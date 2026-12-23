# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 35 (Vitamins, PDF p908-923) with DMR Reference Chapter 29, vitamin A and D part (PDF p704-708).
Every fact carries its PDF page. Misprints and places where a chapter disagrees with itself are kept and marked.

Topics
 1. Vitamins: Definition, Classification and Causes of Deficiency
 2. Thiamine (Vitamin B1)
 3. Beriberi, Wernicke's Encephalopathy and Korsakoff's Psychosis
 4. Riboflavin (Vitamin B2)
 5. Niacin (Vitamin B3) and Pellagra
 6. Pantothenic Acid (Vitamin B5)
 7. Pyridoxine (Vitamin B6) and Biotin (Vitamin B8)
 8. Folic Acid (Vitamin B9)
 9. Cyanocobalamin (Vitamin B12)
10. Choline and Inositol
11. Vitamin C (Ascorbic Acid)
12. Scurvy
13. Vitamin A (Retinol) and Its Deficiency
14. Hypervitaminosis A and Carotenemia
15. Vitamin D: Forms, Metabolism and Functions
16. Rickets (Vitamin D Deficient)
17. Vitamin D Resistant Rickets (Familial Hypophosphatemia)
18. Osteomalacia (Adult Rickets)
19. Vitamin E (Tocopherol)
20. Vitamin K (Phylloquinone)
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
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p923, Marked TB; Others Predicted)"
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
        "id": "om_m35_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl, "sections": sections,
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [

    _topic("vitamins_overview", "Vitamins: Definition, Classification and Causes of Deficiency", _LONG, [
        "No energy, but needed for normal metabolism (TOM p908).",
        "Water soluble: B complex, C, choline, inositol (TOM p908).",
        "Fat soluble: A, D, E, K (TOM p908).",
        "Provitamin: inactive natural form, such as carotene (TOM p908).",
        "Vitamin B lack shows in tongue, mucosa and gingiva (TOM p909)."
    ], "Sore tongue, cracked lip corners and bleeding gums: ask what the patient eats and drinks (TOM p909).", [
        _lq([("L", "**[TB]** Discuss in detail about oral manifestation of vitamin deficiency (table here; each vitamin has its own topic)."), ("S", "(a) Classification of vitamins; (b) Causes of vitamin deficiency; (c) Water soluble and fat soluble vitamins."), ("B", "(1) Provitamin; (2) Vitamins formed in the body.")],
            [("Vitamins", "Vitamins are organic substances in food which are required in small amounts but which cannot be synthesized in adequate quantities in the body and which are soluble in either fat or water.", "TOM p908")], _BOOK),
        _sec("2. Classification", """### Two Groups *(TOM p908)*

| Water soluble | Fat soluble |
| :--- | :--- |
| **B1** thiamine, **B2** riboflavin, **B3** niacin, **B5** pantothenic acid, **B6** pyridoxine, **B8** biotin, **B9** folic acid, **B12** cyanocobalamin | **A** retinol |
| **C** ascorbic acid | **D** |
| **Choline** | **E** tocopherol |
| **Inositol** | **K** phylloquinone |

### Two Groups Compared *(TOM p908-909, p917)*

| Point | Water soluble | Fat soluble |
| :--- | :--- | :--- |
| **Found in** | Yeast, grain, rice, vegetables, fish, meat | Fats and oils; bile salts needed for absorption |
| **Stored** | Hardly, except **B12** | Mostly in the **liver** |
| **Excreted** | Kidney | Not in urine |
| **Role** | Coenzymes: energy release, hemopoiesis, metabolism | Each its own |"""),
        _sec("3. Nature", """### Key Points *(TOM p908)*
* **Cofactors** in metabolism; needed in small amounts, from diet and supplements.
* **Provitamin:** natural inactive form, activated in the animal. **Carotene** of plants is activated in the liver.
* **Made in the body:** vitamin **D** from a steroid precursor, **niacin** from tryptophan, **K and biotin** by intestinal microflora."""),
        _sec("4. Causes of Deficiency", """### Four *(TOM p908)*
1. **Decreased intake.** 2. **Impaired absorption** from the gut. 3. **Increased metabolism:** rapid growth. 4. **Inadequate storage**, fever and pregnancy.

**Primary:** poor diet. **Secondary:** fault in absorption, transport, storage or conversion.

### Effects of B-Complex Lack *(TOM p909)*
Dermatitis, stomatitis, gastritis; blood and marrow disorder, since **B12 and folate** mature red cells; degeneration of brain and nerves, since nerve tissue depends on glucose."""),
        _sec("5. Oral Signs at a Glance", """### By Vitamin *(TOM p910-922)*

| Vitamin | Mouth |
| :--- | :--- |
| **B1** | Hypersensitive mucosa; pain in tongue, teeth, jaws, face |
| **B2** | Magenta tongue, angular cheilitis |
| **B3** | Fiery red mucosa, beefy tongue with tooth marks |
| **B6** | Cheilosis, glossitis, angular stomatitis, tooth decay, halitosis |
| **B8** | Tongue wastes |
| **B9** | Atrophic glossitis, ulcerative stomatitis |
| **B12** | Hunter's glossitis, denture discomfort |
| **C** | Scurvy bud, loose teeth |
| **A** | Enamel hypoplasia, delayed eruption, keratinized gingiva and salivary ducts |
| **D** | Hypoplasia, large pulp, late eruption, lost lamina dura |
| **E** | Enamel change, loss of pigment (in rats) |
| **K** | Gingival bleeding |"""),
        _sec("6. Viva Pearls & Must-Draw", """* **A, D, E, K keep; B and C leak away** (rhyme extra; fact *(TOM p908-909, p917)*)."""),
    ], [
        _cmp("Primary versus Secondary Deficiency (TOM p908)", "Type|Fault", "Primary|Diet", "Secondary|Absorption, transport, storage, conversion"),
        _cmp("Vitamin and Provitamin (TOM p908)", "Form|State", "Provitamin|Natural, inactive", "Vitamin|Active after conversion"),
    ], "Two buckets: a leaking one marked B, C and a covered one marked A, D, E, K over a liver; below, a tongue, a lip and a gingiva.", [
        "Do vitamins give energy?|No [TOM p908]", "Name the fat soluble vitamins?|A, D, E and K [TOM p908]", "Which B vitamin is stored in the body?|B12 [TOM p909]", "What is a provitamin?|The natural inactive form of a vitamin [TOM p908]", "Example of a provitamin?|Carotene [TOM p908]", "Which vitamins are made by gut bacteria?|K and biotin [TOM p908]", "What is niacin made from?|Tryptophan [TOM p908]", "Four causes of deficiency?|Low intake, poor absorption, raised metabolism and poor storage [TOM p908]", "What do fat soluble vitamins need for absorption?|Bile salts [TOM p917]", "Where are fat soluble vitamins stored?|Liver [TOM p917]", "Role of B vitamins?|Coenzymes [TOM p908]", "Why do nerves suffer first?|They depend on glucose [TOM p909]"]),

    _topic("thiamine_b1", "Thiamine (Vitamin B1)", _SHORT, [
        "Aneurin; vitamin for calm nerves; Eijkman, 1897 (TOM p909).",
        "Active form: thiamine pyrophosphate (TOM p909).",
        "Pyruvate to acetyl coenzyme A (TOM p909).",
        "Men 1.3 mg, women 1.0 mg a day (TOM p909).",
        "Lack hits nerves, heart, gut: beriberi (TOM p909)."
    ], "Nerves live on glucose alone, so they fail first when thiamine is short (TOM p909).", [
        _lq([("S", "(a) Vitamin B1; (b) Functions of thiamine."), ("B", "(1) Daily requirement of thiamine; (2) Coenzyme form of thiamine.")]),
        _sec("2. Nature and Fate", """### Facts *(TOM p909)*
* Colorless organic base with a sulfated pyrimidine ring.
* **Absorbed** from small and large intestine, up to **5 mg a day**; phosphorylated in liver and kidney.
* **Thiamine pyrophosphate:** coenzyme for decarboxylation of **pyruvate to acetyl coenzyme A**.
* Excess leaves in the **urine**.

### Sources *(TOM p909)*
**Cereals:** wheat germ, wheat flour, rice bran. **Pulses:** soya, Bengal gram, lentil, moth, dry beans, red gram. **Vegetables:** lotus stem, capsicum, turnip greens. **Nuts:** groundnut, pistachio, mustard seed. **Fruits:** apricot, pineapple, bael. **Meat:** whole meat, pork, sheep liver. **Milk:** skimmed powder, cow's milk, khoa."""),
        _sec("3. Requirement and Function", """### Daily *(TOM p909)*

| Person | mg |
| :--- | :--- |
| **Men; women; children** | 1.3; 1.0; 1.1 |
| **Pregnancy, lactation** | 2 |
| **Therapeutic** | 25 to 100 |

### Functions *(TOM p909)*
Growth, heart muscle, brain; whole nervous system; digestion of carbohydrate; mild diuretic; peristalsis; blood count and circulation; stamina, alertness, skin."""),
        _sec("4. Deficiency", """### By System *(TOM p909-910)*
* **Nerves:** depression, exhaustion, insomnia.
* **Gut:** little hydrochloric acid; poor appetite, constipation, weight loss.
* **Heart:** pyruvic and lactic acid dilate vessels, output rises, heart enlarges: **hypertrophy**.
* **Beriberi; Wernicke's encephalopathy, peripheral neuritis, Korsakoff's psychosis.**

### Overdose *(TOM p910)*
No real toxicity. Rarely tremor, herpes, edema, nervousness, rapid heart, allergy; thyroid and insulin production may suffer."""),
        _sec("5. Viva Pearls & Must-Draw", """* **No thiamine: glucose stops at pyruvate** *(TOM p909)*."""),
    ], [
        _cmp("Normal versus Lacking (TOM p909)", "Step|With B1|Without B1", "Pyruvate|Acetyl coenzyme A|Piles up with lactic acid", "Vessels|Normal|Dilated"),
        _cmp("Daily versus Therapeutic Dose (TOM p909)", "Use|Dose", "Daily, men|1.3 mg", "Therapeutic|25 to 100 mg"),
    ], "Glucose to pyruvate to acetyl coenzyme A, with a gate marked B1; closed gate, pyruvic and lactic acid heap up.", [
        "Other name?|Aneurin [TOM p909]", "Who discovered it?|Eijkman in 1897 [TOM p909]", "Coenzyme form?|Thiamine pyrophosphate [TOM p909]", "Reaction it serves?|Pyruvate to acetyl coenzyme A [TOM p909]", "Daily need in men?|1.3 mg [TOM p909]", "Need in pregnancy?|2 mg daily [TOM p909]", "Most that can be absorbed in a day?|About 5 mg [TOM p909]", "Route of excretion?|Urine [TOM p909]", "Therapeutic dose?|25 to 100 mg [TOM p909]", "Why do vessels dilate in deficiency?|Pyruvic and lactic acid collect [TOM p909]", "Part of rice richest in it?|Bran or husk [TOM p909]", "Is it toxic in excess?|No, excess is excreted [TOM p910]"]),

    _topic("beriberi", "Beriberi, Wernicke's Encephalopathy and Korsakoff's Psychosis", _LONG, [
        "Polished rice, alcohol, infection, pregnancy (TOM p909).",
        "Wet, dry, infantile (TOM p909).",
        "Wet: edema and heart; dry: nerve and muscle wasting (TOM p909-910).",
        "Mouth: hypersensitive mucosa, pain in tongue and teeth (TOM p910).",
        "Thiamine 50 mg IM for 3 days, then 10 mg three times daily (TOM p910)."
    ], "An alcoholic with vague pain in teeth, tongue and jaws and no dental cause may lack thiamine (TOM p909-910).", [
        _lq([("S", "(a) **[TB]** Beriberi; (b) Wernicke's encephalopathy; (c) Korsakoff's psychosis."), ("L", "Discuss etiology, pathogenesis, types, oral manifestations and management of beriberi."), ("B", "(1) Types of beriberi; (2) Triad of Wernicke's encephalopathy.")],
            [("Beriberi", "It is marked by cardiac dilation with four chamber enlargement, pallor and flabbiness of myocardium.", "TOM p909")], _BOOK),
        _sec("2. Etiology and Pathogenesis", """### Causes *(TOM p909)*
**Polished rice:** the husk holds the thiamine. **Alcoholics:** poor food and poor absorption. **Precipitated** by infection, pregnancy, lactation.

### Chain *(TOM p909)*
Thiamine lack; incomplete glucose metabolism; pyruvic and lactic acid collect; peripheral vessels dilate; fluid leaks: **edema**; high output, **heart dilates**."""),
        _sec("3. Clinical and Oral Features", """### Wet and Dry *(TOM p909-910)*

| Feature | Wet | Dry |
| :--- | :--- | :--- |
| **Main organ** | Heart, vessels | Nerves, muscle |
| **Signs** | Leg pain after walking (lactic acid); tachycardia, raised blood pressure, large heart, raised JVP, palpitation, inverted T waves; warm skin; edema of leg, face, trunk | **Peripheral neuropathy**; sensory and motor fibers degenerate and lose myelin; severe **wasting** |

**Mouth** *(TOM p910)*: hypersensitive mucosa (heading printed hypertensive); pain in tongue, teeth, jaws and face."""),
        _sec("4. Management", """### Steps *(TOM p910)*
* **Complete rest.** **Thiamine 50 mg IM for 3 days, then 10 mg three times daily** by mouth.
* **Infantile:** treated through mother's milk; mother printed 10,000 mg twice daily, infant 10,000 to 20,000 mg IM once a day for 3 days (micrograms meant, extra)."""),
        _sec("5. Wernicke and Korsakoff", """### Two Brain Disorders *(TOM p910)*
* **Wernicke's encephalopathy:** alcoholics with persistent vomiting. **Triad: ocular abnormality, ataxia, confusion.** Bilateral symmetrical ophthalmoplegia; symmetrical grayish areas (printed facial). Thiamine 50 mg slowly intravenous, then 50 mg by mouth daily for a week.
* **Korsakoff's psychosis:** **memory defect**; recall and new learning badly impaired."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Wet swells, dry wastes** *(TOM p909-910)*."""),
    ], [
        _cmp("Wet versus Dry Beriberi (TOM p909-910)", "Feature|Wet|Dry", "Edema|Yes|No", "Muscle|Aches on walking|Wastes", "Skin|Warm|Not described"),
        _cmp("Wernicke versus Korsakoff (TOM p910)", "Disorder|Main fault", "Wernicke|Eyes, gait, confusion", "Korsakoff|Memory"),
    ], "Two figures: swollen legs with a large heart, and thin wasted legs; between them a bowl of polished rice.", [
        "Three types?|Wet, dry and infantile [TOM p909]", "Which rice causes it?|Polished rice [TOM p909]", "Why are alcoholics at risk?|Poor diet and poor absorption [TOM p909]", "Cause of edema?|Fluid leaks from dilated vessels [TOM p909]", "Cause of leg pain in the wet type?|Lactic acid [TOM p909]", "Main sign of the dry type?|Peripheral neuropathy with wasting [TOM p910]", "Oral signs?|Hypersensitive mucosa and pain in tongue, teeth and jaws [TOM p910]", "Dose of thiamine?|50 mg IM for 3 days, then 10 mg three times daily [TOM p910]", "How is infantile beriberi treated?|Through the mother's milk [TOM p910]", "Triad of Wernicke's encephalopathy?|Ocular abnormality, ataxia and confusion [TOM p910]", "Main fault in Korsakoff's psychosis?|Memory defect [TOM p910]", "T waves in wet beriberi?|Inverted [TOM p910]"]),

    _topic("riboflavin_b2", "Riboflavin (Vitamin B2)", _LONG, [
        "Beauty vitamin; ribose plus flavin, yellow (TOM p910).",
        "Part of flavin mononucleotide and dinucleotide (TOM p910).",
        "Destroyed by ultraviolet light (TOM p910).",
        "Magenta tongue with mushroom fungiform papillae (TOM p911).",
        "Angular cheilitis, nasolabial dermatitis, eye changes (TOM p911)."
    ], "Magenta tongue, cracked corners and greasy scales beside the nose: riboflavin (TOM p911).", [
        _lq([("L", "Discuss sources, functions, deficiency and oral manifestations of riboflavin."), ("S", "(a) Magenta tongue; (b) Angular cheilitis in vitamin B2 deficiency."), ("B", "(1) Beauty vitamin; (2) Coenzymes of riboflavin.")]),
        _sec("2. Nature and Requirement", """### Facts *(TOM p910)*
* Yellowish green, fluorescent, water soluble; **oxidation-reduction**. Stable to boiling in acid; decomposed by heat (as printed) and ultraviolet light.
* Absorbed and phosphorylated in the intestinal wall; stored in **liver, kidney, heart**; excreted in urine, a little in bile and sweat.
* **Daily:** infants 60 mcg/kg; men **1.5 mg**, women 1.2, children 1.3, pregnancy and lactation 2 to 2.3.
* **Functions:** growth; metabolism of carbohydrate, fat, protein; nerves; digestion; eye strain and glaucoma; skin, nail, hair, oral mucosa.

### Sources *(TOM p910)*
Wheat germ, rice bran, bajra, barley; soya, red gram, green gram, peas; lotus stem, turnip greens, spinach, cauliflower, brinjal; almond, walnut, chilgoza, mustard seed; papaya, raisin, custard apple, jack fruit; **milk**; sheep liver, egg, mutton, prawn."""),
        _sec("3. Deficiency", """### Causes *(TOM p911)*
**Primary:** poor diet. **Secondary:** intestinal disease; long psychotropic drug use; alcohol, burns, trauma.

### Body *(TOM p911)*
* **Seborrheic dermatitis:** scaly gray skin of the **nasolabial fold and ala**, follicles plugged with sebum.
* **Eyes:** corneal vessels, photophobia, keratitis, itching, burning.
* Oily skin, dull hair, wrinkles, split nails; adrenal malfunction, anemia, vaginal itching, cataract."""),
        _sec("4. Oral Manifestations and Management", """### Tongue *(TOM p911)*
Soreness starts at the **lateral margins**. Filiform papillae atrophy; fungiform stay or swell, **mushroom shaped**: red, coarsely granular. Severe: glazed, smooth, **magenta**.

### Lips *(TOM p911)*
Red, shiny from desquamation, or pale. **Angular cheilitis:** maceration, fissure, ulcer, pain on opening; spreads to the cheek; bleeds; may be infected.

### Treatment *(TOM p911)*
Riboflavin 25,000 to 50,000 (printed mg; micrograms meant, extra) daily in divided doses."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Two is magenta, three is beefy** *(TOM p911-912)*."""),
    ], [
        _cmp("Riboflavin versus Niacin Tongue (TOM p911-912)", "Feature|Riboflavin|Niacin", "Color|Magenta|Fiery red, beefy", "Starts at|Lateral margins|Tip and margins", "Fungiform papillae|Mushroom shaped|May enlarge, then go", "Extra|Granular|Tooth marks"),
        _cmp("Primary versus Secondary Lack (TOM p911)", "Type|Cause", "Primary|Diet", "Secondary|Gut disease, drugs, alcohol, burns"),
    ], "Magenta tongue with large round fungiform papillae, cracked lip corners, and gray scales in the nasolabial fold.", [
        "Popular name?|Beauty vitamin [TOM p910]", "Meaning of flavin?|Yellow [TOM p910]", "Two coenzymes?|Flavin mononucleotide and flavin adenine dinucleotide [TOM p910]", "What destroys it?|Ultraviolet light [TOM p910]", "Where is it stored?|Liver, kidneys and heart [TOM p910]", "Daily need in men?|1.5 mg [TOM p910]", "Color of the tongue?|Magenta [TOM p911]", "Where does tongue soreness begin?|Lateral margins [TOM p911]", "Shape of fungiform papillae?|Mushroom shaped [TOM p911]", "Site of the skin lesion?|Nasolabial fold and ala of the nose [TOM p911]", "Lip lesion?|Angular cheilitis [TOM p911]", "Eye signs?|Corneal vessels, photophobia and keratitis [TOM p911]"]),

    _topic("niacin_pellagra", "Niacin (Vitamin B3) and Pellagra", _LONG, [
        "Nicotinic acid, pellagra preventing factor (TOM p911).",
        "Forms NAD and NADP (TOM p911).",
        "60 mg tryptophan gives 1 mg niacin (TOM p911).",
        "Dermatitis, diarrhea, dementia (TOM p912).",
        "Fiery red mucosa; beefy tongue with tooth marks (TOM p912)."
    ], "Glossitis comes before the skin rash, so the mouth can give the diagnosis first (TOM p912).", [
        _lq([("L", "Discuss clinical features, oral manifestations and management of pellagra."), ("S", "(a) Pellagra; (b) Three Ds; (c) Functions of niacin."), ("B", "(1) Meaning of pellagra; (2) Amino acid that forms niacin; (3) Black tongue.")]),
        _sec("2. Niacin", """### Facts *(TOM p911)*
* **NAD and NADP:** redox reactions of carbohydrate, protein and lipid.
* Absorbed from stomach and intestine; stored in all tissues; leaves in urine.
* **Functions:** nerves and circulation; gut metabolism; dilates vessels; sex hormones, cortisone, thyroxin, insulin; skin.

| Person | Daily mg |
| :--- | :--- |
| **Men; women; children** | 17; 13; 15 |
| **Pregnancy, lactation** | 12 to 15 |
| **Infants** | 650 per kg (printed mg) |
| **Therapeutic** | 50 to 500 |

A second line prints children 9 to 16, men 16 to 19, women 13 to 15.

### Sources *(TOM p911)*
Rice bran, barley, wheat, jowar, finger millet; peas, soya, red gram, kesari; turnip, beet and carrot leaves, potato; groundnut, sunflower, almond, mustard; apricot, passion fruit, custard apple, bael; sheep liver, mutton, beef, prawn; milk. **Tryptophan.**"""),
        _sec("3. Pellagra: Causes and Body Signs", """### Causes *(TOM p912)*
Lack of tryptophan or niacin; high **leucine** (printed lucine) blocks NAD; alcohol, diarrhea, **carcinoid syndrome**.

### Signs *(TOM p911-912)*
Pellagra means **rough skin**. Prodrome from 3 weeks: poor appetite, gut upset, numbness, burning.
* **Dermatitis:** like severe **sunburn**, symmetrical, on exposed parts, chiefly the **neck**; sharp border. Acute: vesicles, cracks, crust, ulcer. Chronic: thick, rough, brown.
* **Diarrhea:** atrophy, inflammation, ulceration of the gut; nausea, dysphagia.
* **Dementia** in chronic cases; **delirium** in acute."""),
        _sec("4. Oral Manifestations", """### Mouth *(TOM p912)*
* Whole mucosa **fiery red**, painful; **profuse salivation**.
* **Tongue:** early, tip and margins red and swollen; filiform papillae go first; then bald, **beefy**, so swollen that **teeth leave marks**. **Black tongue** in animals.
* **Angular stomatitis**; ulcers begin at **interdental papillae**; ANUG or Vincent's infection is common."""),
        _sec("5. Management", """### Steps *(TOM p912)*
**Niacin 10 mg a day** with B complex. Stop alcohol."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Dermatitis, diarrhea, dementia: three Ds for B3** *(TOM p912)*."""),
    ], [
        _cmp("Acute versus Chronic Pellagra (TOM p912)", "Feature|Acute|Chronic", "Skin|Vesicles, crust, ulcer|Thick, brown", "Mind|Delirium|Dementia"),
        _cmp("Early versus Late Tongue (TOM p912)", "Stage|Look", "Early|Red swollen tip and margins", "Late|Bald, intense red, tooth marks"),
    ], "Neck with a sharp collar of brown skin, and a swollen beefy tongue with scalloped borders; three Ds beside it.", [
        "Meaning of pellagra?|Rough skin [TOM p911]", "Two coenzymes?|NAD and NADP [TOM p911]", "How much tryptophan gives 1 mg niacin?|60 mg [TOM p911]", "Three Ds?|Dermatitis, diarrhea and dementia [TOM p912]", "What does the dermatitis look like?|Severe sunburn on exposed skin [TOM p912]", "Which comes first, tongue or skin lesion?|Glossitis precedes the skin lesion [TOM p912]", "Papillae lost first?|Filiform [TOM p912]", "Why are there tooth marks on the tongue?|It is very swollen [TOM p912]", "Where do oral ulcers begin?|Interdental papillae [TOM p912]", "Infection often added?|ANUG or Vincent's infection [TOM p912]", "Amino acid that blocks NAD synthesis?|Leucine [TOM p912]", "Tumor syndrome that causes it?|Carcinoid syndrome [TOM p912]", "Dose of niacin?|10 mg a day [TOM p912]"]),

    _topic("pantothenic_acid_b5", "Pantothenic Acid (Vitamin B5)", _SHORT, [
        "Discovered by Roger Williams in 1933 (TOM p912).",
        "Pantos means everywhere (TOM p912).",
        "Adults 10 mg, children 5.5 mg (TOM p912).",
        "Anti-stress: stimulates the adrenal (TOM p912).",
        "Lack: painful burning feet, gray hair (TOM p913)."
    ], "Burning feet with fatigue and graying hair (TOM p913).", [
        _lq([("S", "(a) Pantothenic acid."), ("B", "(1) Meaning of pantos; (2) Anti-stress vitamin.")]),
        _sec("2. Nature and Function", """### Facts *(TOM p912)*
* Growth factor for yeast; pale yellow oil, used as the **calcium** salt.
* Destroyed by processing, caffeine, sulfur drugs, sleeping pills, alcohol. Leaves in urine and milk.
* **Sources:** oatmeal, wheat germ, brown rice, wheat flour; soya flour, peas, lentil; mushroom, broccoli, cauliflower; peanut, sunflower, cashew; calf liver.

### Functions *(TOM p912-913)*
Metabolism and synthesis of amino and fatty acids; **porphyrin** of hemoglobin; **cortisone** from the adrenal; anti-stress; recovery; growth of the nervous system; anti-aging, protects from radiation."""),
        _sec("3. Deficiency and Management", """### Signs *(TOM p913)*
* Fatigue, cramps, **painful burning feet**, weakness.
* Depression, irritability, dizziness, insomnia.
* Gastric distress, constipation, duodenal ulcer.
* Infection, **graying and loss of hair**, skin disorder, low blood sugar and pressure.

**Dose:** 1000 mg daily for 6 weeks. No oral sign is given."""),
        _sec("4. Viva Pearls & Must-Draw", """* **Everywhere in food, everywhere in metabolism** *(TOM p912)*."""),
    ], [
        _cmp("B5 versus B6 (TOM p912-913)", "Feature|B5|B6", "Discovery|Roger Williams, 1933|Not given", "Typical sign|Burning feet|Neuropathy, cheilosis"),
        _cmp("Requirement and Treatment (TOM p912-913)", "Use|Dose", "Daily, adult|10 mg", "Treatment|1000 mg for 6 weeks"),
    ], "Foot with flames and a head with gray hair, joined to an adrenal gland marked B5.", [
        "Discovered by whom?|Roger Williams in 1933 [TOM p912]", "Meaning of pantos?|Everywhere [TOM p912]", "Adult need?|10 mg [TOM p912]", "Child's need?|5.5 mg [TOM p912]", "Which gland does it stimulate?|Adrenal [TOM p912]", "Which pigment needs it?|Porphyrin of hemoglobin [TOM p912]", "Typical foot symptom?|Painful, burning feet [TOM p913]", "Hair change?|Graying and loss [TOM p913]", "Salt in use?|Calcium [TOM p912]", "What destroys it?|Processing, caffeine, sulfur drugs, sleeping pills and alcohol [TOM p912]", "Dose in deficiency?|1000 mg daily for 6 weeks [TOM p913]", "Ulcer linked to its lack?|Duodenal ulcer [TOM p913]"]),

    _topic("pyridoxine_biotin", "Pyridoxine (Vitamin B6) and Biotin (Vitamin B8)", _SHORT, [
        "B6: coenzyme of amino acid metabolism (TOM p913).",
        "B6 lack: neuropathy, anemia, cheilosis, glossitis (TOM p913).",
        "Biotin: formerly vitamin H; hair and skin (TOM p913).",
        "Biotin lack: dermatitis, alopecia, tongue wastes (TOM p913-914).",
        "Pyridoxine 10 to 50 mg daily (TOM p913)."
    ], "Cracked lips with tingling hands: think of pyridoxine as well as iron (TOM p913).", [
        _lq([("S", "(a) Pyridoxine; (b) Biotin."), ("B", "(1) Vitamin H; (2) Oral signs of vitamin B6 deficiency.")]),
        _sec("2. Pyridoxine", """### Facts *(TOM p913)*
* White crystals, soluble in water and alcohol. **Coenzyme** for amino acids and glycolipids.
* Absorbed in **jejunum and ileum** by passive diffusion; leaves by kidney.
* **Daily:** adults 2 mg, children 1.7, infants 0.1 to 0.4.
* **Sources:** wheat germ, brown rice, wheat flour, barley; soya, lentil, lima beans; spinach, sprouts, potato, cauliflower; sunflower, walnut, chestnut; banana, avocado, prune, raisin.

### Deficiency *(TOM p913)*
* **Nerves:** peripheral neuropathy, mental retardation, irritability, confusion. **Blood:** anemia, leukopenia, albuminuria. **Skin:** dermatitis, eczema. **Others:** kidney stones, colitis, pancreas damage, loss of muscular control, migraine, early senility.
* **Mouth:** **cheilosis, glossitis, angular stomatitis**, tooth decay, halitosis.
* **Dose:** 10 to 50 mg daily, divided."""),
        _sec("3. Biotin", """### Facts *(TOM p913-914)*
* Coenzyme for four enzymes (printed carbohydrates) of fatty and amino acid metabolism. **Vitamin H.**
* **Daily (printed mg):** adults 100 to 200, children 50 to 200, infants 35.
* **Sources:** rice bran, polishing and germ, barley, oatmeal, brown rice; soya, peas, lentil; mushroom, cauliflower; walnut, peanut, almond; beef liver.
* **Functions:** metabolism; hair growth, prevents graying and loss; skin, nerves, pigment distribution.

### Deficiency *(TOM p913-914)*
Scaly dermatitis, eczema, seborrhea, prickling; **alopecia**, dandruff; confusion, depression, drowsiness; weakness; anemia, poor appetite, hearing fault, lung infection. **Mouth:** the fleshy part of the **tongue wastes**. Raw egg white causes it: the book asks this in its questions *(TOM p923)*.

**Dose** *(TOM p914)*: 20 mg IM daily for 10 days for skin; 400 mg by mouth daily for 8 to 12 weeks (as printed); 1 percent shampoo for hair loss."""),
        _sec("4. Viva Pearls & Must-Draw", """* **Six for nerves and lips, eight for hair and skin** *(TOM p913-914)*."""),
    ], [
        _cmp("Pyridoxine versus Biotin (TOM p913-914)", "Feature|B6|Biotin", "Mouth|Cheilosis, glossitis|Tongue wastes", "Typical|Neuropathy|Alopecia", "Old name|None given|Vitamin H"),
        _cmp("Biotin by Route (TOM p914)", "Route|For", "Intramuscular|Skin lesions", "Shampoo|Hair loss"),
    ], "Two heads: one with cracked lips and tingling hand (B6), one with bald patches and scaly skin (biotin).", [
        "Role of B6?|Coenzyme in amino acid metabolism [TOM p913]", "Adult need of B6?|2 mg [TOM p913]", "Where is B6 absorbed?|Jejunum and ileum [TOM p913]", "Nerve sign of B6 lack?|Peripheral neuropathy [TOM p913]", "Oral signs of B6 lack?|Cheilosis, glossitis, angular stomatitis, decay and halitosis [TOM p913]", "Dose of B6?|10 to 50 mg daily [TOM p913]", "Old name of biotin?|Vitamin H [TOM p913]", "Hair sign of biotin lack?|Alopecia [TOM p914]", "Tongue in biotin lack?|Its fleshy part wastes [TOM p914]", "Who makes biotin in the body?|Intestinal microflora [TOM p908]", "Dose of intramuscular biotin?|20 mg daily for 10 days [TOM p914]", "Skin sign of biotin lack?|Scaly dermatitis [TOM p913]"]),

    _topic("folic_acid_b9", "Folic Acid (Vitamin B9)", _LONG, [
        "Folacin, folate; absorbed mainly in the jejunum (TOM p914).",
        "Half is stored in the liver (TOM p914).",
        "With B12 it matures red cells; DNA and RNA (TOM p914).",
        "Need rises in pregnancy (TOM p914).",
        "Atrophic glossitis, ulcerative stomatitis (TOM p914)."
    ], "Pale pregnant woman with a smooth fiery tongue: folate before anything else (TOM p914).", [
        _lq([("L", "Discuss folic acid: sources, functions, deficiency and oral manifestations."), ("S", "(a) Folic acid deficiency; (b) Atrophic glossitis."), ("B", "(1) Site of folate absorption; (2) Causes of folate deficiency.")]),
        _sec("2. Nature and Requirement", """### Facts *(TOM p914)*
* Yellow crystals, sparingly soluble; destroyed by heat in neutral or alkaline medium.
* **Daily (printed mg; micrograms meant, extra):** adults 100, children 80, infants 25, **pregnant 400**, lactating 150.
* **Sources:** bajra, jowar, maize, wheat; cowpea, Bengal, green and black gram, lentil; **spinach**, cluster beans, ladies finger, curry leaves, French beans; gingelly, groundnut, coconut; egg, sheep and goat liver.

### Functions *(TOM p914)*
Red cells with B12; growth and division of all cells; nerve transmitters; hair and skin; fetus and lactation; antibodies; **RNA and DNA**."""),
        _sec("3. Deficiency", """### Causes *(TOM p914)*
**Less intake:** diet, malabsorption. **Loss:** hemodialysis. **More need:** pregnancy, infancy, leukemia, hemolytic anemia. **Others:** poor use, disease of the upper small bowel, idiopathic.

### Body *(TOM p914)*
**Anemia**, mostly in pregnant women and children; hair loss, grayish brown skin; abortion, difficult labor, infant death, loss of libido; dementia, depression, fatigue."""),
        _sec("4. Oral Manifestations and Management", """### Mouth *(TOM p914)*
* **Atrophic glossitis:** filiform papillae go first, fungiform stay prominent; then all go: thick, smooth, **fiery red**.
* **Ulcerative stomatitis**, may be severe.
* Swelling and redness of lips and lateral margins of the tongue.

### Treatment *(TOM p914)*
**5000 to 10,000 mcg daily; 5000 mcg weekly** to maintain in megaloblastic anemia."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Folate for the fetus and for the red cell** *(TOM p914)*."""),
    ], [
        _cmp("Folate versus B12 (TOM p914-915)", "Feature|Folate|B12", "Source|Leaves, pulses|Animal food", "Absorption|Jejunum|Needs gastric juice", "Typical patient|Pregnant woman|Man of 50 to 80"),
        _cmp("Early versus Severe Tongue (TOM p914)", "Stage|Papillae", "Early|Filiform lost, fungiform prominent", "Severe|All lost, fiery red"),
    ], "Leafy plate, a dividing red cell precursor, and a tongue in two stages: dotted with fungiform papillae, then bald.", [
        "Other names?|Folacin and folate [TOM p914]", "Main site of absorption?|Jejunum [TOM p914]", "Where is half of it stored?|Liver [TOM p914]", "Partner in making red cells?|Vitamin B12 [TOM p914]", "Who needs most?|Pregnant women [TOM p914]", "Good vegetable source?|Spinach [TOM p914]", "Which treatment removes folate?|Hemodialysis [TOM p914]", "Anemia it causes?|Megaloblastic [TOM p914]", "Papillae lost first?|Filiform [TOM p914]", "Look of the severe tongue?|Thick, smooth and fiery red [TOM p914]", "Other oral lesion?|Ulcerative stomatitis [TOM p914]", "Treatment dose?|5000 to 10,000 mcg daily [TOM p914]", "Obstetric effect?|Spontaneous abortion and difficult labor [TOM p914]"]),

    _topic("cyanocobalamin_b12", "Cyanocobalamin (Vitamin B12)", _LONG, [
        "Contains cobalt; found in animal food (TOM p915).",
        "Gastric juice, calcium and protein help absorption (TOM p915).",
        "Stored in the liver in large amount (TOM p915).",
        "Lack: megaloblastic anemia, numb extremities (TOM p915).",
        "Hunter's glossitis; denture discomfort (TOM p915)."
    ], "A strict vegetarian or a smoker with burning tongue: check vitamin B12 (TOM p915).", [
        _lq([("L", "Discuss vitamin B12: absorption, functions, deficiency and oral manifestations."), ("S", "(a) Vitamin B12 deficiency; (b) Hunter's glossitis."), ("B", "(1) Metal in vitamin B12; (2) Why vegetarians lack vitamin B12.")]),
        _sec("2. Nature and Requirement", """### Facts *(TOM p915)*
* **Cobalamine:** cobalt-containing porphyrin; water soluble; stands boiling when neutral; destroyed by acid and alkali.
* Leaves in urine, stools, breast milk.
* **Daily (printed mg; micrograms meant, extra):** adults 1, children 0.2 to 1, infants 0.2.
* **Sources:** sheep and goat liver, shrimp, egg yolk, meat; milk, curd. Vegetarians need more milk or tablets.

### Functions *(TOM p915)*
**Red cells**; concentration, memory, balance; use of fat, carbohydrate, protein; folate metabolism; growth, appetite."""),
        _sec("3. Deficiency", """### Causes *(TOM p915)*
Congenital without gastric atrophy; **Crohn's disease** of the terminal ileum; **atrophic gastritis without intrinsic factor**; **smoking**; poor diet.

### Body *(TOM p915)*
**Megaloblastic or pernicious anemia**; 5th to 8th decade, more men. Weakness, numb tingling extremities, headache, nausea, diarrhea, pallor."""),
        _sec("4. Oral Manifestations and Management", """### Mouth *(TOM p915)*
* Sore, burning, **beefy or fiery red** tongue; glossodynia.
* **Hunter's glossitis:** small shallow aphtha-like ulcers with atrophy of papillae and loss of muscle tone.
* **Dentures** uncomfortable from weak muscle tone.

### Dose *(TOM p915)*
Mouth 6 to 150; injection 1000 **twice weekly** in anemia (both printed mg; micrograms meant, extra)."""),
        _sec("5. Viva Pearls & Must-Draw", """* **From animals, through the stomach, into the liver** *(TOM p915)*."""),
    ], [
        _cmp("Hunter's Glossitis: Two Chapters (TOM p890, p915)", "Page|Description", "p890|Filiform and fungiform papillae lost; smooth, fiery red", "p915|Shallow aphtha-like ulcers, atrophy of papillae, loss of tone"),
        _cmp("Dietary Lack versus Pernicious Anemia (TOM p915)", "Cause|Fault", "Diet|No vitamin", "Pernicious|No intrinsic factor"),
    ], "Egg, liver and milk going to the stomach, then the ileum, then a store in the liver; beside it a red tongue with shallow ulcers.", [
        "Which metal does it contain?|Cobalt [TOM p915]", "Main source?|Food of animal origin [TOM p915]", "What helps absorption?|Gastric juice, calcium and protein [TOM p915]", "Where is it stored?|Liver [TOM p915]", "Bowel disease that causes its lack?|Crohn's disease [TOM p915]", "Habit that lowers it?|Smoking [TOM p915]", "Anemia it causes?|Megaloblastic [TOM p915]", "Age group?|5th to 8th decade [TOM p915]", "Color of the tongue?|Beefy red [TOM p915]", "Describe Hunter's glossitis?|Shallow ulcers with atrophy of papillae and loss of muscle tone [TOM p915]", "Why do dentures hurt?|Weakened muscular tone [TOM p915]", "Frequency of injection in anemia?|Twice weekly [TOM p915]"]),

    _topic("choline_inositol", "Choline and Inositol", _SHORT, [
        "Choline is made from methionine with B12 and folate (TOM p917).",
        "Choline stops fat collecting in the liver (TOM p917).",
        "Choline forms lecithin; aids memory (TOM p917).",
        "Inositol: sweet, lowers cholesterol, hair growth (TOM p917).",
        "Lack of either: fatty liver, high blood pressure (TOM p917)."
    ], "Both keep fat moving out of the liver (TOM p917).", [
        _lq([("S", "(a) Choline; (b) Inositol."), ("B", "(1) Amino acid that forms choline; (2) Taste of inositol.")]),
        _sec("2. Choline", """### Facts *(TOM p916-917)*
* Colorless crystals, very soluble in water and alcohol; B group; large amount in the body.
* Made from **methionine**. Leaves in urine. **Source:** fish and sea food.
* **Functions:** fat transport; **lecithin** of nerve cells, with fatty acid and phosphorus; memory.
* **Lack:** cirrhosis, fatty liver, high blood pressure, atherosclerosis.
* **Dose:** 1000 to 2000 mg daily, divided."""),
        _sec("3. Inositol", """### Facts *(TOM p917)*
* Sweet crystals; not destroyed by heat in any medium.
* **Functions:** fat transport; feeds brain cells; lowers **cholesterol**; hair growth; prevents eczema.
* **Sources:** liver, brewer's yeast, wheat germ, molasses, peanut, cabbage.
* **Lack:** alopecia, gastritis, hypertension, fatty and hard liver, eczema.
* **Dose:** 2 g a day for 6 to 10 weeks. No oral sign is given for either."""),
        _sec("4. Viva Pearls & Must-Draw", """* **Choline for memory, inositol for hair** *(TOM p917)*."""),
    ], [
        _cmp("Choline versus Inositol (TOM p916-917)", "Feature|Choline|Inositol", "Source|Fish|Liver, yeast", "Special|Lecithin, memory|Hair, cholesterol", "Dose|1 to 2 g daily|2 g daily"),
        _cmp("Shared versus Separate Signs (TOM p917)", "Sign|Seen in", "Fatty liver, high pressure|Both", "Alopecia, eczema|Inositol"),
    ], "Liver with fat droplets carried away by two trucks marked choline and inositol.", [
        "Amino acid that gives choline?|Methionine [TOM p917]", "Vitamins that help make it?|B12 and folic acid [TOM p917]", "Best source of choline?|Fish and sea food [TOM p917]", "What does choline form?|Lecithin [TOM p917]", "Effect of its lack on the liver?|Fatty degeneration and cirrhosis [TOM p917]", "Dose of choline?|1000 to 2000 mg daily [TOM p917]", "Taste of inositol?|Sweet [TOM p917]", "Effect of inositol on cholesterol?|Lowers it [TOM p917]", "Hair sign of inositol lack?|Alopecia [TOM p917]", "Dose of inositol?|2 g a day for 6 to 10 weeks [TOM p917]", "Skin sign of inositol lack?|Eczema [TOM p917]", "Function shared by both?|Transport of fat [TOM p917]"]),

    _topic("vitamin_c", "Vitamin C (Ascorbic Acid)", _SHORT, [
        "Antibiotic vitamin; strongest reducing agent (TOM p915).",
        "Highest in pituitary, adenoid, eye, white cells (TOM p915).",
        "Adults 40 mg; pregnancy and lactation 80 mg (TOM p916).",
        "Forms collagen; helps iron absorption (TOM p916).",
        "Prolonged lack: scurvy (TOM p916)."
    ], "Collagen needs vitamin C, so gums, vessels and wounds fail together (TOM p916).", [
        _lq([("S", "(a) Vitamin C; (b) Functions of ascorbic acid."), ("B", "(1) Daily need of vitamin C; (2) Richest sources of vitamin C.")]),
        _sec("2. Nature", """### Facts *(TOM p915)*
* A modified simple sugar; powerful **antioxidant**. Stress and corticotrophin remove it from the adrenal cortex.
* Keeps the intercellular substance of connective tissue in bone and mesenchymal tissue.
* Absorbed in the **upper small intestine**; leaves by kidney.

### Sources *(TOM p915-916)*
**Fruits:** Indian gooseberry, guava, orange, lime, papaya, strawberry, lemon, pineapple, custard apple, raspberry, mango. **Vegetables:** parsley, drumstick, turnip, radish, carrot and beet leaves, cabbage, bitter gourd, cauliflower, cluster beans, tomato, spinach, ladies finger. **Pulses:** red gram, peas, maize, Bengal gram. **Others:** coconut; Indian shad (printed shard), rohu, tengra, sheep liver; khoa, milk powder."""),
        _sec("3. Requirement and Function", """### Daily *(TOM p916)*
Adults and children **40 mg**; infants 25; pregnant and lactating **80**.

### Functions *(TOM p916)*
**Collagen**, chondroitin sulfate, neurotransmitter; folate pool; movement and phagocytosis of **neutrophils**; bone, adrenal, thyroid; **iron absorption**; metabolism of tryptophan, norepinephrine, tyrosine; healing, stress."""),
        _sec("4. Deficiency", """### Two Degrees *(TOM p916)*
**Mild:** lassitude, poor appetite, muscle pain, infection. **Severe or long:** **scurvy**."""),
        _sec("5. Viva Pearls & Must-Draw", """* **C for collagen** *(TOM p916)*."""),
    ], [
        _cmp("Mild versus Severe Lack (TOM p916)", "Degree|Signs", "Mild|Fatigue, anorexia, muscle pain", "Severe|Scurvy"),
        _cmp("Need by Person (TOM p916)", "Person|mg daily", "Adult|40", "Pregnant, lactating|80", "Infant|25"),
    ], "Gooseberry, guava and lemon feeding a triple-strand collagen rope.", [
        "Other names?|Ascorbic acid and antibiotic vitamin [TOM p915]", "Where is its concentration highest?|Pituitary, adenoid, eye and white cells [TOM p915]", "Where is it absorbed?|Upper small intestine [TOM p915]", "Adult daily need?|40 mg [TOM p916]", "Need in lactation?|80 mg [TOM p916]", "Main protein it helps form?|Collagen [TOM p916]", "Which mineral's absorption does it raise?|Iron [TOM p916]", "Effect on neutrophils?|Keeps mobility and phagocytosis [TOM p916]", "Disease of long deficiency?|Scurvy [TOM p916]", "Early signs of lack?|Fatigue, anorexia, muscular pain and infection [TOM p916]", "Which gland loses it in stress?|Adrenal cortex [TOM p915]", "Chemical nature?|A modified simple sugar [TOM p915]"]),

    _topic("scurvy", "Scurvy", _LONG, [
        "Proline is not hydroxylated: poor collagen (TOM p916).",
        "Perifollicular hemorrhage; frog-like child (TOM p916).",
        "Scurvy bud: bright red, swollen, shiny gingiva (TOM p916).",
        "Ligament bleeds, bone is lost, teeth fall (TOM p916).",
        "Vitamin C 250 mg three times daily (TOM p916)."
    ], "Swollen bleeding gums that do not match the plaque, with bleeding points round the hairs of the leg (TOM p916).", [
        _lq([("S", "(a) **[TB]** Scurvy; (b) Scurvy bud; (c) Scorbutic lattice."), ("L", "Discuss pathogenesis, clinical and oral features and management of scurvy."), ("B", "(1) Defect of collagen in scurvy; (2) Position of the scorbutic child.")],
            [("Scurvy", "It is characterized by weakened blood vessels particularly microvessels having least muscular supports.", "TOM p916")], _BOOK),
        _sec("2. Pathogenesis", """### Two Faults *(TOM p916)*
1. **Collagen:** proline is not changed to **hydroxyproline**. Osteoid is poor; wounds heal badly.
2. **Capillaries** leak: hemorrhage. Anemia from disturbed erythropoiesis."""),
        _sec("3. Clinical Features", """### Body *(TOM p916)*
* **Infantile:** lassitude, anorexia, painful limbs, large **costochondral junction**.
* **Folliculosis:** raised hair follicles, keratin heaped up, **perifollicular bleeding points**.
* **Hemorrhage:** joints, nerve sheath, under nails and conjunctiva; petechiae on buttocks, abdomen, limbs; epistaxis; slow healing.
* **Scorbutic child:** **frog-like position**, subperiosteal hemorrhage.
* **Edema** of limbs and face when severe; early aging, thyroid insufficiency, low resistance."""),
        _sec("4. Oral Manifestations", """### Gingiva and Periodontium *(TOM p916)*
* **Scurvy bud:** interdental and marginal gingiva bright red, swollen, smooth, shiny; later **violaceous**, boggy, ulcerated, bleeding.
* **Fetid breath** with fusospirochetal stomatitis.
* Severe: ligament bleeds and swells, **bone loss, teeth loosen and fall**."""),
        _sec("5. Diagnosis and Management", """### Signs and Tests *(TOM p916)*
Scurvy buds with bleeding tendency. **Scorbutic lattice:** wide zone of calcified but **non-ossified** matrix in the metaphysis. Anemia mild to moderate, sometimes severe.

### Treatment *(TOM p916)*
**Vitamin C 250 mg three times daily.**"""),
        _sec("6. Viva Pearls & Must-Draw", """* **No hydroxyproline, no rope; no rope, no gum, vessel or bone** *(TOM p916)*."""),
    ], [
        _cmp("Scurvy versus Plaque Gingivitis (TOM p916; gingivitis extra)", "Feature|Scurvy|Plaque gingivitis", "Color|Violaceous red|Red", "Skin bleeding|Yes|No", "Answer to scaling alone|Poor|Good"),
        _cmp("Scurvy versus Rickets in the Child (TOM p916, p919)", "Feature|Scurvy|Rickets", "Vitamin|C|D", "Fault|Osteoid not formed|Osteoid not mineralized", "Posture|Frog-like|Bowed legs"),
    ], "Swollen purple-red interdental buds between teeth, a leg with bleeding points round hairs, and a child in frog position.", [
        "Which amino acid change fails?|Proline to hydroxyproline [TOM p916]", "Which vessels suffer most?|Microvessels with least muscular support [TOM p916]", "What is a scurvy bud?|Bright red, swollen, smooth, shiny interdental and marginal gingiva [TOM p916]", "Later color of the gingiva?|Violaceous red [TOM p916]", "Skin sign around hairs?|Perifollicular hemorrhage [TOM p916]", "Position of the child?|Frog-like [TOM p916]", "Why that position?|Subperiosteal hemorrhage [TOM p916]", "What is the scorbutic lattice?|Calcified but non-ossified matrix in the metaphysis [TOM p916]", "Why do teeth fall out?|Ligament hemorrhage with bone loss [TOM p916]", "Breath?|Fetid [TOM p916]", "Treatment?|Vitamin C 250 mg three times daily [TOM p916]", "Which junction enlarges in infants?|Costochondral [TOM p916]"]),

    _topic("vitamin_a", "Vitamin A (Retinol) and Its Deficiency", _LONG, [
        "Retinol in animal food; carotene in plants (TOM p917).",
        "80 percent absorbed, better with fat (TOM p917).",
        "Keeps epithelium; vision; bone and teeth (TOM p918).",
        "Night blindness, Bitot's spot, keratomalacia (TOM p918).",
        "Enamel hypoplasia, delayed eruption, keratinized salivary glands (TOM p918)."
    ], "Night blindness with enamel hypoplasia and dry mouth ties eye, tooth and gland together (TOM p918).", [
        _lq([("L", "Discuss functions, deficiency and oral manifestations of vitamin A."), ("S", "(a) Vitamin A deficiency; (b) Dental changes in vitamin A deficiency; (c) Keratinizing metaplasia."), ("B", "(1) Bitot's spot; (2) Requirement of vitamin A.")]),
        _sec("2. Nature and Requirement", """### Facts *(TOM p917)*
* Carotene is yellow and becomes vitamin A in the body; stored in **liver**. Retinol is light yellow, solid when cool.
* Travels with fat in lymph. Faster in men. Poor in diarrhea, jaundice, abdominal disease. The rest leaves in feces in 1 to 2 days.
* **Sources:** red gram, soya, bajra, lentil; **carrot**, green leaves, spinach; sweet potato, papaya, tomato, mango, persimmon, raspberry; sheep liver, milk, kidney, **fish liver oil**; butter, ghee, oil.

| Person | mcg a day *(TOM p918)* |
| :--- | :--- |
| **Adults, children** | 600 |
| **Pregnancy, lactation** | 950 |
| **Infants** | 350 |

DMR: 420 to 800-1000 (printed mg) *(DMR p704)*."""),
        _sec("3. Functions", """### Eight *(TOM p918)*
Epithelium of skin, airway, gut, urinary tract; cell, lysosome and mitochondrial membranes; **bone and teeth**; **vision**; capillary permeability; prevents aging; glucocorticoid and cholesterol synthesis; somatic growth."""),
        _sec("4. Deficiency", """### Body *(TOM p918; DMR p704-705)*
* **Growth** fails.
* **Eyes:** **night blindness**, dry conjunctiva, **Bitot's spot**, corneal xerosis, ulcer, **keratomalacia**; xerophthalmia from fewer tears.
* **Keratinizing metaplasia** of bladder, vagina, skin: infection.
* **Reproduction:** male sterility; cornified vaginal epithelium.
* **Bone:** osteoblasts and osteoclasts out of balance; odd shape.
* **Skin:** pimples, acne, boils, wrinkles."""),
        _sec("5. Oral Manifestations", """### Teeth *(TOM p918)*
* Odontogenic epithelium fails to differentiate and **grows into the pulp**: characteristic. Incisors and molars distorted.
* **Enamel hypoplasia.** **Dentin** without regular tubules, holding vessels and cells.
* More **caries**; eruption late, or stops.

### Other Tissue *(TOM p918; DMR p705)*
Alveolar bone forms slowly; gingiva hyperplastic, then keratinized; periodontal disease, microabscess; **salivary glands** metaplastic. DMR adds crowding, and roots stunted and thick.

### Radiograph *(DMR p705)*
Periodontal space widened, or so lost that root touches bone."""),
        _sec("6. Management", """### Dose *(TOM p918)*
7500 to 15,000 (printed mg; micrograms meant, extra) a day for one month."""),
        _sec("7. Viva Pearls & Must-Draw", """* **A guards the lining: eye, duct, gum and enamel organ** *(TOM p918)*."""),
    ], [
        _cmp("Retinol versus Carotene (TOM p917)", "Form|Source", "Retinol|Animal food", "Carotene|Plant food; becomes vitamin A"),
        _cmp("Vitamin A versus D in Teeth (TOM p918, p920)", "Feature|A|D", "Enamel|Hypoplasia|Hypoplasia, mottled", "Dentin|Atypical, with inclusions|Thin, large pulp", "Epithelium|Invades the pulp|Not described"),
    ], "Eye with a foamy Bitot's spot, a pitted incisor, and a salivary duct lined by keratin.", [
        "Plant form?|Carotene [TOM p917]", "Where is it stored?|Liver [TOM p917]", "How much is absorbed?|About 80 percent [TOM p917]", "Adult need?|600 mcg daily [TOM p918]", "Need in pregnancy?|950 mcg daily [TOM p918]", "Early eye sign?|Night blindness [TOM p918]", "Severe corneal lesion?|Keratomalacia [TOM p918]", "Epithelial change?|Keratinizing metaplasia [TOM p918]", "Characteristic pulpal change?|Invasion by odontogenic epithelium [TOM p918]", "Effect on enamel?|Hypoplasia [TOM p918]", "Effect on eruption?|Delayed, or stops [TOM p918]", "Salivary gland change?|Keratinizing metaplasia [TOM p918]", "Radiographic sign?|Widened or lost periodontal space [DMR p705]"]),

    _topic("hypervitaminosis_a", "Hypervitaminosis A and Carotenemia", _SHORT, [
        "Above 30,000 mcg a day for many months (DMR p705).",
        "Painful joints, hair loss, large liver (TOM p918).",
        "Acute: one massive dose, vomiting, headache (TOM p918).",
        "Film: fragmented distal fibular epiphysis (TOM p918).",
        "Carotenemia: yellow skin and mucosa (TOM p918)."
    ], "Yellow palms and palate in a carrot eater is carotenemia, not always jaundice (TOM p918).", [
        _lq([("S", "(a) Hypervitaminosis A; (b) Carotenemia."), ("B", "(1) Radiograph in hypervitaminosis A; (2) Causes of yellow mucosa.")],
            [("Hypervitaminosis A (DMR)", "If more than 30,000 mcg is taken daily it can produce toxic effects in adults if continued for many months.", "DMR p705")]),
        _sec("2. Hypervitaminosis A", """### Dose *(TOM p918; DMR p705)*
Adults above 30,000 a day (TOM mg, DMR mcg); infants above 5,550 a day; chronic from 12,000 a day.

### Signs *(TOM p918; DMR p705)*

| Form | Picture |
| :--- | :--- |
| **General** | Painful joints, thick long bones, anorexia, low fever, hair loss, large liver (DMR adds spleen), blurred vision, rash, irregular menses, fatigue, headache |
| **Acute** | Abdominal pain, nausea, vomiting, headache, dizziness, sluggishness |
| **Chronic** | Joint pain, hair loss, **dry fissured lips**, weight loss, low fever |

**Radiograph:** **distal fibular epiphysis fragmented**; marked **periosteal thickening**."""),
        _sec("3. Carotenemia", """### Features *(TOM p918)*
* **Yellow skin and mucosa** from much carotene in food.
* Also in hyperlipidemia, diabetes, nephritis, hypothyroidism, and when conversion fails from inborn error or liver disease.
* **Restrict the diet.**"""),
        _sec("4. Viva Pearls & Must-Draw", """* **Lack hurts the lining; excess hurts the bone** *(TOM p918)*."""),
    ], [
        _cmp("Acute versus Chronic (TOM p918)", "Form|Cause", "Acute|One massive dose", "Chronic|Months of high dose"),
        _cmp("Carotenemia versus Jaundice (TOM p918; jaundice extra)", "Feature|Carotenemia|Jaundice", "Sclera|White|Yellow", "Cause|Carotene|Bilirubin"),
    ], "Lower leg with a broken-up fibular epiphysis and thick periosteum, and a yellow palm beside carrots.", [
        "Toxic daily dose in adults?|Above 30,000 mcg [DMR p705]", "Joint symptom?|Pain [TOM p918]", "Lip change?|Dryness and fissuring [TOM p918]", "Which epiphysis is fragmented?|Distal fibular [TOM p918]", "Other bone sign?|Periosteal thickening [TOM p918]", "Cause of acute toxicity?|A single massive dose [TOM p918]", "Hair change?|Loss of hair [TOM p918]", "Organ enlarged?|Liver [TOM p918]", "What is carotenemia?|Yellow skin and mucosa from excess carotene [TOM p918]", "Name two diseases with it?|Diabetes and hypothyroidism [TOM p918]", "Treatment of carotenemia?|Diet restriction [TOM p918]", "Toxic limit in infants?|5,550 a day [TOM p918]"]),

    _topic("vitamin_d", "Vitamin D: Forms, Metabolism and Functions", _LONG, [
        "Sunshine vitamin; active form 1,25-dihydroxycholecalciferol (TOM p919).",
        "D3 cholecalciferol; D2 ergocalciferol (TOM p919).",
        "Liver makes 25(OH)D; kidney makes 1,25(OH)2D (DMR p705).",
        "0.01 mg or 400 IU a day (TOM p919; DMR p705).",
        "Lack: rickets in children, osteomalacia in adults (TOM p919)."
    ], "Skin, liver, kidney, gut: a fault at any stop gives rickets (DMR p705).", [
        _lq([("S", "(a) Vitamin D metabolism; (b) Functions of vitamin D; (c) Hypervitaminosis D."), ("L", "Discuss vitamin D and the causes of failure of its action."), ("B", "(1) D2 and D3; (2) Daily need of vitamin D.")]),
        _sec("2. Forms, Sources, Need", """### Facts *(TOM p919; DMR p705)*

| Form | Source |
| :--- | :--- |
| **D3 cholecalciferol** | Fish liver oil, animal fat |
| **D2 ergocalciferol** | Irradiated ergosterol |

* **Sunlight** is the chief source; cod and shark liver oil, egg, ghee, butter.
* Absorbed from the **jejunum** with **bile** and fat; carried in lymph chylomicrons; leaves in feces.
* **Need:** 0.01 mg for all; 400 IU."""),
        _sec("3. Functions", """### Three *(TOM p919; DMR p705)*
1. Normal plasma **calcium and phosphorus**. 2. Formation of **teeth and bone**; prevents caries. 3. Healthy **parathyroid** (heading printed thyroid)."""),
        _sec("4. Where It Can Fail", """### Pathway *(DMR p705)*
1. Lack in **diet**. 2. **Malabsorption.** 3. No **ultraviolet** light for provitamin D3. 4. **Liver** disease: no 25(OH)D. 5. **Kidney** disease: no 1,25(OH)2D. 6. Target **gut** cell does not respond, or calcium is short.

Result: calcium is not taken up and bone is not mineralized."""),
        _sec("5. Hypervitaminosis D", """### Excess *(TOM p921)*
Nausea, vomiting, constipation, drowsiness, renal failure; **metastatic calcification** in arterioles, kidney and other tissues."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Skin starts it, liver marks it, kidney arms it, gut obeys it** *(DMR p705)*."""),
    ], [
        _cmp("D2 versus D3 (TOM p919)", "Form|Name|Origin", "D2|Ergocalciferol|Artificial, irradiated ergosterol", "D3|Cholecalciferol|Fish oil, animal fat"),
        _cmp("Rickets versus Osteomalacia (TOM p919, p921)", "Feature|Rickets|Osteomalacia", "Age|Infant, child|Adult", "Bone part|Epiphysis, metaphysis|Flat bones, diaphysis", "Teeth|Affected|Not affected"),
    ], "Sun on skin, arrow to liver (25-OH), to kidney (1,25-OH), to gut taking up calcium, to bone; a red cross possible at each stop.", [
        "Popular name?|Sunshine vitamin [TOM p919]", "Active form?|1,25-dihydroxycholecalciferol [TOM p919]", "What is D3?|Cholecalciferol [TOM p919]", "What is D2?|Ergocalciferol [TOM p919]", "Daily need?|0.01 mg or 400 IU [DMR p705]", "Where is it absorbed?|Jejunum [TOM p919]", "What is essential for absorption?|Bile [TOM p919]", "What does the liver do?|Converts D3 to 25(OH)D [DMR p705]", "What does the kidney do?|Converts 25(OH)D to 1,25(OH)2D [DMR p705]", "Deficiency in children?|Rickets [TOM p919]", "Deficiency in adults?|Osteomalacia [TOM p919]", "Danger of excess?|Metastatic calcification and renal failure [TOM p921]"]),

    _topic("rickets", "Rickets (Vitamin D Deficient)", _LONG, [
        "Failure of endochondral calcification (TOM p919).",
        "Craniotabes, frontal bossing, rachitic rosary, pigeon breast (TOM p919).",
        "Harrison's groove, bowed legs, lumbar lordosis (TOM p919-920).",
        "Late eruption, hypoplasia, large pulp, malocclusion (TOM p920).",
        "Thin lamina dura; teeth seem to hang in air (TOM p920)."
    ], "Teeth hanging in air on the film of a bow-legged child: rickets (TOM p920).", [
        _lq([("S", "(a) **[TB]** Rickets; (b) Radiographic features of rickets; (c) Oral manifestations of rickets."), ("L", "Discuss pathogenesis, clinical, oral and radiographic features and management of rickets."), ("B", "(1) Craniotabes; (2) Rachitic rosary; (3) Harrison's groove.")],
            [("Rickets", "The word ‘Rickets’ refers to any disorder in vitamin D calcium phosphorous axis which results in hypomineralized bone matrix that is failure of endochondral calcification.", "TOM p919")], _BOOK),
        _sec("2. Pathogenesis", """### Steps *(TOM p919)*
1. Epiphyseal cartilage **overgrows**; provisional calcification fails.
2. Distorted masses of cartilage stay and project into the marrow.
3. **Osteoid** is laid on poorly mineralized cartilage.
4. Osteochondral junction **enlarges sideways**.
5. Microfractures bring capillaries and fibroblasts.
6. Skeleton loses rigidity: **deformity**.

Cause: little sunlight; low extracellular calcium and phosphate."""),
        _sec("3. Clinical Features", """### By Site *(TOM p919-920; DMR p705-706)*

| Site | Sign |
| :--- | :--- |
| **General** | First 6 months: **tetany, convulsions** from hypocalcemia (DMR prints hypercalcemia); short stature |
| **Wrist, ankle** | Swollen |
| **Skull** | **Craniotabes:** back of the parietal bone dents under a finger; may be the first sign. **Frontal bossing**, square head |
| **Chest** | **Rachitic rosary** at costochondral junctions; **pigeon breast**; **Harrison's groove** at the diaphragm |
| **Spine, pelvis, legs** | **Lumbar lordosis**; bowed legs |"""),
        _sec("4. Oral Manifestations", """### Teeth *(TOM p920; DMR p706)*
Enamel and dentin defects; hypoplastic, mottled, yellow-gray enamel; **late eruption**; more caries; **large pulp, high horns, open apices**; soft osteoid lets teeth shift: **malocclusion**."""),
        _sec("5. Radiographic Features", """### Bones *(TOM p920; DMR p706)*
* **Epiphysis wide and frayed:** earliest. **Bowing**; fewer fine trabeculae. **Greenstick fracture.**
* Jaw changes come after ribs and long bones *(DMR)*. Inferior border, canal wall, follicle wall and **lamina dura thin or missing**; teeth seem **suspended in air**.

### Teeth *(TOM p920; DMR p706)*
Hypoplasia if before **3 years**; deciduous **pulp very large**, dentin a thin sharp rim of normal density; periodontal space narrow; unerupted teeth."""),
        _sec("6. Diagnosis and Management", """### Treatment *(TOM p920)*
* Vitamin D-enriched **milk**. **Calcium gluconate** IV for tetany.
* Daily **1000 to 2000 IU vitamin D with 500 to 1000 mg calcium**.
* Curative 2000 to 4000 IU daily for 6 to 12 weeks, then maintenance (printed IU of calcium, and the same dose for both).
* Hormonal therapy such as flucytosine (as printed; flucytosine is an antifungal, extra)."""),
        _sec("7. Viva Pearls & Must-Draw", """* **From the head down: tabes, bossing, rosary, pigeon, groove, lordosis, bow** *(TOM p919-920)*."""),
    ], [
        _cmp("Rickets versus Vitamin D Resistant Rickets (TOM p919-921)", "Feature|Deficiency|Resistant", "Cause|Diet, sun|X-linked; phosphate lost by kidney", "Starts|Infancy|When about to walk", "Mouth|Hypoplasia|Abscess of sound teeth", "Ordinary vitamin D|Cures|Not enough"),
        _cmp("Rachitic Rosary versus Harrison's Groove (TOM p919-920)", "Sign|Cause", "Rosary|Overgrown cartilage or osteoid", "Groove|Pull of the diaphragm"),
    ], "Child with square head, beaded ribs, groove and bowed legs, and a molar with a huge pulp hanging in thin bone.", [
        "Basic fault?|Failure of endochondral calcification [TOM p919]", "First sign in the skull?|Craniotabes [TOM p919]", "What is craniotabes?|Thin skull bone that a finger can indent [TOM p919]", "What is the rachitic rosary?|Beads at the costochondral junctions [TOM p919]", "Cause of pigeon breast?|Respiratory muscles bend weak ribs inward [TOM p919]", "What is Harrison's groove?|A groove at the lower rib margin from the pull of the diaphragm [TOM p920]", "Earliest radiographic sign?|Wide, frayed epiphysis of long bones [TOM p920]", "Fracture type?|Greenstick [TOM p920]", "Lamina dura?|Thin or missing [DMR p706]", "Pulp of deciduous teeth?|Grossly enlarged [TOM p920]", "Before what age does it cause hypoplasia?|3 years [TOM p920]", "Treatment of tetany?|Intravenous calcium gluconate [TOM p920]", "Daily vitamin D in treatment?|1000 to 2000 IU with calcium [TOM p920]"]),

    _topic("vitamin_d_resistant_rickets", "Vitamin D Resistant Rickets (Familial Hypophosphatemia)", _LONG, [
        "X-linked dominant; kidney loses phosphate (TOM p920).",
        "Seen when the child is about to walk (TOM p920).",
        "Globular dentin, pulp horns to the enamel (TOM p920).",
        "Abscess and fistula of a sound-looking tooth (TOM p920).",
        "Phosphate with calcitriol; root canal treatment (TOM p921)."
    ], "Many gingival fistulas over caries-free teeth: ask for serum phosphate (TOM p920).", [
        _lq([("L", "Discuss etiology, clinical, oral and radiographic features and management of vitamin D resistant rickets."), ("S", "(a) Familial hypophosphatemia; (b) Dental changes in vitamin D resistant rickets."), ("B", "(1) Inheritance of familial hypophosphatemia; (2) Rachitic metaphysis.")],
            [("Vitamin D resistant rickets (DMR)", "This represents a group of inherited conditions that produce renal tubular disorders, resulting in excessive loss of phosphorus.", "DMR p707")]),
        _sec("2. Cause", """### Mechanism *(TOM p920; DMR p707)*
Also **refractory or hypophosphatemic rickets**.
1. **Proximal renal tubule** does not reabsorb phosphate: hypophosphatemia.
2. **X-linked dominant**, familial.
3. Less calcium and phosphate absorbed by the gut.

**Multiple myeloma** may cause hypophosphatemia by kidney damage *(DMR)*."""),
        _sec("3. Clinical Features", """### Body *(TOM p920; DMR p707-708)*
Child about to walk: slightly short, **bowed legs**, large epiphyses, skull changes. Bone pain, weakness, vertebral fracture, chiefly in adults. **Bony outgrowths** at muscle attachments and joints limit movement."""),
        _sec("4. Oral Manifestations", """### Teeth *(TOM p920)*
* **Dentin:** globular, hypocalcified, with clefts and tubular defects at the pulp horns; less dentin, wide canal, interglobular spaces.
* **Pulp horns** long, often reaching the dentinoenamel junction.
* **Infection without caries:** organisms enter by a tract at the junction or enamel surface; **periapical abscess and multiple gingival fistulas** in normal-looking teeth of both dentitions.
* **Cementum** abnormal."""),
        _sec("5. Radiographic Features", """### Jaws and Teeth *(TOM p920-921; DMR p708)*
* Child: as in rickets. Adult: deformity, fracture, **pseudofracture**.
* Jaw outline faint, trabeculae almost absent; no cortex round follicles.
* **Lamina dura** absent or poor. Thin enamel cap, **large pulp and canals**, thin dentin.
* Periapical and periodontal **abscesses spreading** through bone. DMR adds a view that lesions are primarily periodontal, from poor cementum. Severe: early loss of teeth."""),
        _sec("6. Diagnosis and Management", """### Biopsy *(TOM p921)*
Bone salt laid between rows of hypertrophic cartilage cells. **Rachitic metaphysis:** broad zone with tongues of cartilage toward the shaft, parted by capillaries.

### Treatment *(TOM p921; DMR p708)*
* **25-hydroxycholecalciferol** in low dose, better than ordinary vitamin D.
* **Phosphate many times a day with calcitriol** (printed calcitrol).
* DMR: vitamin D 15,000 to 50,000 IU/day with oral phosphate.
* **Endodontic therapy** for periapical disease."""),
        _sec("7. Viva Pearls & Must-Draw", """* **The horn touches the enamel, the germ finds the crack** *(TOM p920)*."""),
    ], [
        _cmp("Resistant Rickets versus Dentinogenesis Imperfecta (TOM p920; second extra)", "Feature|Resistant rickets|Dentinogenesis imperfecta", "Pulp|Very large|Obliterated", "Bone|Bowed legs|Normal in type II"),
        _cmp("Two Views of the Apical Lesion (DMR p708)", "View|Reason", "Pulpal|Large horns, defective dentin and enamel", "Periodontal|Defective cementum"),
    ], "Molar with pulp horns reaching the enamel, a fine crack, and an abscess with a gingival fistula; kidney leaking phosphate.", [
        "Inheritance?|X-linked dominant [TOM p920]", "Where is phosphate lost?|Proximal renal tubule [DMR p707]", "When is it noticed?|When the child is about to walk [TOM p920]", "How far do pulp horns reach?|To the dentinoenamel junction [TOM p920]", "Type of dentin?|Globular, hypocalcified with clefts [TOM p920]", "Why abscess without caries?|Organisms enter through defects in enamel and dentin [TOM p920]", "Lamina dura?|Absent or poorly defined [TOM p920]", "Cementum?|Abnormal [TOM p920]", "Name the zone seen in biopsy?|Rachitic metaphysis [TOM p921]", "Medical treatment?|Phosphate with calcitriol [TOM p921]", "Dental treatment?|Endodontic therapy [TOM p921]", "Tumor that may cause hypophosphatemia?|Multiple myeloma [DMR p707]", "Vitamin D dose in DMR?|15,000 to 50,000 IU a day [DMR p708]"]),

    _topic("osteomalacia", "Osteomalacia (Adult Rickets)", _LONG, [
        "Flat bones and shafts of long bones (TOM p921).",
        "Postmenopausal women, low calcium, little sun (TOM p921).",
        "Bone pain, weakness, waddling or penguin gait (TOM p921).",
        "Looser's zone: pseudofracture (TOM p921).",
        "Alkaline phosphatase three times normal or more (TOM p921)."
    ], "Ribbon-like lucent line at right angles to the cortex with bone pain: Looser's zone (TOM p921).", [
        _lq([("S", "(a) Osteomalacia; (b) Looser's zone; (c) Osteomalacia and hyperparathyroidism."), ("L", "Discuss clinical, radiographic and laboratory features and management of osteomalacia."), ("B", "(1) Pseudofracture; (2) Penguin gait.")],
            [("Pseudofracture", "A poorly calcified ribbon-like zone extending into bone at approximately right angles to the periosteal margin.", "TOM p921")]),
        _sec("2. Clinical and Oral Features", """### Body *(TOM p921; DMR p706)*
* Adults; **pelvic deformity** in females. Remodeling without calcium: bone softens and bends.
* **Bone pain, muscle weakness**, fractures, greenstick fractures, tetany, **waddling or penguin gait**.

### Mouth *(TOM p921; DMR p706)*
**Severe periodontitis** in some; tooth defects rare."""),
        _sec("3. Radiographic Features", """### Bone *(TOM p921; DMR p706-707)*
* **Looser's zone:** fracture without displacement; callus and osteoid form but no calcium comes, so it stays visible. Ribs, pelvis, weight-bearing bones; rarely mandible *(DMR)*; near the **angle** *(TOM)*.
* Cortex thin. Often no jaw change; panoramic view lucent; trabeculae **sparse, coarse**.
* **Lamina dura** thin or absent when long and severe. **Teeth normal:** formed before the disease.

**Differential** *(DMR p707)*: hyperparathyroidism, rheumatoid arthritis, muscle strain."""),
        _sec("4. Laboratory and Management", """### Serum *(TOM p921)*
**Alkaline phosphatase three or more times normal**; phosphorus low; calcium low side.

### Treatment *(TOM p921; DMR p707)*
Vitamin D and calcium. In malabsorption: **40,000 to 100,000 IU vitamin D with 15 to 20 g calcium lactate** a day; watch for excess vitamin D."""),
        _sec("5. Viva Pearls & Must-Draw", """* **The callus waits for calcium that never comes** *(TOM p921)*."""),
    ], [
        _cmp("Osteomalacia versus Osteoporosis (TOM p921; osteoporosis extra)", "Feature|Osteomalacia|Osteoporosis", "Matrix|Normal, not mineralized|Reduced", "Alkaline phosphatase|High|Normal"),
        _cmp("Osteomalacia versus Hyperparathyroidism (TOM p865, p921)", "Feature|Osteomalacia|Primary hyperparathyroidism", "Calcium|Low|High", "Phosphorus|Low|Low", "Sign|Looser's zone|Subperiosteal erosion"),
    ], "Femur and pelvis with ribbon-like lucent Looser's zones, a figure with a waddling gait, and bars: alkaline phosphatase up, phosphorus down.", [
        "Other name?|Adult rickets [TOM p921]", "Who is most affected?|Postmenopausal women [TOM p921]", "Which bones?|Flat bones and diaphyses of long bones [TOM p921]", "Gait?|Waddling or penguin gait [TOM p921]", "What is Looser's zone?|A pseudofracture seen as a ribbon-like uncalcified band [TOM p921]", "Why does the fracture stay visible?|No calcium to mineralize the osteoid [TOM p921]", "Where in the jaw?|Near the angle of the mandible [TOM p921]", "Alkaline phosphatase?|Three or more times normal [TOM p921]", "Serum phosphorus?|Low [TOM p921]", "Are teeth affected?|No, they are already formed [DMR p707]", "Oral finding?|Severe periodontitis in some cases [TOM p921]", "Chief differential diagnosis?|Hyperparathyroidism [DMR p707]", "Vitamin D dose in malabsorption?|40,000 to 100,000 IU a day [TOM p921]"]),

    _topic("vitamin_e", "Vitamin E (Tocopherol)", _SHORT, [
        "Tocos, childbirth; pheros, to bear (TOM p921).",
        "Anti-aging factor; vegetable oils, wheat germ (TOM p921).",
        "Men 15 mg, women 12 mg (TOM p922).",
        "Lack: abortion, sterility, muscle atrophy (TOM p922).",
        "Enamel change in deficient rats (TOM p922)."
    ], "The oral changes are from rats; do not claim them in man (TOM p922).", [
        _lq([("S", "(a) Vitamin E."), ("B", "(1) Meaning of tocopherol; (2) Richest source of vitamin E.")]),
        _sec("2. Nature and Requirement", """### Facts *(TOM p921-922)*
* Yellow oil; alpha, beta, gamma, lambda (as printed) forms. Stands heat above 100 C; destroyed by ultraviolet light.
* Absorbed with fat through lymph; **one third** leaves in bile, rest in urine.
* **Sources:** cold pressed wheat germ, sunflower, safflower, soya oil; sprouted seeds, whole wheat; little in meat and egg.
* **Daily:** men 15 mg, women 12, children 8.3, infants 4 to 5."""),
        _sec("3. Functions", """### Five *(TOM p922)*
Reproduction, all three layers of the embryo; dilates capillaries, prevents and dissolves clots; cofactor in **electron transport**; less scar; stores creatinine in muscle, prevents liver necrosis, protects **vitamin A**."""),
        _sec("4. Deficiency and Management", """### Signs *(TOM p922)*
* Abortion; atrophy of spermatogenic tissue, permanent **sterility**.
* **Muscle** fibers replaced by connective tissue; heart necrosis and fibrosis.
* Capillary degeneration: heart and lung disease, pulmonary embolism, stroke.
* **Mouth:** loss of pigment, atrophic change of enamel in **rats**.

**Dose:** 100 to 400 mg daily."""),
        _sec("5. Viva Pearls & Must-Draw", """* **E bears the child and guards vitamin A** *(TOM p921-922)*."""),
    ], [
        _cmp("Vitamin E versus K (TOM p921-922)", "Feature|E|K", "Blood|Prevents clots|Helps clotting", "Source|Oils|Green leaves"),
        _cmp("Heat versus Light (TOM p921)", "Agent|Effect on vitamin E", "Heat above 100 C|None", "Ultraviolet light|Destroyed"),
    ], "Oil drop from wheat germ with four arrows: embryo, muscle, capillary, vitamin A shield.", [
        "Meaning of tocos?|Childbirth [TOM p921]", "Popular name?|Anti-aging factor [TOM p921]", "Richest source?|Cold pressed vegetable oils such as wheat germ [TOM p921]", "Need in men?|15 mg daily [TOM p922]", "Need in women?|12 mg daily [TOM p922]", "What destroys it?|Ultraviolet light [TOM p921]", "Effect of lack in males?|Permanent sterility [TOM p922]", "Effect of lack in pregnancy?|Abortion [TOM p922]", "Muscle change?|Atrophy with connective tissue replacement [TOM p922]", "Which vitamin does it protect?|Vitamin A [TOM p922]", "Oral change and in whom?|Enamel atrophy and loss of pigment in rats [TOM p922]", "Dose?|100 to 400 mg daily [TOM p922]"]),

    _topic("vitamin_k", "Vitamin K (Phylloquinone)", _SHORT, [
        "Anti-hemorrhagic vitamin (TOM p922).",
        "K1 from plants, K2 from gut bacteria (TOM p922).",
        "Liver makes factors II, V, VII, IX, X, as printed (TOM p922).",
        "Lack: long clotting time, gingival bleeding (TOM p922).",
        "10 to 20 mg daily (TOM p923)."
    ], "Gums bleed after a long antibiotic course: gut bacteria that make K2 may be gone (antibiotic link extra; TOM p922).", [
        _lq([("S", "(a) Vitamin K; (b) Bleeding in vitamin K deficiency."), ("B", "(1) Vitamin K dependent factors; (2) K1 and K2.")]),
        _sec("2. Nature and Requirement", """### Facts *(TOM p922)*
* Needed for **prothrombin**. Stands light, heat, air; destroyed by strong acid, alkali and oxidizing agents.
* **K1** in plants; **K2** by most intestinal bacteria.
* **Daily (printed mg; micrograms meant, extra):** adults 70 to 140, children 35 to 75.
* **Sources:** kale, turnip greens, spinach, broccoli, cabbage, lettuce, asparagus, watercress."""),
        _sec("3. Function and Deficiency", """### Function *(TOM p922)*
Liver synthesis of factors **II, V, VII, IX, X** (factor V is not vitamin K dependent, extra). Stops bleeding only when prothrombin is short. Cofactor in oxidative phosphorylation.

### Deficiency *(TOM p922)*
**Long clotting time**, profuse bleeding, nasal bleeding. **Mouth: gingival bleeding.**

**Dose:** 10 to 20 mg daily *(TOM p923)*."""),
        _sec("4. Viva Pearls & Must-Draw", """* **K for koagulation: II, VII, IX, X** (rhyme extra; factors *(TOM p922)*)."""),
    ], [
        _cmp("K1 versus K2 (TOM p922)", "Form|Origin", "K1|Plants", "K2|Intestinal bacteria"),
        _cmp("Vitamin K versus C Bleeding (TOM p916, p922)", "Vitamin|Why it bleeds", "K|Clotting factors lacking", "C|Weak vessels"),
    ], "Green leaf (K1) and gut bacteria (K2) feeding the liver, which sends out factors II, VII, IX and X; bleeding gingiva below.", [
        "Popular name?|Anti-hemorrhagic vitamin [TOM p922]", "Source of K1?|Plants [TOM p922]", "Source of K2?|Intestinal bacteria [TOM p922]", "Where are the factors made?|Liver [TOM p922]", "Factors that need it?|II, V, VII, IX and X as printed [TOM p922]", "Clotting time in deficiency?|Prolonged [TOM p922]", "Oral sign?|Gingival bleeding [TOM p922]", "Other bleeding?|Nasal bleeding [TOM p922]", "What destroys it?|Strong acid, alkali and oxidizing agents [TOM p922]", "Dose?|10 to 20 mg daily [TOM p923]", "Good food source?|Green leaves such as spinach and kale [TOM p922]", "Which drug poisoning does it treat?|Coumarin overdose [TOM p906]"]),
]
