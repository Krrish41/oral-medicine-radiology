# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 42 (Corticosteroids, PDF p975-982).
Every fact carries its PDF page. Doses are the book's own; doubtful ones are kept as printed and marked.
Tables 42.1 and 42.2, Figure 42.1 and the summary chart were checked on the page images. The multiple choice questions are not reproduced.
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
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p982, Marked TB; Others Predicted)"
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
        "id": "om_m42_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl,
        "sections": [_sec(f"{i}. {s['title']}", s["content"]) for i, s in enumerate(sections, 1)],
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [

    _topic("regulation", "Corticosteroids: Source, Regulation, Synthesis and Classification", _LONG, [
        "Glomerulosa: aldosterone; fasciculata: cortisol; androgens from fasciculata and reticularis (TOM p975).",
        "CRH drives ACTH, ACTH drives cortisol; cortisol feeds back on both (TOM p975).",
        "Peak at about 6 AM: give the drug early in the morning (TOM p975).",
        "Short 8 to 12, intermediate 12 to 36, long 36 to 72 hours (TOM p976).",
        "Prednisolone is 4 times, dexamethasone 25 times hydrocortisone (TOM p976)."
    ], "Give the dose when the body gives its own: once, early in the morning (TOM p975).", [
        _lq([("L", "Classify corticosteroids. Describe the regulation of their secretion."), ("S", "(a) Hypothalamic-pituitary-adrenal axis; (b) Classification of glucocorticoids; (c) Relative potency of corticosteroids; (d) Synthesis of steroids."), ("B", "(1) Zones of the adrenal cortex; (2) Diurnal rhythm of cortisol; (3) StAR protein; (4) Addison's disease and Cushing's syndrome; (5) Long acting glucocorticoids.")],
            [("Steroids", "Steroids are the name given to a group of hormones, which are produced naturally in the body.", "TOM p975")]),
        _sec("Source and Regulation", """### Adrenal Cortex *(TOM p975)*

| Zone | Position | Product |
| :--- | :--- | :--- |
| **Glomerulosa** | Just beneath the capsule | **Aldosterone**, the most potent mineralocorticoid |
| **Fasciculata** | Middle | **Cortisol** (hydrocortisone), the main circulating glucocorticoid; androgens |
| **Reticularis** | Innermost | Androgens |

### HPA Axis *(TOM p975)*
1. Hypothalamus releases **CRH**.
2. Anterior pituitary releases **ACTH**, in pulses every **30 to 120 minutes**.
3. Adrenal cortex releases **cortisol**.
4. Cortisol, or a steroid taken as a drug, **feeds back** to lower CRH and ACTH.

* **Addison disease:** little cortisol, so **ACTH is high**. Excess steroid, natural or given, **suppresses ACTH**.
* **Stress** releases cytokines, especially **interleukin-1**, which raise cortisol and mobilize glycogen and fat.
* **Diurnal rhythm:** most in early morning (plasma peak about **6 AM**), least at midnight."""),
        _sec("Synthesis", """### Figure 42.1 *(TOM p976)*
The substrate is **cholesterol**. The **StAR** protein moves it from the outer to the inner mitochondrial membrane, where **20,22-desmolase** makes **pregnenolone**.

| Product | Path |
| :--- | :--- |
| **Aldosterone** | Pregnenolone, progesterone, 11-deoxycorticosterone (21-hydroxylase), corticosterone (11 beta-hydroxylase), 18-OH-corticosterone, aldosterone |
| **Cortisol** | 17-OH-pregnenolone, 17-OH-progesterone, deoxycortisol (21-hydroxylase), cortisol (11 beta-hydroxylase) |
| **Androgens** | Dehydroepiandrosterone, androstenedione, testosterone; aromatase leads on to estrone and estradiol |"""),
        _sec("Classification", """### By Duration *(TOM p975-976)*

| Group | Biological half-life | Drugs |
| :--- | :--- | :--- |
| **Short acting** | 8 to 12 hours (text: less than 12) | Hydrocortisone (cortisol), cortisone |
| **Intermediate** | 12 to 36 hours | Prednisolone, methylprednisolone, triamcinolone |
| **Long acting** | 36 to 72 hours (text: more than 36) | Paramethasone, dexamethasone, betamethasone |
| **Mineralocorticoids** | | Desoxycorticosterone acetate (DOCA), fludrocortisone, aldosterone |

### Relative Potency *(TOM p976)*

| Drug | Anti-inflammatory | Mineralocorticoid | Growth inhibiting |
| :--- | :--- | :--- | :--- |
| Hydrocortisone | 1 | 1 | 1 |
| Cortisone | 0.8 | 0.8 | 0.8 |
| Prednisolone, prednisone | **4** | 0.8 | 5 |
| Methylprednisolone | **5** | 0.5 | 7.5 |
| Dexamethasone | **25** | **0** | **80** |
| Fludrocortisone | 10 | **125** | Not given |"""),
        _sec("Viva Pearls & Must-Draw", """* **Read the table across:** dexamethasone has the strongest anti-inflammatory action with no salt effect *(TOM p976)*."""),
    ], [
        _cmp("Glucocorticoid versus Mineralocorticoid (TOM p975-976)", "Point|Glucocorticoid|Mineralocorticoid", "Zone|Fasciculata|Glomerulosa", "Main action|Liver glycogen, anti-inflammatory|Sodium, potassium and fluid", "Example|Cortisol|Aldosterone"),
        _cmp("Addison versus Cushing (TOM p975-976)", "Point|Addison's disease|Cushing's syndrome", "Steroid|Deficient|Excess"),
    ], "Hypothalamus, pituitary, adrenal in a column with CRH, ACTH and cortisol arrows and a minus-sign loop back; adrenal wedge with three zones.", [
        "Which zone makes aldosterone?|Zona glomerulosa [TOM p975]", "Which zone makes cortisol?|Zona fasciculata [TOM p975]", "What drives ACTH release?|Corticotropin releasing hormone from the hypothalamus [TOM p975]", "What happens to ACTH in Addison's disease?|It is elevated [TOM p975]", "Which cytokine raises cortisol in stress?|Interleukin-1 [TOM p975]", "When is plasma cortisol highest?|About 6 AM [TOM p975]", "How often do ACTH pulses occur?|Every 30 to 120 minutes [TOM p975]", "Substrate for steroid synthesis?|Cholesterol [TOM p976]", "What does the StAR protein do?|Moves cholesterol to the inner mitochondrial membrane [TOM p976]", "Three long acting glucocorticoids?|Dexamethasone, betamethasone and paramethasone [TOM p976]", "Potency of prednisolone?|4 times hydrocortisone [TOM p976]", "Potency of dexamethasone?|25 times hydrocortisone [TOM p976]", "Drug with the highest mineralocorticoid potency in the table?|Fludrocortisone, 125 [TOM p976]", "Which enzyme is last in cortisol synthesis?|11 beta-hydroxylase [TOM p976]"]),

    _topic("actions", "Pharmacological Actions of Glucocorticoids", _LONG, [
        "Receptor in cytoplasm, then nucleus, then new protein: 30 to 60 minutes (TOM p976-977).",
        "Anti-insulin: raise glucose, break down protein (TOM p977).",
        "Fat moves from limbs to face and neck (TOM p977).",
        "Inflammation: prostaglandins fall, vessels constrict (TOM p977).",
        "Neutrophils rise in blood; lymphocytes and eosinophils fall (TOM p977)."
    ], "A steroid cannot work at once: it must first make protein. In anaphylaxis adrenaline comes first (first part TOM p977; second TOM p993).", [
        _lq([("L", "Describe the pharmacological actions of glucocorticoids."), ("S", "(a) Anti-inflammatory action of corticosteroids; (b) Metabolic actions; (c) Mechanism of action at cellular level."), ("B", "(1) Permissive action; (2) Buffalo hump and moon face; (3) Effect on blood cells; (4) Effect on bone; (5) Human glucocorticoid receptor.")],
            [("Permissive action", "Permissive actions means in absence of it certain normal functions of the body get affected.", "TOM p976")]),
        _sec("Cellular Action", """### Steps *(TOM p976-977)*
1. The drug enters the cell and binds the **human glucocorticoid receptor** in the cytoplasm.
2. The activated receptor moves to the **nucleus** and binds a site on **chromatin**.
3. Specific **mRNA** is transcribed and specific protein made.
4. This takes at least **30 to 60 minutes**, then the effect lasts long."""),
        _sec("Metabolic Actions", """### Four Metabolisms *(TOM p977)*

| Metabolism | Effect | Result of prolonged use |
| :--- | :--- | :--- |
| **Carbohydrate and protein** | Less glucose uptake, more **gluconeogenesis**, antianabolic | Hyperglycemia, **diabetic-like state**, muscle wasting, thin skin, capillary fragility, slow growth |
| **Fat** | Lipolysis; raised insulin adds lipogenesis; net deposition | **Buffalo hump**, supraclavicular fat, **moon face**, thin limbs |
| **Calcium and bone** | Oppose **vitamin D**, less calcium absorbed | **Osteoporosis**; impaired cartilage and linear growth |
| **Water and electrolytes** | Keep sodium, lose potassium | Edema, hypokalemia |

They keep glucose available for **brain and heart** in starvation."""),
        _sec("Anti-inflammatory Action", """### What Is Suppressed *(TOM p977)*
Edema, fibrin deposition, capillary dilatation, leukocyte migration, phagocytosis. Blood changes are greatest at **6 hours** and gone in **24 hours**.

* **Neutrophils rise in blood**: released from marrow, unable to leave the vessels.
* **Lymphocytes fall** (T more than B); monocytes, eosinophils, basophils move to lymphoid tissue.
* **Macrophage-migration inhibition factor, TNF, IL-1, 2, 3 and 6** inhibited.
* **Prostaglandin, leukotriene and platelet activating factor** reduced, through phospholipase; less cyclooxygenase.
* **Vasoconstriction** on the skin; less mast cell degranulation and histamine, so lower capillary permeability."""),
        _sec("Other Actions", """### By System *(TOM p977)*

| System | Effect |
| :--- | :--- |
| **Immune** | Antibody level not significantly lowered; early steps and cell mediated immunity suppressed; prevents homograft rejection |
| **Blood** | More hemoglobin, red cells, neutrophils, platelets |
| **CNS** | Mild euphoria; large doses may raise intracranial pressure |
| **Stomach** | More acid and pepsin: **peptic ulcer** |
| **Hormones** | Suppress ACTH, GH, TSH, LH |
| **Fetal lung** | **Surfactant** production |
| **Cell** | Inhibits DNA synthesis and division; catabolic on lymphoid tissue, muscle, fat, skin |
| **Kidney** | Maintains filtration; more uric acid excreted |"""),
        _sec("Viva Pearls & Must-Draw", """* **High white count on steroids** may be the drug, not infection: neutrophils cannot leave the vessel *(first part TOM p977; interpretation added)*."""),
    ], [
        _cmp("Blood Cells on Glucocorticoids (TOM p977)", "Point|Rise|Fall", "Cells|Neutrophils, red cells, platelets|Lymphocytes, monocytes, eosinophils, basophils", "Reason|Marrow release, less migration|Redistribution to lymphoid tissue"),
        _cmp("Direct versus Permissive (TOM p976)", "Point|Direct|Permissive", "Meaning|The steroid causes the effect|Its absence lets normal functions fail"),
    ], "Cell with steroid passing the membrane, receptor, nucleus, mRNA and protein, with a clock at 30 to 60 minutes; below, vessel with neutrophils kept inside.", [
        "Where is the glucocorticoid receptor?|In the cytoplasm [TOM p976]", "Why is the onset delayed?|New protein must be made, 30 to 60 minutes [TOM p977]", "Effect on blood glucose?|It rises [TOM p977]", "Name of the fat in the neck?|Buffalo hump [TOM p977]", "Which vitamin do they antagonize?|Vitamin D [TOM p977]", "Effect on sodium and potassium?|Sodium is retained and potassium lost [TOM p977]", "Effect on neutrophils in blood?|Increase [TOM p977]", "Which lymphocytes fall more?|T lymphocytes [TOM p977]", "Three mediators reduced?|Prostaglandin, leukotriene and platelet activating factor [TOM p977]", "When are blood changes maximal?|At 6 hours [TOM p977]", "Effect on the stomach?|More acid and pepsin, risk of ulcer [TOM p977]", "Effect on the fetal lung?|Stimulates surfactant [TOM p977]", "Four pituitary hormones suppressed?|ACTH, GH, TSH and LH [TOM p977]", "Are antibodies much reduced?|No [TOM p977]"]),

    _topic("uses_precautions", "Uses of and Precautions with Glucocorticoids", _LONG, [
        "Replacement, intensive, prolonged high dose, low dose palliative, topical, diagnostic (TOM p977-978).",
        "Oral uses: aphthae, pemphigus, erythema multiforme, lichen planus, OSMF (TOM p978).",
        "Ask about peptic ulcer; check urine sugar, weight, blood pressure (TOM p978).",
        "Never stop abruptly (TOM p978).",
        "Raise the dose in acute infection or stress (TOM p978)."
    ], "Steroid without antibiotic in an infected mouth feeds the infection (TOM p978).", [
        _lq([("S", "(a) Role of corticosteroid in the management of oral conditions (TB); (b) Precautions during steroid therapy; (c) Diagnostic uses of steroids."), ("L", "Discuss the uses of corticosteroids in medicine and dentistry with precautions."), ("B", "(1) Dexamethasone suppression test; (2) Substitution therapy; (3) Abrupt withdrawal; (4) Steroid in infection; (5) Four oral diseases treated with steroids.")],
            [("Instruction to the patient", "Instruct the patient not to stop the therapy abruptly", "TOM p978")]),
        _sec("Uses", """### Plan of Therapy *(TOM p977-978)*

| Therapy | Conditions |
| :--- | :--- |
| **Substitution** | Addison's disease, hypopituitarism |
| **Intensive, short term** | Anaphylactic shock, status asthmaticus, acute necrotizing vasculitis |
| **Prolonged high dose** | Rheumatic fever, ulcerative colitis, subacute hepatitis, autoimmune hemolytic anemia, **pemphigus**, ITP, Hodgkin's disease |
| **Low dose palliative** | With salicylates in rheumatoid arthritis; to suppress ACTH in congenital virilizing adrenal hyperplasia |
| **Topical** | Skin, mouth, eye, external ear |
| **Diagnostic** | **Dexamethasone suppression** of the adrenal; cortisone test in calcium disorder; prednisolone test for intra- versus extrahepatic jaundice |
| **Miscellaneous** | Bell's palsy, infective hepatitis, encephalitis |"""),
        _sec("Role in Oral Conditions", """### Dental Use *(TOM p978-981)*

| Condition | Steroid in this chapter |
| :--- | :--- |
| **Aphthous stomatitis** | Topical with Orabase; hydrocortisone acetate 25 mg/mL into the lesion; triamcinolone 0.1 percent |
| **Lichen planus** | Topical 1 percent hydrocortisone twice a day; triamcinolone into the lesion |
| **Pemphigus** | Topical, intralesional; systemic prednisone with an immunosuppressant: **life saving** |
| **Erythema multiforme** | Prednisone 30 mg/day for several days |
| **Oral submucous fibrosis** | Hydrocortisone or triamcinolone into the fibrosed area |
| **Desquamative gingivitis** | Hydrocortisone 0.25 to 0.5 percent |
| **Mucous membrane pemphigoid, cheilitis, hemangioma** | Triamcinolone, topical or intralesional |
| **Post-herpetic neuralgia, Bell's palsy, sinusitis** | Systemic, as given under each |"""),
        _sec("Precautions", """### Six Rules *(TOM p978)*
1. **History** of peptic ulcer before starting.
2. **Urine sugar** periodically.
3. Record **weight and blood pressure**.
4. **Do not stop abruptly**: sudden withdrawal after long use may cause acute adrenal insufficiency; the axis may need months to recover *(TOM p976)*.
5. **Increase the dose** in acute infection or when the patient must undergo treatment.
6. **Do not use in infection** unless it is treated with an antibiotic at the same time."""),
        _sec("Viva Pearls & Must-Draw", """* **Saliva washes topical steroid away**: use an adhesive base such as Orabase *(TOM p978-979)*."""),
    ], [
        _cmp("Topical versus Systemic Steroid in the Mouth (TOM p978-979)", "Point|Topical or intralesional|Systemic", "For|Aphthae, lichen planus, OSMF|Severe pemphigus, erythema multiforme", "Limit|Diluted by saliva|Adrenal suppression"),
        _cmp("Replacement versus Suppressive Therapy (TOM p977)", "Point|Replacement|Suppressive", "Aim|Give what is missing|Damp down disease", "Example|Addison's disease|Pemphigus"),
    ], "Mouth in the center with six labels (aphthae, lichen planus, pemphigus, erythema multiforme, OSMF, desquamative gingivitis) and a traffic sign: do not stop suddenly.", [
        "Four oral diseases treated with steroids?|Aphthous stomatitis, pemphigus, erythema multiforme and lichen planus [TOM p978]", "Two conditions needing substitution?|Addison's disease and hypopituitarism [TOM p977]", "Two emergencies treated with intensive steroid?|Anaphylactic shock and status asthmaticus [TOM p977]", "Which history is asked first?|Peptic ulceration [TOM p978]", "Which urine test is repeated?|Sugar [TOM p978]", "Why not stop abruptly?|Acute adrenal insufficiency may follow [TOM p976]", "What is done if infection develops?|Increase the steroid dose and give antibiotics [TOM p978]", "Diagnostic steroid test for the adrenal?|Dexamethasone suppression [TOM p978]", "Strength of hydrocortisone for desquamative gingivitis?|0.25 to 0.5 percent [TOM p978]", "Prednisone dose in erythema multiforme?|30 mg/day [TOM p978]", "How is steroid given in OSMF?|Injected into the areas of fibrosis [TOM p978]", "Vehicle that holds steroid on the mucosa?|Orabase [TOM p978]", "Name two non-oral prolonged high dose uses.|Ulcerative colitis and autoimmune hemolytic anemia [TOM p977]"]),

    _topic("short_intermediate", "Hydrocortisone, Cortisone, Prednisolone and Methylprednisolone", _LONG, [
        "Hydrocortisone: natural, rapid, short (TOM p978).",
        "OSMF: hydrocortisone 25 to 50 mg/mL into the lesion, fortnightly (TOM p978).",
        "Addison: 20 mg morning, 10 mg afternoon (TOM p978).",
        "Prednisolone: 4 times hydrocortisone, little sodium retention (TOM p978).",
        "Methylprednisolone: pulse therapy (TOM p979)."
    ], "Hydrocortisone 100 mg IV is the steroid of the emergency tray; prednisolone tablets are the steroid of the oral medicine clinic (doses TOM p978-979; the wording is added).", [
        _lq([("L", "Describe the uses and doses of hydrocortisone and prednisolone."), ("S", "(a) Hydrocortisone in oral submucous fibrosis; (b) Prednisolone; (c) Methylprednisolone."), ("B", "(1) Dose in status asthmaticus; (2) Dose in Addison's disease; (3) Prednisone in post-herpetic neuralgia; (4) Pulse therapy; (5) Trade names of prednisolone.")],
            [("Hydrocortisone", "It is naturally occurring steroid. It acts rapidly but has short duration of action.", "TOM p978")]),
        _sec("Hydrocortisone", """### Uses and Dose *(TOM p978)*
Anti-allergic and anti-inflammatory.

| Use | Dose or form |
| :--- | :--- |
| **OSMF** | **25 to 50 mg/mL into the fibrosis, fortnightly**; topical in Orabase; 25 mg tablets, 100 mg/day, relieve burning; combined with dexamethasone (printed 90 mg) at biweekly intervals. Fibrinolytic, less collagen |
| **Aphthous ulcer** | Topical with Orabase; acetate **25 mg/mL** intralesional |
| **Desquamative gingivitis** | 0.25 to 0.5 percent cream or ointment |
| **Osteoarthritis** | 25 mg/mL into the joint; repeated injections may destroy the joint painlessly |
| **Addison disease** | 20 to 30 mg/day: **20 mg morning, 10 mg afternoon** |
| **Congenital adrenal hyperplasia** | 0.6 mg/kg oral in 2 to 4 doses |
| **Lichen planus, pemphigus, eczema** | 1 percent twice a day; severe pemphigus systemic, life saving |
| **Ulcerative colitis, Crohn's disease** | 100 mg on alternate days; high dose: intestinal perforation |
| **Shock, status asthmaticus** | **100 mg IV bolus + 100 mg infusion every 8 hours** |

**Trade names:** Cortef, Efcorlin, Wycort, Orabase-HCA.

**Preparations:** tablets 5, 10, 20 mg; eye drops 1 percent; nasal drops 0.025; skin 0.25 to 2.5 percent. Acetate 25, 50 mg/mL for soft tissue and joint. Sodium phosphate 50 mg/mL. Sodium succinate 100 to 1000 mg/vial IV, IM."""),
        _sec("Cortisone", """### Rarely Used Now *(TOM p978)*
* **OSMF:** 25 mg tablet, or 25 mg/mL IM.
* **Addison:** 25 to 40 mg a day maintenance. **Hodgkin lymphoma:** lower doses.
* Corlin, Cortone; tablets 5, 10, 25 mg; injection printed 22, 25 mg/mL."""),
        _sec("Prednisolone and Prednisone", """### Most Selective, Four Times as Potent *(TOM p978-979)*
Mainly anti-inflammatory, anti-allergic, immunosuppressive; little sodium retention.

| Use | Dose |
| :--- | :--- |
| **Rheumatoid arthritis** | 10 mg/day divided, raised slowly |
| **Collagen disease** (polyarteritis nodosa) | 1 mg/kg daily; raise by 20 mg; reduce to 5 mg/week |
| **Lupus erythematosus** | IM, IV; topical 2 to 3 times a day in the mouth |
| **Acute lymphoblastic leukemia** | Oral maintenance, at least 2 to 3 years |
| **Erythema multiforme** | **30 mg/day** for several days; life saving when severe |
| **Pemphigus** | Topical, intralesional, systemic, then reduce; with cyclosporine |
| **Bullous pemphigoid** | Low dose with dapsone, short |
| **Behcet's syndrome** | Systemic with immunosuppressants if life threatening; intralesional; topical |
| **Rheumatic arthritis** | 40 mg/day divided |
| **Status asthmaticus** | 40 to 60 mg, withdrawn slowly |
| **Advanced malignancy** | 30 mg/day for relief |
| **Post-herpetic neuralgia** | **40 to 60 mg daily for 1 to 2 weeks**; IM, IV over 60 years |
| **Others** | Amyloidosis, cyclic neutropenia, purpura, urticaria, renal disease |

**Trade names:** Delta-cortef, Prelone, **Wysolone**, Meticorten. Tablets 5, 10, 20 mg; syrup 15 mg/5 mL; drops 5 mg/mL; injection 25, 50 mg/mL. Summary chart: 5 to 60 mg/day in divided doses *(TOM p981)*."""),
        _sec("Methylprednisolone", """### Slightly More Potent and Selective *(TOM p979)*
Uses as prednisolone; known for **pulse therapy**: rheumatoid arthritis, renal transplant, ulcerative colitis. Medrol, Depomedrol; tablets 2 mg; injection 20, 40, 80 mg/mL."""),
        _sec("Viva Pearls & Must-Draw", """* **Succinate for the vein, acetate for the lesion or joint** *(TOM p978)*."""),
    ], [
        _cmp("Hydrocortisone versus Prednisolone (TOM p976, p978)", "Point|Hydrocortisone|Prednisolone", "Potency|1|4", "Action|Short|Intermediate", "Sodium retention|1|0.8, little", "Best use|Replacement, emergency|Long suppression"),
        _cmp("Hydrocortisone Salts (TOM p978)", "Salt|Strength|Route", "Acetate|25, 50 mg/mL|Lesion, joint", "Sodium phosphate|50 mg/mL|IV, IM, SC", "Sodium succinate|100 to 1000 mg/vial|IV, IM"),
    ], "Syringe entering a pale fibrous band of the cheek (OSMF) labelled 25 to 50 mg/mL fortnightly; beside it a dose ladder for prednisolone.", [
        "Which steroid is naturally occurring?|Hydrocortisone [TOM p978]", "Intralesional dose of hydrocortisone in OSMF?|25 to 50 mg/mL fortnightly [TOM p978]", "Split of the dose in Addison's disease?|20 mg in the morning and 10 mg in the afternoon [TOM p978]", "Dose in shock or status asthmaticus?|100 mg IV bolus and 100 mg infusion every 8 hours [TOM p978]", "Risk of repeated joint injections?|Painless destruction of the joint [TOM p978]", "Prednisolone compared with hydrocortisone?|Four times more potent [TOM p978]", "Prednisone dose in post-herpetic neuralgia?|40 to 60 mg daily for 1 to 2 weeks [TOM p979]", "Prednisone dose in status asthmaticus?|40 to 60 mg, then withdrawn gradually [TOM p979]", "Which drug is added to prednisone in pemphigus?|An immunosuppressant such as cyclosporine [TOM p979]", "Which drug is added in bullous pemphigoid?|Dapsone [TOM p979]", "What is methylprednisolone known for?|Pulse therapy [TOM p979]", "Two trade names of prednisolone?|Wysolone and Delta-cortef [TOM p979]", "Why does hydrocortisone help OSMF?|Fibrinolytic and reduces collagen formation [TOM p978]", "Daily dose range of prednisolone in the summary chart?|5 to 60 mg [TOM p981]"]),

    _topic("long_topical", "Triamcinolone, Dexamethasone, Betamethasone and Newer Steroids", _LONG, [
        "Triamcinolone 10 to 20 mg/mL, 0.5 to 1 mL into the lesion (TOM p979).",
        "Triamcinolone 0.1 percent on the mucosa 2 to 3 times a day (TOM p979).",
        "Dexamethasone: very potent, no fluid retention in the table (TOM p976, p979).",
        "Betamethasone: cerebral edema and shock (TOM p979).",
        "Budesonide, fluticasone inhaled; clobetasol 0.05 percent topical (TOM p980)."
    ], "Mucosal lesion that saliva keeps washing: put the drug under the surface, not on it (TOM p979).", [
        _lq([("L", "Describe the topical and intralesional steroids used in oral medicine."), ("S", "(a) Triamcinolone; (b) Dexamethasone; (c) Betamethasone; (d) Newer corticosteroids."), ("B", "(1) Kenacort; (2) Dose of intralesional triamcinolone; (3) Betnovate; (4) Clobetasol; (5) Steroid for benign migratory glossitis.")],
            [("Dexamethasone", "It is very potent and highly selective glucocorticosteroids.", "TOM p979")]),
        _sec("Triamcinolone", """### Uses and Dose *(TOM p979)*
Slightly more potent than prednisolone, highly selective.

| Use | Dose |
| :--- | :--- |
| **Lichen planus, OSMF, aphthae** | Acetonide **10 to 20 mg/mL, 0.5 to 1 mL** into the lesion, repeated; **0.1 percent** ointment 2 to 3 times a day |
| **Cheilitis** (contact, exfoliative, plasma cell, granulomatous) | 0.2 percent topical; repeated intralesional |
| **Mucous membrane pemphigoid** | Topical or intralesional |
| **Hemangioma** | Intralesional and IM at intervals, with immunosuppressants |
| **Asthma** | 40 mg oral; 40 mg/mL IM |
| **Rheumatoid arthritis** | 10 to 40 mg large joint; 2 to 6 mg/mL small joint |
| **Osteoarthritis** | 20 mg/mL |
| **Eye** (keratitis, spring catarrh, iritis) | 0.1 percent drops every 4 hours by day |
| **Purpura** | 40 mg/mL IM until platelets are normal, then taper |

**Trade names:** **Kenacort**, Kenalog, Ledercort, Aristocort, Atolone. Oral 1, 4, 8 mg; injection 3, 10, 40 mg/mL."""),
        _sec("Dexamethasone and Betamethasone", """### Long Acting Pair *(TOM p979-980)*

| Point | Dexamethasone | Betamethasone |
| :--- | :--- | :--- |
| **Action** | Very potent, highly selective; for adrenal suppression | Same |
| **Allergy, serum sickness, angioneurotic edema** | 24 mg IV; ointment 2 to 4 times a day | Same uses |
| **Benign migratory glossitis** | Topical 4 to 5 times a day | |
| **Eye** | 1 percent drops every 4 hours and at bedtime | 0.1 percent drops |
| **Shock, cerebral edema** | 24 mg/mL IV infusion and IM | **Mainly preferred here** |
| **Trade names** | **Decadron**, Wymesone | Celestone, **Betnovate**, Betnesol, Betnelan |
| **Preparations** | Tablets 0.25 to 6 mg; injection 4 to 20 mg/mL | Drops 0.5 mg/mL, tablets 0.5 to 1 mg, cream 0.12 percent, injection 4 mg/mL |"""),
        _sec("Newer Drugs", """### Six Names *(TOM p980)*

| Drug | Form | Use |
| :--- | :--- | :--- |
| **Budesonide** (Budecort) | Inhaler 100, 200, 400 per puff; adult 200 to 1600, child 200 to 800 a day (printed mg) | Chronic asthma |
| **Fluticasone** (Flixotide) | Inhaler, twice a day | Asthma prophylaxis; negligible absorption |
| **Clobetasol** (Emosone) | **0.05 percent**, 2 to 4 times a day | Skin |
| **Fluocinolone** (Flucort) | 0.05 percent; 0.025 percent in the chart | Lichen planus, aphthae *(TOM p981)* |
| **Halcinonide** (Clobederm-H) | 0.025 to 0.1 percent | Skin |
| **Mometasone** (Elocon) | 0.1 percent twice a day | Skin |"""),
        _sec("Summary Chart", """### Topical Choices *(TOM p981)*

| Drug | Product | Dose | Avoid in |
| :--- | :--- | :--- | :--- |
| Hydrocortisone | Wycort 2.5, Orabase HCA 0.5, Locoid 0.001 percent | 3 to 4 times | HSV, diabetes, TB, osteoporosis, pregnancy |
| Triamcinolone | Kenalog cream 0.1, spray 0.2 percent; Tac-3 3 mg/mL intralesional 2 to 3 mL | 3 to 4 times | Viral infection, TB |
| Betamethasone | Diprovate 0.05, Valisone 0.1, Betnovate 0.12 percent | 3 to 4 times | Viral infection, live viral immunization |
| Fluocinolone | Flucort, Cuti cream 0.025 percent | 3 to 4 times | Viral infection |

**Local adverse effects:** cutaneous atrophy, secondary infection, delayed healing; glaucoma is listed for hydrocortisone."""),
        _sec("Viva Pearls & Must-Draw", """* **Never on a viral ulcer:** every topical steroid in the chart lists viral infection as a contraindication *(TOM p981)*."""),
    ], [
        _cmp("Triamcinolone versus Dexamethasone (TOM p976, p979)", "Point|Triamcinolone|Dexamethasone", "Duration|Intermediate|Long", "Oral use|Lichen planus, OSMF, aphthae|Migratory glossitis", "Brand|Kenacort|Decadron"),
        _cmp("Inhaled versus Skin Steroids (TOM p980)", "Point|Inhaled|Skin", "Drugs|Budesonide, fluticasone|Clobetasol, mometasone, halcinonide", "Use|Asthma|Dermatoses"),
    ], "White lace lesion on the cheek with a needle depositing 0.5 to 1 mL beneath it; beside it a ladder of topical strengths.", [
        "Intralesional dose of triamcinolone?|0.5 to 1 mL of 10 to 20 mg/mL [TOM p979]", "Strength of topical triamcinolone in the mouth?|0.1 percent [TOM p979]", "Two trade names of triamcinolone?|Kenacort and Ledercort [TOM p979]", "Strength for cheilitis?|0.2 percent [TOM p979]", "Vascular lesion treated with triamcinolone?|Hemangioma [TOM p979]", "Dexamethasone in allergic disease?|24 mg IV [TOM p979]", "Tongue condition treated with topical dexamethasone?|Benign migratory glossitis [TOM p979]", "Where is betamethasone mainly preferred?|Cerebral edema and shock [TOM p979]", "Two trade names of betamethasone?|Betnovate and Celestone [TOM p980]", "Two inhaled steroids?|Budesonide and fluticasone [TOM p980]", "Strength of clobetasol?|0.05 percent [TOM p980]", "Infection in which topical steroids are avoided?|Viral, such as herpes simplex [TOM p981]", "Three local adverse effects?|Atrophy, secondary infection and delayed healing [TOM p981]", "Weakness of topical steroid in the mouth?|Saliva dilutes it [TOM p979]"]),

    _topic("adverse", "Adverse Effects and Contraindications of Glucocorticoids", _LONG, [
        "Cushingoid look: moon face, buffalo hump (TOM p980).",
        "Osteoporosis, hyperglycemia, peptic ulcer, cataract, glaucoma (TOM p980).",
        "HPA suppression after prolonged use (TOM p980).",
        "Infections spread, wounds heal slowly (TOM p980).",
        "100 mg hydrocortisone daily for over 2 weeks: Cushing syndrome (TOM p980)."
    ], "Moon face in the waiting room: expect slow healing, hidden infection and an adrenal that cannot answer stress (TOM p980).", [
        _lq([("L", "Describe the adverse effects and contraindications of corticosteroid therapy."), ("S", "(a) Adverse effects of glucocorticoids; (b) Contraindications of steroids; (c) HPA axis suppression."), ("B", "(1) Cushingoid appearance; (2) Ocular effects of steroids; (3) Steroid in pregnancy; (4) Steroid in herpes simplex; (5) Steroid myopathy.")],
            [("Cushing syndrome", "Most patients who are given daily doses of 100 mg of hydrocortisone for longer than 2 weeks undergo series of changes termed as Cushing syndrome", "TOM p980")]),
        _sec("Adverse Effects", """### With Long Use *(TOM p980)*

| System | Effect |
| :--- | :--- |
| **Fat** | Moon face, buffalo hump, upper abdomen, supraclavicular fat: **Cushingoid appearance** |
| **Fluid** | Edema, hypokalemia, hypertension |
| **Bone** | Osteoporosis, **osteonecrosis**, fractures; stunted growth in children |
| **Glucose** | Hyperglycemia, glycosuria |
| **HPA axis** | ACTH and own steroid production suppressed |
| **Stomach** | Peptic ulcer |
| **Eye** | **Subcapsular cataract, glaucoma** |
| **Muscle** | Wasting of limbs, worst with **fluorinated** drugs: betamethasone, triamcinolone |
| **Infection** | Fungal, bacterial, viral; delayed healing |
| **Others** | Acne, thin skin, weight gain, hepatomegaly; Kaposi's sarcoma may be activated in AIDS |"""),
        _sec("Contraindications", """### And the Reason *(TOM p980)*

| Contraindication | Reason |
| :--- | :--- |
| **Cushing syndrome** (absolute) | Already in excess |
| **Diabetes mellitus** | Anti-insulin |
| **Hypertension** | Pressure rises; hypokalemia and alkalosis; intracranial hypertension |
| **Pregnancy, first trimester; lactation** | **Cleft palate**, growth retardation |
| **Peptic ulcer** | Bleeding, **silent perforation** |
| **Osteoporosis** | Opposes vitamin D |
| **Glaucoma** | Intraocular pressure rises |
| **Heart failure** | Sodium retention |
| **Herpes simplex** | Palliative only; favors **spread** |

**Caution:** pregnancy, tuberculosis, epilepsy, debilitated patients."""),
        _sec("Viva Pearls & Must-Draw", """* **Silent perforation:** the steroid hides the pain of the ulcer *(perforation TOM p980; reason added)*."""),
    ], [
        _cmp("Local versus Systemic Adverse Effects (TOM p980-981)", "Point|Local|Systemic", "Examples|Atrophy, candidal and other infection|Moon face, diabetes, osteoporosis", "Seen with|Creams, injections|Tablets for long periods"),
        _cmp("Iatrogenic Cushing versus Addison on Withdrawal (TOM p976, p980)", "Point|During long therapy|After sudden stop", "Picture|Cushing syndrome|Acute adrenal insufficiency", "Reason|Excess steroid|Atrophied cortex"),
    ], "Front figure with moon face, thick trunk and thin limbs; labels for eye, stomach, bone, sugar, skin and muscle.", [
        "Two features of Cushingoid appearance?|Moon face and buffalo hump [TOM p980]", "Two ocular adverse effects?|Subcapsular cataract and glaucoma [TOM p980]", "Effect on bone?|Osteoporosis and osteonecrosis [TOM p980]", "Effect on children's growth?|Suppressed skeletal growth [TOM p980]", "Which steroids waste muscle most?|Fluorinated ones such as betamethasone and triamcinolone [TOM p980]", "Absolute contraindication?|Cushing syndrome [TOM p980]", "Dose and time that produce Cushing syndrome?|100 mg hydrocortisone daily for more than 2 weeks [TOM p980]", "Fetal risk in the first trimester?|Cleft palate and growth retardation [TOM p980]", "Risk in peptic ulcer?|Bleeding and silent perforation [TOM p980]", "Why avoid in herpes simplex?|It favors spread of the infection [TOM p980]", "Why avoid in heart failure?|Sodium retention aggravates it [TOM p980]", "Effect on wound healing?|Delayed [TOM p980]", "Tumor activated in AIDS?|Kaposi's sarcoma [TOM p980]", "Three conditions needing caution?|Tuberculosis, epilepsy and pregnancy [TOM p980]"]),

    _topic("mineralo", "Mineralocorticoids: DOCA and Fludrocortisone", _SHORT, [
        "Keep sodium, lose potassium (TOM p980).",
        "Receptor in the cytoplasm of principal cells (TOM p980).",
        "DOCA: precursor of aldosterone; 2 to 5 mg sublingual (TOM p980).",
        "Fludrocortisone 0.1 mg: Addison's disease (TOM p980).",
        "Drug of choice in autonomic neuropathy (TOM p981)."
    ], "Addison's disease lacks both hormones: hydrocortisone for stress, fludrocortisone for salt (doses TOM p978, p980; pairing added).", [
        _lq([("S", "(a) Mineralocorticoids; (b) Fludrocortisone; (c) Desoxycorticosterone acetate."), ("B", "(1) Action of aldosterone; (2) Dose of fludrocortisone; (3) Adverse effects of mineralocorticoids; (4) Contraindications; (5) Drug of choice in autonomic neuropathy.")],
            [("Mineralocorticoid action", "They have sodium retaining and potassium depleting action.", "TOM p980")]),
        _sec("Mechanism", """### Salt and Water *(TOM p980)*
* Aldosterone, fludrocortisone, desoxycorticosterone.
* Bind receptors in the **cytoplasm of principal cells**, then act as glucocorticoids do: more sodium reabsorbed, more potassium secreted.
* One dose of aldosterone retains sodium and increases urinary potassium. In deficiency the tubules **cannot conserve sodium**."""),
        _sec("Drugs", """### Compared *(TOM p980-981)*

| Point | DOCA | Fludrocortisone |
| :--- | :--- | :--- |
| **Nature** | Precursor of aldosterone; mainly mineralocorticoid | More potent; some glucocorticoid action, anti-inflammatory only at high dose |
| **Addison's disease** | 2 to 5 mg sublingual; 10 to 20 mg IM once or twice a week | 0.1 mg tablet; 0.1 to 0.2 mg daily maintenance |
| **Hypotension** | Severe postural: 2 to 5 mg/day sublingual | Yes |
| **Hypoaldosteronism** | 20 mg/mL IM weekly | |
| **Autonomic neuropathy** | | **Drug of choice**, 0.5 to 1 mg/day |
| **Congenital adrenal hypoplasia** (as printed) | | 0.1 mg/day, for salt wasting (printed resting) |
| **Trade name** | Percorten | Florinef |"""),
        _sec("Adverse Effects and Contraindications", """### Lists *(TOM p981)*
* **Adverse:** edema, **hypokalemia**, progressive rise in blood pressure, fluid and electrolyte disturbance, weight gain; systemic hypotension is also printed.
* **Contraindicated:** hypertension, systemic heart disease, osteoporosis, Cushing syndrome."""),
        _sec("Viva Pearls & Must-Draw", """* **125 to 1:** fludrocortisone against hydrocortisone for salt retention *(TOM p976)*."""),
    ], [
        _cmp("DOCA versus Fludrocortisone (TOM p980-981)", "Point|DOCA|Fludrocortisone", "Route|Sublingual, IM|Oral", "Glucocorticoid action|Little|Some", "Brand|Percorten|Florinef"),
    ], "Kidney tubule cell: sodium drawn back into blood, potassium pushed into urine, with aldosterone at the receptor.", [
        "Action on sodium and potassium?|Retain sodium and deplete potassium [TOM p980]", "Three mineralocorticoids?|Aldosterone, fludrocortisone and desoxycorticosterone [TOM p980]", "Which kidney cells do they act on?|Principal cells [TOM p980]", "What does DOCA become?|It is a precursor of aldosterone [TOM p980]", "Sublingual dose of DOCA?|2 to 5 mg a day [TOM p980]", "Tablet strength of fludrocortisone?|0.1 mg [TOM p980]", "Drug of choice in autonomic neuropathy?|Fludrocortisone [TOM p981]", "Trade name of fludrocortisone?|Florinef [TOM p981]", "Trade name of DOCA?|Percorten [TOM p980]", "Electrolyte disturbance caused?|Hypokalemia [TOM p981]", "Two contraindications?|Hypertension and heart disease [TOM p981]", "What fails in aldosterone deficiency?|The tubules cannot conserve sodium [TOM p980]"]),

    _topic("dental", "Dental Care of the Patient on Steroids", _LONG, [
        "Consult the physician first (TOM p981).",
        "Minor work: no change of dose (TOM p981).",
        "Moderate stress: double the dose 8 hours before, then taper (TOM p981).",
        "Major surgery: 100 mg cortisol IM 8 hours before, 300 mg IV during (TOM p981).",
        "Look for osteoporotic jaw and periodontal change (TOM p981)."
    ], "Match the steroid to the stress: scaling nothing extra, impaction double, general anesthesia by injection (TOM p981).", [
        _lq([("L", "Discuss the dental management of a patient on long term corticosteroid therapy."), ("S", "(a) Steroid cover for dental procedures; (b) Adrenal suppression and dentistry; (c) Oral and jaw changes in long term steroid therapy."), ("B", "(1) Doubling the dose; (2) Procedures needing no change of dose; (3) Signs of adrenal insufficiency; (4) Cover for major surgery; (5) Tapering after surgery.")],
            [("Doubling the dose", "For moderate stressful dental procedure in suppressed patients, normal dose should be doubled 8 hours before the procedure like 3rd molar impaction, vertical extraction, incision and drainage of dental infection.", "TOM p981")]),
        _sec("Before Treatment", """### Assess *(TOM p981)*
* **Consult the physician** about any change of dose.
* **Jaw and periodontium:** adrenal suppression goes with osteoporotic change in the jaw and degenerative change in the periodontium.
* **Under stress** the patient may show **hypotension, vomiting, glucose intolerance, arthralgia**. Support blood pressure, fluid volume and electrolytes."""),
        _sec("Steroid Cover by Procedure", """### Three Levels *(TOM p981)*

| Stress | Procedures | Cover |
| :--- | :--- | :--- |
| **Minor** | Minor restoration, minor biopsy, denture or orthodontic adjustment, scaling, prophylaxis | None: keep the usual dose; minimum stress |
| **Moderate** | **Third molar impaction**, vertical extraction, incision and drainage | **Double the normal dose 8 hours before**; taper back when pain and fever have gone |
| **Major** | General anesthesia, facial trauma, severe infection, orthognathic surgery | **100 mg cortisol IM 8 hours before**, then **300 mg hydrocortisone IV** during |

(Present guidance often gives smaller cover: extra.)"""),
        _sec("If the Patient Collapses", """### Acute Adrenal Insufficiency *(TOM p995)*
Collapse with hypoglycemia and hypotension during stress. Give **hydrocortisone** promptly and **send to hospital**. The book's emergency chapter says dexamethasone and methylprednisolone are contraindicated for this."""),
        _sec("Viva Pearls & Must-Draw", """* **Why cover is needed:** the suppressed cortex may take several months to recover after the drug is stopped *(TOM p976)*."""),
    ], [
        _cmp("Moderate versus Major Procedure (TOM p981)", "Point|Moderate|Major", "Example|Impaction|Orthognathic surgery", "Route|Usual dose doubled|IM, then IV infusion", "Timing|8 hours before|8 hours before and during"),
        _cmp("Scaling versus Impaction (TOM p981)", "Point|Scaling|Impaction", "Dose change|None|Doubled"),
    ], "Three steps rising: scaling (no change), impaction (x 2, 8 hours before), general anesthesia (100 mg IM + 300 mg IV).", [
        "First step before treating a patient on steroids?|Consult the physician [TOM p981]", "Three procedures needing no change of dose?|Minor restoration, scaling and denture adjustment [TOM p981]", "Cover for third molar impaction?|Double the normal dose 8 hours before [TOM p981]", "When is the dose tapered back?|After pain, fever and other stress have ceased [TOM p981]", "IM dose before major surgery?|100 mg cortisol 8 hours before [TOM p981]", "IV dose during major surgery?|300 mg hydrocortisone [TOM p981]", "Four signs in stressful conditions?|Hypotension, vomiting, glucose intolerance and arthralgia [TOM p981]", "Jaw change after long steroid therapy?|Osteoporotic change [TOM p981]", "Periodontal change?|Degenerative change [TOM p981]", "What three things are supported in collapse?|Blood pressure, fluid volume and electrolytes [TOM p981]", "Steroid for acute adrenal insufficiency?|Hydrocortisone [TOM p995]", "How long may the HPA axis take to recover?|Several months [TOM p976]"]),
]
