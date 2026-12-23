# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 33 (Endocrine Disorders, PDF p857-876) with DMR Reference Chapter 29, general part and endocrine part (PDF p681-697).
Every fact carries its PDF page. Misprints and places where a chapter disagrees with itself are kept and marked.

Topics
 1. Endocrine System: Glands, Hormones and Classification of Disorders
 2. Systemic Disease in the Jaws: General Radiographic Features
 3. Anatomy and Physiology of the Pituitary, Thyroid, Parathyroid and Adrenal Glands
 4. Hyperpituitarism: Gigantism and Acromegaly
 5. Hypopituitarism: Pituitary Dwarfism, Simmond's Disease and Sheehan's Syndrome
 6. Progeria
 7. Hyperthyroidism (Thyrotoxicosis)
 8. Hypothyroidism: Cretinism, Juvenile Myxedema and Myxedema
 9. Hyperparathyroidism: Types, Clinical and Oral Features
10. Hyperparathyroidism: Radiographic Features and Differential Diagnosis
11. Hypoparathyroidism
12. Pseudohypoparathyroidism (Albright Hereditary Osteodystrophy)
13. Diabetes Mellitus: Definition, Types, Etiology and Pathogenesis
14. Diabetes Mellitus: Clinical, Oral and Radiographic Features and Complications
15. Diabetes Mellitus: Diagnosis and Medical Management
16. Diabetes Mellitus: Dental Considerations
17. Diabetes Insipidus
18. Addison's Disease (Chronic Adrenal Insufficiency)
19. Adrenogenital Syndrome
20. Cushing's Syndrome
21. Acute Adrenal Insufficiency and Steroid Cover
22. Hypergonadism and Hypogonadism
23. Pregnancy: Oral Changes and Dental Management
24. Menopause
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
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p876, Marked TB; Others Predicted)"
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
        "id": "om_m33_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl, "sections": sections,
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [

    _topic("endocrine_overview", "Endocrine System: Glands, Hormones and Classification of Disorders", _LONG, [
        "Major glands: pituitary, thyroid, parathyroid, adrenal, pancreas, testis and ovary (TOM p857).",
        "Most hormones are controlled by negative feedback (TOM p857).",
        "Exceptions: adrenal medulla, posterior pituitary and, less so, pancreas answer to nerves (TOM p857).",
        "Supreme control lies in the central nervous system through the hypothalamus (DMR p682).",
        "Eight groups in the DMR classification (DMR p683)."
    ], "Multiple deficiencies or excesses often occur together, so one oral change rarely names one gland (DMR p681-682).", [
        _lq([("L", "Name the endocrine glands and their secretions, and classify endocrine disorders."), ("S", "(a) Functions of the endocrine system; (b) Classification of endocrine disorders; (c) Negative feedback."), ("B", "(1) Hormones; (2) Hormones of the anterior pituitary; (3) Two hormones of the posterior pituitary.")]),
        _sec("2. What the System Does", """### Functions *(TOM p857)*
* Controls the processes involved in movement and physiological equilibrium.
* Includes all tissues or glands that secrete hormones into the blood.
* Most secretion is regulated by a **negative feedback** system.
* The **number of receptors** for a hormone can be altered to meet the body's demand.

### How It Works *(TOM p857)*
* Glands act individually, in series or in parallel. They communicate by **hormones**, which they produce, store and release, carried by the blood.
* Usually the stimulus or brake is the hormone of the target gland. **Exceptions:** adrenal medulla, posterior pituitary and, to a lesser extent, pancreas. They are linked to the **autonomic nervous system** and secrete in response to electrical stimuli from higher brain centers.
* Hormones vary widely in chemistry and biologic activity. Endocrine disorders harm the skeleton through altered metabolism.

### The DMR View *(DMR p681-682)*
* Hormones are specific chemical substances that act as **catalysts** to reactions in specific cells.
* External and internal environment can alter secretion. Stimuli travel by **humoral or neural** means, or both.
* A change in one gland usually affects the others, so scattered glands act as one entity.
* **Supreme control:** central nervous system, through mediator substances from the nuclei of the **hypothalamus**."""),
        _sec("3. Glands and Secretions", """### Table 29.1 *(DMR p682)*

| Gland | Site | Secretion |
| :--- | :--- | :--- |
| **Pituitary, anterior (adenohypophysis)** | Sella turcica, base of brain | GH (STH), ACTH, TSH (TTH), FSH, LH, prolactin |
| **Pituitary, pars intermedia** | Same | MSH: melanocytes make melanin |
| **Pituitary, posterior (neurohypophysis)** | Same | Vasopressin, oxytocin, antidiuretic hormone |
| **Thyroid** | Midline of the neck at the cricoid; two lobes, isthmus, pyramidal lobe | Tri-iodothyronine, tetra-iodothyronine (thyroxine), thyrocalcitonin |
| **Parathyroids (four)** | Behind the thyroid lobes | Parathyroid hormone |
| **Thymus** | - | No action after puberty |
| **Pancreas (islets of Langerhans)** | - | Insulin |
| **Adrenal medulla** | Superior poles of the kidneys | Epinephrine, norepinephrine |
| **Adrenal cortex** | Same | Glucocorticoids (cortisols), aldosterone, sex hormones |
| **Gonads** | - | Testosterone, estrogen, progesterone |

Vasopressin and antidiuretic hormone are listed separately; they are the same hormone (extra)."""),
        _sec("4. Classification of Disorders", """### Table 29.2 *(DMR p683)*

| Group | Members |
| :--- | :--- |
| **i. Pituitary** | Hyperpituitarism (gigantism, acromegaly); hypopituitarism (dwarfism, Simmond's disease); progeria |
| **ii. Thyroid** | Hyperthyroidism; hypothyroidism (cretinism, juvenile myxedema, myxedema) |
| **iii. Parathyroid** | Hyperparathyroidism (primary, secondary, tertiary, ectopic); hypoparathyroidism (DiGeorge's syndrome, postoperative, idiopathic, pseudohypoparathyroidism) |
| **iv. Pancreas** | Diabetes mellitus type I and type II |
| **v. Adrenal** | Hypofunction: acute (Waterhouse-Friderichsen) and chronic (Addison's). Hyperfunction: adrenogenital syndrome, Cushing's syndrome, adrenal insufficiency |
| **vi. Gonads** | Hypergonadism, hypogonadism |
| **vii. Physiological** | Puberty, pregnancy, menopause |
| **viii.** | Oral contraceptives |

The table prints adrenal insufficiency under hyperfunction, where it does not belong. TOM lists the same diseases and adds **diabetes insipidus** *(TOM p857)*."""),
        _sec("5. Viva Pearls & Must-Draw", """* **The pituitary is the master gland; the hypothalamus is its master** *(DMR p682)*."""),
    ], [
        _cmp("Feedback versus Nerve Control (TOM p857)", "Control|Glands", "Hormone feedback|Most glands", "Electrical stimuli|Adrenal medulla, posterior pituitary, partly pancreas"),
        _cmp("Medulla versus Cortex (DMR p682)", "Part|Secretion", "Medulla|Epinephrine, norepinephrine", "Cortex|Cortisol, aldosterone, sex hormones"),
    ], "Body outline with pituitary, thyroid, parathyroids, adrenals, pancreas and gonads labeled with their hormones.", [
        "Which is the master gland?|Pituitary [DMR p682]", "Where does the pituitary lie?|In the sella turcica at the base of the brain [DMR p682]", "Which system regulates most hormones?|Negative feedback [TOM p857]", "Name glands under nerve control?|Adrenal medulla, posterior pituitary and partly pancreas [TOM p857]", "Hormones of the anterior pituitary?|GH, ACTH, TSH, FSH, LH and prolactin [DMR p682]", "Hormones of the posterior pituitary?|Vasopressin and oxytocin [DMR p682]",
        "What does MSH do?|Stimulates melanocytes to make melanin [DMR p682]", "Which gland has no action after puberty?|Thymus [DMR p682]", "Secretions of the adrenal medulla?|Epinephrine and norepinephrine [DMR p682]", "Mineralocorticoid of the adrenal cortex?|Aldosterone [DMR p682]", "Name the physiological causes in the classification?|Puberty, pregnancy and menopause [DMR p683]", "Where does the supreme control reside?|In the central nervous system, through the hypothalamus [DMR p682]"]),

    _topic("systemic_radiographic_principles", "Systemic Disease in the Jaws: General Radiographic Features", _SHORT, [
        "5 to 10 percent of bone mass is replaced each year (DMR p681).",
        "Turnover: trabecular 20 percent, cortical 5 percent (DMR p681).",
        "The whole skeleton is affected (DMR p681).",
        "Low bone density does not affect teeth, so they stand out (DMR p681).",
        "Three groups: endocrine, metabolic, blood (DMR p681)."
    ], "Often no radiographic change can be seen, and the first symptom is a dental problem (DMR p681).", [
        _lq([("S", "(a) General radiographic features of systemic disease in the jaws; (b) Bone remodeling."), ("B", "(1) Turnover rate of trabecular bone; (2) Dental changes when disease occurs during tooth formation.")]),
        _sec("2. Bone Is Always Remodeling", """### Turnover *(DMR p681)*
* Bone gives support, protection and an environment for hemopoiesis, and is the major **calcium reserve**.
* About **5 to 10 percent** of total bone mass is replaced each year. **Trabecular 20 percent, cortical 5 percent.**
* Systemic disease acts by changing the number and activity of **osteoclasts, osteoblasts and osteocytes**."""),
        _sec("3. What to Look For", """### General Features *(DMR p681)*
* Entire skeleton affected.
* Size and shape of bone.
* Number, size and orientation of **trabeculae**.
* Thickness and density of **cortical structures**.
* Overall density:

| Density | Appearance |
| :--- | :--- |
| **Decreased** | Teeth keep normal density and stand out in a radiolucent jaw, sometimes as if without bony support. Cortices thin, less defined or not seen |
| **Truly increased** | Loss of contrast of the **inferior cortex of the mandible**, as cancellous bone nears its density. The inferior alveolar canal looks more distinct |

### Disease During Tooth Formation *(DMR p681)*
Accelerated or delayed eruption, hypoplasia, hypocalcification, loss of a distinct lamina dura."""),
        _sec("4. Three Groups", """### Systemic Diseases Manifested in the Jaws *(DMR p681)*
**A.** Endocrinal disorders. **B.** Metabolic bone diseases due to nutritional deficiency. **C.** Blood disorders."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Teeth do not lose mineral; bone around them does** *(DMR p681)*."""),
    ], [
        _cmp("Low versus High Density (DMR p681)", "Feature|Decreased|Increased", "Teeth|Stand out|Less contrast with bone (implied)", "Inferior cortex|Thin|Merges with cancellous bone", "Inferior alveolar canal|Border thin or lost|More distinct"),
        _cmp("Turnover (DMR p681)", "Bone|Yearly rate", "Trabecular|20 percent", "Cortical|5 percent"),
    ], "Three jaw sections: normal, pale bone with bright teeth, and dense bone hiding the lower cortex.", [
        "How much bone is replaced yearly?|About 5 to 10 percent [DMR p681]", "Turnover of trabecular bone?|20 percent [DMR p681]", "Turnover of cortical bone?|5 percent [DMR p681]", "Which cells change in systemic bone disease?|Osteoclasts, osteoblasts and osteocytes [DMR p681]", "How do teeth look when bone density falls?|Normal in density, standing out against a radiolucent jaw [DMR p681]", "Sign of a true increase in density?|Loss of contrast of the inferior cortex of the mandible [DMR p681]",
        "How does the inferior alveolar canal look in dense bone?|More distinct [DMR p681]", "Four dental effects of disease during tooth formation?|Altered eruption, hypoplasia, hypocalcification and loss of lamina dura [DMR p681]", "Three groups of systemic disease of the jaws?|Endocrine, metabolic and blood disorders [DMR p681]", "Is only the jaw affected?|No, the entire skeleton [DMR p681]", "Which mineral does bone store?|Calcium [DMR p681]", "Can the radiograph be normal?|Yes, there may be no detectable change [DMR p681]"]),

    _topic("endocrine_physiology", "Anatomy and Physiology of the Pituitary, Thyroid, Parathyroid and Adrenal Glands", _LONG, [
        "Anterior lobe from Rathke's pouch; posterior lobe from the third ventricle (TOM p857-858).",
        "T4 is a prohormone; 83 percent of T3 comes from T4 in other tissues (TOM p858).",
        "Thyrocalcitonin lowers calcium; PTH raises it (TOM p858).",
        "PTH: 84 amino acids, chief cells (TOM p858).",
        "Adrenal cortex: glucocorticoid, mineralocorticoid, sex hormones (TOM p858)."
    ], "Stress in the dental chair releases epinephrine and can change blood pressure and pulse markedly (TOM p858).", [
        _lq([("L", "Describe the anatomy and physiology of the thyroid and parathyroid glands."), ("S", "(a) Lobes of the pituitary; (b) Actions of PTH; (c) Hormones of the adrenal gland."), ("B", "(1) Prohormone; (2) Chief cells; (3) Parafollicular cells.")]),
        _sec("2. Pituitary Gland", """### Location and Lobes *(TOM p857-858)*
Lies in the **sella turcica** at the base of the brain.

| Lobe | Origin | Hormones |
| :--- | :--- | :--- |
| **Anterior (adenohypophysis)** | Epithelium of **Rathke's pouch** | GH, ACTH, TSH, FSH, LH, prolactin |
| **Intermediate** | Dorsal part of Rathke's pouch | Melanocyte stimulating hormone |
| **Posterior (neurohypophysis)** | Base of the **third ventricle** | Vasopressin, oxytocin |

The hypothalamus modulates it through complex feedback."""),
        _sec("3. Thyroid Gland", """### Anatomy and Function *(TOM p858)*
* **Site:** midline of the neck at the cricoid cartilage; two lateral lobes, an **isthmus**, and a third **pyramidal lobe**.
* **Development:** downgrowth from the four pharyngeal pouches.
* **Function:** regulates basal metabolic rate, stimulates somatic and psychic growth, and has a role in calcium metabolism.
* **Follicular cells:** tri-iodothyronine (T3) and tetra-iodothyronine (T4, thyroxine).
* **Parafollicular cells:** **thyrocalcitonin**, which deposits calcium salts in skeleton and other tissue and tends to cause **hypocalcemia**.

### T3 and T4 *(TOM p858)*
* **83 percent of T3** is made by monodeiodination of T4 in liver, muscle and kidney. T4 is probably inactive until converted: a **prohormone**.
* Almost all is bound to plasma protein, mainly **thyroxine binding globulin**. Only the minute **free** fraction enters tissues and acts.
* **TSH**, a glycoprotein of the anterior pituitary, stimulates production. TSH itself answers to the hypothalamic tripeptide, **thyrotrophic releasing hormone**.
* **Feedback:** hyperthyroidism, high T3 and T4 with TSH suppressed; thyroid disease with hypothyroidism, low T3 and T4 with **high TSH**."""),
        _sec("4. Parathyroid Glands", """### Four Small Glands *(TOM p858)*
* Behind the thyroid lobes. **Not regulated by the pituitary**; they answer directly to serum ionized calcium.
* **PTH:** single-chain polypeptide of **84 amino acids**, made by **chief cells**, released when ionized calcium falls.
* **Direct effect:** calcium reabsorption from renal tubules and bone.
* **Indirect effect:** more active vitamin D (printed 1,25-hydroxycholecalciferol), so more calcium is absorbed from food and mobilized from bone.
* First effect on bone: **osteolysis**, returning calcium from bone to extracellular fluid."""),
        _sec("5. Adrenal Gland", """### Medulla *(TOM p858)*
Triangular gland on the upper pole of the kidney; its secretions maintain life and adaptation to stress. The medulla comes from **ectoderm** and works as part of the sympathetic system.

| Catecholamine | Action |
| :--- | :--- |
| **Epinephrine** | Supports blood pressure by raising heart rate; increases tissue oxygen use and glucose release by the liver |
| **Norepinephrine** | Vasoconstriction, so raises peripheral resistance |

Both promote lipolysis, raise blood sugar through glycogenolysis, raise body temperature and basal metabolic rate.

### Cortex *(TOM p858)*
* **Glucocorticoids (cortisols):** inflammation, carbohydrate and protein metabolism.
* **Mineralocorticoid (aldosterone):** water and electrolyte balance.
* **Sex hormones:** testosterone, estrogen, progesterone."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Thyrocalcitonin puts calcium in bone; PTH takes it out** *(TOM p858)*."""),
    ], [
        _cmp("PTH versus Thyrocalcitonin (TOM p858)", "Feature|PTH|Thyrocalcitonin", "Cell|Chief cell|Parafollicular cell", "Serum calcium|Raises|Lowers"),
        _cmp("T3 versus T4 (TOM p858)", "Feature|T3|T4", "Role|Active hormone|Prohormone", "Source|Mostly from T4 in tissues|Thyroid follicle"),
        _cmp("TSH in Thyroid Disease (TOM p858)", "State|T3, T4|TSH", "Hyperthyroidism|High|Low", "Primary hypothyroidism|Low|High"),
    ], "Feedback loop: hypothalamus, pituitary, thyroid with a minus arrow back; beside it PTH acting on bone, kidney and gut.", [
        "Origin of the adenohypophysis?|Epithelium of Rathke's pouch [TOM p857]", "Origin of the posterior lobe?|Base of the third ventricle [TOM p858]", "At which cartilage does the thyroid lie?|Cricoid [TOM p858]", "Which cells secrete thyrocalcitonin?|Parafollicular cells [TOM p858]", "Share of T3 made from T4 in tissues?|83 percent [TOM p858]", "Why is T4 called a prohormone?|It is probably inactive until converted to T3 [TOM p858]",
        "Main carrier of thyroid hormone?|Thyroxine binding globulin [TOM p858]", "TSH level in primary hypothyroidism?|High [TOM p858]", "How many amino acids in PTH?|84 [TOM p858]", "What releases PTH?|A fall in serum ionized calcium [TOM p858]", "Does the pituitary regulate the parathyroids?|No [TOM p858]", "Action of norepinephrine?|Vasoconstriction, raising peripheral resistance [TOM p858]", "Origin of the adrenal medulla?|Ectoderm [TOM p858]"]),

    _topic("hyperpituitarism", "Hyperpituitarism: Gigantism and Acromegaly", _LONG, [
        "Excess growth hormone, usually from a benign adenoma of eosinophilic cells (TOM p859).",
        "Before epiphyseal closure gigantism; after it acromegaly (TOM p859).",
        "Class III prognathism, macroglossia, spaced and fanned teeth (TOM p859-860).",
        "Large sella turcica, large sinuses, hypercementosis (TOM p859; DMR p685).",
        "Trans-sphenoidal surgery, octreotide, radiotherapy, pegvisomant (TOM p860)."
    ], "Ask whether the hat, ring or denture has become too small: hat size may change (TOM p859).", [
        _lq([("S", "(a) **[TB]** Gigantism; (b) Acromegaly; (c) Radiographic features of hyperpituitarism."), ("L", "Discuss the clinical, oral and radiographic features and management of hyperpituitarism."), ("B", "(1) Cause of hyperpituitarism; (2) Jaw relation in acromegaly.")],
            [("Hyperpituitarism (TOM)", "It results from hyperfunction of anterior lobe of pituitary gland, most significantly with increased production of growth hormone.", "TOM p859"), ("Hyperpituitarism (DMR)", "This results from hyper function of the anterior pituitary gland, usually with the increased secretion of the growth hormone.", "DMR p682")], _BOOK),
        _sec("2. Cause and Types", """### Cause *(TOM p859; DMR p682)*
* Benign functioning tumor of the **eosinophilic** cells (DMR: **acidophilic**) of the anterior lobe.
* GH acts directly on some tissue, but mostly through **insulin-like growth factor I** and its binding proteins (made in the liver; the page prints lower).

| Type | When | Result |
| :--- | :--- | :--- |
| **Gigantism** | Before the epiphyses close | Generalized symmetrical overgrowth with genital underdevelopment |
| **Acromegaly** | After closure | Endochondral growth is over; only some parts can still grow |"""),
        _sec("3. Clinical Features", """### Gigantism *(TOM p859; DMR p682-683)*
* Overgrowth of most tissues; height **7 to 8 feet** or more with remarkably normal proportions. Eyes and other parts of the central nervous system do not enlarge, except rarely when it begins in infancy.
* Later: genital underdevelopment, perspiration, headache, lassitude, fatigue, muscle and joint pain, hot flashes.
* Calvarium enlarges, so **hat size** changes.
* Tumor may cause lack of other pituitary hormones: decreased libido, menstrual problems.

### Acromegaly *(TOM p859; DMR p683)*
* More common in **males, third decade**.
* Temporal headache, photophobia, reduced vision.
* **Coarse face:** bone overgrowth and thick soft tissue; supraorbital ridges and frontal sinus enlarge.
* Large hands and feet, **clubbing** from enlarged tufts of the terminal phalanges; ribs enlarge."""),
        _sec("4. Oral Manifestations", """### In the Mouth *(TOM p859; DMR p683)*
* **Jaws:** condylar growth lengthens condyle, ramus and body: **prognathism, class III**. Growth at the condyle may exceed that of the alveolar process, so the teeth fail to occlude. New bone at the alveolar crest adds vertical depth; posterior overgrowth gives **anterior open bite**.
* **Teeth:** in gigantism proportional to the jaw, roots may be longer *(TOM)*. DMR: tooth size does not change, so **diastemas** form; crowns normal, posterior **roots enlarged by secondary cementum**; eruption normal.
* Spacing from the large tongue and from upper teeth lying inside the lower arch. Anterior teeth pushed forward, **fan shaped**.
* **Palate** flattened. **Tongue** uniformly enlarged with crenations. **Lips** thick.
* **Edentulous:** enlarged alveolus spoils the fit of complete dentures."""),
        _sec("5. Radiographic Features", """### Skull and Sinuses *(TOM p859; DMR p685)*
* **Sella turcica enlarged and ballooned**; pituitary fossa distorted.
* Paranasal sinuses enlarged; temporal squama and petrous ridge over-pneumatized. More marked in **acromegaly** than gigantism.
* **Outer table** of the skull diffusely thick in adults.

### Jaws and Teeth *(TOM p859-860; DMR p683, p685)*
* Larger angle between ramus and body; long condylar process; class III.
* New bone on condyle, tip and back of coronoid, posterior border of ramus and chin. **Antegonial notch lost.**
* **Inferior dental canal enlarged.**
* Hypercementosis, especially posterior teeth; diastemas; thick, high alveolar process with open bite.
* Posterior teeth supraerupt to compensate for mandibular growth."""),
        _sec("6. Diagnosis and Management", """### Diagnosis *(TOM p860; DMR p685)*
Stature, radiographic findings and **radioimmunoassay of growth hormone**. **Inherited prognathism** differs by lacking the incisal flaring.

### Management *(TOM p860)*

| Line | Detail |
| :--- | :--- |
| **Surgery** | **Trans-sphenoidal**; may cure, especially macroadenoma (as printed) |
| **Octreotide** | Long-acting **somatostatin** analog, subcutaneous, 2 to 3 times a day. Also lanreotide, vapreotide |
| **Dopamine antagonists** | As printed; agonists are meant (extra) |
| **Radiotherapy** | Stops tumor growth; GH falls slowly; risk of hypopituitarism |
| **Pegvisomant** | GH receptor antagonist: 10 mg/day for 2 weeks, then 20 mg/day for 12 weeks |"""),
        _sec("7. Viva Pearls & Must-Draw", """* **Closed epiphysis: the condyle still has growth cartilage, so the mandible still grows** *(DMR p683)*."""),
    ], [
        _cmp("Gigantism versus Acromegaly (TOM p859; DMR p683)", "Feature|Gigantism|Acromegaly", "Epiphyses|Open|Closed", "Growth|Whole body in proportion|Hands, feet, jaw, face", "Sinuses|Less prominent|Prominent"),
        _cmp("Tooth Size: Two Books (TOM p859; DMR p683)", "Book|Statement", "TOM|Teeth in proportion to the jaw", "DMR|Teeth do not change in size, so gaps form"),
    ], "Lateral skull with ballooned sella, thick outer table, large frontal sinus, long prognathic mandible and fanned incisors; beside it a giant and a normal figure.", [
        "Usual cause of hyperpituitarism?|Benign functioning tumor of eosinophilic cells of the anterior lobe [TOM p859]", "What separates gigantism from acromegaly?|Closure of the epiphyses [TOM p859]", "Height in gigantism?|7 to 8 feet [TOM p859]", "Through which factor does GH mostly act?|Insulin-like growth factor I [TOM p859]", "Decade and sex in acromegaly?|Third decade, males [TOM p859]", "Skeletal relation in acromegaly?|Class III with prognathism [TOM p859-860]",
        "Why do dentures stop fitting?|The alveolus enlarges [TOM p859]", "Change in the sella turcica?|Enlarged and ballooned [DMR p685]", "Change at the roots of posterior teeth?|Hypercementosis [DMR p685]", "What happens to the antegonial notch?|It is lost [TOM p860]", "Laboratory test?|Radioimmunoassay of growth hormone [TOM p860]", "Which somatostatin analog is used?|Octreotide [TOM p860]", "Which drug blocks the GH receptor?|Pegvisomant [TOM p860]", "Surgical route?|Trans-sphenoidal [TOM p860]"]),

    _topic("hypopituitarism", "Hypopituitarism: Pituitary Dwarfism, Simmond's Disease and Sheehan's Syndrome", _LONG, [
        "Before puberty dwarfism; after puberty Simmond's disease (TOM p860; DMR p685).",
        "Growth is retarded more than bone and dental development (TOM p860).",
        "Delayed shedding and eruption; crowns look small (TOM p861).",
        "Short roots, open apices, missing third molar buds (TOM p861).",
        "Sheehan's syndrome: infarct after postpartum hemorrhage (TOM p860)."
    ], "Small and symmetrical with crowded teeth: the arch is small, not the crowns (TOM p861).", [
        _lq([("L", "Describe hypopituitarism with its oral and radiographic features."), ("S", "(a) Pituitary dwarfism; (b) Simmond's disease; (c) Sheehan's syndrome."), ("B", "(1) Panhypopituitarism; (2) Hallmark of dwarfism.")],
            [("Panhypopituitarism", "Total absence of all pituitary secretions is known as panhypopituitarism.", "TOM p860"), ("Sheehan's syndrome", "Sheehan’s syndrome is a form of hypopituitarism caused by infarction of the pituitary associated with postpartum hemorrhage.", "TOM p860"), ("Hypopituitarism (DMR)", "This is a result of decreased secretion of the pituitary hormone, which may be due to a congenital or destructive disease of the gland, space occupying lesions or pituitary adenomas.", "DMR p685")]),
        _sec("2. Etiology", """### Causes *(TOM p860)*
* **Disease of the gland:** congenital, or destructive such as an infarct before puberty.
* **Space-occupying lesions of the sella:** craniopharyngioma, adenoma, sarcoidosis. An adenoma compresses the gland; the stalk may stop working.
* **Sheehan's syndrome:** infarct with postpartum hemorrhage."""),
        _sec("3. Clinical Features", """### Dwarfism *(TOM p860; DMR p685)*
* Symmetrical and very small, well proportioned; sometimes long bones are disproportionately short. Fine sparse silky hair, wrinkled atrophic skin, hypogonadism.
* **Hallmark:** growth is retarded to a greater degree than bone and dental development.
* **Hypocalcemia** from lack of GH and cortisol. Lack of gonadotrophin **delays puberty**.

### Loss of Each Hormone *(TOM p860; DMR p685)*

| Hormone | Effect |
| :--- | :--- |
| **GH, adults** | Lethargy, muscle weakness, more fat |
| **LH, male** | Loss of libido, impotence, gynecomastia; skin fair and wrinkled |
| **LH, female** | Oligomenorrhea or amenorrhea |
| **Vasopressin** | **Diabetes insipidus** |

### Simmond's Disease (Pituitary Cachexia) *(DMR p685)*
Weight loss, diminished sexual function, low basal metabolic rate, atrophic skin, **thin lips, loss of eyelashes, thin eyebrows, sharp features, immobile expression**. Marked alveolar resorption and tooth loss; no specific dental changes."""),
        _sec("4. Oral and Radiographic Features", """### Mouth *(TOM p860-861; DMR p685)*
* Jaws fail to develop; no condylar growth, **short ramus**. Maxilla is less retarded than mandible, so the **chin is retruded**.
* Somatotrophic and thyrotrophic hormones drive eruption and alveolar growth. Without them eruption and shedding are **delayed**.
* Small arch: **crowding and malocclusion**. Crowns look small because eruption is incomplete.

### Radiographs *(TOM p860-861; DMR p685-686)*
* Skull and facial bones small. Skeleton matures late; epiphyses may stay open for life.
* **Third molar buds absent**, roots **short**, apices **wide open** with a wide canal at the apex, alveolar bone lost.
* Deciduous teeth erupt normally but are shed years late. Permanent crowns form normally but erupt years late."""),
        _sec("5. Diagnosis and Management", """### Steps *(TOM p861; DMR p686)*
* Short for age, late eruption, short open roots. **Radioimmunoassay:** GH well below normal.
* Remove the cause. Replace **growth hormone** (recombinant DNA technology), pituitary hormones or those of the target gland."""),
        _sec("6. Viva Pearls & Must-Draw", """* **The body lags more than the teeth** *(TOM p860)*."""),
    ], [
        _cmp("Dwarfism versus Simmond's Disease (TOM p860; DMR p685)", "Feature|Dwarfism|Simmond's disease", "Onset|Before puberty|After puberty", "Main sign|Small stature|Cachexia", "Teeth|Late eruption, crowding|No specific change; bone loss"),
        _cmp("Excess versus Lack of GH (TOM p859-861)", "Feature|Excess|Lack", "Arch|Large, spaced|Small, crowded", "Roots|Long or thick|Short, open"),
    ], "Child of normal height beside a small well-proportioned child; panoramic strip with retained deciduous teeth, short open roots and no third molar buds.", [
        "What is panhypopituitarism?|Total absence of all pituitary secretions [TOM p860]", "Name for hypopituitarism after puberty?|Simmond's disease [TOM p860]", "Cause of Sheehan's syndrome?|Pituitary infarction with postpartum hemorrhage [TOM p860]", "Hallmark of dwarfism?|Growth is retarded more than bone and dental development [TOM p860]", "Why does diabetes insipidus occur?|Vasopressin is deficient [TOM p860]", "Which two hormones control eruption?|Somatotrophic and thyrotrophic [TOM p861]",
        "Why do the crowns look small?|Eruption is incomplete [TOM p861]", "Which tooth buds may be absent?|Third molars [TOM p861]", "Root changes?|Short with wide open apices [TOM p861]", "Which jaw is more retarded?|Mandible [DMR p685]", "Name a sellar tumor that causes it?|Craniopharyngioma [TOM p860]", "How is growth hormone produced for treatment?|By recombinant DNA technology [TOM p861]", "Face in pituitary cachexia?|Thin lips, few lashes, sharp immobile features [DMR p685]"]),

    _topic("progeria", "Progeria", _SHORT, [
        "Premature senility in a person of infantile proportions (TOM p861).",
        "Autosomal dominant; pituitary dysfunction (TOM p861).",
        "Alopecia, beak-like nose, squeaky voice (TOM p861).",
        "Accelerated irregular dentin; late eruption; underhung chin (TOM p861).",
        "No treatment; death before 27 years (TOM p861)."
    ], "Intelligence is normal or above normal, so talk to the child, not over the child (TOM p861).", [
        _lq([("S", "(a) Progeria; (b) Facial features of progeria."), ("B", "(1) Dentin in progeria; (2) Voice in progeria.")],
            [("Progeria (TOM)", "It is regarded as premature senility in an individual of infantile proportions.", "TOM p861"), ("Progeria (DMR)", "This is transmitted as an autosomal dominant trait, which results in pituitary dysfunction, presented as premature senility in an individual of infantile proportions.", "DMR p686-687")]),
        _sec("2. Clinical Features", """### Signs *(TOM p861; DMR p687)*
* Normal at birth; typical signs within the first few years. Rare.
* **Skin and hair:** alopecia, pigmented areas on the trunk, atrophic skin, prominent veins, loss of subcutaneous fat.
* **Face:** pointed, **beak-like nose**, large head, small mandible, thin lips; exophthalmos possible.
* **Voice:** high pitched and squeaky. **Joints:** deformed.
* **Mind:** normal or above normal; behaves like an old person."""),
        _sec("3. Oral and Radiographic Features", """### Findings *(TOM p861; DMR p687)*
* **Accelerated formation of irregular dentin**; delayed eruption.
* Osteoporosis of long bones.
* Frontal and parietal bones relatively overdeveloped; ossification late and deficient.
* Both jaws small, mandible most: **underhung chin**. Primary teeth retained."""),
        _sec("4. Diagnosis and Management", """### Outcome *(TOM p861; DMR p687)*
Recognized clinically, with osteoporosis, late ossification and underhung chin. **No treatment.** Death before **27 years** *(TOM)*; in the second or third decade *(DMR)*."""),
        _sec("5. Viva Pearls & Must-Draw", """* **An old face on a child's body** *(TOM p861)*."""),
    ], [
        _cmp("Progeria versus Pituitary Dwarfism (TOM p860-861)", "Feature|Progeria|Dwarfism", "Face|Old, beaked nose|Small, in proportion", "Dentin|Irregular, fast|Not described", "Treatment|None|Growth hormone"),
        _cmp("Life Span: Two Books (TOM p861; DMR p687)", "Book|Statement", "TOM|Dies before 27 years", "DMR|Dies in the second or third decade"),
    ], "Head of a child without hair, with prominent veins, beak nose and small chin; beside it a tooth with the pulp filled by irregular dentin.", [
        "Define progeria?|Premature senility in an individual of infantile proportions [TOM p861]", "Inheritance?|Autosomal dominant [TOM p861]", "Appearance at birth?|Normal [TOM p861]", "Shape of the nose?|Like the beak of a bird [TOM p861]", "Voice?|High pitched and squeaky [TOM p861]", "Intelligence?|Normal or above normal [TOM p861]", "Change in dentin?|Irregular dentin forms fast [TOM p861]", "Eruption?|Delayed [TOM p861]", "Long bones?|Osteoporosis [TOM p861]", "Jaw most underdeveloped?|Mandible, giving an underhung chin [TOM p861]", "Treatment?|None [TOM p861]", "Age at death?|Usually before 27 years [TOM p861]"]),

    _topic("hyperthyroidism", "Hyperthyroidism (Thyrotoxicosis)", _LONG, [
        "Excess thyroxine: diffuse toxic goiter, nodular goiter or adenoma (TOM p861).",
        "Women of 20 to 40 years; exophthalmos, tremor, tachycardia, weight loss (TOM p862).",
        "Early eruption and early loss of primary teeth (TOM p862).",
        "T3 and T4 high, TSH low (TOM p862).",
        "Dental treatment can set off a thyroid crisis (TOM p861)."
    ], "Constant look of surprise, sweaty warm hands and a fast pulse: avoid epinephrine and get a physician first (DMR p688).", [
        _lq([("L", "Discuss etiology, clinical features, oral manifestations and management of hyperthyroidism."), ("S", "(a) Thyroid crisis; (b) Exophthalmic goiter; (c) Antithyroid drugs."), ("B", "(1) Dental age in hyperthyroidism; (2) TSH level.")],
            [("Hyperthyroidism (TOM)", "it is a syndrome in which there is excessive production of thyroxin in thyroid gland.", "TOM p861"), ("Hyperthyroidism (DMR)", "It is a condition in which there is excessive production of thyroxine in the thyroid gland.", "DMR p687")]),
        _sec("2. Etiology", """### Causes *(TOM p861-862; DMR p687)*
* **Exophthalmic goiter** (Graves' disease, diffuse toxic goiter): diffuse hyperplasia with eye signs.
* **Toxic adenoma**; toxic nodular or multinodular goiter.
* **Anterior pituitary disease** with excess TSH.
* **Others:** ectopic thyroid tissue, choriocarcinoma, autonomous stroma ovarii, polyostotic fibrous dysplasia.

Excess thyroxine raises the metabolic rate of all tissues. Dental treatment can precipitate **thyroid crisis or thyroid storm**."""),
        _sec("3. Clinical Features", """### By System *(TOM p862; DMR p687-688)*

| System | Features |
| :--- | :--- |
| **Age, sex** | Women, 20 to 40 years |
| **Thyroid** | Diffuse, smooth, or asymmetrical and nodular; thrill; tender |
| **Neuromuscular** | Nervousness, **fine tremor**, weakness, swings from depression to euphoria, emotional lability, hyper-reflexia, ill-sustained clonus, proximal and bulbar myopathy, periodic paralysis |
| **Gut** | **Weight loss despite normal or increased appetite**, diarrhea, bowel change, anorexia, vomiting, hyperdefecation; abdomen, liver, spleen may enlarge |
| **Cardiorespiratory** | Palpitation, tachycardia, irregular beat, raised pulse pressure, systolic hypertension, exertional dyspnea, ankle edema, angina, cardiomyopathy, congestive failure |
| **Eye** | **Exophthalmos**, retraction and jerky movement, partial paralysis of ocular muscles, corneal ulcer, optic neuritis, papilledema, loss of vision |
| **Reproductive** | Amenorrhea, oligomenorrhea, infertility, abortion, loss of libido, impotence |
| **Skin** | Sweating, pruritus, onycholysis, pigmentation, vitiligo, clubbing, **pretibial myxedema** (bilateral, nonpitting) |
| **Other** | Heat intolerance, warm moist limbs, thin shiny skin, early fatigue, lymphadenopathy, thirst, osteoporosis |

DMR adds: expression of **constant surprise**, irritability, and **sensitivity to epinephrine**."""),
        _sec("4. Oral and Radiographic Features", """### Mouth and Films *(TOM p862; DMR p688)*
* **Advanced dental development, early eruption, premature loss of primary teeth.**
* Generalized fall in bone density, or loss of parts of edentulous alveolar bone. Sometimes trabeculae are denser.
* Marked generalized **osteoporosis** in older children and adults, but not revealed in the jaw *(TOM)*. Alveolar resorption in some."""),
        _sec("5. Diagnosis", """### Laboratory *(TOM p862; DMR p688)*
* **T3 and T4 raised, free thyroxine index raised, TSH decreased.**
* Hypochromic anemia with abnormal red cells after long disease, moderate to severe.
* Serum bound iodine up, urinary iodine down, since the gland takes up more iodine *(DMR)*.
* Differential diagnosis: hyperparathyroidism, osteoporosis *(DMR)*."""),
        _sec("6. Management", """### Four Lines *(TOM p862)*

| Line | Detail |
| :--- | :--- |
| **General** | Sedation; cold packs to lower temperature |
| **Antithyroid drugs** | 12 to 18 months if a single episode is expected. **Carbimazole:** weeks 0 to 3, 40 to 60 mg; weeks 4 to 8, 20 to 40 mg; maintenance 5 to 20 mg daily. Also thionamides, thiocyanate, propylthiouracil |
| **Subtotal thyroidectomy** | Make euthyroid first. Stop the drug 2 weeks before; give **potassium iodate 170 mg daily** |
| **Radioactive iodine** | 131-I, **5 to 10 mCi** (185 to 370 MBq) orally; destroys cells or stops their replication |
| **Beta blocker** | Propranolol 160 mg daily in divided doses, or nadolol 40 to 80 mg once daily; relieves but does not abolish symptoms in 24 to 48 hours |

The page calls propranolol selective; it is non-selective (extra)."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Everything runs fast: pulse, gut, mood and eruption** *(TOM p862)*."""),
    ], [
        _cmp("Hyperthyroidism versus Hypothyroidism (TOM p862-863)", "Feature|Hyper|Hypo", "T3, T4|High|Low", "TSH|Low|High (primary)", "Weight|Loss|Modest gain", "Temperature|Heat intolerance|Cold intolerance", "Eruption|Early|Late"),
        _cmp("Drug, Surgery, Iodine (TOM p862)", "Line|Key number", "Carbimazole|40 to 60 mg at first", "Potassium iodate|170 mg daily for 2 weeks", "131-I|5 to 10 mCi"),
    ], "Face with bulging eyes and a swollen neck, with tremor of the hand and a fast pulse trace; dental chart showing early permanent teeth.", [
        "Other name of hyperthyroidism?|Thyrotoxicosis [TOM p861]", "Age and sex?|Women between 20 and 40 years [TOM p862]", "What is exophthalmic goiter?|Diffuse thyroid hyperplasia with eye signs [TOM p861]", "Emergency set off by dental treatment?|Thyroid crisis or thyroid storm [TOM p861]", "Weight and appetite?|Weight falls although appetite is normal or increased [TOM p862]", "What is pretibial myxedema?|Bilateral nonpitting edema over the tibia [TOM p862]",
        "Effect on dental development?|Advanced, with early eruption [TOM p862]", "T3, T4 and TSH?|T3 and T4 high, TSH low [TOM p862]", "First carbimazole dose?|40 to 60 mg daily in divided doses [TOM p862]", "Dose of radioactive iodine?|5 to 10 mCi orally [TOM p862]", "What is given before thyroidectomy?|Potassium iodate 170 mg daily [TOM p862]", "Beta blocker used?|Propranolol 160 mg daily [TOM p862]", "To which dental drug are they sensitive?|Epinephrine [DMR p688]"]),

    _topic("hypothyroidism", "Hypothyroidism: Cretinism, Juvenile Myxedema and Myxedema", _LONG, [
        "Infancy cretinism; childhood juvenile myxedema; after puberty myxedema (TOM p863).",
        "Primary: thyroid at fault. Secondary: pituitary at fault (TOM p863).",
        "Maxilla over, mandible under developed; open bite; big tongue (TOM p863).",
        "Late eruption, enamel hypoplasia, wormian bones, thin lamina dura (TOM p863).",
        "Sedatives and analgesics can precipitate coma (TOM p863)."
    ], "Dull puffy face that does not pit on pressure: be careful with every sedative (TOM p863).", [
        _lq([("S", "(a) **[TB]** Myxedema; (b) Cretinism; (c) Dental considerations in thyroid disorders."), ("L", "Discuss types, clinical, oral and radiographic features and management of hypothyroidism."), ("B", "(1) Wormian bones; (2) Danger of sedatives in hypothyroidism.")],
            [("Hypothyroidism", "It is caused by insufficient secretion of thyroxin by the thyroid gland.", "TOM p862"), ("Hypothyroidism (DMR)", "When it occurs in infancy it is called cretinism, in childhood, it is called Juvenile Myxedema, and in adults it is known as Myxedema, and is associated with subcutaneous deposition of hydrophilic mucopolysaccharides.", "DMR p688")], _BOOK),
        _sec("2. Causes and Types", """### Causes *(TOM p862)*
Failure of thyrotrophic function, atrophy or destruction of the gland: thyroiditis, insufficient replacement, after thyroidectomy, after radioactive iodine.

### Types *(TOM p863)*

| Type | Meaning |
| :--- | :--- |
| **Cretinism** | Failure in infancy |
| **Juvenile myxedema** | In childhood |
| **Myxedema** | After puberty; subcutaneous **glycosaminoglycan**, so **non-pitting edema** |
| **Primary** | Thyroid gland abnormal |
| **Secondary** | Pituitary makes too little TSH |"""),
        _sec("3. Clinical Features", """### Cretinism and Juvenile Myxedema *(TOM p863; DMR p688)*
* At birth or in the first few months. **Hoarse cry, constipation, feeding problems**, hypothermia, dry skin.
* Mental and physical retardation; generalized edema.
* **Protuberant abdomen with umbilical hernia.** Sparse brittle hair, brittle nails, atrophic sweat glands.
* Late fusion of all epiphyses; sinuses ossify late and are partly pneumatized.

### Myxedema *(TOM p863; DMR p688)*
* **Early:** weakness, fatigue, **cold intolerance**, lethargy, dry skin, headache, menorrhagia, anorexia.
* **Late:** slow mind and movement, no sweating, modest weight gain, constipation, edema, pallor, hoarseness, less taste and smell, cramps, dyspnea, angina, deafness; poor memory.
* **Signs:** dull expressionless face, puffy pale face and eyelids, watery eyes, thick nose, doughy skin (printed droughty), sparse hair, **delayed return of tendon reflexes**, enlarged thyroid, disorientation, tachycardia (as printed), diastolic hypertension, displaced apex beat, purpura, pleural effusion.
* **Complications:** coronary disease, congestive failure, infection, depression."""),
        _sec("4. Oral Manifestations", """### Cretinism and Juvenile Myxedema *(TOM p863; DMR p688)*
* Late dental development; primary teeth retained; **enamel hypoplasia; large pulp chambers**; more caries *(DMR)*.
* **Maxilla overdeveloped, mandible underdeveloped**; retarded condyle gives **micrognathia and open bite**.
* **Tongue** large from edema fluid, protrudes and causes malocclusion.
* Skull base short: nasal bridge retracted with flaring. Face wide, short lengthwise *(TOM)*; DMR prints horizontal.
* Lips puffy, thick, protruding.

### Myxedema *(TOM p863; DMR p688, p690)*
* **Macroglossia** and large lips from water and protein; teeth separate, speech affected. Non-pitting facial swelling.
* More **periodontal disease**, alveolar destruction, loose teeth, external root resorption."""),
        _sec("5. Radiographic Features", """### Films *(TOM p863; DMR p690)*
* Late closing of fontanels and epiphyses; many **wormian bones** (accessory bones in the sutures). Dense transverse line at the metaphyses.
* **Lamina dura thin** or lost; late eruption; short roots; external root resorption.
* Alveolar process large for the small body of the bone. Both jaws relatively small *(DMR)*."""),
        _sec("6. Diagnosis and Management", """### Diagnosis *(TOM p863)*
**TSH raised, T3 and T4 low.** Cholesterol and triglycerides high, serum sodium low. **ECG:** sinus bradycardia, low voltage, ST/T changes. DMR prints these findings under the word hyperthyroidism *(DMR p690)*; hypothyroidism is meant.

### Levothyroxine *(TOM p863)*
* Tablets of 25, 50 and 100; start **50 a day for 3 weeks**, finally **150 a day**. Elderly or ischemic heart: start at **25 micrograms**.
* The page prints mg for the first figures; micrograms are meant (extra).
* In children start as early as possible to avoid developmental and intellectual defects."""),
        _sec("7. Dental Considerations of Thyroid Disorders", """### Rules *(TOM p863)*
* **Hypothyroid:** sedatives and analgesics are dangerous; they can precipitate **coma**.
* **Severe hyperthyroid** (heading misprinted as hyperparathyroidism): expect thyroid crisis, emotional disturbance, cardiac trouble.
* **Emergency:** cold packs, support of respiration, narcotic antagonist and oxygen if needed; if severe, **hospitalize at once**."""),
        _sec("8. Viva Pearls & Must-Draw", """* **Everything runs slowly: mind, gut, reflex and eruption** *(TOM p863)*."""),
    ], [
        _cmp("Cretinism versus Myxedema (TOM p863)", "Feature|Cretinism|Myxedema", "Age|Infancy|After puberty", "Growth|Retarded|Complete", "Teeth|Late, hypoplastic|Periodontal loss", "Mandible|Micrognathia|Underdeveloped, as printed"),
        _cmp("Primary versus Secondary (TOM p863)", "Type|Fault", "Primary|Thyroid", "Secondary|Pituitary"),
    ], "Cretin face with a flat nasal bridge, thick lips and protruding tongue; skull with wormian bones; tooth with a large pulp and a thin enamel.", [
        "Name for hypothyroidism of infancy?|Cretinism [TOM p863]", "Name for hypothyroidism after puberty?|Myxedema [TOM p863]", "Why does the edema not pit?|Glycosaminoglycan is deposited under the skin [TOM p863]", "Fault in secondary hypothyroidism?|The pituitary makes too little TSH [TOM p863]", "Cry of a cretin?|Hoarse [TOM p863]", "Reflex sign in myxedema?|Delayed return of tendon reflexes [TOM p863]",
        "Jaw relation in cretinism?|Maxilla overdeveloped and mandible underdeveloped [TOM p863]", "What are wormian bones?|Accessory bones in the sutures [TOM p863]", "Pulp chamber?|Enlarged [TOM p863]", "TSH, T3 and T4?|TSH high, T3 and T4 low [TOM p863]", "ECG?|Sinus bradycardia with low voltage [TOM p863]", "Drug of treatment?|Levothyroxine [TOM p863]", "Danger of sedatives?|They can precipitate coma [TOM p863]", "Lamina dura?|Thin [TOM p863]"]),

    _topic("hyperparathyroidism", "Hyperparathyroidism: Types, Clinical and Oral Features", _LONG, [
        "Excess PTH pulls calcium from bone: hypercalcemia (TOM p864).",
        "Primary, secondary, tertiary, ectopic (TOM p864).",
        "Classic triad: kidney stones, bone resorption, duodenal ulcers (TOM p864).",
        "Female to male 3:1; 30 to 60 years (TOM p864).",
        "Brown tumor; loose, drifting teeth (TOM p864)."
    ], "Before calling a jaw lesion a giant cell granuloma, send serum calcium (TOM p866).", [
        _lq([("L", "**[TB]** Discuss in detail clinical features, oral manifestations, radiological features of hyperparathyroidism."), ("S", "(a) Types of hyperparathyroidism; (b) Brown tumor; (c) Serum chemistry in hyperparathyroidism."), ("B", "(1) Classic triad; (2) Tertiary hyperparathyroidism.")],
            [("Hyperparathyroidism (TOM)", "It is an endocrine disorder in which there is an excess of circulating parathyroid hormone.", "TOM p864"), ("Tertiary hyperparathyroidism", "Occasionally parathyroid tumor after long standing secondary hyperparathyroidism develops this condition known as tertiary hyperparathyroidism.", "TOM p864")], _BOOK),
        _sec("2. What Excess PTH Does", """### Sequence *(TOM p864; DMR p690)*
1. **Targets:** bone and kidney. Osteoclasts resorb bone actively.
2. **Calcium** is released into extracellular fluid; serum calcium rises.
3. **Kidney tubules:** diuresis of phosphorus, so serum phosphorus falls; calcium reabsorption rises.
4. **Gut:** TOM says increased absorption is not definitely established; DMR adds more active vitamin D [1,25(OH)2D] from the kidney.

PTH injected into a healthy person: **calcium up, phosphorus down, alkaline phosphatase up**."""),
        _sec("3. Types", """### Four Types *(TOM p864; DMR p690)*

| Type | Cause | Serum calcium |
| :--- | :--- | :--- |
| **Primary** | Autonomous PTH from hyperplasia, benign or malignant tumor of one or more glands. Incidence 1 percent *(DMR)* | Raised |
| **Secondary** | Compensation for **hypocalcemia**: poor intake or absorption of vitamin D, or its poor metabolism in liver or kidney | Low |
| **Tertiary** | Parathyroid tumor after long-standing secondary disease | Raised |
| **Ectopic** | PTH made by malignant disease elsewhere | - |

High PTH with hypercalcemia is **diagnostic of primary disease** *(DMR p690)*."""),
        _sec("4. Clinical Features", """### Stones, Bones and Ulcers *(TOM p864; DMR p690)*
* **Female to male 3:1**, 30 to 60 years *(TOM)*; 30 to 69 years *(DMR)*.
* **Classic triad: kidney stones, resorption of bone, duodenal ulcers.**
* **Renal:** hematuria, back pain, urinary infection.
* **Mind:** emotional instability.
* **Gut:** anorexia, nausea, vomiting, crampy pain.
* **Bone:** pain, pathologic fracture, deformity: bent long bones, collapsed vertebrae, **pigeon chest** *(DMR)*.
* **Hypercalcemia:** weakness, fatigue, weight loss, insomnia, headache, polydipsia, polyuria.

### Oral Manifestations *(TOM p864)*
* **Brown tumor:** peripheral or central; swelling inside or outside the mouth.
* Gradual **loosening, drifting and loss of teeth**, malocclusion, diastemas."""),
        _sec("5. Laboratory Findings", """### Serum *(TOM p865; DMR p690, p692)*

| Type | Calcium | Phosphorus | Alkaline phosphatase |
| :--- | :--- | :--- | :--- |
| **Primary** | Up | Down | Up |
| **Secondary** | Down | Up | Up |

* Rarely **multiple myeloma and metastatic tumors** give the same serum changes *(DMR)*.
* **Biopsy:** osteoclasts resorb trabeculae of the spongiosa and along vessels of the haversian system; marked **fibrosis** of marrow spaces.
* Hormone level shown by radioisotope studies."""),
        _sec("6. Management", """### Steps *(TOM p866; DMR p693)*
* Remove hyperplastic tissue; **parathyroidectomy** if treatment fails.
* **Vitamin D by mouth** in the secondary type prevents demineralization in most cases.
* Restrict dietary phosphate; phosphate-binding agents and aluminum salts.
* After success the radiograph returns to normal, except that a **brown tumor heals more sclerotic**."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Stones, bones and ulcers** *(TOM p864)*."""),
    ], [
        _cmp("Primary versus Secondary (TOM p864-865)", "Feature|Primary|Secondary", "Start|Gland|Low calcium", "Calcium|High|Low", "Phosphorus|Low|High", "Treatment|Surgery|Vitamin D"),
        _cmp("Hyper versus Hypoparathyroidism (TOM p864-866)", "Feature|Hyper|Hypo", "Calcium|High in primary|Low", "Nerve and muscle|Weakness|Tetany", "Teeth|Lamina dura lost|Enamel hypoplasia"),
    ], "PTH arrow to bone, kidney and serum bars for primary and secondary disease; triad of stone, bone and ulcer.", [
        "Target organs of PTH?|Bone and kidney [TOM p864]", "Classic triad?|Kidney stones, resorption of bone and duodenal ulcers [TOM p864]", "Sex ratio?|Female to male 3:1 [TOM p864]", "Cause of the secondary type?|Compensation for hypocalcemia [TOM p864]", "What is the tertiary type?|A parathyroid tumor after long-standing secondary disease [TOM p864]", "What is the ectopic type?|PTH made by malignant disease [TOM p864]",
        "Serum in primary disease?|Calcium high, phosphorus low, alkaline phosphatase high [TOM p865]", "Serum in secondary disease?|Calcium low, phosphorus and alkaline phosphatase high [TOM p865]", "What is diagnostic of primary disease?|High PTH with hypercalcemia [DMR p690]", "Oral swelling in this disease?|Brown tumor [TOM p864]", "Chest deformity?|Pigeon chest [DMR p690]", "What prevents demineralization in the secondary type?|Oral vitamin D [TOM p866]", "Which tumors imitate the serum changes?|Multiple myeloma and metastases [DMR p692]"]),

    _topic("hyperparathyroidism_radiology", "Hyperparathyroidism: Radiographic Features and Differential Diagnosis", _LONG, [
        "Earliest: subperiosteal erosion of the phalanges (TOM p865).",
        "Ground glass or moth-eaten bone; loss of lamina dura (TOM p865).",
        "Pepper-pot skull (TOM p865).",
        "Brown tumor: ill-defined radiolucency, late, about 10 percent (TOM p865; DMR p692).",
        "Mature teeth do not demineralize (DMR p692)."
    ], "Lamina dura gone but the tooth itself solid: the disease is in the blood, not the pulp (DMR p692).", [
        _lq([("L", "Describe the radiographic features and differential diagnosis of hyperparathyroidism."), ("S", "(a) Brown tumor; (b) Pepper-pot skull; (c) Loss of lamina dura."), ("B", "(1) Earliest radiographic change; (2) Osteitis fibrosa generalisata.")],
            [("Osteitis fibrosa generalisata", "Localized destruction of bone is produced by osteoclastic activity leaving residual area of fibrosis.", "TOM p865"), ("Pepper-pot skull", "Evidence in the skull vault of osteopenia producing a fine overall stippled pattern to the bone, hence it is called as pepper-pot skull", "TOM p865")]),
        _sec("2. Skeleton and Skull", """### Changes *(TOM p864-865; DMR p692)*
* Seen in only **1 of 5 patients** *(DMR)*.
* **Earliest:** subtle erosion of the **subperiosteal surface of the phalanges** of the hand.
* **Demineralization:** overall grayness, loss of contrast, granular bone.
* Repair is tried and resorbed again, ending in **pseudocysts** *(DMR)*.
* **Skull:** granular calvarium from loss of central (diploic) trabeculae and thin cortical tables: **pepper-pot skull**.
* **Punctate and nodular calcification** in kidneys and joints."""),
        _sec("3. Jaws and Teeth", """### Jaws *(TOM p864-865; DMR p692)*
* Normal, granular, **ground glass** (many small, randomly oriented trabeculae) or **moth eaten**.
* Thin borders of mandibular canal and maxillary sinus; cortices thin or lost.
* **Lamina dura lost** around one tooth or all, partly or completely; root looks **tapered**. In 10 percent of cases *(DMR)*.
* Teeth stand out; mature teeth are **immune** to systemic demineralization *(DMR)*. They may loosen and migrate.

### Osteitis Fibrosa and Brown Tumor *(TOM p865; DMR p692)*
* **Osteitis fibrosa generalisata (cystica):** local loss of all bone structure, cyst-like.
* **Brown tumor:** ill-defined radiolucency, **no trabeculae**; unilocular or multilocular, variable margin, cortical expansion. Gross specimen brown or reddish brown. Facial bones and jaws most; also pelvis, ribs, femur. **Late, in about 10 percent**; may be several in one bone. A single one looks like a central giant cell granuloma or aneurysmal bone cyst."""),
        _sec("4. Differential Diagnosis", """### Table *(TOM p865-866; DMR p692-693)*

| Look | Condition | How it differs |
| :--- | :--- | :--- |
| **Unilocular** | Extraction socket, surgical defect | History |
| | Primordial, traumatic, odontogenic cyst | Younger; normal serum |
| **Multilocular** | Paget's disease | Normal calcium; bone formation exceeds resorption; high alkaline phosphatase |
| | Ameloblastoma | Honeycomb, paresthesia, normal serum |
| | Central giant cell granuloma | Same histology; **only serum chemistry separates**; screen even in the second decade |
| | Cherubism | Bilateral, children, familial |
| | Aneurysmal bone cyst, central hemangioma | Younger |
| | Osteomalacia | Blood calcium low |
| | Fibrous dysplasia | Localized; lamina dura loss less common |
| | Multiple myeloma | Punched-out lesions; no generalized demineralization |"""),
        _sec("5. Viva Pearls & Must-Draw", """* **First the finger, then the lamina dura, late the brown tumor** *(TOM p865; DMR p692)*."""),
    ], [
        _cmp("Brown Tumor versus Giant Cell Granuloma (TOM p866; DMR p692)", "Feature|Brown tumor|Granuloma", "Histology|Same|Same", "Serum calcium|High|Normal (implied)", "Skeleton|Generalized change|Normal (implied)"),
        _cmp("Skull Patterns (TOM p865)", "Name|Look", "Pepper-pot|Fine stippling", "Moth eaten|Mottled, uneven density", "Ground glass|Homogeneous fine grain"),
    ], "Four panels: finger phalanx with a ragged border, stippled skull, tooth without lamina dura in ground glass bone, and brown tumor of the mandible.", [
        "Earliest radiographic change?|Subperiosteal erosion of the phalanges [TOM p865]", "What is a pepper-pot skull?|A skull vault with fine stippling from osteopenia [TOM p865]", "Share of patients with radiographic change?|1 in 5 [DMR p692]", "What happens to lamina dura?|Partial or complete loss around one or all teeth [TOM p865]", "Why is a brown tumor brown?|The gross specimen is brown or reddish brown [TOM p865]", "Where are brown tumors most common?|Facial bones and jaws [TOM p865]",
        "Do mature teeth demineralize?|No [DMR p692]", "How does the root look without lamina dura?|Tapered [TOM p865]", "How is giant cell granuloma separated?|Only by serum chemistry [TOM p866]", "How is cherubism different?|Bilateral, in children and familial [TOM p866]", "Radiographic pattern of ameloblastoma?|Honeycomb [TOM p865]", "How does a brown tumor heal?|More sclerotic than normal bone [DMR p693]", "What makes ground glass?|Many small randomly oriented trabeculae [DMR p692]"]),

    _topic("hypoparathyroidism", "Hypoparathyroidism", _LONG, [
        "Too little PTH, most often after thyroid surgery (TOM p866; DMR p693).",
        "Hypocalcemia gives tetany and carpopedal spasm (TOM p866).",
        "Trousseau's sign: cuff for 3 minutes (TOM p866).",
        "Chvostek sign: tap on the facial nerve (TOM p866).",
        "Enamel hypoplasia, root dilaceration, basal ganglion calcification (TOM p866)."
    ], "Tingling around the mouth after thyroid surgery: tap in front of the ear (TOM p866).", [
        _lq([("L", "Describe etiology, clinical features, oral manifestations and management of hypoparathyroidism."), ("S", "(a) Trousseau's sign; (b) Chvostek sign; (c) Tetany."), ("B", "(1) Serum calcium in hypoparathyroidism; (2) Endocrine-candidiasis syndrome.")],
            [("Hypoparathyroidism (TOM)", "It is an uncommon condition in which there is insufficient secretion of parathyroid hormone.", "TOM p866"), ("Chvostek sign", "A sharp tap over the facial nerve in front of ear causes muscle twitching of facial muscle around the mouth which is called as Chvostek sign", "TOM p866")]),
        _sec("2. Etiology", """### Causes *(TOM p866; DMR p693)*
* **Surgical damage** to the glands or their vessels in thyroid surgery: most common.
* **Radioactive iodine 131.**
* **Autoimmune** destruction; developmental familial type *(DMR)*.
* **DiGeorge syndrome; endocrine-candidiasis syndrome.**"""),
        _sec("3. Clinical Features", """### Hypocalcemia *(TOM p866; DMR p693)*
* **Tetany:** carpopedal spasm of wrist and ankle.
* Stiff hands, feet and lips; paresthesia and tingling around the mouth, fingers and toes.
* Anxiety, depression, epilepsy, Parkinsonism, chorea; reduced intellect from calcification in the brain. Some show no change *(DMR)*.

### Two Signs *(TOM p866)*

| Sign | How to elicit | Result |
| :--- | :--- | :--- |
| **Trousseau's** | Cuff on the arm above systolic pressure for **3 minutes** | Carpopedal spasm |
| **Chvostek** | Sharp tap over the facial nerve in front of the ear | Twitching around the mouth |"""),
        _sec("4. Oral and Radiographic Features", """### Teeth *(TOM p866; DMR p693-694)*
* **Enamel hypoplasia**, delayed eruption, external root resorption, **root dilaceration**, blunt molar roots; large pulp chambers and abnormal calcification *(DMR)*. Dental defects follow onset in childhood.
* **Chronic candidiasis** with the endocrine-candidiasis syndrome.
* DMR adds ectopic subcutaneous calcification, pitted brittle nails (printed bones), thick skull bones.

### Skull *(TOM p866)*
**Basal ganglion calcification**, flocculent and paired in the hemispheres on the PA view."""),
        _sec("5. Diagnosis and Management", """### Laboratory *(TOM p866)*
Serum calcium usually **below 7 mg/dL**, phosphate raised, urinary calcium low or absent.

### Treatment *(TOM p866)*
Calcium and vitamin D by severity. Severe: **intravenous calcium gluconate**."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Trousseau squeezes the arm, Chvostek taps the cheek** *(TOM p866)*."""),
    ], [
        _cmp("Trousseau versus Chvostek (TOM p866)", "Feature|Trousseau|Chvostek", "Stimulus|Cuff for 3 minutes|Tap on facial nerve", "Answer|Hand spasm|Lip twitch"),
        _cmp("Hypo versus Pseudohypoparathyroidism (TOM p866-868)", "Feature|Hypo|Pseudohypo", "PTH|Low|High", "Fault|Gland|Target cell", "Stature|Normal (implied)|Short"),
    ], "Hand in carpopedal spasm below a blood pressure cuff; face with a finger tapping before the ear and a twitching lip corner.", [
        "Commonest cause?|Surgical damage during thyroid surgery [DMR p693]", "Which isotope can damage the glands?|Iodine 131 [TOM p866]", "What is carpopedal spasm?|Tetany of the wrist and ankle [TOM p866]", "How long is the cuff kept in Trousseau's sign?|3 minutes [TOM p866]", "Pressure in Trousseau's sign?|Above systolic [TOM p866]", "Where is the tap in Chvostek sign?|Over the facial nerve in front of the ear [TOM p866]",
        "Serum calcium?|Usually below 7 mg/dL [TOM p866]", "Serum phosphate?|Raised [TOM p866]", "Where does calcification appear in the skull?|Basal ganglion [TOM p866]", "Tooth changes?|Enamel hypoplasia, late eruption, root resorption and dilaceration [TOM p866]", "Drug in severe cases?|Intravenous calcium gluconate [TOM p866]", "Which fungal disease may be present?|Chronic candidiasis [TOM p866]"]),

    _topic("pseudohypoparathyroidism", "Pseudohypoparathyroidism (Albright Hereditary Osteodystrophy)", _SHORT, [
        "PTH is present but target cells do not respond (TOM p866; DMR p693).",
        "Types Ia, Ib, Ic and II (TOM p867).",
        "Short stature, short fourth metacarpal, round face (TOM p867).",
        "Osteoma cutis; dagger-shaped pulp calcification (TOM p867).",
        "PTH high, calcium low, phosphate high (TOM p868)."
    ], "Ask the patient to make a fist: a short fourth metacarpal leaves a dimple (fist test is extra; short metacarpal TOM p867).", [
        _lq([("S", "(a) Pseudohypoparathyroidism; (b) Types of Albright hereditary osteodystrophy; (c) Dental features."), ("B", "(1) Acrodysostosis; (2) Osteoma cutis; (3) Dagger-shaped calcification.")],
            [("Pseudohypoparathyroidism (DMR)", "Pseudohypoparathyroidism is a condition in which there is a defect in the response of the tissue target cells to normal levels of parathyroid hormone.", "DMR p693")]),
        _sec("2. Names and Types", """### Background *(TOM p866-867)*
Also **acrodysostosis**. Described by Fuller **Albright in 1942**; with or without resistance to PTH. Reduced **Gs alpha** activity on the erythrocyte membrane.

| Type | Defect |
| :--- | :--- |
| **Ia** | Intracellular binding protein is faulty, so **cyclic AMP** is not formed; autosomal dominant |
| **Ib** | Defective **PTH receptor** on the cell surface; autosomal dominant |
| **Ic** | Defect of **adenylate cyclase** |
| **II** | cAMP is formed, but the cell does not respond |"""),
        _sec("3. Clinical Features", """### Body *(TOM p867)*
* **Short stature** from early closure of some epiphyses; stocky build, short neck.
* **Brachydactyly:** short metacarpals (fourth in the book's case) and metatarsals.
* **Osteoma cutis:** subcutaneous calcification. Basal ganglia may calcify.
* Osteoporosis, mild mental retardation, hypertelorism, low-set ears, low hairline.

### Face and Mouth *(TOM p867)*
* **Round face**, midfacial hypoplasia, low nasal bridge, **synophrys**.
* Generalized **enamel hypoplasia**, thin enamel, **oligodontia**, delayed or failed eruption, small crowns, blunt roots, large pulp chambers, early tooth loss, short wide jaws."""),
        _sec("4. Radiographic Features, Diagnosis, Management", """### Findings *(TOM p867-868)*
* Blunt apices, wide pulp chamber, **dagger-shaped calcification in the pulp** (typical).
* **PTH high, calcium low, phosphate high.** Treat with **vitamin D and calcium**.
* TOM first says PTH is normal, then that it is raised *(TOM p866, p868)*."""),
        _sec("5. Viva Pearls & Must-Draw", """* **The key is right; the lock is broken** *(TOM p866-867)*."""),
    ], [
        _cmp("Type I versus Type II (TOM p867)", "Feature|Type I|Type II", "cAMP|Not formed|Formed", "Cell response|None|None"),
        _cmp("Ia, Ib, Ic (TOM p867)", "Type|Site", "Ia|Binding protein inside", "Ib|Receptor on the surface", "Ic|Adenylate cyclase"),
    ], "Hand with a short fourth metacarpal, tooth with a dagger-shaped pulp stone, and a cell with receptor, binding protein and adenylate cyclase marked Ib, Ia, Ic.", [
        "Two other names?|Albright hereditary osteodystrophy and acrodysostosis [TOM p866]", "What is wrong in this disease?|Target cells do not respond to PTH [TOM p866]", "Who described it and when?|Fuller Albright in 1942 [TOM p866-867]", "Defect in type Ia?|Intracellular binding protein, so cAMP is not formed [TOM p867]", "Defect in type Ib?|PTH receptor [TOM p867]", "Defect in type Ic?|Adenylate cyclase [TOM p867]",
        "What happens in type II?|cAMP forms but the cell does not respond [TOM p867]", "What is osteoma cutis?|Subcutaneous calcification [TOM p867]", "Which metacarpal is shown short?|The fourth [TOM p867]", "Typical pulp finding?|Dagger-shaped calcification [TOM p867]", "Serum findings?|High PTH, low calcium, high phosphate [TOM p868]", "Treatment?|Vitamin D and calcium [TOM p868]", "What is synophrys here?|A facial feature listed with the round face: eyebrows that meet [TOM p867]"]),

    _topic("diabetes_types_pathogenesis", "Diabetes Mellitus: Definition, Types, Etiology and Pathogenesis", _LONG, [
        "Chronic hyperglycemia from lack or ineffectiveness of insulin (TOM p868).",
        "Type I: no insulin. Type II: resistance (TOM p868).",
        "Type I: viruses, cow's milk albumin, stress, autoimmunity (TOM p868).",
        "Type II: genes, overeating, age, pregnancy (TOM p868).",
        "Secondary: pancreatic and endocrine disease, drugs, syndromes (DMR p694)."
    ], "Type II is often found by chance on a routine blood test, so ask every middle-aged patient (TOM p869).", [
        _lq([("L", "Define diabetes mellitus. Give its classification, etiology and pathogenesis."), ("S", "(a) Type I and type II diabetes; (b) Secondary diabetes; (c) Gestational diabetes."), ("B", "(1) MODY; (2) Why polyuria occurs.")],
            [("Diabetes mellitus (TOM)", "It is a syndrome of impaired carbohydrates, fats and protein metabolism caused either by lack of insulin secretion or decreased sensitivity of tissues to insulin.", "TOM p868"), ("Diabetes mellitus (DMR, as printed)", "This is a metabolic disorder which causes inappropriate hypoglycemia due to tissue resistance to insulin action, reduced insulin secretion or both.", "DMR p694"), ("Gestational diabetes", "The term gestational diabetes refers to hyperglycemia occurring for the first time during pregnancy.", "TOM p868-869")]),
        _sec("2. Types", """### Classification *(TOM p868; DMR p694)*

| Type | Fault |
| :--- | :--- |
| **Type I (IDDM), juvenile onset** | No or too little insulin from the **beta cells**; severe hyperglycemia and ketoacidosis |
| **Type II (NIDDM)** | **Insulin resistance:** abnormal insulin, excess antagonists, target tissue defect. Non-obese, obese, **MODY** |
| **Gestational** | First seen in pregnancy |
| **Secondary** *(DMR)* | Pancreatic disease (pancreatitis, hemochromatosis, neoplasm, pancreatectomy, cystic fibrosis); endocrine disease (GH in acromegaly); drugs (corticosteroid, thiazide, phenytoin); Down's, Klinefelter's, Turner's syndromes; impaired glucose tolerance |

DMR prints hypoglycemia in its definition; **hyperglycemia** is meant. It also gives type II half the normal number of beta cells and an autoimmune response with a virus; TOM gives autoimmunity to type I."""),
        _sec("3. Etiology", """### Type I *(TOM p868)*
* **Viruses:** mumps, coxsackie B4, retrovirus, rubella, cytomegalovirus, Epstein-Barr; damage beta cells directly or by autoimmunity.
* **Diet:** **bovine serum albumin** of cow's milk early in infancy.
* **Stress:** counter-regulatory hormones; immune activity.
* **Immunological:** T cell mediated, HLA-linked; mononuclear cells (printed monocular) in the islets; remission with **cyclosporine**.

### Type II *(TOM p868-869)*
* **Genetic:** hepatocyte nuclear factor, glucokinase, mitochondrial DNA, insulin receptors.
* **Lifestyle:** overeating with obesity and inactivity. **Malnutrition** in utero and infancy harms beta cells.
* **Age:** 10 percent of people over 65.
* **Pregnancy:** placental hormones reduce insulin sensitivity."""),
        _sec("4. Pathogenesis", """### Why the Symptoms Appear *(TOM p868)*
* **Type I:** no insulin, so glucose stays in blood. Energy is lacking: tired, thin in spite of eating more. High osmolarity of blood and urine: **polyuria**, then **polydipsia**.
* **Type II:** fewer insulin receptors, so glucose is not taken up: insulin resistance."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Type I has no key; type II has a jammed lock** *(TOM p868)*."""),
    ], [
        _cmp("Type I versus Type II (TOM p868-869)", "Feature|Type I|Type II", "Insulin|Absent|Present but ineffective", "Age|Young|Middle-aged and elderly", "Ketoacidosis|Yes|Not stressed", "Symptoms|Marked|Mild"),
        _cmp("Mellitus versus Insipidus (TOM p868-871)", "Feature|Mellitus|Insipidus", "Hormone|Insulin|Vasopressin", "Urine|Glucose|Low specific gravity"),
    ], "Two cells: type I with an empty pancreas and locked glucose, type II with insulin present but few receptors; arrows to polyuria and polydipsia.", [
        "Principal laboratory sign?|Hyperglycemia [TOM p868]", "Fault in type I?|Lack of insulin [TOM p868]", "Fault in type II?|Insulin resistance [TOM p868]", "Expand MODY?|Maturity onset diabetes of the young [TOM p868]", "Viruses linked to type I?|Mumps, coxsackie B4, retrovirus, rubella, cytomegalovirus and Epstein-Barr [TOM p868]", "Milk protein linked to type I?|Bovine serum albumin [TOM p868]",
        "Which cells mediate type I?|T cells [TOM p868]", "Why does polyuria occur?|High osmolarity of blood and urine [TOM p868]", "What falls in number in type II?|Insulin receptors [TOM p868]", "Share of people over 65 with type II?|10 percent [TOM p868]", "Name drugs that cause secondary diabetes?|Corticosteroid, thiazide and phenytoin [DMR p694]", "Which cells make insulin?|Beta cells of the islets of Langerhans [DMR p694]", "Why is pregnancy a risk?|Placental hormones reduce insulin sensitivity [TOM p868]"]),

    _topic("diabetes_oral_features", "Diabetes Mellitus: Clinical, Oral and Radiographic Features and Complications", _LONG, [
        "Polyuria, polydipsia, polyphagia, acetone breath (TOM p869).",
        "Does not cause periodontal disease; it speeds and worsens it (TOM p869).",
        "Candidiasis, median rhomboid glossitis, dry socket, burning mouth (TOM p869).",
        "Bilateral painless parotid enlargement (TOM p870).",
        "Microangiopathy, coronary disease, blindness (TOM p870)."
    ], "Several periodontal abscesses in one mouth: check the sugar (TOM p869).", [
        _lq([("L", "Discuss the clinical features, oral manifestations and complications of diabetes mellitus."), ("S", "(a) Diabetes and periodontal disease; (b) Diabetic sialadenosis; (c) Complications of diabetes."), ("B", "(1) Three Ps of diabetes; (2) Diabetes and dry socket.")]),
        _sec("2. Clinical Features", """### Body *(TOM p869; DMR p694)*
* **Three Ps:** polydipsia (thirst), polyuria (urine), polyphagia (hunger). Weight loss, fatigue, nocturia.
* **Acetone breath**; acetone in urine.
* **Vision:** from color blindness to blindness after more than 20 years.
* **Atherosclerosis:** coronary disease and stroke. Nerves compressed: **diabetic neuropathy**, irritability.
* **Infection:** recurrent vaginal yeast, urinary and skin (feet). Reversible paresthesia of fingers or toes.
* Obesity, temperature, hypertension, weak peripheral pulses.
* **Type II:** very mild; found on routine blood test."""),
        _sec("3. Periodontium", """### Why It Is Worse *(TOM p869; DMR p695)*
Diabetes **does not cause periodontal disease directly**. It alters the response to local irritants, hastens bone loss and slows healing after surgery. Gingival fluid has more **glucose**, which feeds microflora.

* Abnormal gingival vessels.
* Disturbed cytokines and growth factors; less collagen synthesis and cross-linking: **advanced glycosylation end products (AGEs)**.
* More **collagenase**.
* Depressed immunity; polymorphs, monocytes and macrophages altered; **chemotaxis and phagocytosis impaired**.

**Result:** fulminating periodontitis, **periodontal abscesses**, rapid bone loss, mobile teeth. Insulin-dependent children lose most around **first molars and incisors**. Gingiva spongy, purplish and bleeding *(DMR)*."""),
        _sec("4. Other Oral Features", """### List *(TOM p869-870; DMR p694-695)*

| Feature | Reason |
| :--- | :--- |
| **Median rhomboid glossitis** | Poor blood supply to the dorsum; fewer Langerhans cells |
| **Candidiasis** | Glucose and weak immunity |
| **Localized osteitis (dry socket)** | Delayed healing |
| **Burning mouth** | With atypical paresis, dysesthesia, dysgeusia |
| **Trigeminal involvement** | Polyneuropathy |
| **Xerostomia and caries** | Excess fluid loss |
| **Delayed healing** | Less polymorph chemotaxis |
| **Diabetic sialadenosis** | Diffuse, **nontender, bilateral** parotid enlargement |
| **Others** | Angular cheilosis, altered taste, lichen planus, pyogenic granuloma; attrition, pulpal vessel change *(DMR)* |"""),
        _sec("5. Radiographic Features and Complications", """### Films *(TOM p870; DMR p695)*
* Nothing characteristic. Blurring of the alveolar crest cortex up to wide loss of **lamina dura**; horizontal and vertical bone loss.
* Cannot be told from periodontal disease without diabetes *(DMR)*.

### Complications *(TOM p870)*
* **Microangiopathy:** small vessels close, poor perfusion, severe infection such as **gangrene**.
* **Coronary disease:** infarction, cerebrovascular accident, stroke.
* **Retina:** blindness.
* Ketoacidosis, diabetic coma, premature death."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Diabetes pours fuel; plaque lights the fire** *(TOM p869)*."""),
    ], [
        _cmp("Diabetic Sialadenosis versus Bacterial Sialadenitis (TOM p870)", "Feature|Sialadenosis|Sialadenitis", "Pain|None|Painful (implied)", "Side|Bilateral|Often one (implied)"),
        _cmp("Ps of Diabetes (TOM p869)", "Word|Meaning", "Polydipsia|Excess fluid intake", "Polyuria|Excess urine", "Polyphagia|Excess hunger"),
    ], "Face and mouth map: parotid swelling, red rhomboid patch on the tongue, periodontal abscess with bone loss, dry socket.", [
        "Three Ps?|Polydipsia, polyuria and polyphagia [TOM p869]", "Smell of the breath?|Acetone [TOM p869]", "Does diabetes cause periodontal disease?|Not directly; it alters the response to irritants [TOM p869]", "Which enzyme rises in the gingiva?|Collagenase [TOM p869]", "Expand AGEs?|Advanced glycosylation end products [TOM p869]", "Where do diabetic children lose bone most?|First molars and incisors [TOM p869]",
        "Tongue lesion linked to diabetes?|Median rhomboid glossitis [TOM p869]", "Why is healing slow?|Polymorph chemotaxis is reduced [TOM p869]", "Describe diabetic sialadenosis?|Diffuse nontender bilateral parotid enlargement [TOM p870]", "Why is caries increased?|Xerostomia from fluid loss [TOM p869]", "What is microangiopathy?|Occlusion of small vessels [TOM p870]", "Is the radiograph specific?|No [TOM p870]", "Which white lesion is listed?|Oral lichen planus [TOM p870]"]),

    _topic("diabetes_diagnosis_management", "Diabetes Mellitus: Diagnosis and Medical Management", _LONG, [
        "Plasma glucose above 140 mg/dL; tolerance test 200 mg/dL (TOM p870).",
        "Glycated hemoglobin HbA1c; fructosamine in gestational diabetes (TOM p871).",
        "Diet: 50 percent of calories from carbohydrate (TOM p871).",
        "Tolbutamide, metformin 500 mg 12 hourly, acarbose 50 to 100 mg (TOM p871).",
        "Short-acting insulin 30 minutes before a meal (TOM p871)."
    ], "After insulin the patient must eat, or the sugar falls to insulin shock (TOM p871).", [
        _lq([("L", "Describe the diagnosis and management of diabetes mellitus."), ("S", "(a) Oral hypoglycemic drugs; (b) Insulin therapy; (c) Diet in diabetes."), ("B", "(1) Glycated hemoglobin; (2) Side effects of insulin; (3) Contraindications to metformin.")]),
        _sec("2. Diagnosis", """### Tests *(TOM p870-871)*
* Three Ps with periodontal trouble.
* **Plasma glucose** clearly above **140 mg/dL**. **Glucose tolerance test: 200 mg/dL.**
* Random, fasting and 2-hour postprandial glucose raised.
* Test paper strip (printed taste paper); urine glucose; self-monitoring.
* **Glycated hemoglobin: HbA1 and HbA1c.** **Fructosamine:** gestational diabetes.

The 140 mg/dL level is older than current criteria (extra)."""),
        _sec("3. Diet", """### Rules *(TOM p871)*
* Obese NIDDM: balanced calories, exercise and weight loss may be the **sole treatment**.
* **50 percent** of calories from carbohydrate, much of it non-starch polysaccharide. Less fat; **mono-unsaturated oils** such as olive and peanut.
* Sodium no more than **6 g a day**, no alcohol, sugar-free drinks."""),
        _sec("4. Oral Drugs", """### Doses and Actions *(TOM p871)*

| Group | Drug and dose | Note |
| :--- | :--- | :--- |
| **Sulfonylurea, first** | Tolbutamide 25 or 500 mg, 8 or 12 hourly (as printed) | Useful in the elderly at risk of hypoglycemia |
| **Sulfonylurea, second** | Gliclazide, glipizide | Widely used |
| **Biguanide** | **Metformin 500 mg 12 hourly** | More insulin sensitivity and glucose uptake. **Not in renal or hepatic impairment or alcohol excess: lactic acidosis** |
| **Alpha-glucosidase inhibitor** | **Acarbose 50 to 100 mg with each meal** | Delays carbohydrate absorption in the gut |

### Table 33.1: Oral Agents for Type II *(TOM p871)*

| Class | Drugs |
| :--- | :--- |
| Sulfonylureas, first generation | Chlorpropamide, tolbutamide |
| Sulfonylureas, second generation | Glyburide, glipizide |
| Biguanide | Metformin |
| Oral anti-hyperglycemics | Rosiglitazone, pioglitazone |
| Alpha-glucosidase inhibitors | Acarbose |
| Insulin-enhancers | Repaglinide, nateglinide |"""),
        _sec("5. Insulin", """### Therapy *(TOM p871)*
* Discovered in **1921**. Short-acting insulin is clear; **protamine and zinc** at neutral pH prolong it.
* **Subcutaneous** in the anterior abdominal wall, upper arm, outer thigh or buttock.
* Short-acting: at least **30 minutes before a meal**. Then carbohydrate, or **insulin shock** may follow.
* **Side effects:** hypoglycemia, weight gain, peripheral edema, antibodies, local allergy, lipodystrophy."""),
        _sec("6. Viva Pearls & Must-Draw", """* **HbA1c looks back; the strip looks at now** (explanation extra; tests *(TOM p870-871)*)."""),
    ], [
        _cmp("Sulfonylurea versus Metformin (TOM p871)", "Feature|Sulfonylurea|Metformin", "Main risk|Hypoglycemia|Lactic acidosis", "Avoid in|Not listed here|Renal, hepatic disease, alcohol excess"),
        _cmp("Three Lines of Care (TOM p871)", "Line|For", "Diet and exercise|First; obese type II", "Oral drugs|Diet fails", "Insulin|Type I, or when needed"),
    ], "Ladder of care: plate with half carbohydrate, tablets, insulin syringe with four injection sites.", [
        "Diagnostic plasma glucose in this book?|Above 140 mg/dL [TOM p870]", "Glucose tolerance test value?|200 mg/dL [TOM p870]", "Test for gestational diabetes?|Fructosamine [TOM p871]", "Share of calories from carbohydrate?|50 percent [TOM p871]", "Limit of sodium?|6 g a day [TOM p871]", "Dose of metformin?|500 mg 12 hourly [TOM p871]", "Danger of metformin?|Lactic acidosis [TOM p871]", "Dose of acarbose?|50 to 100 mg with each meal [TOM p871]",
        "When was insulin discovered?|1921 [TOM p871]", "What prolongs insulin?|Protamine and zinc [TOM p871]", "When is short-acting insulin injected?|At least 30 minutes before a meal [TOM p871]", "Sites of injection?|Abdominal wall, upper arms, outer thighs and buttocks [TOM p871]", "Name two insulin enhancers?|Repaglinide and nateglinide [TOM p871]"]),

    _topic("diabetes_dental_considerations", "Diabetes Mellitus: Dental Considerations", _LONG, [
        "Two emergencies: diabetic coma and insulin shock (TOM p871).",
        "Short morning appointment on the usual regimen (TOM p871).",
        "Glucose drink ready for hypoglycemia (TOM p871).",
        "Local anesthesia without epinephrine (TOM p871).",
        "Antibiotic prophylaxis; suture sockets (TOM p871-872)."
    ], "Thirsty, nauseous, breathless, with warm dry skin: hyperglycemia. Refer at once, do not treat (TOM p871).", [
        _lq([("S", "(a) **[TB]** Dental consideration in diabetes mellitus; (b) Diabetic coma and insulin shock; (c) Extraction in a diabetic patient."), ("L", "Describe the dental management of a patient with diabetes mellitus."), ("B", "(1) Why avoid epinephrine; (2) Best time of appointment.")], (), _BOOK),
        _sec("2. Emergencies", """### Coma or Shock *(TOM p871)*
* On tolbutamide, chlorpropamide or small insulin doses, diabetic coma is less likely. On **large daily insulin**, coma or insulin shock is possible.
* **Thirst, nausea, shortness of breath, warm dry skin: hyperglycemia.** Refer immediately to the physician. The dentist gives no treatment.
* **Hypoglycemia:** give a **glucose drink**."""),
        _sec("3. Dental Management", """### Rules *(TOM p871-872; DMR p695)*

| Step | Reason |
| :--- | :--- |
| **Short, morning appointment**; standard regimen kept | Least disturbance of metabolic balance |
| **Glucose drink ready** | Hypoglycemia |
| **Local anesthesia without epinephrine** | Arteriosclerosis already cuts blood to the mandible; epinephrine cuts it more and raises the risk of dry socket |
| **Suture the socket** | To aid hemostasis (printed homeostasis) |
| **Physician's advice** before general anesthesia | Safety |
| **Antibiotic prophylaxis** | Infection |
| **Defer complicated procedures** in uncontrolled diabetes | Until glucose is stable; emergencies only *(DMR)* |
| **Atraumatic technique** *(DMR)* | Healing |"""),
        _sec("4. Viva Pearls & Must-Draw", """* **Morning, short, fed and without epinephrine** *(TOM p871)*."""),
    ], [
        _cmp("Hyperglycemia versus Hypoglycemia (TOM p871)", "Feature|Hyperglycemia|Hypoglycemia", "Skin|Warm, dry|Cold, moist (extra)", "First act|Refer to physician|Glucose drink", "Danger|Diabetic coma|Insulin shock"),
        _cmp("Controlled versus Uncontrolled (TOM p872)", "Patient|Plan", "Controlled|Short morning visit", "Uncontrolled|Emergency care only until stable"),
    ], "Checklist beside a dental chair: morning clock, glucose drink, cartridge without epinephrine, sutured socket, antibiotic, physician.", [
        "Best time for the appointment?|Morning, and short [TOM p871]", "Two emergencies?|Diabetic coma and insulin shock [TOM p871]", "Signs of hyperglycemia in the chair?|Thirst, nausea, shortness of breath and warm dry skin [TOM p871]", "What do you do for hyperglycemia?|Refer immediately to the physician [TOM p871]", "What do you keep ready for hypoglycemia?|A glucose drink [TOM p871]", "Which local anesthetic?|One without epinephrine [TOM p871]",
        "Why avoid epinephrine?|It further reduces blood supply and favors dry socket [TOM p871]", "Why suture the socket?|To aid hemostasis [TOM p871]", "When is the physician needed?|Before general anesthesia [TOM p872]", "Why give antibiotic prophylaxis?|To prevent infection after surgery [TOM p872]", "Complicated surgery in uncontrolled diabetes?|Avoid until glucose is stable [TOM p872]", "Which patients are at most risk of coma or shock?|Those on large daily doses of insulin [TOM p871]"]),

    _topic("diabetes_insipidus", "Diabetes Insipidus", _SHORT, [
        "Lack of posterior pituitary hormone, vasopressin (TOM p871).",
        "Head trauma or surgery near the pituitary; tumor, syphilis, meningitis (TOM p871).",
        "Great thirst, large volume of dilute urine (TOM p871).",
        "Vasopressin is the treatment of choice (TOM p871).",
        "Desmopressin by the nose, once or twice daily (TOM p871)."
    ], "Restricting fluid causes headache, irritability and dehydration, so let the patient drink (TOM p871).", [
        _lq([("S", "(a) Diabetes insipidus; (b) Diabetes insipidus and diabetes mellitus."), ("B", "(1) Hormone lacking in diabetes insipidus; (2) Drug of choice.")]),
        _sec("2. Causes", """### Damage to the Neurohypophysis *(TOM p871; DMR p695)*
* **Trauma:** head injury or surgery near the pituitary destroys the posterior lobe, so vasopressin is not made.
* **Others:** tumors such as **craniopharyngioma**, syphilis, basal meningitis."""),
        _sec("3. Features and Management", """### Symptoms *(TOM p871)*
Increased **thirst**, large quantities of urine of **low specific gravity**, dehydration, headache, irritability, fatigue when fluid is restricted.

### Treatment *(TOM p871)*
**Vasopressin.** Desmopressin intranasal 5 to 10 mg once or twice daily as printed; micrograms are meant (extra).

The summary box on p872 also lists polyphagia, diabetic coma and insulin shock. These belong to diabetes mellitus."""),
        _sec("4. Viva Pearls & Must-Draw", """* **Insipid means tasteless: dilute urine without sugar** (extra; low specific gravity *(TOM p871)*)."""),
    ], [
        _cmp("Insipidus versus Mellitus (TOM p868-871)", "Feature|Insipidus|Mellitus", "Gland|Posterior pituitary|Pancreas", "Hormone|Vasopressin|Insulin", "Urine|Low specific gravity|Contains glucose", "Treatment|Vasopressin|Diet, tablets, insulin"),
        _cmp("Causes (TOM p871)", "Group|Example", "Trauma|Head injury, surgery", "Tumor|Craniopharyngioma", "Infection|Syphilis, basal meningitis"),
    ], "Pituitary with a crossed-out posterior lobe, a kidney passing much pale urine, and a glass of water.", [
        "Which hormone is lacking?|Vasopressin [TOM p871]", "Which lobe is damaged?|Posterior lobe of the pituitary [TOM p871]", "Two traumatic causes?|Head injury and surgery near the pituitary [TOM p871]", "Tumor that causes it?|Craniopharyngioma [TOM p871]", "Infections that cause it?|Syphilis and basal meningitis [TOM p871]", "Specific gravity of urine?|Low [TOM p871]", "Chief symptom?|Increased thirst with much urine [TOM p871]", "Effect of fluid restriction?|Dehydration, headache, irritability and fatigue [TOM p871]", "Treatment of choice?|Vasopressin [TOM p871]", "Route of desmopressin?|Intranasal [TOM p871]", "How often is desmopressin given?|Once or twice daily [TOM p871]", "Is blood glucose the problem?|No, water balance is [TOM p871]"]),

    _topic("addisons_disease", "Addison's Disease (Chronic Adrenal Insufficiency)", _LONG, [
        "Chronic insufficiency of the adrenal cortex; Addison, 1855 (TOM p872).",
        "Autoimmune, tuberculosis, metastasis, drugs (TOM p872).",
        "Bronze skin; brown oral pigmentation may be first sign (TOM p872).",
        "Potassium high, sodium and chloride low, urea high (TOM p872).",
        "Hydrocortisone 15 mg on waking, 5 mg at 6 pm (TOM p872)."
    ], "New brown patches from the angle of the mouth over the buccal mucosa in a weak, dizzy patient: think Addison's (TOM p872).", [
        _lq([("L", "Discuss etiology, clinical features, oral manifestations and management of Addison's disease."), ("S", "(a) Oral pigmentation in Addison's disease; (b) Laboratory findings in Addison's disease."), ("B", "(1) Drugs that cause Addison's disease; (2) Electrolytes in Addison's disease.")]),
        _sec("2. Etiology", """### Causes *(TOM p872; DMR p695)*
* **Autoimmune:** sporadic and polyglandular; bilateral destruction of the suprarenals.
* **Infection:** **tuberculosis**, deep fungal infection.
* **Others:** metastatic carcinoma, intradermal hemorrhage (as printed), amyloidosis, hemochromatosis, infarction, congenital adrenal hypoplasia.
* **Drugs:** aminoglutethimide, **ketoconazole**, etomidate."""),
        _sec("3. Clinical Features", """### Body *(TOM p872; DMR p696)*
* More in **males**, third and fourth decades.
* Feeble heart action, general debility, vomiting, diarrhea, severe anemia, **postural hypotension**. Low resistance to infection, trauma and stress.
* **Bronzing of the skin** and mucosal pigmentation.
* Low cortisol: no carbohydrate from protein, so **hypoglycemia** and little liver glycogen.
* Neuromuscular function inhibited: **weakness**."""),
        _sec("4. Oral Features and Diagnosis", """### Mouth *(TOM p872)*
**Pale brown to deep chocolate** pigmentation, spreading over the buccal mucosa from the angle of the mouth, or on gingiva, tongue and lips. **May be the first evidence.**

### Laboratory *(TOM p872)*
* **Biopsy:** acanthosis with **silver-positive granules** in the stratum germinativum.
* Anemia normocytic, normochromic, with reticulocytosis.
* **Potassium high; sodium and chloride low; urea nitrogen high.**

No radiographic change *(DMR p696)*."""),
        _sec("5. Management", """### Replacement *(TOM p872)*
**Cortisol is the drug of choice.** Not critically ill: **hydrocortisone 15 mg on waking and 5 mg at 6 pm**. Mineralocorticoid can be added."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Bronze skin, brown mouth, low pressure, low sugar** *(TOM p872)*."""),
    ], [
        _cmp("Addison's versus Cushing's (TOM p872-873)", "Feature|Addison's|Cushing's", "Cortisol|Low|High", "Blood pressure|Low|High", "Sugar|Low|Diabetes", "Look|Bronze|Moon face, purple striae"),
        _cmp("Electrolytes in Addison's Disease (TOM p872)", "Ion|Level", "Potassium|High", "Sodium|Low", "Chloride|Low"),
    ], "Two atrophied adrenals over the kidneys, bronze figure, and a mouth with brown patches on cheek, gingiva and tongue.", [
        "Other name?|Chronic adrenal insufficiency of the adrenal cortex [TOM p872]", "First described when?|1855 [TOM p872]", "Infection that causes it?|Tuberculosis [TOM p872]", "Antifungal that causes it?|Ketoconazole [TOM p872]", "Sex and age?|Males in the third and fourth decades [TOM p872]", "Color of oral pigmentation?|Pale brown to deep chocolate [TOM p872]",
        "Skin sign?|Bronzing [TOM p872]", "Why hypoglycemia?|Low cortisol stops carbohydrate being made from protein [TOM p872]", "Electrolytes?|High potassium, low sodium and chloride [TOM p872]", "Biopsy finding?|Acanthosis with silver-positive granules in the stratum germinativum [TOM p872]", "Hydrocortisone dose?|15 mg on waking and 5 mg at 6 pm [TOM p872]", "Radiographic change?|None [DMR p696]"]),

    _topic("adrenogenital_syndrome", "Adrenogenital Syndrome", _SHORT, [
        "Overproduction of androgens (TOM p872).",
        "Hyperplasia or tumor of the adrenal cortex (TOM p872).",
        "Features depend on age: birth, childhood, adult (TOM p872).",
        "Early onset: premature eruption of teeth (TOM p872).",
        "Corticosteroid or estrogen (TOM p872)."
    ], "Teeth well ahead of age in a very mature child: look at the adrenal cortex (TOM p872; DMR p696).", [
        _lq([("S", "(a) Adrenogenital syndrome; (b) Causes of premature eruption."), ("B", "(1) Sexual precocity; (2) Treatment of adrenogenital syndrome.")],
            [("Adrenogenital syndrome", "It refers to any situation in which there is overproduction of androgens.", "TOM p872")]),
        _sec("2. Features by Age", """### Table *(TOM p872)*

| Onset | Female | Male |
| :--- | :--- | :--- |
| **Birth** | Pseudohermaphroditism | Macrogenitosomia praecox |
| **Childhood** | Masculinization | Sexual precocity |
| **Adult** | Virilism | Feminization |"""),
        _sec("3. Teeth, Bones and Treatment", """### Dental Effect *(TOM p872; DMR p695-696)*
* Early onset may cause **premature eruption**.
* DMR's cases: a boy of 5 1/2 years with dental age 5 but **skeletal age 12 1/2**; a girl of 9 with **dental age about 13**.

### Treatment *(TOM p872)*
Corticosteroid or estrogen."""),
        _sec("4. Viva Pearls & Must-Draw", """* **Skeleton may run years ahead of the teeth** *(DMR p695)*."""),
    ], [
        _cmp("Female versus Male in Childhood (TOM p872)", "Sex|Effect", "Female|Masculinization", "Male|Sexual precocity"),
        _cmp("Two Cases (DMR p695-696)", "Case|Dental age", "Boy, 5 1/2 years|5 years; carpal age 12 1/2", "Girl, 9 years|About 13 years"),
    ], "Adrenal gland with a large cortex sending androgen to three ages, with a two-column label for female and male.", [
        "What is overproduced?|Androgens [TOM p872]", "Two causes?|Hyperplasia or tumor of the adrenal cortex [TOM p872]", "Effect at birth in a girl?|Pseudohermaphroditism [TOM p872]", "Effect at birth in a boy?|Macrogenitosomia praecox [TOM p872]", "Effect in childhood in a girl?|Masculinization [TOM p872]", "Effect in childhood in a boy?|Sexual precocity [TOM p872]", "Effect in an adult woman?|Virilism [TOM p872]", "Effect in an adult man?|Feminization [TOM p872]", "Dental effect?|Premature eruption [TOM p872]", "Treatment?|Corticosteroid or estrogen [TOM p872]", "Dental age of the 9-year-old girl?|About 13 years [DMR p696]", "Skeletal age of the 5 1/2-year-old boy?|12 1/2 years [DMR p695]"]),

    _topic("cushings_syndrome", "Cushing's Syndrome", _LONG, [
        "Excess glucocorticoid; Harvey Cushing, 1932 (TOM p872).",
        "ACTH dependent or independent (TOM p873).",
        "Moon face, buffalo hump, purple striae (TOM p873).",
        "Osteoporosis, fractures, loss of lamina dura (TOM p873).",
        "Dexamethasone does not suppress it (TOM p873)."
    ], "Commonly the cause is the prescription: give the lowest steroid dose that works (TOM p873).", [
        _lq([("L", "Discuss etiology, classification, clinical and radiographic features and management of Cushing's syndrome."), ("S", "(a) Moon face and buffalo hump; (b) Classification of Cushing's syndrome; (c) Dexamethasone suppression."), ("B", "(1) Cushing's disease; (2) Purple striae.")],
            [("Cushing's syndrome", "Cushing’s syndrome arises from excess secretion of glucocorticoids by the adrenal glands.", "TOM p872")]),
        _sec("2. Etiology and Classification", """### Causes *(TOM p872-873; DMR p696)*
* Adrenal adenoma, carcinoma, hyperplasia (usually bilateral); **basophilic adenoma of the anterior pituitary** making ACTH (**Cushing's disease**).
* **Exogenous corticosteroid.** Ectopic adrenal-like tumor, such as in the ovary.
* Alcohol excess, major depression, primary obesity.

### Classification *(TOM p873)*

| Group | Meaning |
| :--- | :--- |
| **ACTH dependent (secondary)** | Chronic excess ACTH; hyperplasia of zonae fasciculata and reticularis; more cortisol and androgens |
| **Ectopic ACTH** | ACTH from elsewhere |
| **Cushing's disease** | Pituitary adenoma |
| **ACTH independent (primary)** | Adrenal neoplasm or nodular hyperplasia; cortisol high, ACTH suppressed |

High glucocorticoid breaks down protein and lowers osteoblast function, so bone mass falls *(DMR p697)*."""),
        _sec("3. Clinical Features", """### Signs *(TOM p873; DMR p697)*
* Third and fourth decades. TOM prints female to male **3:5**; DMR says **females** are affected more.
* Weight loss, menstrual irregularity, hirsutism, backache, weakness, hypertension, diabetes.
* **Moon face:** fat gained fast in the upper body.
* **Buffalo hump:** supraclavicular and dorsal cervical fat pads; truncal obesity. Kyphosis *(DMR)*.
* **Purple abdominal striae**, dusky plethoric look. Thin limbs; hair distribution changes.
* Children: growth, skeletal and **dental age retarded**.
* **Cleft palate** reported in babies of mothers on steroid in the first three months *(DMR)*."""),
        _sec("4. Radiographic Features", """### Films *(TOM p873; DMR p697)*
* **Generalized osteoporosis:** vertebrae and ribs, also long bones. Demineralization with **pathological fractures**.
* Skull diffusely thin and mottled.
* **Loss of lamina dura** in areas of the jaw."""),
        _sec("5. Diagnosis and Management", """### Test *(TOM p873)*
Serum ACTH and cortisol after **dexamethasone:** fall in the normal person, **unchanged in Cushing's syndrome**.

### Treatment *(TOM p873)*
* **Surgery** for adrenal tumor; corticosteroid afterward.
* **Pituitary irradiation:** best for adrenocortical hyperplasia.
* **Drugs:** metyrapone 2 to 6 g a day in divided doses; aminoglutethimide, ketoconazole (block steroid synthesis).
* **Prevention:** lowest steroid dose.
* **Complications to plan for:** steroid cover, hypertension, heart disease, diabetes, psychosis, poor healing, infection. No specific oral manifestations."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Fat trunk, thin limbs, weak bones** *(TOM p873)*."""),
    ], [
        _cmp("ACTH Dependent versus Independent (TOM p873)", "Feature|Dependent|Independent", "ACTH|High|Suppressed", "Fault|Pituitary or ectopic|Adrenal", "Adrenal|Hyperplasia|Neoplasm or nodules"),
        _cmp("Sex: Two Books (TOM p873; DMR p697)", "Book|Statement", "TOM|Female to male 3:5", "DMR|Females more commonly affected"),
    ], "Figure with moon face, hump, wide trunk, purple striae and thin limbs; beside it cortisol bars before and after dexamethasone.", [
        "Hormone in excess?|Glucocorticoid [TOM p872]", "Described by whom and when?|Harvey Cushing in 1932 [TOM p872]", "What is Cushing's disease?|The form due to a pituitary adenoma [TOM p873]", "What is moon face?|Rounded face from rapid fat deposition [TOM p873]", "What is buffalo hump?|Fat pads at the base of the neck [TOM p873]", "Color of abdominal striae?|Purple [TOM p873]",
        "Bones most affected?|Vertebrae and ribs [TOM p873]", "Change around teeth?|Areas of lost lamina dura [TOM p873]", "Result of dexamethasone in Cushing's?|Cortisol does not fall [TOM p873]", "ACTH in the primary type?|Suppressed [TOM p873]", "Dose of metyrapone?|2 to 6 g a day in divided doses [TOM p873]", "Best treatment for adrenocortical hyperplasia?|Pituitary irradiation [TOM p873]", "Defect reported in babies of mothers on steroid?|Cleft palate [DMR p697]"]),

    _topic("adrenal_insufficiency", "Acute Adrenal Insufficiency and Steroid Cover", _LONG, [
        "Acute septicemia: Waterhouse-Friderichsen syndrome (TOM p873).",
        "Commonest dental concern: patient on long-term steroid (TOM p873).",
        "Sudden withdrawal or stress sets it off (TOM p874).",
        "Shock position, oxygen, saline, hydrocortisone 100 to 200 mg (TOM p874).",
        "Double or triple the dose 2 to 3 days before surgery (TOM p874)."
    ], "Ask every patient about steroids: the crisis is prevented by the history, not by the drug tray (TOM p874).", [
        _lq([("L", "Describe adrenal crisis: cause, features, management in the dental chair and prevention."), ("S", "(a) Waterhouse-Friderichsen syndrome; (b) Steroid cover for dental surgery; (c) Primary and secondary adrenal insufficiency."), ("B", "(1) Dose of hydrocortisone in adrenal crisis; (2) When steroid cover is not needed.")]),
        _sec("2. Types and Causes", """### Types *(TOM p873-874)*
* **Waterhouse-Friderichsen syndrome:** rare, with acute septicemia.
* **Primary:** disorder of pituitary or adrenal glands (as printed); primary insufficiency is Addison's disease.
* **Secondary:** chronic corticosteroid suppresses the body's own steroid.

### What Sets It Off *(TOM p874)*
* **Sudden steroid withdrawal**, in primary disease or in a suppressed normal cortex.
* **Stress**, physiologic or psychological.
* Bilateral adrenalectomy, or removal of a tumor that had suppressed the other gland.
* Sudden destruction of the pituitary.
* Injury to both adrenals: trauma, hemorrhage, infection, thrombosis, tumor."""),
        _sec("3. Clinical Features", """### Picture *(TOM p874)*
* Mostly children, also adults. **Rapid septic course, purpura, death in 48 to 72 hours.**
* **Cannot tolerate stress:** anxiety, fatigue, **hypotension**, abdominal pain, nausea, vomiting, cold clammy skin, lethargy, **mental confusion**, loss of consciousness.
* Patches of **brown, gray or blue** pigment on oral, conjunctival and vaginal mucosa. In dark skin, depigmented patch with a dark rim.
* Teeth may erupt early, in harmony with skeletal age (as printed; DMR gives this sentence for **hypergonadism**, p697).

### Laboratory *(TOM p874)*
Plasma cortisol low and **does not rise after ACTH**; plasma ACTH high; serum sodium and chloride, urinary 17-ketosteroid and 17-hydroxycorticosteroid low."""),
        _sec("4. Management in the Dental Chair", """### Adrenal Crisis *(TOM p874)*
1. **Stop** dental treatment.
2. **Shock position.**
3. **Airway and oxygen.**
4. Call the **physician**.
5. Intravenous **5 percent dextrose saline**.
6. **Hydrocortisone 100 to 200 mg**, sodium succinate, intravenously.

**Long term:** cortisol, fluorocortisone and anabolic steroid; mild cases hydrocortisone alone."""),
        _sec("5. Prevention", """### Steroid Cover *(TOM p874)*
* Careful **history** of long-term steroid.
* **Double or triple the dose 2 to 3 days before surgery**, then taper to maintenance.
* **Off steroid for one year without ill effect: no supplement needed.**
* Physician decides the dose before, during and after surgery."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Stress asks for cortisol; a sleeping adrenal cannot answer** *(TOM p873-874)*."""),
    ], [
        _cmp("Primary versus Secondary (TOM p874)", "Feature|Primary|Secondary", "Fault|Adrenal gland|Long steroid therapy", "Example|Addison's disease|Patient on prednisolone (extra)"),
        _cmp("Acute versus Chronic (TOM p872-874)", "Feature|Acute|Chronic", "Name|Waterhouse-Friderichsen|Addison's", "Course|48 to 72 hours|Months (implied)"),
    ], "Dental chair tilted head down with oxygen, drip and hydrocortisone, beside a dose staircase before surgery.", [
        "Name of the septic form?|Waterhouse-Friderichsen syndrome [TOM p873]", "Commonest trigger?|Sudden withdrawal of steroid [TOM p874]", "Time to death in the fulminating form?|48 to 72 hours [TOM p874]", "Blood pressure in crisis?|Low [TOM p874]", "Mental sign?|Confusion [TOM p874]", "Plasma cortisol after ACTH?|Fails to rise [TOM p874]", "First step in the chair?|Stop dental treatment [TOM p874]", "Position?|Shock position [TOM p874]", "Hydrocortisone dose?|100 to 200 mg [TOM p874]", "Intravenous fluid?|5 percent dextrose saline [TOM p874]", "Steroid dose before surgery?|Double or triple, 2 to 3 days before [TOM p874]", "When is no supplement needed?|Off steroid for one year without ill effect [TOM p874]"]),

    _topic("gonadal_disorders", "Hypergonadism and Hypogonadism", _SHORT, [
        "Hypergonadism in children: precocious puberty, tall then short (TOM p874).",
        "Teeth erupt early, in step with the skeleton (DMR p697).",
        "Hypogonadism: long slender bones, late fusion (TOM p874).",
        "Pointed chin, high palate, large mandible with short rami (TOM p874).",
        "Small skull with very large sinuses (TOM p874)."
    ], "The tall child with early puberty may end as a short adult (TOM p874).", [
        _lq([("S", "(a) Hypogonadism; (b) Hypergonadism; (c) Jaw changes in hypogonadism."), ("B", "(1) Precocious puberty and height; (2) Sinuses in hypogonadism.")]),
        _sec("2. Hypergonadism", """### In Children *(TOM p874; DMR p697)*
* **Precocious puberty.** Long bones grow fast, so the child is tall; early epiphyseal fusion leaves a **short adult**.
* Teeth may erupt early, in harmony with skeletal age *(DMR)*."""),
        _sec("3. Hypogonadism", """### Features *(TOM p874; DMR p697)*
* Equal in both sexes. Bones **long and slender**; epiphyses fuse late.
* Supraciliary ridges, malar bone and mandible more developed.
* **Pointed chin, high arched palate**, irregular teeth.
* Male: mandible large, even massive, with **short rami**.
* **Films:** small skull; marked enlargement of frontal and sphenoid sinuses and especially **mastoid air cells**."""),
        _sec("4. Viva Pearls & Must-Draw", """* **Early hormone closes the bone early; late hormone leaves it growing** *(TOM p874)*."""),
    ], [
        _cmp("Hyper versus Hypogonadism (TOM p874)", "Feature|Hyper|Hypo", "Epiphyses|Fuse early|Fuse late", "Adult height|Short|Long slender bones", "Palate|Not described|High arched"),
        _cmp("Mandible in Hypogonadism (TOM p874)", "Part|Change", "Body|Large, even massive", "Ramus|Short", "Chin|Pointed"),
    ], "Growth lines: early steep curve that stops, and a slow long curve; skull with a pointed chin and large sinuses.", [
        "Effect of hypergonadism in a child?|Precocious puberty [TOM p874]", "Why is the adult short?|Epiphyses fuse early [TOM p874]", "Eruption in hypergonadism?|Early, in harmony with skeletal age [DMR p697]", "Sex distribution of hypogonadism?|Equal [TOM p874]", "Long bones in hypogonadism?|Long and slender [TOM p874]", "Epiphyses in hypogonadism?|Fuse late [TOM p874]", "Chin?|Pointed [TOM p874]", "Palate?|High and markedly arched [TOM p874]", "Rami in male hypogonadism?|Short [TOM p874]", "Skull size?|Small [TOM p874]", "Air spaces most enlarged?|Mastoid air sinuses [TOM p874]", "Which facial bones overgrow?|Supraciliary ridges, malar bone and mandible [TOM p874]"]),

    _topic("pregnancy", "Pregnancy: Oral Changes and Dental Management", _LONG, [
        "Pregnancy gingivitis begins in the second month (TOM p875).",
        "Estrogen and progesterone exaggerate the response to plaque (TOM p875).",
        "Second trimester is safest for routine care (TOM p875).",
        "Supine hypotension: turn the patient on the left side (TOM p875).",
        "Avoid planned surgery in the first and third trimesters (TOM p875)."
    ], "If she faints in the chair, turn her on her left side (TOM p875).", [
        _lq([("L", "Discuss the oral manifestations and dental management of a pregnant patient."), ("S", "(a) Pregnancy gingivitis; (b) Supine hypotension syndrome; (c) Radiographs in pregnancy."), ("B", "(1) Safest trimester; (2) Pregnancy tumor.")]),
        _sec("2. Physiologic Changes", """### Body *(TOM p874-875)*
* More blood volume, cardiac output, glomerular filtration and oxygen need.
* **First trimester:** nausea, vomiting, morning sickness from carbohydrate starvation and ketosis.
* **Third trimester:** stress releases steroid; the pituitary secretes **oxytocin**, which can bring on contractions and premature labor.
* **Diabetes:** gestational; repeated pregnancy may make it permanent, more so if obese. Diabetic pregnancy has higher perinatal mortality.
* **Epilepsy** may worsen, especially in the third trimester, as drug levels fall: monitor blood level."""),
        _sec("3. Oral Changes", """### Gingiva *(TOM p875; DMR p697)*
* **Pregnancy gingivitis:** fiery red, swollen, bleeding gums. Starts in the **second month** and progresses. An exaggerated response to plaque and calculus from raised estrogen and progesterone. Returns to normal after pregnancy with good hygiene.
* Diffuse gingival enlargement. **Pregnancy tumor:** exuberant granulation tissue at the interdental papilla *(DMR)*.
* **Before menses or on oral contraceptives:** gingival enlargement, bleeding, pulpal hyperemia from capillary dilatation, mucosal ulcers *(DMR)*.
* No radiographic change *(DMR)*."""),
        _sec("4. Supine Hypotension Syndrome", """### Mechanism and Care *(TOM p875)*
Lying flat, the gravid uterus presses the **inferior vena cava**; less blood returns to the heart; pressure falls, with syncope. **Turn her on the left side.**"""),
        _sec("5. Dental Management", """### By Trimester *(TOM p875)*

| Trimester | Plan |
| :--- | :--- |
| **First** | No planned surgery; fetus is vulnerable; most care with X-rays |
| **Second** | **Safest** for routine dental care |
| **Third** | Best postponed: comfort, supine hypotension, premature labor |

### Rules *(TOM p875)*
* Scaling and prophylaxis as often as needed. Avoid stressful procedures.
* **Radiographs:** not routine. In emergencies use lead apron, reduced radiation and careful beam position.
* **Drugs:** some anesthetics, pain relievers, antibiotics and sedatives are unsafe for the fetus; some pass into milk. The usual local anesthetic is considered safe for emergency care.
* **Prevention:** brushing, flossing, check-up and cleaning."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Hormone does not start the gingivitis; plaque does** *(TOM p875)*."""),
    ], [
        _cmp("Trimesters (TOM p875)", "Trimester|Risk|Dental care", "First|Fetal growth|Emergency only", "Second|Least|Routine", "Third|Labor, supine hypotension|Postpone"),
        _cmp("Pregnancy Gingivitis versus Pregnancy Tumor (TOM p875; DMR p697)", "Feature|Gingivitis|Tumor", "Extent|General|One papilla", "Look|Fiery red|Exuberant granulation tissue"),
    ], "Pregnant woman supine with uterus pressing the inferior vena cava, then turned to the left; trimester bar with the second in green.", [
        "Safest trimester for routine care?|Second [TOM p875]", "When does pregnancy gingivitis begin?|Second month [TOM p875]", "Color of the gums?|Fiery red [TOM p875]", "Hormones involved?|Estrogen and progesterone [TOM p875]", "Which vein is compressed in supine hypotension?|Inferior vena cava [TOM p875]", "Treatment of supine hypotension?|Turn on the left side [TOM p875]", "Hormone that may start labor under stress?|Oxytocin [TOM p875]", "What is a pregnancy tumor?|Exuberant granulation tissue of the interdental papilla [DMR p697]",
        "Radiographs in pregnancy?|Only in emergency, with lead apron and reduced radiation [TOM p875]", "Cause of morning sickness?|Carbohydrate starvation and ketosis [TOM p875]", "Epilepsy in pregnancy?|May worsen, mostly in the third trimester [TOM p875]", "Effect of oral contraceptives?|Gingival enlargement and bleeding [DMR p697]", "Is local anesthetic allowed?|Considered safe for emergency care [TOM p875]"]),

    _topic("menopause", "Menopause", _SHORT, [
        "Menstrual function ceases, between 40 and 55 years (TOM p875).",
        "Cause: deficiency of estrogen (TOM p875).",
        "Burning mouth and tongue, altered taste, dryness (TOM p875).",
        "Desquamative gingivitis (TOM p875).",
        "Estrogen replacement by symptoms (TOM p875)."
    ], "Burning tongue with a normal-looking mouth in a woman near fifty: ask about menopause (TOM p875).", [
        _lq([("S", "(a) Oral manifestations of menopause; (b) Desquamative gingivitis in menopause."), ("B", "(1) Hormone lacking in menopause; (2) Age of menopause.")],
            [("Menopause", "It begins when menstrual function ceases and it usually occurs between the ages 40 and 55 years.", "TOM p875")]),
        _sec("2. Features", """### General *(TOM p875; DMR p697)*
Irritability, insomnia, nervousness, **osteoporosis**, back and joint pain.

### Oral *(TOM p875; DMR p697)*
* **Burning mouth and tongue**, taste abnormalities, dry mucosa.
* **Desquamative gingivitis:** atrophy, ulceration and bleeding.
* No radiographic change *(DMR)*."""),
        _sec("3. Management", """### Treatment *(TOM p875)*
**Estrogen replacement therapy**, depending on symptoms."""),
        _sec("4. Viva Pearls & Must-Draw", """* **Pregnancy has too much estrogen, menopause too little; the gum suffers in both** *(TOM p875)*."""),
    ], [
        _cmp("Pregnancy versus Menopause (TOM p875)", "Feature|Pregnancy|Menopause", "Estrogen|High|Low", "Gingiva|Red, swollen|Atrophic, peeling"),
        _cmp("Oral Complaints (TOM p875)", "Complaint|Site", "Burning|Mouth and tongue", "Dryness|Mucous membrane", "Peeling|Gingiva"),
    ], "Falling estrogen curve across 40 to 55 years with three oral signs: burning tongue, dry mouth, peeling gingiva.", [
        "Age of menopause?|40 to 55 years [TOM p875]", "Hormone lacking?|Estrogen [TOM p875]", "Bone change?|Osteoporosis [TOM p875]", "Tongue symptom?|Burning [TOM p875]", "Gingival disease?|Desquamative gingivitis [TOM p875]", "What is seen in the gingiva?|Atrophy, ulceration and bleeding [TOM p875]", "Mucosal complaint?|Dryness [TOM p875]", "Change in taste?|Abnormal taste [TOM p875]", "Mental symptoms?|Irritability, insomnia and nervousness [TOM p875]", "Treatment?|Estrogen replacement [TOM p875]", "Radiographic change?|None in the jaws [DMR p697]", "Joint symptom?|Back and joint pain [TOM p875]"]),
]
