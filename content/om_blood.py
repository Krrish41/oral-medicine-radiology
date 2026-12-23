# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 34 (Blood Disorders, PDF p877-907) with DMR Reference Chapter 29, blood part (PDF p709-715).
Every fact carries its PDF page. Misprints and places where a chapter disagrees with itself are kept and marked.

Topics
 1. Blood: Composition, Plasma Proteins and Basic Facts
 2. Red Blood Cells and Hemoglobin
 3. White Blood Cells and Platelets
 4. Blood Coagulation, Clotting Factors and Blood Groups
 5. Anemia: Definition, Symptoms and Classifications
 6. Posthemorrhagic Anemia
 7. Iron Deficiency Anemia
 8. Plummer-Vinson Syndrome
 9. Erythroblastosis Fetalis (Hemolytic Disease of the Newborn)
10. Sickle Cell Anemia: Pathogenesis, Clinical and Oral Features
11. Sickle Cell Anemia: Radiographic Features, Management and Dental Considerations
12. Thalassemia: Types, Clinical and Oral Features
13. Thalassemia: Radiographic Features, Diagnosis and Management
14. Erythropoietic Porphyria
15. Megaloblastic Anemia
16. Pernicious Anemia
17. Aplastic Anemia
18. Fanconi's Anemia
19. Uncommon Anemias, Hereditary Spherocytosis and Enzyme Deficiencies
20. Dental Considerations in Anemia
21. Polycythemia
22. White Cell Disorders: Classification and Raised Counts
23. Agranulocytosis and Neutropenia
24. Cyclic Neutropenia
25. Chronic Idiopathic Neutropenia and Other Variants
26. Lazy Leukocyte Syndrome and Chediak-Higashi Syndrome
27. Platelet Disorders and Thrombocytopenic Purpura
28. Von Willebrand Disease
29. Wiskott-Aldrich Syndrome and Familial Thrombasthenia (Glanzmann's Disease)
30. Onyalai and Thrombocytosis
31. Hemophilia A and B
32. Dental Management of Hemophilia
33. Parahemophilia (Factor V Deficiency) and Hypofibrinogenemia
34. Macroglobulinemia of Waldenstrom
35. Hereditary Hemorrhagic Telangiectasia (Osler-Rendu-Weber Syndrome)
36. Rare Hemorrhagic Disorders, DIC and Anticoagulant Bleeding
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
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p907, Marked TB; Others Predicted)"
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
        "id": "om_m34_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl, "sections": sections,
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [

    _topic("blood_composition", "Blood: Composition, Plasma Proteins and Basic Facts", _SHORT, [
        "Plasma 55 percent, cells 45 percent (TOM p878).",
        "Serum is plasma without fibrinogen (TOM p878).",
        "Plasma proteins 6.5 to 7.5 percent, mostly albumin (TOM p878).",
        "Volume about 5 liters; specific gravity 1.052 to 1.063 (TOM p878).",
        "pH 7.36 to 7.45, average 7.4 (TOM p878)."
    ], "The dentist is often the first to meet a blood disorder, because the tongue shows it early (TOM p877).", [
        _lq([("S", "(a) Composition of blood; (b) Functions of plasma proteins; (c) Plasma and serum."), ("B", "(1) Hemocytes; (2) pH of blood; (3) Specific gravity of blood.")]),
        _sec("2. Composition", """### What Blood Is *(TOM p877-878)*
* Bright red (arterial) to dark red (venous) liquid of variable composition. **Plasma** holds erythrocytes, leukocytes and thrombocytes, together called **hemocytes**.
* **Serum:** amber liquid left after clotting. It differs from plasma only by the loss of **fibrinogen**.
* Blood keeps the oral mucosa healthy, above all that of the **tongue**.

| Part | Amount |
| :--- | :--- |
| **Plasma; cells** | 55 percent; 45 percent |
| **Water** | 91 to 92 percent |
| **Minerals** (sodium, potassium, calcium, magnesium, phosphorus, iron, copper) | 0.9 percent |
| **Albumin, globulin, fibrinogen** | 7.5 percent |
| **Others** | Urea, uric acid, carbohydrate, fat; amylase, protease, lipase |

Yellow color of plasma: **bilirubin and carotene**."""),
        _sec("3. Plasma Proteins", """### Amounts *(TOM p878)*
Total 6.5 to 7.5 percent, average 7.

| Protein | Percent |
| :--- | :--- |
| **Albumin** | 4.7 to 5.7 |
| **Globulin** | 1.8 to 2.5 |
| **Fibrinogen** | 0.2 to 0.4 |
| **Prothrombin** | 0.1 |

### Functions *(TOM p878)*
1. Blood **clotting**. 2. **Antibodies** (globulins). 3. **Transport** of hormones and enzymes. 4. Colloidal **osmotic pressure**; ESR. 5. **Buffer** and protein reservoir. 6. **Trephones:** made by leukocytes from plasma protein to nourish tissue cells."""),
        _sec("4. Facts and Figures", """### Numbers *(TOM p878)*

| Item | Value |
| :--- | :--- |
| **Volume** | About 5 liters, or 90 mL per kg |
| **Specific gravity** | 1.052 to 1.063; depends on the ratio of plasma to red cells |
| **Viscosity** | Water 1, plasma 1.8, blood 4.7 |
| **pH** | 7.36 to 7.45; average 7.4 |"""),
        _sec("5. Viva Pearls & Must-Draw", """* **Plasma minus fibrinogen is serum** *(TOM p878)*."""),
    ], [
        _cmp("Plasma versus Serum (TOM p878)", "Feature|Plasma|Serum", "Fibrinogen|Present|Absent", "Obtained|Before clotting|After clotting"),
        _cmp("Albumin versus Globulin (TOM p878)", "Protein|Percent|Special role", "Albumin|4.7 to 5.7|Osmotic pressure (role by name is extra)", "Globulin|1.8 to 2.5|Antibodies"),
    ], "Test tube with 55 percent plasma above 45 percent cells, and a bar of the four plasma proteins.", [
        "Share of plasma in blood?|55 percent [TOM p878]", "How does serum differ from plasma?|It lacks fibrinogen [TOM p878]", "What are hemocytes?|Red cells, white cells and platelets together [TOM p878]", "Why is plasma yellow?|Bilirubin and carotene [TOM p878]", "Total plasma protein?|6.5 to 7.5 percent [TOM p878]", "Percentage of albumin?|4.7 to 5.7 [TOM p878]", "What are trephones?|Substances made by leukocytes from plasma proteins to nourish tissue [TOM p878]", "Blood volume?|About 5 liters [TOM p878]", "Specific gravity?|1.052 to 1.063 [TOM p878]", "Average pH?|7.4 [TOM p878]", "Relative viscosity of blood?|4.7 [TOM p878]", "Chemical nature of antibodies?|Globulin [TOM p878]"]),

    _topic("rbc_hemoglobin", "Red Blood Cells and Hemoglobin", _LONG, [
        "Biconcave disc, 6.9 to 7.4 microns, life 120 days (TOM p878).",
        "Male 5 to 5.4, female 4.5 to 4.8 million per cubic mm (TOM p878).",
        "Made in marrow after birth; liver, spleen, nodes before (TOM p878).",
        "Erythropoietin from the kidney; B12 and folic acid (TOM p878).",
        "Hemoglobin: two pairs of chains with heme (TOM p878-879)."
    ], "A red cell cannot repair itself: no mitochondria, no ribosomes, so it wears out in 120 days (TOM p878).", [
        _lq([("L", "Describe the red blood cell and the factors that control erythropoiesis."), ("S", "(a) Functions of hemoglobin; (b) Factors controlling erythropoiesis; (c) Variations in red cell count."), ("B", "(1) Life span of RBC; (2) Erythropoietin.")]),
        _sec("2. The Cell", """### Form *(TOM p878)*
* Described by **Leeuwenhoek, 1674**. No nucleolus, mitochondria or ribosomes: no new protein, no oxidative mechanism, no mitosis.
* **Biconcave disc**, 6.9 to 7.4 microns; changes shape in capillaries.
* Water 65 percent, solids 35 percent, of which hemoglobin 33 and stroma 2.
* **Origin:** liver, spleen and lymph nodes in the embryo; only **bone marrow** after birth.

### Count per Cubic mm *(TOM p878)*

| Person | Million |
| :--- | :--- |
| **Male** | 5 to 5.4 |
| **Female** | 4.5 to 4.8 |
| **Infant** | 6 to 7 |
| **Fetus** | 7 to 8 |

Lowest in sleep, highest in the evening. Raised by exercise, altitude, heat, adrenaline, excitement.

**Life:** about **120 days**. Old cells turn flask-shaped and brittle, break, and are taken by reticuloendothelial cells; hemoglobin splits into heme and protein."""),
        _sec("3. Control of Erythropoiesis", """### Six Factors *(TOM p878)*

| Factor | Why |
| :--- | :--- |
| **Diet** | First-class protein gives amino acids for globin |
| **Tissue oxygen** | Low oxygen raises output: anemia, altitude, long cardiac failure, lung disease |
| **Erythropoietin** | Hormone formed in the **kidney** |
| **Vitamins** | **B12** for DNA; **folic acid** for pre-erythroblast to early normoblast; also C and B6 |
| **Metals** | Iron; copper, magnesium and cobalt as catalysts; calcium spares iron |
| **Bile salts** | Absorption of metals |"""),
        _sec("4. Functions", """### Red Cell *(TOM p878)*
Oxygen and carbon dioxide carriage, acid-base balance, viscosity, source of pigments.

### Hemoglobin *(TOM p878-879)*
* Red conjugated protein, roughly spherical: **two pairs of polypeptide chains (globin)** plus **heme**, iron with protoporphyrin.
* **Oxygen:** oxyhemoglobin holds it loosely; CO, CO2 and H2S displace it and bind more firmly.
* **Carbon dioxide:** carbamino compound.
* **Buffer.** Source of pigments of bile, stool and urine."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Low oxygen speaks, the kidney listens, the marrow works** *(TOM p878)*."""),
    ], [
        _cmp("Before versus After Birth (TOM p878)", "Stage|Site of red cell formation", "Embryo|Liver, spleen, lymph nodes", "After birth|Bone marrow only"),
        _cmp("B12 versus Folic Acid (TOM p878)", "Vitamin|Role", "B12|DNA synthesis", "Folic acid|Pre-erythroblast to early normoblast"),
    ], "Biconcave cell in face and side view with diameter; hemoglobin with four chains and four heme groups; kidney to marrow arrow for erythropoietin.", [
        "Who first described red cells?|Leeuwenhoek in 1674 [TOM p878]", "Shape and size?|Biconcave disc of 6.9 to 7.4 microns [TOM p878]", "Life span?|About 120 days [TOM p878]", "Count in the adult male?|5 to 5.4 million per cubic mm [TOM p878]", "Count in the adult female?|4.5 to 4.8 million per cubic mm [TOM p878]", "Where is erythropoietin formed?|Kidney [TOM p878]", "Why is B12 needed?|For DNA synthesis [TOM p878]", "Role of copper and cobalt?|Catalysts for putting iron into hemoglobin [TOM p878]", "What is heme?|A complex of iron and protoporphyrin [TOM p879]", "How does hemoglobin carry carbon dioxide?|As a carbamino compound [TOM p879]", "Percentage of hemoglobin in the cell?|33 percent [TOM p878]", "When is the count highest?|In the evening [TOM p878]"]),

    _topic("wbc_platelets", "White Blood Cells and Platelets", _LONG, [
        "White cells 4000 to 11000 per cubic mm (TOM p879).",
        "Neutrophils 62 to 70, lymphocytes 25 to 30 percent (TOM p879).",
        "Highest in newborns and in labor (TOM p879).",
        "Platelets 250,000 to 450,000; 2.5 microns; no nucleus (TOM p879).",
        "Platelets release thromboplastin and 5-hydroxytryptamine (TOM p879)."
    ], "A white count of 17,000 in a woman in labor is physiologic (TOM p879).", [
        _lq([("S", "(a) Functions of leukocytes; (b) Functions of platelets; (c) Differential leukocyte count."), ("B", "(1) Granulocytes; (2) Normal platelet count; (3) Physiologic leukocytosis.")]),
        _sec("2. Leukocytes", """### Form and Number *(TOM p879)*
* Mobile units of defense, formed partly in **marrow** and partly in **lymph tissue**. Nucleated. The page says with hemoglobin; without is meant (extra).
* Rich in nucleoprotein, lipid, glycogen, cholesterol, ascorbic acid and proteolytic enzymes.
* Average 6000 to 8000, **range 4000 to 11000** per cubic mm. Life 2 to 4 days up to 12 to 15 days.

### Types *(TOM p879)*

| Group | Cell | Percent |
| :--- | :--- | :--- |
| **Granulocytes** | Neutrophil | 62 to 70 |
| | Eosinophil | 1 to 4 |
| | Basophil | 0 to 1 |
| **Agranulocytes** | Lymphocyte, small and large | 25 to 30 |
| | Monocyte | 5 to 10 |

### Physiologic Variation *(TOM p879)*
Lowest in the morning, highest in the evening. Raised by exercise, adrenaline, menstruation, pregnancy; **labor 17,000; newborn 20,000**."""),
        _sec("3. Functions of Leukocytes", """### Six *(TOM p879)*
1. **Phagocytosis:** neutrophils and monocytes. 2. **Defense:** part of serum globulin; fibroblasts. 3. **Trephones:** nutrition, growth, repair. 4. **Heparin** stops intravascular clotting. 5. **Antihistaminic.** 6. **Fibroblasts** from lymphocytes in inflammation."""),
        _sec("4. Platelets", """### Form and Function *(TOM p879)*
* Non-nucleated round or oval biconvex discs, **2.5 microns**, unit membrane. **250,000 to 450,000** per cubic mm; raised by exercise, altitude, hypoxia.
* **Hemostasis:** they break up and release **thromboplastin** (prothrombin to thrombin) and **5-hydroxytryptamine** (vasoconstriction).
* **Repair:** stick to damaged endothelium.
* **Clot retraction:** speed is proportional to platelet number."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Neutrophils eat, lymphocytes remember, platelets plug** (memory is extra; rest *(TOM p879)*)."""),
    ], [
        _cmp("Granulocytes versus Agranulocytes (TOM p879)", "Group|Members", "Granulocytes|Neutrophil, eosinophil, basophil", "Agranulocytes|Lymphocyte, monocyte"),
        _cmp("Two Platelet Products (TOM p879)", "Product|Effect", "Thromboplastin|Forms thrombin", "5-hydroxytryptamine|Constricts the vessel"),
    ], "Five white cells with their nuclei and percentages, and a platelet plug on a torn vessel.", [
        "Normal range of white cells?|4000 to 11000 per cubic mm [TOM p879]", "Commonest white cell?|Neutrophil, 62 to 70 percent [TOM p879]", "Percentage of lymphocytes?|25 to 30 [TOM p879]", "Percentage of monocytes?|5 to 10 [TOM p879]", "Count in a newborn?|About 20,000 per cubic mm [TOM p879]", "Count during labor?|17,000 per cubic mm [TOM p879]", "Which cells are phagocytic?|Neutrophils and monocytes [TOM p879]", "Why is heparin secreted?|To prevent intravascular clotting [TOM p879]", "Size of a platelet?|About 2.5 microns [TOM p879]", "Normal platelet count?|250,000 to 450,000 per cubic mm [TOM p879]", "Vasoconstrictor from platelets?|5-hydroxytryptamine [TOM p879]", "What sets the speed of clot retraction?|The number of platelets [TOM p879]"]),

    _topic("coagulation_blood_groups", "Blood Coagulation, Clotting Factors and Blood Groups", _LONG, [
        "Thirteen factors, I to XIII (TOM p879).",
        "Three steps: thromboplastin, thrombin, fibrin (TOM p880).",
        "Factor VII works in the extrinsic pathway (TOM p879).",
        "Factor VIII antihemophilic; IX Christmas (TOM p879).",
        "Groups A, B, AB, O; D antigen makes Rh positive (TOM p880)."
    ], "Factor XIII turns a soft clot into a firm one; without it bleeding comes a day later (TOM p879, p906).", [
        _lq([("L", "**[TB]** Enumerate clotting factors and discuss in detail hemophilia (factors here; hemophilia in its own topic)."), ("S", "(a) Mechanism of blood coagulation; (b) Blood groups; (c) Rh factor."), ("B", "(1) Factor IX; (2) Fibrin stabilizing factor; (3) Hageman factor.")], (), _BOOK),
        _sec("2. Clotting Factors", """### I to XIII *(TOM p879)*

| Factor | Name | Role |
| :--- | :--- | :--- |
| **I** | Fibrinogen | Becomes fibrin |
| **II** | Prothrombin | Becomes thrombin by thromboplastin |
| **III** | Thromboplastin | Prothrombin to thrombin |
| **IV** | Calcium | Forms intrinsic and extrinsic thromboplastin; prothrombin to thrombin |
| **V** | Labile factor, accelerator globulin, proaccelerin | Complete conversion of prothrombin |
| **VI** | Accelerin | Hypothetical activation product of proaccelerin |
| **VII** | Stable factor | With tissue thromboplastin activates X: **extrinsic** pathway |
| **VIII** | Antihemophilic factor or globulin, platelet cofactor | Intrinsic thromboplastin; prothrombin conversion |
| **IX** | **Christmas factor**, plasma thromboplastin component, platelet cofactor II | Intrinsic thromboplastin |
| **X** | Stuart factor | Like factor VIII |
| **XI** | Plasma thromboplastin antecedent | Activated by Hageman factor; leads to thrombin |
| **XII** | **Hageman**, surface factor | Activates XI |
| **XIII** | **Fibrin stabilizing factor** | With calcium makes soft fibrin solid |"""),
        _sec("3. Mechanism", """### Three Steps *(TOM p879-880)*
Coagulation: shed blood loses its fluidity in a few minutes and sets into a semisolid jelly.
1. **Thromboplastin release:** platelets break up on a rough, water-wettable surface; damaged tissue also releases it.
2. **Prothrombin to thrombin** by prothrombin activator.
3. **Fibrinogen to fibrin threads**, which trap cells and plasma. The page names thromboplastin as this enzyme; **thrombin** does it (extra)."""),
        _sec("4. Blood Groups", """### ABO and Rh *(TOM p880)*
* **A, B, AB, O** by the agglutinogen on red cells; O has none.
* **Rh antigens C, D, E.** D present: **Rh positive**. No D, only C and E: **Rh negative**."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Thromboplastin, thrombin, fibrin: three words for the whole answer** *(TOM p880)*."""),
    ], [
        _cmp("Factor VIII versus IX (TOM p879, p903)", "Factor|Name|Deficiency", "VIII|Antihemophilic factor|Hemophilia A", "IX|Christmas factor|Hemophilia B"),
        _cmp("Rh Positive versus Negative (TOM p880)", "Group|Antigen", "Positive|D", "Negative|No D; C and E"),
    ], "Three-step cascade: platelets and tissue to thromboplastin, prothrombin to thrombin, fibrinogen to fibrin net with red cells.", [
        "Factor I?|Fibrinogen [TOM p879]", "Factor II?|Prothrombin [TOM p879]", "Factor IV?|Calcium [TOM p879]", "Factor V?|Proaccelerin or labile factor [TOM p879]", "Which factor is only hypothetical?|Factor VI, accelerin [TOM p879]", "Factor VIII?|Antihemophilic factor [TOM p879]", "Factor IX?|Christmas factor [TOM p879]", "Factor XII?|Hageman factor [TOM p879]", "Factor XIII?|Fibrin stabilizing factor [TOM p879]", "Which factor belongs to the extrinsic pathway?|Factor VII [TOM p879]", "Three steps of clotting?|Release of thromboplastin, formation of thrombin, formation of the clot [TOM p880]", "Which antigen decides Rh status?|D [TOM p880]", "Group without agglutinogen?|O [TOM p880]"]),

    _topic("anemia_classification", "Anemia: Definition, Symptoms and Classifications", _LONG, [
        "Reduced red cells, hemoglobin and packed cell volume (TOM p880).",
        "Etiologic: loss, destruction, deficiency, poor production (TOM p881).",
        "Morphologic: macrocytic, normocytic, microcytic, hypochromic (TOM p881).",
        "Third: iron, megaloblastic, chronic disorders, hemoglobin (TOM p881).",
        "Symptoms depend on speed and compensation (TOM p880)."
    ], "Slow anemia is well borne; sudden anemia is not: ask how fast the tiredness came (TOM p880).", [
        _lq([("L", "**[TB]** Classify anemia and discuss clinical features, oral manifestations and management of megaloblastic anemia (classification here)."), ("S", "(a) Morphologic classification of anemia; (b) Factors that decide the symptoms of anemia."), ("B", "(1) Define anemia; (2) Causes of macrocytic anemia.")],
            [("Anemia", "It is an abnormal reduction in the number of circulating red blood cells, the quantity of hemoglobin and the volume of packed red cells in a given unit of blood.", "TOM p880")], _BOOK),
        _sec("2. What Decides the Symptoms", """### Factors *(TOM p880)*
1. Fall in **oxygen-carrying capacity**. 2. Change in **total blood volume**. 3. **Rate** at which both develop. 4. Capacity of the **cardiovascular and respiratory systems** to compensate. The page says five and lists these."""),
        _sec("3. Classification by Etiology", """### Table 34.1 *(TOM p881)*

| Group | Causes |
| :--- | :--- |
| **Loss of blood** | Acute, chronic posthemorrhagic |
| **Destruction, extracorpuscular** | Antibodies; infection such as malaria; splenic sequestration; lymphoma; drugs, chemicals, physical agents; trauma |
| **Destruction, intracorpuscular, hereditary** | Glycolysis defects; reduced glutathione defects; globin synthesis abnormal in quality or quantity; membrane defects; erythropoietic porphyria |
| **Destruction, intracorpuscular, acquired** | Paroxysmal nocturnal hemoglobinuria, lead poisoning |
| **Deficiency** | Iron; B12 and folic acid; pyridoxine-responsive; protein; ascorbic acid |
| **Erythroblast deficiency** | **Aplastic** (chemical or physical, hereditary, idiopathic); **pure red cell aplasia** (thymoma, chemicals, antibodies) |
| **Marrow infiltration** | Leukemia, multiple myeloma, carcinoma, sarcoma, myelofibrosis |
| **Endocrine** | Myxedema, Addison's disease, pituitary insufficiency, hyperthyroidism |
| **Other** | Chronic renal failure; chronic inflammation, infectious or not (granulomatous, collagen); cirrhosis |"""),
        _sec("4. Classification by Morphology", """### Table 34.2 *(TOM p881)*

| Type | MCV, MCH | MCHC | Causes |
| :--- | :--- | :--- | :--- |
| **Macrocytic** | Raised | Normal | Lack of maturing factors |
| **Normocytic** | Normal; only cell number falls | Normal | Hemorrhage, hemolysis, poor formation, dilution |
| **Simple microcytic** | Reduced | Reduced | Infection, inflammation |
| **Hypochromic microcytic** | Reduced | Reduced | **Iron deficiency** |"""),
        _sec("5. Third Classification", """### Table 34.3 *(TOM p881)*
* **Disturbed iron metabolism:** iron deficiency, sideroblastic.
* **Megaloblastic:** pernicious (B12), folic acid deficiency.
* **Chronic disorders:** chronic infection; inflammatory connective tissue disease; malignancy (chronic bleeding, myelophthisic); uremia; endocrine failure; liver disease.
* **Hemolytic:** extrinsic (splenomegaly, antibodies, trauma in the circulation, direct toxins); membrane (spur cell, paroxysmal nocturnal hemoglobinuria, spherocytosis, elliptocytosis); interior (Embden-Meyerhof pathway, hexose monophosphate shunt).
* **Hemoglobin:** sickle cell anemia, thalassemia.

### DMR Table 29.5, Red Cell Disorders *(DMR p709)*
* **Increase:** polycythemia vera, secondary, apparent polycythemia.
* **Decrease:** iron deficiency (Plummer-Vinson), pernicious, normocytic, aplastic, **hemolytic**.
* **Hemolytic, extracorpuscular:** infection and toxin, hypersplenism, Rh incompatibility, chronic liver disease, autoimmune disease, transfusion reaction.
* **Hemolytic, intracorpuscular:** spherocytosis, sickle cell; thalassemia; glucose-6-phosphate dehydrogenase, pyruvate kinase, folic acid and B12 deficiency."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Lost, broken, starved or not made** *(TOM p881)*."""),
    ], [
        _cmp("Cell Size and First Suspicion (TOM p881)", "Cell|Think of", "Macrocytic|B12 or folic acid", "Normocytic|Bleeding or hemolysis", "Microcytic|Iron"),
        _cmp("Extra versus Intracorpuscular (TOM p881)", "Fault|Example", "Outside the cell|Antibody, malaria", "Inside the cell|Sickle cell, porphyria"),
    ], "Four doors to anemia: a leak, broken cells, an empty plate, an idle marrow; below, small pale, normal and large cells.", [
        "Define anemia?|Abnormal reduction in red cells, hemoglobin and packed cell volume per unit of blood [TOM p880]", "Four etiologic groups?|Blood loss, destruction, deficiency and inadequate production [TOM p881]", "Which anemia is hypochromic microcytic?|Iron deficiency [TOM p881]", "Which anemia has high MCV and MCH?|Macrocytic [TOM p881]", "Cause of macrocytic anemia?|Lack of erythrocyte maturing factors [TOM p881]", "Morphology after hemorrhage?|Normocytic [TOM p881]", "An acquired intracorpuscular cause?|Paroxysmal nocturnal hemoglobinuria [TOM p881]", "Name two hemoglobin disorders?|Sickle cell anemia and thalassemia [TOM p881]", "Endocrine causes?|Myxedema, Addison's disease, pituitary insufficiency and hyperthyroidism [TOM p881]", "What is myelophthisic anemia due to?|Malignancy [TOM p881]", "Name an enzyme deficiency anemia?|Pyruvate kinase deficiency [DMR p709]", "What does the rate of onset affect?|The severity of symptoms [TOM p880]"]),

    _topic("posthemorrhagic_anemia", "Posthemorrhagic Anemia", _SHORT, [
        "Acute: large loss, iron stores adequate (TOM p881).",
        "Chronic: small long loss empties iron (TOM p881).",
        "500 to 1000 mL: usually no symptoms (TOM p881).",
        "Over 2000 mL: severe shock (TOM p882).",
        "Normocytic, normochromic; reticulocytes rise (TOM p882)."
    ], "Rapid thready pulse with cold clammy skin after an extraction: 1500 mL or more may be gone (TOM p882).", [
        _lq([("S", "(a) Posthemorrhagic anemia; (b) Signs by volume of blood loss."), ("B", "(1) Blood picture after acute hemorrhage; (2) Treatment of acute blood loss.")]),
        _sec("2. Types", """### Acute and Chronic *(TOM p881)*
* **Acute:** large loss in a short time; anemia although iron stores are adequate.
* **Chronic:** small loss over a long time; iron is depleted; findings as in iron deficiency anemia.
* Features depend on rate, amount, time elapsed, and site, external or internal."""),
        _sec("3. Clinical Features", """### By Volume *(TOM p881-882)*

| Loss | Effect |
| :--- | :--- |
| **500 to 1000 mL** | Mostly none; few have weakness, sweating |
| **1000 to 1500 mL, rapid** | Lightheadedness, hypotension |
| **1500 to 2000 mL** | Sweating, thirst, short breath, clouded or lost consciousness; rapid low-volume pulse; cold clammy skin; pressure falls |
| **Above 2000 to 2500 mL** | Severe shock |"""),
        _sec("4. Diagnosis and Management", """### Laboratory *(TOM p882)*
Plasma volume and red cell mass fall in proportion. **Normocytic, normochromic.** Erythropoietin gives marrow hyperplasia in **3 to 5 days**; reticulocytes rise; neutrophilia peaks at 2 to 5 hours.

### Treatment *(TOM p882)*
1. Find and **control bleeding**. 2. **Transfuse** in acute, unstable loss. 3. **Iron** when stable. 4. Intravenous saline, dextrin (as printed), albumin or plasma. 5. Iron-rich diet."""),
        _sec("5. Viva Pearls & Must-Draw", """* **At first the blood count lies: cells and plasma are lost together** *(TOM p882)*."""),
    ], [
        _cmp("Acute versus Chronic (TOM p881)", "Feature|Acute|Chronic", "Iron stores|Adequate|Empty", "Cells|Normocytic|Microcytic, as in iron deficiency"),
        _cmp("Two Volumes to Remember (TOM p881-882)", "Volume|Meaning", "1500 mL|Clear symptoms", "2000 mL|Shock"),
    ], "Four blood bags of 1000, 1500, 2000 and over 2000 mL with a face growing pale and the pulse growing fast.", [
        "Two types?|Acute and chronic [TOM p881]", "Iron stores in the acute type?|Adequate [TOM p881]", "Signs at 1000 to 1500 mL?|Lightheadedness and hypotension [TOM p882]", "Signs at 1500 to 2000 mL?|Sweating, thirst, breathlessness and clouded consciousness [TOM p882]", "What happens above 2000 mL?|Severe shock [TOM p882]", "Morphology?|Normocytic and normochromic [TOM p882]", "When does marrow hyperplasia appear?|Within 3 to 5 days [TOM p882]", "White cell change?|Neutrophilic leukocytosis [TOM p882]", "First step of treatment?|Identify and control the bleeding [TOM p882]", "When is blood transfused?|In acute loss with an unstable patient [TOM p882]", "What is given to a stable patient?|Iron [TOM p882]", "Pulse in severe loss?|Rapid and low in volume [TOM p882]"]),

    _topic("iron_deficiency_anemia", "Iron Deficiency Anemia", _LONG, [
        "Imbalance between iron intake and loss (TOM p882).",
        "Four stages: prelatent, latent, early, marked (TOM p882).",
        "Women in the fourth and fifth decades; koilonychia (TOM p882).",
        "Filiform papillae go first; smooth waxy tongue (TOM p882).",
        "Ferrous sulfate 300 mg three to four times a day, 6 months (TOM p883)."
    ], "Sore smooth tongue, cracked corners and spoon nails: ask for hemoglobin before giving an antifungal (TOM p882).", [
        _lq([("L", "Discuss etiology, clinical features, oral manifestations and management of iron deficiency anemia."), ("S", "(a) Stages of iron deficiency; (b) Tongue in anemia; (c) Sideroblastic anemia."), ("B", "(1) Koilonychia; (2) Ring sideroblast; (3) Dose of ferrous sulfate.")],
            [("Iron deficiency anemia", "Iron deficiency anemia is caused by imbalance between iron intake and loss or inadequate utilization.", "TOM p882")]),
        _sec("2. Causes and Stages", """### Causes *(TOM p882)*
* **Intake** low. **Malabsorption:** hypochlorhydria, diarrhea; gastrectomy (printed gastrotomy).
* **Need** raised: growing child, pregnancy.
* **Loss:** injury, epistaxis, peptic ulcer, menstrual and menopausal bleeding, childbirth.

### Stages *(TOM p882)*

| Stage | Stores | Serum iron | Hemoglobin |
| :--- | :--- | :--- | :--- |
| **Prelatent** | Depleted | Normal | Normal |
| **Latent** | Exhausted | Low | Normal |
| **Early anemia** | Exhausted | Low | Reduced |
| **Marked anemia** | Exhausted | Low | **Below 10 g/100 mL**; cells change shape |"""),
        _sec("3. Clinical Features", """### General *(TOM p882)*
* **Women, fourth and fifth decades.** Tired, headache, paresthesia, poor concentration.
* **Koilonychia:** brittle, flat, spoon-shaped nails. **Knuckle pigmentation.**
* Tingling, pins and needles.
* **Dysphagia** from pharyngeal thickening and webs.
* Liver and spleen may be palpable; gut bleeding and menorrhagia form a vicious circle.
* **Sideropenic (sideroblastic) anemia:** iron collects in mitochondria as granules round the nucleus: **ring sideroblast**. Hereditary, or acquired with rheumatoid arthritis, malignancy, pernicious anemia, myxedema."""),
        _sec("4. Oral Manifestations", """### In the Mouth *(TOM p882)*
* **Pallor** of mucosa and gingiva; generalized **atrophy**.
* **Tongue:** red, sore, burning. **Filiform papillae of the anterior two thirds go first**, then fungiform: smooth, waxy, glistening.
* **Angular cheilitis**; linear ulcers beyond the mucocutaneous junction, painful or bleeding.
* Recurrent **aphthae**, **candidiasis**, slow healing, sometimes gingival enlargement."""),
        _sec("5. Diagnosis and Management", """### Laboratory *(TOM p882-883)*
**Microcytic, hypochromic.** Hemoglobin down to 4 g/100 mL; red count normal or slightly low; **MCV, MCH, MCHC all reduced**.

### Treatment *(TOM p883)*
* First find the **cause**.
* **Oral iron:** ferrous fumarate or sulfate **300 mg three to four times a day for 6 months**.
* **Parenteral:** iron sorbitol **1.5 mg per kg** daily if it cannot be taken or absorbed by mouth."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Stores first, serum next, hemoglobin last** *(TOM p882)*."""),
    ], [
        _cmp("Iron Deficiency versus Megaloblastic (TOM p882-883, p889-890)", "Feature|Iron|B12 or folate", "Cell|Small, pale|Large", "Tongue|Pale or red, waxy|Fiery red", "Nails|Spoon|Not listed"),
        _cmp("Prelatent versus Latent (TOM p882)", "Stage|Serum iron", "Prelatent|Normal", "Latent|Low"),
    ], "Tongue half normal and half bald, spoon nail in side view, cracked lip corner, and small pale red cells beside a normal one.", [
        "Four stages?|Prelatent, latent, early anemia and marked anemia [TOM p882]", "Serum iron in the latent stage?|Reduced [TOM p882]", "Hemoglobin in marked anemia?|Below 10 g per 100 mL [TOM p882]", "What is koilonychia?|Spoon-shaped nails [TOM p882]", "Which papillae atrophy first?|Filiform papillae of the anterior two thirds [TOM p882]", "Blood picture?|Microcytic hypochromic [TOM p882]", "What is a ring sideroblast?|A cell with iron granules in a ring round the nucleus [TOM p882]", "Dose of ferrous sulfate?|300 mg three to four times a day for 6 months [TOM p883]", "Parenteral dose?|Iron sorbitol 1.5 mg per kg daily [TOM p883]", "Why dysphagia?|Mucosal thickening and webs in the pharynx [TOM p882]", "Age and sex?|Women in the fourth and fifth decades [TOM p882]", "Change over the knuckles?|Pigmentation [TOM p882]"]),

    _topic("plummer_vinson", "Plummer-Vinson Syndrome", _SHORT, [
        "Paterson-Brown-Kelly syndrome (TOM p883).",
        "Dysphagia, iron deficiency anemia, koilonychia, glossitis (TOM p883).",
        "Middle-aged women (TOM p883).",
        "Webs in the esophagus (TOM p883).",
        "Iron; dilatation or laser for webs (TOM p883)."
    ], "A woman whose food sticks in the throat and whose denture no longer holds: look at her nails (TOM p883).", [
        _lq([("S", "(a) Plummer-Vinson syndrome; (b) Dysphagia with glossitis."), ("B", "(1) Other name of Plummer-Vinson syndrome; (2) Treatment of esophageal web.")],
            [("Plummer-Vinson syndrome", "It is characterized by dysphagia, iron deficiency anemia, dystrophy of nails (koilonychia)", "TOM p883")]),
        _sec("2. Clinical and Oral Features", """### Picture *(TOM p883)*
* Exclusively **middle-aged women**; asthenic look.
* **Dysphagia** from esophageal webs: spasm in the throat, food sticking.
* **Mouth:** narrow; thin vermilion; **angular cheilosis**; pale painful mucosa, dry mouth; cannot retain dentures.
* **Tongue:** smooth, red, sore, fissured, sometimes large.
* Atrophy of mouth, pharynx, upper esophagus and vulva. Spoon-shaped nails."""),
        _sec("3. Diagnosis and Management", """### Tests *(TOM p883)*
As in iron deficiency anemia. **Biopsy:** atrophic epithelium, lamina propria and muscle.

### Treatment *(TOM p883)*
* **Iron**, which also improves mild dysphagia. Diet change if mild.
* Long dysphagia: **esophageal dilatation**; web broken by endoscope, **Nd:YAG laser** or needle-knife electroincision.

It is known as a precancerous condition (extra; not in this section)."""),
        _sec("4. Viva Pearls & Must-Draw", """* **Web, weak blood, spoon nail, sore tongue** *(TOM p883)*."""),
    ], [
        _cmp("Plummer-Vinson versus Iron Deficiency Alone (TOM p882-883)", "Feature|Syndrome|Anemia alone", "Dysphagia|Part of the definition|In some", "Patient|Middle-aged woman|Mostly women"),
        _cmp("Mild versus Severe Dysphagia (TOM p883)", "Degree|Treatment", "Mild|Iron and diet", "Severe|Dilatation, laser, electroincision"),
    ], "Esophagus cut open with a shelf-like web holding food, beside a spoon nail and a smooth fissured tongue.", [
        "Another name?|Paterson-Brown-Kelly syndrome [TOM p883]", "Four features?|Dysphagia, iron deficiency anemia, koilonychia and glossitis [TOM p883]", "Who is affected?|Middle-aged women [TOM p883]", "Cause of dysphagia?|Webs in the esophagus [TOM p883]", "Lip corners?|Angular cheilosis [TOM p883]", "Tongue?|Smooth, red, sore and fissured [TOM p883]", "Why are dentures a problem?|They cannot be retained [TOM p883]", "Biopsy?|Atrophic epithelium, lamina propria and muscle [TOM p883]", "First treatment?|Iron supplements [TOM p883]", "Treatment of severe dysphagia?|Esophageal dilatation [TOM p883]", "Which laser is used?|Nd:YAG [TOM p883]", "Which genital site shows atrophy?|Vulva [TOM p883]"]),

    _topic("erythroblastosis_fetalis", "Erythroblastosis Fetalis (Hemolytic Disease of the Newborn)", _LONG, [
        "Isoimmune hemolysis from Rh incompatibility (TOM p884).",
        "Rh-negative mother, Rh-positive fetus; antigen D (TOM p884).",
        "Kernicterus, jaundice, hydrops (TOM p884).",
        "Green, brown or blue teeth; Rh hump (TOM p884).",
        "Rh antiglobulin prevents sensitization (TOM p884)."
    ], "Green-blue teeth with a ring defect on the crown: ask about jaundice at birth (TOM p884).", [
        _lq([("L", "Discuss pathogenesis, clinical and oral features and management of erythroblastosis fetalis."), ("S", "(a) Rh hump; (b) Rh incompatibility; (c) Intrinsic staining in erythroblastosis fetalis."), ("B", "(1) Kernicterus; (2) Strongest Rh antigen.")],
            [("Erythroblastosis fetalis (DMR)", "Congenital hemolytic anemia results due to Rh incompatibility which results in destruction of fetal blood brought about by the reaction between maternal and fetal blood factors.", "DMR p710"), ("Rh hump", "There is ring like defect called as ‘Rh hump’.", "TOM p884")]),
        _sec("2. Pathogenesis", """### Steps *(TOM p884)*
Rh factor: Landsteiner and Wiener, **1940**, from the Rhesus monkey. Also printed hereditary disease of newborn (HDN).
1. Fetus inherits **Rh-positive** antigen from the father; mother is Rh negative.
2. Antigen crosses the placenta and **immunizes the mother**.
3. Her **antibodies** cross back and destroy fetal red cells.
4. Of C, D and E, **D is the strongest** and responsible."""),
        _sec("3. Clinical Features", """### Infant *(TOM p884; DMR p710)*
* Some **stillborn**. Pallor, jaundice, medullary and extramedullary erythropoiesis, edema: **fetal hydrops**.
* **Kernicterus:** apathy, poor feeding; later mental retardation, irritability, cranial nerve palsy."""),
        _sec("4. Oral and Radiographic Features", """### Teeth *(TOM p884)*
* Blood pigment in enamel and dentin: **green, brown or blue**, in parts formed when jaundice was at its height.
* **Enamel hypoplasia:** incisal edges of anterior teeth, middle of deciduous cuspid and first molar crown. Ring defect: **Rh hump**.

### Bones *(TOM p884; DMR p710)*
Transverse dense and lucent lines at the ends of some long bones; thick cranial bone, maxilla and mandible from wide **diploe**; **radiating spicules**."""),
        _sec("5. Diagnosis and Management", """### Laboratory *(TOM p884)*
Red count from under 1,000,000 to near normal; **icterus index up to 100 units**; many immature red cells.

### Treatment *(TOM p884-885)*
* **Before birth:** **300 mg (as printed; micrograms, extra) Rh antiglobulin** after amniocentesis; plasmapheresis of the mother; intravenous transfusion of the fetus.
* **After birth:** fresh packed red cells.
* **Splenectomy:** lasting improvement; then penicillin V 250 mg 12 hourly.
* **Crisis:** transfusion; folic acid 5 mg.
* **Vaccines:** pneumococcus, *Haemophilus influenzae*."""),
        _sec("6. Viva Pearls & Must-Draw", """* **The stain marks the days of jaundice** *(TOM p884)*."""),
    ], [
        _cmp("Rh Stain versus Porphyria Stain (TOM p884, p889)", "Feature|Erythroblastosis|Porphyria", "Color|Green, brown, blue|Red, brown", "Pigment|Blood pigment|Porphyrin; fluoresces", "Dentition|Forming at birth|Both dentitions"),
        _cmp("Before versus After Birth (TOM p884)", "Time|Treatment", "Before|Rh antiglobulin, plasmapheresis, fetal transfusion", "After|Packed red cells"),
    ], "Rh-negative mother and Rh-positive fetus with D antigen going over and antibody coming back; tooth with green crown and ring defect.", [
        "What type of anemia is it?|Isoimmune hemolytic [TOM p884]", "Which antigen is responsible?|D [TOM p884]", "Who discovered the Rh factor?|Landsteiner and Wiener in 1940 [TOM p884]", "Rh status of mother and fetus?|Mother negative, fetus positive [TOM p884]", "What is kernicterus shown by?|Apathy, poor feeding, later retardation and nerve palsy [TOM p884]", "Color of the teeth?|Green, brown or blue [TOM p884]", "What is the Rh hump?|A ring-like enamel defect on the crown [TOM p884]", "Where is hypoplasia seen?|Incisal edges of anterior teeth and middle of the deciduous cuspid and first molar crown [TOM p884]", "Highest icterus index?|100 units [TOM p884]", "How is sensitization prevented?|Rh antiglobulin [TOM p884]", "Vaccines after splenectomy?|Pneumococcus and Haemophilus influenzae [TOM p885]", "Skull change?|Thick vault from wide diploe [TOM p884]"]),

    _topic("sickle_cell_features", "Sickle Cell Anemia: Pathogenesis, Clinical and Oral Features", _LONG, [
        "Valine replaces glutamine (glutamic acid) at position 6 (TOM p885; DMR p710).",
        "Deoxygenated HbS forms tactoids and sickles the cell (TOM p885).",
        "Homozygous disease; heterozygous trait (TOM p885).",
        "Crisis: hypoxia, infection, cold, dehydration (TOM p885).",
        "Mental nerve paresthesia, osteomyelitis, bimaxillary prognathism (TOM p886)."
    ], "Numb lip in a sickle cell patient may be an infarct, not a tumor or a block injury (TOM p886).", [
        _lq([("L", "Discuss sickle cell anemia: pathogenesis, clinical, oral and radiographic features and dental considerations."), ("S", "(a) Sickle cell crisis; (b) Sickle cell trait; (c) Oral manifestations of sickle cell anemia."), ("B", "(1) Tactoids; (2) Acute chest syndrome.")],
            [("Sickle cell anemia", "It is chronic hemolytic blood disorder characterized by abnormal hemoglobin (deoxygenated hemoglobin) which under low oxygen tension, results in sickling of cell.", "TOM p885"), ("Sickle cell trait", "In heterozygous individuals, only 50% of HbA is replaced by HbS and this is known as ‘sickle cell trait’.", "TOM p885")]),
        _sec("2. Pathogenesis", """### Chain of Events *(TOM p885; DMR p710)*
Described by **Herrick, 1910**. TOM: autosomal **dominant**; DMR: autosomal **recessive**.
1. In HbA, **valine** replaces the amino acid at **position 6** (TOM glutamine; DMR glutamic acid): **HbS**.
2. Deoxygenated HbS forms **tactoids**, which bend the membrane into a **sickle**.
3. Viscosity rises, flow slows: **thrombosis and infarction**. Damaged cells stick to endothelium *(DMR)*.
4. Phagocytes and spleen destroy cells: **hemolysis**. Marrow becomes hyperplastic; **folic acid** runs short.

| Type | HbA replaced |
| :--- | :--- |
| **Homozygous: sickle cell anemia** | All |
| **Heterozygous: trait** | 50 percent; no related clinical findings *(DMR)* |"""),
        _sec("3. Clinical Features", """### General *(TOM p885; DMR p710-711)*
* Commoner in **females**; clear before 30 years. Starts after several months, since **fetal hemoglobin** protects.
* Fatigue, breathlessness; severe abdominal, muscle and joint pain; high temperature; circulatory collapse; painless hematuria.
* Pale palms, large heart, murmur, infections, **leg ulcers, gallstones**; with folate lack, late growth and puberty. Many die before 40.
* **Skull:** marrow hyperplasia gives **bossing**, prominent malars, protuberant teeth.

### Crisis and Complications *(TOM p885)*
* **Sickle cell crisis:** after a long quiet spell; hypoxia, infection, hypothermia, dehydration; severe ischemic pain.
* **Acute chest syndrome:** lung involvement; serious.
* **Infarction:** bone and spleen; in infants fingers and toes.
* **Brain thrombosis:** stroke, convulsion, coma, speech, sight and hearing loss; small vessels: headache, cranial nerve palsy, paresthesia."""),
        _sec("4. Oral Manifestations", """### Mouth and Jaws *(TOM p886; DMR p711)*
* **Pallor and jaundice** of mucosa.
* Delayed eruption, **hypoplasia**.
* **Osteomyelitis:** thrombosis leaves marrow poorly supplied.
* **Paresthesia of the mental nerve.**
* Mongoloid facies, high cheek bones, **bimaxillary prognathism**; hard palate longer, wider palate-alveolar angle.
* Bone change is greater in **children** *(DMR)*."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Low oxygen bends the cell; the bent cell blocks the vessel; the blocked vessel lowers oxygen more** *(TOM p885)*."""),
    ], [
        _cmp("Anemia versus Trait (TOM p885; DMR p710)", "Feature|Anemia|Trait", "Gene|Homozygous|Heterozygous", "HbS|All|50 percent", "Symptoms|Severe|None"),
        _cmp("Inheritance: Two Books (TOM p885; DMR p710)", "Book|Statement", "TOM|Autosomal dominant", "DMR|Autosomal recessive"),
    ], "Round cell passing a capillary and sickle cells jammed in one; below, the amino acid chain with position 6 changed to valine.", [
        "Which amino acid enters HbS?|Valine [TOM p885]", "At which position?|6 [TOM p885]", "What are tactoids?|Structures formed by deoxygenated HbS that distort the cell [TOM p885]", "Who described the disease?|Herrick in 1910 [TOM p885]", "Hemoglobin in the trait?|50 percent of HbA is replaced by HbS [TOM p885]", "Why are newborns spared?|Fetal hemoglobin protects [TOM p885]", "What brings on a crisis?|Hypoxia, infection, hypothermia or dehydration [TOM p885]", "What is acute chest syndrome?|Lung involvement in a crisis [TOM p885]", "Which nerve becomes numb?|Mental nerve [TOM p886]", "Why is osteomyelitis common?|Thrombosis makes the marrow hypovascular [TOM p886]", "Facial appearance?|High cheek bones and bimaxillary prognathism [TOM p886]", "Which bones infarct?|Bone and spleen are typical sites; fingers and toes in infants [TOM p885]", "Which vitamin runs short?|Folic acid [TOM p885]"]),

    _topic("sickle_cell_radiology", "Sickle Cell Anemia: Radiographic Features, Management and Dental Considerations", _LONG, [
        "Marrow expands at the expense of spongy bone (DMR p711).",
        "Hair-on-end skull (TOM p886).",
        "Step-ladder trabeculae between roots (TOM p886).",
        "Lamina dura looks more prominent (TOM p886).",
        "Avoid general anesthesia and hypoxia (TOM p886)."
    ], "Horizontal rungs between the roots with a clear lamina dura: marrow is at work, not infection (TOM p886).", [
        _lq([("L", "Describe the radiographic features, management and dental considerations of sickle cell anemia."), ("S", "(a) Hair-on-end appearance; (b) Step-ladder effect; (c) General anesthesia in sickle cell anemia."), ("B", "(1) Hydroxyurea; (2) When to transfuse in sickle cell anemia.")]),
        _sec("2. Jaws", """### Findings *(TOM p886; DMR p711-712)*
* Generalized **osteoporosis**; large irregular marrow spaces; few fine trabeculae: **ground glass** look.
* **Inferior border of the mandible thin.**
* **Lamina dura more prominent** against the lucent bone.
* **Step-ladder effect:** horizontal trabeculae between the roots.
* Maxilla enlarged; upper anterior teeth protruded and separated.
* **Local sclerosis** from small infarcts *(DMR)*."""),
        _sec("3. Skull", """### Hair on End *(TOM p886; DMR p712)*
Diploe wide, inner and outer tables thin; outer table may be invisible. Trabeculae stand perpendicular, radiating outward: **hair on end**. Frontal and parietal bones thick.

**Differential diagnosis** *(DMR p712)*: hypophosphatasia, hyperparathyroidism, osteoporosis."""),
        _sec("4. Laboratory and Management", """### Laboratory *(TOM p886; DMR p711)*
Sickle cells on smear; red count 10 lakh or less per cubic mm; **hemoglobin 5 to 12 g/dL**. Rigid cells **logjam** in small vessels and break.

### Treatment *(TOM p886)*

| Step | Detail |
| :--- | :--- |
| **Prevention** | Avoid cold, dehydration, hypoxia, high altitude |
| **Folic acid** | 5 mg daily |
| **Antibiotics** | Prophylactic; phenoxymethyl penicillin in the young with hyposplenism |
| **Pain** | Avoid addictive drugs; aspirin, paracetamol |
| **Hydroxyurea** | Severe adult disease; raises fetal hemoglobin, which stops HbS polymerizing |
| **Transfusion** | Only in crisis; it raises viscosity |
| **Counseling** | Genetic, in the trait |"""),
        _sec("5. Dental Considerations", """### Rules *(TOM p886)*
* Short visits; no extensive soft-tissue surgery unless necessary. Keep teeth healthy: any infection may bring an **aplastic crisis**.
* **Avoid general anesthesia**; if used, never allow hypoxia: cerebral or myocardial thrombosis.
* DMR notes that dental X-rays have been recommended as a screening test *(DMR p711)*."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Hair on the skull, ladder in the jaw** *(TOM p886)*."""),
    ], [
        _cmp("Sickle Cell versus Thalassemia on Film (TOM p886, p888)", "Feature|Sickle cell|Thalassemia", "Lamina dura|Prominent|Thin", "Trabeculae|Step-ladder|Coarse; compensatory lamellar striation", "Antrum|Not stressed|Small or lost", "Hair on end|Yes|Yes"),
        _cmp("Transfusion (TOM p886)", "Time|Decision", "Crisis|Give", "Routine|Avoid: viscosity rises"),
    ], "Skull with radiating spicules above a wide diploe, and two molars with ladder-like trabeculae between the roots.", [
        "Skull pattern?|Hair on end [TOM p886]", "Pattern between roots?|Step-ladder [TOM p886]", "Lamina dura?|More prominent than normal [TOM p886]", "What causes the osteoporosis?|Marrow hyperplasia with loss of trabeculae [TOM p886]", "Why does sclerosis appear in places?|Small infarcts [DMR p712]", "Hemoglobin level?|5 to 12 g per dL [TOM p886]", "Which drug raises fetal hemoglobin?|Hydroxyurea [TOM p886]", "When is transfusion given?|Only in crisis [TOM p886]", "Daily folic acid?|5 mg [TOM p886]", "Why avoid general anesthesia?|Hypoxia may cause cerebral or myocardial thrombosis [TOM p886]", "What can infection precipitate?|An aplastic crisis [TOM p886]", "Lower border of the mandible?|Thin [TOM p886]"]),

    _topic("thalassemia_features", "Thalassemia: Types, Clinical and Oral Features", _LONG, [
        "Cooley's, Mediterranean, erythroblastic anemia (TOM p886).",
        "Failure to make alpha or beta globin chains (TOM p887).",
        "Major homozygous; minor heterozygous (TOM p887).",
        "Rodent and chipmunk facies (TOM p887).",
        "Mucosa pale with lemon-yellow tint (TOM p887)."
    ], "Look at the end of the hard palate for the lemon-yellow tint of chronic jaundice (TOM p887).", [
        _lq([("S", "(a) **[TB]** Thalassemia; (b) Types of thalassemia; (c) Chipmunk facies."), ("L", "Discuss pathogenesis, types, clinical, oral and radiographic features and management of thalassemia."), ("B", "(1) Hemoglobin H disease; (2) Rodent facies; (3) Hemoglobin Bart.")],
            [("Thalassemia (TOM)", "It is an inherited impairment of hemoglobin synthesis in which there is partial or complete failure to synthesize a specific type of globin chain.", "TOM p887"), ("Thalassemia (DMR)", "This is a hereditary disorder that results in a defect in hemoglobin synthesis.", "DMR p712")], _BOOK),
        _sec("2. Pathogenesis", """### Steps *(TOM p886-887)*
Thalassa means sea: most cases around the **Mediterranean**. Printed autosomal dominant. **Beta** commoner than alpha.
1. Hemoglobin has two alpha and two beta chains; one kind is not made.
2. Less hemoglobin; short cell life.
3. **Excess free chains** precipitate and damage the cell.
4. Spleen destroys cells: **hypochromic microcytic** anemia.
5. **Marrow hyperplasia** to keep up."""),
        _sec("3. Types", """### Table *(TOM p887; DMR p712)*

| Type | Detail |
| :--- | :--- |
| **Alpha** | Alpha chains less or absent. Needed for HbA and **HbF**, so the major form is fatal: hydrops fetalis |
| **Beta** | Beta chains less or absent; free alpha chains damage the membrane |
| **Major (Cooley's)** | Homozygous beta; two defective genes |
| **Hemoglobin H disease** | Very mild; near-normal life |
| **Hemoglobin Bart disease** | Stillborn or dies soon after birth |
| **Intermedia** | Between major and minor |
| **Minor (trait)** | Heterozygous; one defective gene |

Both books list hemoglobin H and Bart under major; they are alpha forms (extra)."""),
        _sec("4. Clinical Features", """### General *(TOM p887; DMR p712)*
* Between 6 and 24 months. Pallor, fever, chills, malaise, weakness, mild hepatosplenomegaly.
* **Mongoloid look:** frontal bossing, big malars, short nose with depressed bridge.
* **Iron overload** from transfusions: organ failure.
* Most die in childhood of anemia and heart failure.
* **Alpha form:** severe alveolar bone loss, spaced maxillary anterior teeth, mongoloid look."""),
        _sec("5. Oral Manifestations", """### Face and Mouth *(TOM p887-888)*
* **Maxilla overgrown:** lacrimation, nasal stuffiness.
* **Rodent facies:** large maxilla and alveolar process, anterior open bite, prominent cheek bones.
* **Chipmunk facies:** saddle nose, flared ala, prominent malar, **upper lip retracted**. TOM prints pneumatization of the sinus here; DMR prints decreased pneumatization.
* **Mucosa** pale, **lemon-yellow**, best seen at the end of the hard palate and floor of the mouth.
* **Teeth:** protruded, spaced, short upper lip; dentin and enamel discolored by iron.
* Poor healing, oral pigmentation, persistent **mamelons**."""),
        _sec("6. Viva Pearls & Must-Draw", """* **The marrow outgrows the face** *(TOM p887)*."""),
    ], [
        _cmp("Major versus Minor (TOM p887)", "Feature|Major|Minor", "Genes|Two defective|One defective", "Course|Severe, early death|Trait"),
        _cmp("Alpha versus Beta (TOM p887)", "Feature|Alpha|Beta", "Fetal hemoglobin|Affected|Spared", "Major form|Death in utero|Cooley's anemia"),
        _cmp("Rodent versus Chipmunk Facies (TOM p887)", "Name|Based on", "Rodent|Maxilla, open bite, cheek bones", "Chipmunk|Saddle nose and retracted upper lip"),
    ], "Child's profile with bossed forehead, saddle nose, retracted lip and protruding spaced teeth; hemoglobin with one pair of chains missing.", [
        "Other names?|Cooley's, Mediterranean and erythroblastic anemia [TOM p886]", "What does thalassa mean?|Sea [TOM p886]", "Basic defect?|Failure to make a globin chain [TOM p887]", "Which is commoner?|Beta thalassemia [TOM p887]", "What is thalassemia major?|The homozygous form, Cooley's anemia [TOM p887]", "Which disease leaves infants stillborn?|Hemoglobin Bart disease [TOM p887]", "What damages the cell in beta thalassemia?|Free alpha chains [TOM p887]", "Describe rodent facies?|Overgrown maxilla, open bite and prominent cheek bones [TOM p887]", "Describe chipmunk facies?|Saddle nose, prominent malar and retracted upper lip [TOM p887]", "Color of oral mucosa?|Pale with a lemon-yellow tint [TOM p887]", "Where is the tint best seen?|End of the hard palate and floor of the mouth [TOM p887]", "Cause of tooth discoloration?|Iron [TOM p888]", "Blood picture?|Hypochromic microcytic [TOM p887]"]),

    _topic("thalassemia_radiology", "Thalassemia: Radiographic Features, Diagnosis and Management", _LONG, [
        "Hair-on-end skull; granular vault (TOM p888).",
        "Antra small or lost (TOM p888).",
        "Spike-shaped roots of mandibular first molar and incisors (TOM p888).",
        "Compensatory lamellar striation (TOM p888).",
        "Transfusion with desferrioxamine (TOM p889)."
    ], "No antrum on the panoramic film of a pale child: thalassemia (DMR p713).", [
        _lq([("L", "Describe radiographic features, laboratory diagnosis and management of thalassemia."), ("S", "(a) Compensatory lamellar striation; (b) Hair-on-end appearance; (c) Iron overload."), ("B", "(1) Safety pin cells; (2) Chelating agent in thalassemia.")]),
        _sec("2. Teeth and Jaws", """### Findings *(TOM p888; DMR p713)*
* Roots short; **mandibular first molar and central incisors spike shaped**. Lamina dura thin; crypts thin. Circular radiolucency in the lower anterior region.
* Osteoporosis, blurred trabeculae, large marrow spaces; coarse trabeculae in places: **compensatory lamellar striation**.
* All cortical borders thin. **Premaxilla prominent**, malocclusion.
* **Antra** reduced or lost."""),
        _sec("3. Skull and Long Bones", """### Findings *(TOM p888; DMR p713)*
* Vault thick from wide **diploic space**, mostly frontal; granular; **hair on end**: calcified spicules between the tables.
* Long bones lucent, shaft wide, cortex narrow; pathological fracture."""),
        _sec("4. Laboratory Diagnosis", """### Tests *(TOM p889)*
Hypochromic microcytic; reticulocytes raised; marrow active; serum bilirubin, fecal and urinary **urobilinogen** raised; **fetal hemoglobin** raised; **safety pin cells**."""),
        _sec("5. Management", """### Steps *(TOM p889)*
* **Repeated transfusion:** iron load, **hemochromatosis**.
* **Desferrioxamine:** chelating agent.
* **Allogenic marrow transplant:** young, little organ damage, HLA-matched donor.
* **Splenectomy** if anemia worsens. **Folic acid.**
* **Surgery** for facial deformity."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Blood gives life and iron; the chelator takes the iron back** *(TOM p889)*."""),
    ], [
        _cmp("Two Causes of Hair on End (TOM p886, p888)", "Disease|Extra clue", "Sickle cell|Step-ladder trabeculae", "Thalassemia|Lost antrum, spiked roots"),
        _cmp("Spherocytosis versus Thalassemia (DMR p713)", "Feature|Spherocytosis|Thalassemia", "Spicules|Less wide|Pronounced", "Treatment of choice|Splenectomy|Transfusion"),
    ], "Skull with hair-on-end vault and filled antrum; molar with a spike-shaped root in coarse bone.", [
        "Which roots are spike shaped?|Mandibular first molar and central incisors [TOM p888]", "What is compensatory lamellar striation?|Areas of prominent coarse trabeculae [TOM p888]", "What happens to the antrum?|It is reduced or effaced [TOM p888]", "Which skull pattern?|Hair on end [TOM p888]", "Lamina dura?|Thin [TOM p888]", "Which cells are seen in the smear?|Safety pin cells [TOM p889]", "Which hemoglobin is raised?|Fetal hemoglobin [TOM p889]", "Main treatment?|Repeated blood transfusion [TOM p889]", "What does repeated transfusion cause?|Iron overload, hemochromatosis [TOM p889]", "Chelating agent?|Desferrioxamine [TOM p889]", "Who is suited to marrow transplant?|Young patient, slight organ damage, HLA-matched donor [TOM p889]", "Where is the diploe widest?|Frontal region [DMR p713]"]),

    _topic("erythropoietic_porphyria", "Erythropoietic Porphyria", _SHORT, [
        "Excess uroporphyrinogen-I in maturing red cells (TOM p889).",
        "Burgundy-red urine from soon after birth (TOM p889).",
        "Blisters and scars on light-exposed skin (TOM p889).",
        "Erythrodontia that fluoresces in ultraviolet light (TOM p889).",
        "Splenectomy if hemolysis is severe (TOM p889)."
    ], "Red-brown teeth in both dentitions: shine ultraviolet light (TOM p889).", [
        _lq([("S", "(a) Erythropoietic porphyria; (b) Erythrodontia."), ("B", "(1) Urine in porphyria; (2) Test for porphyrin in teeth.")],
            [("Porphyria", "It is a group of inherited or acquired disorders characterized by excessive production, accumulation and excretion of porphyrins and their precursors.", "TOM p889")]),
        _sec("2. Clinical and Oral Features", """### Body *(TOM p889)*
Soon after birth. **Burgundy-red urine**, or urine that turns red in light. **Photosensitivity:** blisters and scars. Hemolytic anemia, splenomegaly.

### Mouth *(TOM p889)*
* **Erythrodontia:** porphyrin in dentin, less in enamel; red or brown deciduous and permanent teeth.
* Bullous erosions. Late: pigmented atrophic **scars of the lip like keloid**, so the mouth cannot close."""),
        _sec("3. Diagnosis and Management", """### Tests *(TOM p889)*
Ultraviolet light makes teeth **fluoresce**. About 50 percent of normoblasts, reticulocytes and red cells show intense red fluorescence.

### Treatment *(TOM p889)*
**Splenectomy** in severe hemolysis."""),
        _sec("4. Viva Pearls & Must-Draw", """* **Red urine, red teeth, red glow** *(TOM p889)*."""),
    ], [
        _cmp("Porphyria versus Tetracycline Stain (TOM p889; tetracycline extra)", "Feature|Porphyria|Tetracycline", "Color|Red, brown|Yellow, gray", "Skin|Blisters|None"),
        _cmp("Porphyrin in Tooth Tissue (TOM p889)", "Tissue|Amount", "Dentin|More", "Enamel|Less"),
    ], "Red-brown tooth in daylight beside the same tooth glowing under ultraviolet light, and a glass of burgundy urine.", [
        "Metabolic defect?|Excess uroporphyrinogen-I in maturing erythrocytes [TOM p889]", "Color of urine?|Burgundy red [TOM p889]", "What does light do to skin?|Blisters and scars [TOM p889]", "What is erythrodontia?|Red or brown teeth from porphyrin [TOM p889]", "Which tooth tissue holds more porphyrin?|Dentin [TOM p889]", "How is it confirmed?|Fluorescence in ultraviolet light [TOM p889]", "Which dentition?|Both [TOM p889]", "Type of anemia?|Hemolytic [TOM p889]", "Why can the mouth not close?|Keloid-like scars of the lip [TOM p889]", "When does it start?|Soon after birth [TOM p889]", "Treatment in severe hemolysis?|Splenectomy [TOM p889]", "Share of red cells that fluoresce?|About 50 percent [TOM p889]"]),

    _topic("megaloblastic_anemia", "Megaloblastic Anemia", _LONG, [
        "Lack of B12, folate or both (TOM p889).",
        "Folate: pregnancy, lactation, overcooked food, sprue (TOM p889).",
        "Hunter's glossitis: smooth fiery red tongue (TOM p890).",
        "Macrocytes; Howell-Jolly bodies, Cabot's rings (TOM p890).",
        "Reticulocytes rise in 3 to 5 days of treatment (TOM p890)."
    ], "Watch potassium in the first days of treatment: its fall can kill (TOM p890).", [
        _lq([("L", "**[TB]** Classify anemia and discuss clinical features, oral manifestation and management of megaloblastic anemia."), ("S", "(a) Hunter's glossitis; (b) Bone marrow in megaloblastic anemia; (c) Folic acid deficiency."), ("B", "(1) Megaloblast; (2) Dose of vitamin B12.")],
            [("Megaloblastic anemia", "Megaloblastic anemia occurs due to deficiency of vitamin B12 or folate or both, resulting in disordered cell proliferation leading to megaloblastic anemia.", "TOM p889")], _BOOK),
        _sec("2. Causes", """### Two Vitamins *(TOM p889)*
* **Folate:** women in **pregnancy and lactation**; poor diet, prolonged cooking, malabsorption such as tropical sprue, malaria.
* **B12:** taken in the gut by bacteria or parasites; chronic dietary lack."""),
        _sec("3. Clinical and Oral Features", """### Body *(TOM p889)*
Weakness, loss of appetite, palpitation, periodic diarrhea; faint lemon-yellow skin; palpable spleen; **paresthesia of fingers and toes**, dementia.

### Mouth *(TOM p890)*
* Burning tongue, hypersensitivity, paresthesia, later dryness.
* **Hunter's glossitis:** filiform and fungiform papillae lost; smooth **fiery red** tongue.
* **Angular cheilitis**; dysphagia from pharyngitis and esophagitis.
* Yellow-brown mucosa from bile pigment."""),
        _sec("4. Laboratory Diagnosis", """### Blood and Marrow *(TOM p890)*
* **Macrocytic**; many abnormal red cells; leukopenia, sometimes thrombocytopenia.
* Late: polychromatophilic, stippled and nucleated cells, **Howell-Jolly bodies, Cabot's ring**.
* **Marrow:** megaloblasts, erythroid hyperplasia, few normoblasts; large neutrophils with many-lobed nuclei; megakaryocytes normal."""),
        _sec("5. Management", """### Steps *(TOM p890)*
* **Education** on food and cooking.
* **Transfuse** below 4 g/dL.
* **B12:** 100 to 1000 micrograms daily by injection for 2 weeks, then weekly until hematocrit is normal, then **monthly for life**.
* **Folate:** 3 to 5 mg by mouth.
* **Response:** reticulocytosis in 3 to 5 days, peak 4 to 10; hemoglobin up about 1 g/dL a week.
* Watch **potassium** (falls, may be fatal) and **iron stores** (used up)."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Big cells, bald tongue, numb feet** *(TOM p889-890)*."""),
    ], [
        _cmp("Folate versus B12 Deficiency (TOM p889-890)", "Feature|Folate|B12", "Typical cause|Pregnancy, overcooking|Gut parasite, diet", "Dose|3 to 5 mg by mouth|100 to 1000 micrograms by injection"),
        _cmp("Megaloblast versus Normoblast (TOM p890)", "Cell|In this disease", "Megaloblast|Many", "Normoblast|Few"),
    ], "Normal red cell beside a macrocyte with a Howell-Jolly body and one with a Cabot ring; many-lobed neutrophil; bald red tongue.", [
        "Two vitamins involved?|B12 and folate [TOM p889]", "Precursor cell seen?|Megaloblast [TOM p889]", "Who commonly lacks folate?|Women in pregnancy and lactation [TOM p889]", "What is Hunter's glossitis?|A smooth fiery red tongue from loss of papillae [TOM p890]", "Two red cell inclusions?|Howell-Jolly bodies and Cabot's ring [TOM p890]", "Neutrophils?|Large with many-lobed nuclei [TOM p890]", "When does reticulocytosis appear?|In 3 to 5 days [TOM p890]", "Weekly rise of hemoglobin?|About 1 g per dL [TOM p890]", "Which electrolyte falls in treatment?|Potassium [TOM p890]", "Folate dose?|3 to 5 mg by mouth [TOM p890]", "When is transfusion given?|Hemoglobin below 4 g per dL [TOM p890]", "How long is B12 given?|Monthly for life [TOM p890]"]),

    _topic("pernicious_anemia", "Pernicious Anemia", _LONG, [
        "B12 lack from lack of intrinsic factor (TOM p890).",
        "Autoantibodies to gastric parietal cells (TOM p890).",
        "Triad: weakness, sore tongue, numb extremities (TOM p890).",
        "Beefy red tongue; Hunter's or Moeller's glossitis (TOM p891).",
        "Achlorhydria constant; Schilling test (TOM p891)."
    ], "The burning tongue may annoy so much that the dentist is consulted first (TOM p890-891).", [
        _lq([("S", "(a) **[TB]** Pernicious anemia; (b) Tongue in pernicious anemia; (c) Schilling test."), ("L", "Discuss etiology, clinical and oral features, diagnosis and management of pernicious anemia."), ("B", "(1) Triad of pernicious anemia; (2) Intrinsic factor; (3) Achlorhydria.")],
            [("Pernicious anemia", "The term pernicious anemia should be reserved for patients who have B12 deficiency secondary to intrinsic factor deficiency.", "TOM p890")], _BOOK),
        _sec("2. Cause", """### Stomach *(TOM p890)*
Also **primary, Addison's or Biermer's anemia**. Atrophy of gastric mucosa, so no **intrinsic factor**. Probably **autoimmune:** antibodies to parietal cells."""),
        _sec("3. Clinical Features", """### Body *(TOM p890)*
* Rare before 30, commoner with age; more in **males**.
* **Triad:** generalized weakness; sore painful tongue; numbness and tingling of the extremities.
* Fatigue, headache, dizziness, nausea, diarrhea, breathlessness, weight loss, pallor, abdominal pain, epigastric discomfort.
* **Nerves:** stiffness, difficult walking, irritability, depression, incoordination, loss of vibration sense; tingling that ends in numbness."""),
        _sec("4. Oral Manifestations", """### Mouth *(TOM p890-891)*
* **Glossitis** with burning pain; taste altered; dentures not tolerated; dry mouth.
* **Beefy red** tongue, wholly or in patches on dorsum and lateral border.
* Papillae atrophy: smooth **bald tongue, Hunter's or Moeller's glossitis**, like the bald tongue of Sandwith in pellagra. Remits and recurs. Dryness may leave the tongue lobulated.
* **Greenish-yellow** at the junction of hard and soft palate in daylight."""),
        _sec("5. Diagnosis", """### Laboratory *(TOM p891)*
* **Oral epithelial cells:** large hyperchromatic nuclei, prominent nucleoli, serrated membranes.
* Red count often 3 (million) or less; macrocytosis, **poikilocytosis**; fewer white cells. The page says mean corpuscular hemoglobin falls, against Table 34.2, where MCH rises.
* Howell-Jolly bodies, Cabot rings; marrow **arrested at megaloblasts**.
* **Achlorhydria** is constant; gastric pH high.
* **Schilling test** detects absence of intrinsic factor."""),
        _sec("6. Management", """### Vitamin B12 *(TOM p891)*
* Subcutaneous **daily for the first week**; if reticulocytes rise, **twice weekly for 4 to 5 weeks**; then **100 micrograms monthly**.
* Those who take no egg, milk or meat: tablet of 100 to 200 micrograms.
* Limit strenuous activity."""),
        _sec("7. Viva Pearls & Must-Draw", """* **The food has B12; the stomach has lost the ticket** *(TOM p890)*."""),
    ], [
        _cmp("Pernicious versus Folate Megaloblastic Anemia (TOM p889-891)", "Feature|Pernicious|Folate lack", "Cause|No intrinsic factor|Diet, pregnancy", "Nerves|Marked|Less stressed", "Acid|Absent|Not described"),
        _cmp("Pernicious versus Iron Deficiency (TOM p882, p890-891)", "Feature|Pernicious|Iron", "Sex|Male more|Female more", "Cell|Large|Small", "Tongue|Beefy red|Pale, waxy"),
    ], "Stomach with atrophied lining, B12 passing the ileum without its intrinsic factor partner, and a beefy red bald tongue.", [
        "Cause of pernicious anemia?|Lack of intrinsic factor [TOM p890]", "Other names?|Primary, Addison's and Biermer's anemia [TOM p890]", "Triad?|Weakness, sore tongue and numb tingling extremities [TOM p890]", "Autoantibody?|Against gastric parietal cells [TOM p890]", "Age?|Rare before 30 years [TOM p890]", "Sex?|Males more than females [TOM p890]", "Color of the tongue?|Beefy red [TOM p891]", "Names for the bald tongue?|Hunter's or Moeller's glossitis [TOM p891]", "Color at the junction of the palates?|Greenish yellow [TOM p891]", "Test for intrinsic factor?|Schilling test [TOM p891]", "Constant gastric finding?|Achlorhydria [TOM p891]", "Maintenance dose of B12?|100 micrograms monthly [TOM p891]", "Epithelial nuclei?|Large, hyperchromatic with serrated membranes [TOM p891]"]),

    _topic("aplastic_anemia", "Aplastic Anemia", _LONG, [
        "Pancytopenia with marrow suppression (TOM p891).",
        "Primary fatal in the young; secondary has a cause (TOM p891).",
        "Chloramphenicol, benzene, anticancer drugs, radiation (TOM p891).",
        "Pallor, bleeding, infection (TOM p891-892).",
        "Ragged ulcers with gray or black membrane (TOM p892)."
    ], "Pale, bruised and infected at the same time: three cell lines are failing (TOM p892).", [
        _lq([("L", "Discuss etiology, clinical features, oral manifestations and management of aplastic anemia."), ("S", "(a) Drugs causing aplastic anemia; (b) Pancytopenia; (c) Oral lesions in aplastic anemia."), ("B", "(1) Types of aplastic anemia; (2) Antifibrinolytic drugs.")],
            [("Aplastic anemia", "It is a rare disorder characterized by peripheral blood pancytopenia (anemia, leukopenia and thrombocytopenia) associated with bone marrow suppression.", "TOM p891")]),
        _sec("2. Types and Etiology", """### Types *(TOM p891)*
* **Primary (idiopathic):** unknown; young adults; rapid; usually fatal.
* **Secondary:** known cause; any age; better outlook.
* May go with Fanconi anemia and **dyskeratosis congenita**.

### Causes *(TOM p891)*
* **Drugs and chemicals:** benzene derivatives, **chloramphenicol**, amidopyrine, organic arsenicals, colloidal silver, bismuth, mercury, sulfonamides, penicillin, anticancer drugs. By **myelosuppression**, marrow depression or **hypersensitivity**.
* **Infection:** tuberculosis, hepatitis, infectious mononucleosis.
* **Radiation**, long and small. **Pregnancy, thymoma.**"""),
        _sec("3. Clinical and Oral Features", """### By Cell Line *(TOM p891-892)*

| Lost cell | Body | Mouth |
| :--- | :--- | :--- |
| **Red cells** | Weakness, pallor, breathlessness, headache; ankle edema, angina, failure | Pallor |
| **Platelets** | Bruising; retinal and cerebral hemorrhage | Gingival bleeding, **petechiae of the soft palate**, ecchymosis |
| **White cells** | Bacterial and fungal infection | Large ragged ulcers with **gray or black membrane** |

Numbness of extremities; sometimes **gingival hyperplasia**."""),
        _sec("4. Laboratory Diagnosis", """### Blood and Marrow *(TOM p892)*
Red cells to 1 million, white cells to 2000, **platelets below 20,000** per cubic mm; reticulocytes low. **Bleeding time long, clotting time normal.** Normocytic, some macrocytosis. **Marrow fatty** with few developing cells."""),
        _sec("5. Management", """### Steps *(TOM p892)*
Remove the cause. Antibiotics, transfusion. **Androgenic steroid.** Marrow transplant. **Aminocaproic or tranexamic acid** for gingival bleeding. **Antithymocyte globulin with cyclosporine** when transplant is not possible."""),
        _sec("6. Viva Pearls & Must-Draw", """* **An empty factory: no red, no white, no platelets** *(TOM p891)*."""),
    ], [
        _cmp("Primary versus Secondary (TOM p891)", "Feature|Primary|Secondary", "Cause|Unknown|Known", "Age|Young adult|Any", "Outlook|Fatal|Better"),
        _cmp("Aplastic Anemia versus Agranulocytosis (TOM p892, p895)", "Feature|Aplastic|Agranulocytosis", "Cells lost|All three lines|Granulocytes", "Platelets|Low|Normal"),
    ], "Normal marrow full of cells beside a fatty empty marrow, with three arrows to pallor, bleeding and ulcer.", [
        "Define pancytopenia?|Anemia, leukopenia and thrombocytopenia together [TOM p891]", "Antibiotic that causes it?|Chloramphenicol [TOM p891]", "Industrial chemical?|Benzene derivatives [TOM p891]", "Prognosis of the primary type?|Usually fatal [TOM p891]", "Cause of oral ulcers?|Lack of resistance to infection and trauma [TOM p892]", "Color of the ulcer membrane?|Gray or black [TOM p892]", "Where are petechiae seen?|Soft palate [TOM p892]", "Platelet count?|May fall below 20,000 per cubic mm [TOM p892]", "Bleeding and clotting time?|Bleeding long, clotting normal [TOM p892]", "Marrow?|Fatty with few cells [TOM p892]", "Which hormone stimulates the marrow?|Androgenic steroid [TOM p892]", "Immunosuppressive treatment?|Antithymocyte globulin with cyclosporine [TOM p892]"]),

    _topic("fanconi_anemia", "Fanconi's Anemia", _SHORT, [
        "Pancytopenia, marrow hypoplasia, congenital anomalies (TOM p892).",
        "Children; brown skin pigmentation (TOM p892).",
        "Hypoplastic thumb, microcephaly, short stature (TOM p892).",
        "Spontaneous gingival bleeding, infections (TOM p892).",
        "Tranexamic acid 20 mg/kg four times a day (TOM p892)."
    ], "Small child, small head, small thumb and bleeding gums: count the blood cells (TOM p892).", [
        _lq([("S", "(a) Fanconi's anemia; (b) Congenital anomalies in Fanconi's anemia."), ("B", "(1) Thumb in Fanconi's anemia; (2) Dose of tranexamic acid.")],
            [("Fanconi's anemia", "It is a rare congenital disease characterized by pancytopenia, bone marrow hypoplasia and congenital anomalies.", "TOM p892")]),
        _sec("2. Features", """### Body *(TOM p892)*
Children. Brown skin pigmentation; hypoplasia of **kidney and spleen**; **microcephaly, hypoplastic thumb, short stature, polydactyly, squint**; mental and sexual retardation.

### Mouth *(TOM p892)*
Gingival bleeding, sometimes spontaneous; frequent infections."""),
        _sec("3. Diagnosis and Management", """### Laboratory *(TOM p892)*
As in aplastic anemia.

### Bleeding *(TOM p892)*
Aminocaproic acid; **tranexamic acid 20 mg/kg four times a day**, from 24 hours before the procedure, for 3 to 4 days. Printed anti-thrombolytic; antifibrinolytic is meant."""),
        _sec("4. Viva Pearls & Must-Draw", """* **Aplastic anemia with birth defects** *(TOM p892)*."""),
    ], [
        _cmp("Fanconi versus Acquired Aplastic Anemia (TOM p891-892)", "Feature|Fanconi|Acquired", "Onset|Congenital, child|Any age", "Anomalies|Present|Absent"),
        _cmp("Small and Extra Parts (TOM p892)", "Change|Part", "Small|Head, thumb, kidney, spleen, stature", "Extra|Digits"),
    ], "Child outline with small head, brown patches, small kidney and spleen, and a hand with a tiny thumb.", [
        "Three parts of the definition?|Pancytopenia, marrow hypoplasia and congenital anomalies [TOM p892]", "Skin change?|Brown pigmentation [TOM p892]", "Thumb?|Hypoplastic [TOM p892]", "Head?|Microcephaly [TOM p892]", "Organs that are small?|Kidney and spleen [TOM p892]", "Digits?|Polydactyly may occur [TOM p892]", "Eye sign?|Squint [TOM p892]", "Oral sign?|Spontaneous gingival bleeding [TOM p892]", "Laboratory picture?|Same as aplastic anemia [TOM p892]", "Tranexamic acid dose?|20 mg per kg four times a day [TOM p892]", "When is it started?|24 hours before the procedure [TOM p892]", "How long is it continued?|3 to 4 days [TOM p892]"]),

    _topic("uncommon_anemias", "Uncommon Anemias, Hereditary Spherocytosis and Enzyme Deficiencies", _LONG, [
        "Warm antibody IgG at 37 C; cold antibody IgM below 30 C (TOM p892).",
        "G6PD type: asymptomatic until a drug or infection (TOM p893).",
        "Pyruvate kinase lack: rigid cells, spleen destroys them (TOM p893).",
        "Spherocytosis: sodium leaks in; splenectomy (TOM p893; DMR p713).",
        "Nocturnal hemoglobinuria: dark morning urine (TOM p893)."
    ], "Ask about dark urine after a drug: aspirin or an antimalarial can set off hemolysis in enzyme deficiency (TOM p893).", [
        _lq([("S", "(a) Hereditary spherocytosis; (b) Glucose-6-phosphate dehydrogenase deficiency; (c) Autoimmune hemolytic anemia; (d) Paroxysmal nocturnal hemoglobinuria."), ("B", "(1) Warm and cold antibodies; (2) Drugs causing hemolytic anemia.")],
            [("Hereditary spherocytosis (DMR)", "It is a disorder in which the red blood cells are excessively permeable to sodium ions.", "DMR p713")]),
        _sec("2. Antibody, Drug, Chemical and Heat", """### Causes Outside the Cell *(TOM p892-893)*
* **Autoimmune:** antibody against normal or altered red cell membrane. **Warm** IgG, active at 37 C. **Cold** IgM, below 30 C.
* **Drugs:** naphthalene, nitrofurantoin, aminosalicylic acid, phenacetin, **dapsone, sulfones**, nitrobenzene. Within 1 to 2 weeks; reticulocytosis, hyperbilirubinemia, erythroid hyperplasia.
* **Chemicals:** arsenic, potassium chlorate, pyrogallic acid.
* **Burns:** heat acts on red cells; severity follows the area burnt; lasts many weeks."""),
        _sec("3. Enzyme Deficiencies", """### Inside the Cell *(TOM p893)*

| Deficiency | Mechanism | Picture |
| :--- | :--- | :--- |
| **Pyruvate kinase** | Too little ATP in glycolysis: rigid distorted cells die in the spleen | Anemia, jaundice, splenomegaly, neonatal jaundice; normocytic normochromic |
| **Glucose-6-phosphate dehydrogenase** (printed glucose-6-phosphatase) | Glutathione not kept reduced; methemoglobin forms | Silent until **antimalarials, vitamin K, aspirin**, *Salmonella*, *E. coli*; then jaundice, pallor, dark urine, pain; white count up |"""),
        _sec("4. Membrane Disorders", """### Hereditary Spherocytosis *(TOM p893; DMR p713)*
* Cell too permeable to **sodium**; osmotic fragility abnormal; membrane is lost, cell becomes a **sphere**; destroyed in the spleen.
* Childhood *(DMR)*. Hepatosplenomegaly, jaundice, anemia. Spherocytes, reticulocytes up, hemoglobin 5 to 12 g (printed gm/mL).
* **Radiograph:** vault thick from diploe; **radiating spicules** less widely spread but symmetrical.
* **Splenectomy** is the treatment of choice, with folic acid *(DMR)*. Differential: sickle cell, thalassemia.

### Others *(TOM p893)*
* **Hereditary elliptocytosis:** mostly silent; many elliptocytes; mild normocytic anemia.
* **Paroxysmal nocturnal hemoglobinuria:** very rare; acquired susceptibility to normal blood antibody. **Dark morning urine**, later samples clear; palpable spleen; leukopenia, thrombocytopenia. Alkali helps, but stopping it brings massive hemolysis."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Sphere, ellipse, rigid cell: the spleen sorts them all out** *(TOM p893)*."""),
    ], [
        _cmp("Warm versus Cold Antibody (TOM p892)", "Feature|Warm|Cold", "Class|IgG|IgM", "Temperature|37 C|Below 30 C"),
        _cmp("Pyruvate Kinase versus G6PD (TOM p893)", "Feature|Pyruvate kinase|G6PD", "Lack of|ATP|Reduced glutathione", "Anemia|Constant|After drug or infection"),
        _cmp("Spherocyte versus Elliptocyte (TOM p893)", "Cell|Course", "Spherocyte|Hemolysis, big spleen", "Elliptocyte|Mostly silent"),
    ], "Row of red cells: normal, spherocyte, elliptocyte, rigid cell and antibody-coated cell, all moving to the spleen.", [
        "Class of warm antibody?|IgG [TOM p892]", "Class of cold antibody?|IgM [TOM p892]", "Leprosy drug that causes hemolysis?|Dapsone [TOM p892]", "What does pyruvate kinase lack reduce?|ATP [TOM p893]", "What keeps G6PD cells safe normally?|Reduced glutathione [TOM p893]", "Which drugs harm G6PD-deficient cells?|Antimalarials, vitamin K and aspirin [TOM p893]", "Ion that enters the spherocyte?|Sodium [TOM p893]", "Treatment of choice in spherocytosis?|Splenectomy [DMR p713]", "Radiograph in spherocytosis?|Thick vault with a few radiating spicules [DMR p713]", "When is urine dark in nocturnal hemoglobinuria?|In the morning sample [TOM p893]", "Danger of stopping alkali?|Massive hemolysis [TOM p893]", "Do elliptocytes cause symptoms?|Mostly not [TOM p893]"]),

    _topic("anemia_dental_considerations", "Dental Considerations in Anemia", _SHORT, [
        "Blood tests when anemia is suspected (TOM p893).",
        "Refer if hemoglobin is clearly low (TOM p893).",
        "No surgery in marked anemia (TOM p893).",
        "General anesthesia only at 10 g/dL or more (TOM p893).",
        "Chlorhexidine 0.2 percent; no nerve block if platelets are low (TOM p893)."
    ], "Ten is the number: below 10 g/dL, no general anesthesia (TOM p893).", [
        _lq([("S", "(a) Dental management of an anemic patient."), ("B", "(1) Minimum hemoglobin for general anesthesia; (2) Why avoid nerve block in thrombocytopenia.")]),
        _sec("2. Before Treatment", """### Find and Refer *(TOM p893)*
* **Routine blood investigation** in a suspected case.
* Hemoglobin significantly low: **physician** for diagnosis and treatment."""),
        _sec("3. During Treatment", """### Rules *(TOM p893)*

| Step | Rule |
| :--- | :--- |
| **Surgery** | No surgical or periodontal procedure in marked anemia |
| **General anesthesia** | Never unless hemoglobin is **at least 10 g/dL** |
| **Hygiene** | **Chlorhexidine 0.2 percent** aqueous rinse cuts plaque and organisms |
| **Injections** | Avoid intramuscular injection and nerve block: thrombocytopenia and bleeding |"""),
        _sec("4. Viva Pearls & Must-Draw", """* **Test, refer, wait, rinse** *(TOM p893)*."""),
    ], [
        _cmp("Allowed versus Avoided (TOM p893)", "Allowed|Avoided", "Chlorhexidine rinse|Surgery in marked anemia", "Referral|Nerve block with low platelets"),
        _cmp("Hemoglobin and Decision (TOM p893)", "Level|General anesthesia", "10 g/dL or more|Possible", "Below 10 g/dL|No"),
    ], "Hemoglobin gauge with a line at 10 g/dL, and four signs: blood test, physician, no scalpel, mouth rinse.", [
        "Minimum hemoglobin for general anesthesia?|10 g per dL [TOM p893]", "First step when anemia is suspected?|Routine blood investigation [TOM p893]", "Whom do you refer to?|Physician [TOM p893]", "Surgery in marked anemia?|Not performed [TOM p893]", "Which mouth rinse?|Chlorhexidine 0.2 percent [TOM p893]", "What does the rinse reduce?|Plaque and microorganisms [TOM p893]", "Why avoid nerve block?|Bleeding tendency from thrombocytopenia [TOM p893]", "Intramuscular injection?|Avoid [TOM p893]", "Periodontal surgery in marked anemia?|Avoid [TOM p893]", "Danger of general anesthesia in sickle cell anemia?|Hypoxia with thrombosis [TOM p886]", "Which anemia shows slow healing after surgery?|Iron deficiency [TOM p882]", "Which anemias carry a bleeding risk?|Those with low platelets, such as aplastic anemia [TOM p892]"]),

    _topic("polycythemia", "Polycythemia", _LONG, [
        "Raised red cells, usually with raised hemoglobin (TOM p893).",
        "Vera, relative, secondary (TOM p893).",
        "Vera: Osler's or Vaquez's disease; hemoglobin above 18 g/dL (TOM p893-894).",
        "Tongue as if painted with crystal violet (TOM p894).",
        "Venesection 500 to 600 mL (TOM p894)."
    ], "Purple-red swollen gums that bleed but never ulcerate: polycythemia, not leukemia (TOM p894).", [
        _lq([("S", "(a) **[TB]** Polycythemia; (b) Polycythemia vera; (c) Secondary polycythemia."), ("L", "Discuss types, clinical and oral features and management of polycythemia."), ("B", "(1) Erythromelalgia; (2) Relative polycythemia; (3) Vaquez's disease.")],
            [("Polycythemia", "It is defined as abnormal increase in the number of red blood cells in the peripheral blood, usually with an increase in hemoglobin level.", "TOM p893")], _BOOK),
        _sec("2. Three Types", """### Table *(TOM p893-894)*

| Type | Cause | Red cell mass |
| :--- | :--- | :--- |
| **Vera** (rubra vera, Osler's, Vaquez's, erythremia) | Uncontrolled erythroid stem cells; granulocytes and megakaryocytes also rise | Raised |
| **Relative** (stress, spurious) | Lost plasma: vomiting, diarrhea, electrolyte loss | **Normal** |
| **Secondary** | **Hypoxia** and erythropoietin: altitude, lung disease, congenital heart disease; vascular brain tumor, Cushing's syndrome, renal and lung carcinoma | Raised |"""),
        _sec("3. Polycythemia Vera: Clinical Features", """### Body *(TOM p893)*
* **Males**, middle age or later.
* Lassitude, headache, dizziness, blackout, slurred speech, pruritus, confusion, indigestion, paresthesia of cranial nerves.
* Skin flushed; **purplish-red head, neck, hands and feet: angry look**. Dark distended veins, cyanotic fingertips, palpable spleen.
* **Erythromelalgia** (printed erythromealgia): burning, red, warm hands and feet; may end in digital gangrene.
* **Thrombosis; peptic ulcer.**

### Mouth *(TOM p894)*
* Purplish-red ears, mucosa, gingiva and tongue; **tongue as if painted with crystal violet**.
* Gingiva swollen, **bleeds spontaneously, no ulceration**. Petechiae.
* **Severe hemorrhage after surgery.**"""),
        _sec("4. Diagnosis and Management", """### Laboratory *(TOM p894)*
Hemoglobin **above 18 g/dL**; white cells and platelets raised; marrow hypercellular.

### Treatment *(TOM p894)*
**Venesection (phlebotomy) 500 to 600 mL** at intervals; **radioactive phosphorus**; aspirin for thrombosis; triethylene-melamine 30 mg, remission 8 to 9 months; **busulfan 2 to 4 mg/day** or melphalan."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Vera is a disease, secondary is an answer, relative is an illusion** *(TOM p893-894)*."""),
    ], [
        _cmp("Vera versus Relative (TOM p893-894)", "Feature|Vera|Relative", "Red cell mass|High|Normal", "Plasma|Not the cause|Low"),
        _cmp("Vera versus Secondary (TOM p893-894)", "Feature|Vera|Secondary", "Trigger|Stem cell fault|Hypoxia, tumor", "White cells, platelets|Raised|Not listed"),
    ], "Three tubes: normal, true excess of cells, and normal cells with little plasma; beside them a purple-red face and tongue.", [
        "Three types?|Vera, relative and secondary [TOM p893]", "Other names of polycythemia vera?|Osler's disease, Vaquez's disease and erythremia [TOM p893]", "Hemoglobin in vera?|Above 18 g per dL [TOM p894]", "Color of the tongue?|As if painted with crystal violet [TOM p894]", "Do the gums ulcerate?|No, they swell and bleed [TOM p894]", "What is erythromelalgia?|Burning red warm hands and feet [TOM p893]", "Cause of relative polycythemia?|Loss of plasma volume [TOM p894]", "Red cell mass in the relative type?|Normal [TOM p894]", "Stimulus in the secondary type?|Hypoxia [TOM p894]", "How much blood is removed?|500 to 600 mL [TOM p894]", "Radioactive agent used?|Radioactive phosphorus [TOM p894]", "Busulfan dose?|2 to 4 mg a day [TOM p894]", "Surgical danger?|Severe hemorrhage [TOM p894]"]),

    _topic("wbc_disorders_classification", "White Cell Disorders: Classification and Raised Counts", _SHORT, [
        "Quantitative and qualitative disorders (TOM p894).",
        "Neutrophilia: infection (TOM p897).",
        "Eosinophilia: allergy, parasites (TOM p897).",
        "Lymphocytosis: tuberculosis, syphilis, brucellosis (TOM p897).",
        "Monocytosis: recovery from infection, high steroid dose (TOM p897)."
    ], "Eosinophils up: ask about allergy and worms (TOM p897).", [
        _lq([("S", "(a) Classification of white blood cell disorders; (b) Leukocytosis; (c) Eosinophilia."), ("B", "(1) Causes of lymphocytosis; (2) Qualitative disorders of WBC.")]),
        _sec("2. Classification", """### Table 34.4 *(TOM p894)*, with DMR Table 29.5 *(DMR p709)*

| Group | Members |
| :--- | :--- |
| **Decrease in number** | Granulocytopenia (leukopenia, agranulocytopenia); neutropenia: cyclic, primary splenic, chronic hypoplastic, chronic granulocytopenia in childhood, familial, transitory neonatal |
| **Increase in number** | Granulocytosis, neutrophilia, basophilic and eosinophilic leukocytosis, lymphocytosis, monocytosis |
| **Qualitative** | Lazy leukocyte syndrome, Chediak-Higashi syndrome, multiple myeloma, infectious mononucleosis, lymphoma, leukemia |

DMR adds leukemia types (acute lymphocytic, acute myelocytic, chronic granulocytic, chronic lymphocytic), Hodgkin's, non-Hodgkin's and Burkitt's lymphoma, and **plasmacytosis**. TOM sends multiple myeloma, lymphoma and leukemia to its Chapter 16 *(TOM p898)*."""),
        _sec("3. Raised Counts", """### Causes *(TOM p897)*

| Cell | Seen in |
| :--- | :--- |
| **Neutrophilia** (printed above 7.25 x 10^6) | Acute and chronic infection |
| **Granulocytosis** | Chronic infection, Hodgkin's disease, polycythemia vera, skin inflammation; stress, exercise |
| **Eosinophilia** | **Allergy, skin disease, parasites**, leukemia, polycythemia, malignancy, irradiation |
| **Basophilic leukocytosis** | Myxedema, ulcerative colitis, chronic sinusitis, leukemia, polycythemia, Hodgkin's disease, after splenectomy |
| **Monocytosis** | Bacterial and protozoal infection, recovery from infection and agranulocytosis, lymphoma, leukemia, stomach and breast carcinoma, high-dose steroid |
| **Lymphocytosis** | **Brucellosis, tuberculosis, syphilis**, leukemia, lymphosarcoma |"""),
        _sec("4. Viva Pearls & Must-Draw", """* **Too few, too many, or too lazy** *(TOM p894)*."""),
    ], [
        _cmp("Quantitative versus Qualitative (TOM p894)", "Fault|Example", "Number|Neutropenia", "Function|Lazy leukocyte syndrome"),
        _cmp("Neutrophilia versus Lymphocytosis (TOM p897)", "Cell|Infection", "Neutrophil|Acute and chronic pyogenic (word pyogenic is extra)", "Lymphocyte|Tuberculosis, syphilis, brucellosis"),
    ], "Tree with three branches: fewer cells, more cells, faulty cells, with one white cell drawn on each.", [
        "Two main groups?|Quantitative and qualitative [TOM p894]", "Two qualitative disorders?|Lazy leukocyte and Chediak-Higashi syndromes [TOM p894]", "Causes of eosinophilia?|Allergy, skin disease, parasites and leukemia [TOM p897]", "Causes of lymphocytosis?|Brucellosis, tuberculosis, syphilis and leukemia [TOM p897]", "Cause of neutrophilia?|Acute and chronic infection [TOM p897]", "Which count rises after splenectomy?|Basophils [TOM p897]", "Which count rises with high-dose steroid?|Monocytes [TOM p897]", "Why does exercise raise granulocytes?|Epinephrine is released [TOM p897]", "Endocrine disease with basophilia?|Myxedema [TOM p897]", "Name two neutropenias?|Cyclic and familial [TOM p894]", "Where does infectious mononucleosis stand?|Among qualitative disorders [TOM p894]", "Which blood disease raises eosinophils and basophils?|Polycythemia or leukemia [TOM p897]"]),

    _topic("agranulocytosis", "Agranulocytosis and Neutropenia", _LONG, [
        "Granulocytopenia, agranulocytic angina (TOM p894).",
        "Mild 1000 to 2000, moderate 500 to 1000, severe below 500 (TOM p894).",
        "Drugs are the classic cause (TOM p894).",
        "Necrotic ulcers without inflamed margin or pus (TOM p895).",
        "Stop the drug; antibiotics; GM-CSF (TOM p895)."
    ], "A dirty ulcer with no red border means there are no cells to make the border red (TOM p895).", [
        _lq([("L", "Discuss etiology, clinical features, oral manifestations, differential diagnosis and management of agranulocytosis."), ("S", "(a) Types of neutropenia; (b) Oral lesions of agranulocytosis; (c) Differential diagnosis of necrotic oral ulcer."), ("B", "(1) Agranulocytic angina; (2) Drugs causing agranulocytosis.")],
            [("Agranulocytopenia (TOM)", "It is a serious disease characterized by marked leukopenia with reduction and absence of neutrophilic leukocytes.", "TOM p894"), ("Agranulocytopenia (DMR)", "This is characterized by marked leucopenia with reduction and absence of neutrophilic leukocytes.", "DMR p713")]),
        _sec("2. Types and Etiology", """### Types *(TOM p894; DMR p714)*

| Type | Neutrophils per cubic mm |
| :--- | :--- |
| **Mild** | 1000 to 2000 |
| **Moderate** | 500 to 1000 |
| **Severe** | Below 500 |
| **Agranulocytosis** | None in the smear |

**Primary:** cause unknown. **Secondary:** cause known.

### Causes *(TOM p894-895)*
* **Drugs:** aminophylline, chlorpromazine, **phenylbutazone**, benzene, bismuth, **chloramphenicol, sulfonamides**, cytotoxics, antimetabolites.
* **Lack of B12, folic acid.**
* **Infection:** hepatitis A, varicella zoster; septicemia.
* **Disease:** lupus, **Felty's syndrome**, leukemia, pancytopenia, hypersplenism.
* **Hemodialysis:** complement. **Irradiation:** marrow."""),
        _sec("3. Clinical and Oral Features", """### Body *(TOM p895)*
* More in adult **women**, and in hospital staff who use drug samples.
* Sore throat, **high fever, rigors**, prostration; pale or jaundiced skin.
* Rapid **necrotic ulcers of throat and mouth, little pus**. Without treatment death in **3 to 5 days** from toxemia and septicemia.

### Mouth *(TOM p895)*
* **Gingiva, palate, tonsil, pharynx.** Pain, salivation, spontaneous bleeding.
* Ragged necrotic ulcers, **gray-black membrane**, foul smell, **no inflammation at the margin** (the summary box prints inflamed).
* Spreads fast; supporting tissue and teeth are lost.

### Radiograph *(TOM p895; DMR p714)*
Alveolar bone destroyed; teeth held by soft tissue only; rarely osteomyelitis."""),
        _sec("4. Diagnosis", """### Laboratory *(TOM p895)*
White cells **below 2000**, granulocytes **below 100** per cubic mm. Hemoglobin and platelets normal *(TOM)*; below normal *(DMR p714)*.

### Differential Diagnosis *(TOM p895; DMR p714)*

| Disease | Difference |
| :--- | :--- |
| **Leukemia** | Anemia, purpura, very high white count (printed above 1,000,000), long bleeding and clotting time |
| **Cyclic neutropenia** | Returns every 20 to 25 days |
| **Wegener's granulomatosis** | Kidney and lung |
| **ANUG** | Starts at papilla tips; leukopenia not needed |
| **Necrotizing sialometaplasia** | Painless palatal ulcer, flat border; patient well |
| **Erythema multiforme** | Target lesions |"""),
        _sec("5. Management", """### Medical *(TOM p895)*
* **Remove the offending agent.**
* Red cells if hemoglobin is under 10 g/dL; sometimes white cells.
* **Carbenicillin, methicillin and gentamicin** by injection, with corticosteroid.
* **GM-CSF** after cancer treatment. Splenectomy for recurrent life-threatening infection; drain abscesses.
* No raw or moldy food; soft liquid diet.

### Oral *(TOM p895)*
Antibacterial rinse; **soft splint** with a drug well over palatal ulcers; **5 percent dyclonine and 5 percent diphenhydramine with milk of magnesia** or kaolin-pectin for pain."""),
        _sec("6. Viva Pearls & Must-Draw", """* **No neutrophil: no pus, no red border, no mercy** *(TOM p895)*."""),
    ], [
        _cmp("Agranulocytosis versus ANUG (TOM p895)", "Feature|Agranulocytosis|ANUG", "Site|Gingiva, palate, throat|Papilla tips", "Blood|Leukopenia|Not needed", "Border|Not inflamed|Inflamed (extra)"),
        _cmp("Platelets: Two Books (TOM p895; DMR p714)", "Book|Statement", "TOM|Normal", "DMR|Below normal"),
    ], "Smear with red cells and platelets but no neutrophil, and an open mouth with gray-black ulcers of palate and gingiva without a red border.", [
        "Other name?|Agranulocytic angina [TOM p894]", "Severe neutropenia is below what count?|500 per cubic mm [TOM p894]", "Moderate neutropenia?|500 to 1000 per cubic mm [TOM p894]", "Two classic drugs?|Phenylbutazone and chloramphenicol [TOM p894]", "Who is at occupational risk?|Hospital staff with easy access to drugs [TOM p895]", "First symptoms?|Sore throat, high fever and rigors [TOM p895]", "Appearance of the ulcer?|Ragged, necrotic, gray-black membrane, foul [TOM p895]", "Why no red margin?|Neutrophils are absent, so inflammation is lacking [TOM p895]", "Time to death if untreated?|3 to 5 days [TOM p895]", "Granulocyte count?|Below 100 per cubic mm [TOM p895]", "First step of treatment?|Remove the offending drug [TOM p895]", "Growth factor?|GM-CSF [TOM p895]", "Topical pain relief?|Dyclonine and diphenhydramine in milk of magnesia [TOM p895]"]),

    _topic("cyclic_neutropenia", "Cyclic Neutropenia", _LONG, [
        "Periodic fall of neutrophils from stem cell failure (TOM p896).",
        "One third autosomal dominant (TOM p896).",
        "Every 21 days, for 3 to 5 days (TOM p896).",
        "Painful ragged ulcers with a core; scar in two weeks (TOM p896).",
        "Prepubertal periodontitis (TOM p896)."
    ], "Ulcers that come back on the same day of every third week: count neutrophils weekly (TOM p896).", [
        _lq([("L", "Describe the clinical, oral and radiographic features, diagnosis and management of cyclic neutropenia."), ("S", "(a) Cyclic neutropenia; (b) Prepubertal periodontitis."), ("B", "(1) Length of the cycle; (2) Diagnostic neutrophil count.")],
            [("Cyclic neutropenia", "It is a rare disorder characterized by periodic or cyclic diminution in circulating neutrophils due to failure of stem cells of bone marrow.", "TOM p896")]),
        _sec("2. The Cycle", """### Timing *(TOM p896)*
* **Periodic neutropenia, cyclic hematopoiesis.** One third autosomal dominant; two thirds spontaneous in early childhood.
* Every 2 to 4 weeks, commonly **21 days**, for **3 to 5 days**. Neutrophils **below 500**, even zero. Healthy between attacks.
* Neutrophils fall over 4 to 5 days while **monocytes and lymphocytes rise** *(DMR p715)*."""),
        _sec("3. Clinical and Oral Features", """### Body *(TOM p896)*
Infancy and childhood, both sexes. Fever, sore throat, stomatitis, nodes, headache, arthritis, skin infection, conjunctivitis; less often lung, urinary, rectal and vaginal lesions. **Amyloidosis** from repeated antigenic stimulation.

### Mouth *(TOM p896)*
* Lip, tongue, palate, gums, buccal mucosa.
* Severe **gingivitis**; painful **ragged ulcers with a core-like center**, healing in about 2 weeks **with scarring**.

### Radiograph *(TOM p896)*
Loss of superficial alveolar bone to periodontitis; around many teeth in children: **prepubertal periodontitis**."""),
        _sec("4. Diagnosis and Management", """### Laboratory *(TOM p896)*
Neutrophils **below 500 in three successive cycles**; may vanish for 1 or 2 days.

### Treatment *(TOM p896; DMR p715)*
Antibiotics; corticosteroid, ACTH or testosterone; oral hygiene, recall every **2 to 3 months**; **G-CSF** several times a week, cutting neutropenia from 5 days to 1; splenectomy, nutrition. DMR: no specific treatment."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Twenty-one days well, five days ill** (rounded; *(TOM p896)*)."""),
    ], [
        _cmp("Cyclic Neutropenia versus Aphthae (TOM p896; aphthae extra)", "Feature|Cyclic neutropenia|Minor aphthae", "Interval|Regular|Irregular", "Fever|Yes|No", "Scar|Yes|No"),
        _cmp("Cyclic versus Drug Agranulocytosis (TOM p895-896)", "Feature|Cyclic|Drug", "Onset|Childhood|Adult", "Course|Returns|Single, dangerous"),
    ], "Wave of neutrophil count over 63 days dipping below 500 every 21 days, with an ulcer drawn at each dip.", [
        "Commonest interval?|21 days [TOM p896]", "Length of each episode?|3 to 5 days [TOM p896]", "Neutrophil count in the attack?|Below 500 per cubic mm [TOM p896]", "How many cycles prove it?|Three successive cycles [TOM p896]", "Inheritance?|One third autosomal dominant [TOM p896]", "Age of onset?|Infancy and childhood [TOM p896]", "Which cells rise during the fall?|Monocytes and lymphocytes [TOM p896]", "Describe the ulcer?|Painful, ragged, with a core-like center [TOM p896]", "Does it scar?|Yes, after about two weeks [TOM p896]", "Name for bone loss in children?|Prepubertal periodontitis [TOM p896]", "Late systemic complication?|Amyloidosis [TOM p896]", "Effect of G-CSF?|Shortens neutropenia from 5 days to 1 day [TOM p896]"]),

    _topic("neutropenia_variants", "Chronic Idiopathic Neutropenia and Other Variants", _SHORT, [
        "Chronic idiopathic: maturation arrest; monocytes compensate (TOM p898).",
        "Primary splenic: splenomegaly, polyarthritis (TOM p896).",
        "Childhood type: benign, recovers (TOM p897).",
        "Familial: dominant, furuncles (TOM p897).",
        "Neonatal: fetal-maternal mismatch, 2 to 17 days (TOM p897)."
    ], "Fast bone loss in a healthy young woman with normal total white count: ask for the differential (TOM p898).", [
        _lq([("S", "(a) Chronic idiopathic neutropenia; (b) Variants of neutropenia; (c) Transitory neonatal neutropenia."), ("B", "(1) Maturation arrest; (2) Compensatory monocytosis.")]),
        _sec("2. Chronic Idiopathic Neutropenia", """### Features *(TOM p896, p898)*
* Group: familial, chronic benign, chronic, hyperplastic (as printed) neutropenia. Cause unknown; marrow makes fewer neutrophils.
* **Young adults, mostly female.** Usually no symptoms, because **monocytes compensate**. Some have respiratory infection, otitis media, bronchitis, furuncles.
* **Mouth:** severe, rapid **periodontitis**; intensely red gingiva with granulomatous margins; recession, mobility, tooth loss. **Recurrent ulcers** second; dental abscess, maxillary sinusitis.
* **Marrow:** immature cells normal, mature few: **maturation arrest**. Neutrophils may be below 500.
* **Treatment:** none if silent; **alternate-day corticosteroid** in severe infection."""),
        _sec("3. Other Variants", """### Table *(TOM p896-897)*

| Variant | Features |
| :--- | :--- |
| **Primary splenic** | Mild neutropenia, splenomegaly, myeloid hyperplasia; polyarthritis, oral ulcers, weight loss |
| **Chronic granulocytopenia in children** | Neutrophils destroyed; repeated pyogenic infection; **recovers** |
| **Familial** | Dominant, not sex-linked; mostly silent; periodontal disease, **furuncles**; total count normal |
| **Transitory neonatal** | **Fetal-maternal incompatibility**; skin infection; monocytosis, mild eosinophilia; **2 to 17 days** |"""),
        _sec("4. Viva Pearls & Must-Draw", """* **Monocytes do the work of the missing neutrophils** *(TOM p898)*."""),
    ], [
        _cmp("Benign versus Troublesome (TOM p896-898)", "Variant|Outcome", "Childhood type|Recovers", "Neonatal|2 to 17 days", "Chronic idiopathic|Periodontal destruction"),
        _cmp("Idiopathic versus Cyclic (TOM p896, p898)", "Feature|Idiopathic|Cyclic", "Count|Always low|Dips", "Patient|Young woman|Child"),
    ], "Marrow assembly line that stops before the mature neutrophil, with a monocyte filling the gap, and red granular gingiva.", [
        "What is maturation arrest?|Normal immature cells but few mature neutrophils [TOM p898]", "Who gets chronic idiopathic neutropenia?|Young adults, mostly female [TOM p898]", "Why are most free of symptoms?|Compensatory monocytosis [TOM p898]", "Main oral finding?|Severe rapid periodontal disease [TOM p898]", "Look of the gingiva?|Intensely red with granulomatous margins [TOM p898]", "Treatment in severe infection?|Alternate-day corticosteroid [TOM p898]", "Signs of primary splenic neutropenia?|Splenomegaly, polyarthritis and oral ulcers [TOM p896]", "Outcome of the childhood type?|Complete recovery [TOM p897]", "Inheritance of familial neutropenia?|Dominant, not sex-linked [TOM p897]", "Skin lesion in familial neutropenia?|Furuncles [TOM p897]", "Cause of neonatal neutropenia?|Fetal-maternal incompatibility of neutrophils [TOM p897]", "How long does the neonatal type last?|2 to 17 days [TOM p897]"]),

    _topic("lazy_leukocyte_chediak", "Lazy Leukocyte Syndrome and Chediak-Higashi Syndrome", _LONG, [
        "Lazy leukocyte: chemotaxis lost, killing normal (TOM p897).",
        "Neutrophils 100 to 200 per cubic mm; marrow normal (TOM p897).",
        "Chediak-Higashi: autosomal recessive; giant granules (TOM p897).",
        "Oculocutaneous albinism, infections, photophobia (TOM p897).",
        "Ulcers, gingivitis, glossitis, periodontitis (TOM p897)."
    ], "Pale-haired child with photophobia and lost teeth: look for giant granules in the smear (TOM p897).", [
        _lq([("S", "(a) Lazy leukocyte syndrome; (b) Chediak-Higashi syndrome; (c) Qualitative disorders of neutrophils."), ("B", "(1) Schwachman syndrome; (2) Giant granules.")],
            [("Lazy leukocyte syndrome", "It is a result of loss of chemotactic function of the neutrophil.", "TOM p897"), ("Chediak-Higashi syndrome", "It is a congenital autosomal recessive defect of granulocytes and melanocytes.", "TOM p897")]),
        _sec("2. Lazy Leukocyte Syndrome", """### Features *(TOM p897)*
* Printed also as **Schwachman syndrome**. Neutrophils cannot migrate; **phagocytosis and killing are normal**.
* Seen at **1 to 2 years:** stomatitis, otitis media, bronchitis; recurrent infection. **Mouth:** stomatitis, periodontitis.
* Total white count slightly low; **neutrophils 100 to 200** per cubic mm; mature neutrophils in marrow normal.
* **Antibiotics.**"""),
        _sec("3. Chediak-Higashi Syndrome", """### Features *(TOM p897)*
* Abnormal granules in all granulocytes: poor **chemotaxis and killing**.
* **Oculocutaneous albinism**, photophobia, nystagmus; respiratory and sinus infection; hepatosplenomegaly; cervical nodes; thrombocytopenia; nerve problems; may go with **malignant lymphoma**.
* **Mouth:** ulcers very common, gingivitis, glossitis, tooth loss from periodontitis.
* **Giant abnormal granules** in blood and marrow.
* **Treatment:** prompt antibiotics; vincristine, prednisolone, ascorbic acid tried; HLA-matched marrow or placental blood graft; drain deep abscesses."""),
        _sec("4. Viva Pearls & Must-Draw", """* **One cell will not walk; the other carries its weapons in a knot** *(TOM p897)*."""),
    ], [
        _cmp("Lazy Leukocyte versus Chediak-Higashi (TOM p897)", "Feature|Lazy leukocyte|Chediak-Higashi", "Chemotaxis|Lost|Reduced", "Killing|Normal|Reduced", "Color|Normal (implied)|Albinism", "Smear|Few neutrophils|Giant granules"),
        _cmp("Marrow (TOM p897)", "Disease|Marrow", "Lazy leukocyte|Normal mature neutrophils", "Chediak-Higashi|Giant granules in precursors"),
    ], "Vessel with neutrophils that do not leave toward bacteria; beside it a neutrophil with giant granules and an albino face.", [
        "Defect in lazy leukocyte syndrome?|Loss of chemotaxis [TOM p897]", "Is phagocytosis normal in it?|Yes [TOM p897]", "Age it appears?|1 to 2 years [TOM p897]", "Neutrophil count in it?|100 to 200 per cubic mm [TOM p897]", "Marrow in it?|Normal number of mature neutrophils [TOM p897]", "Inheritance of Chediak-Higashi?|Autosomal recessive [TOM p897]", "Which cells are affected?|Granulocytes and melanocytes [TOM p897]", "Characteristic feature?|Oculocutaneous albinism [TOM p897]", "Smear finding?|Giant abnormal granules [TOM p897]", "Eye signs?|Photophobia and nystagmus [TOM p897]", "Tumor associated?|Malignant lymphoma [TOM p897]", "Oral findings?|Ulcers, gingivitis, glossitis and periodontitis [TOM p897]"]),

    _topic("thrombocytopenic_purpura", "Platelet Disorders and Thrombocytopenic Purpura", _LONG, [
        "Purplish skin and mucosa from extravasated blood (TOM p898).",
        "Signs appear below 100,000 platelets (TOM p898).",
        "Petechiae do not blanch on pressure (TOM p899).",
        "Bleeding time long, clotting time normal (TOM p899-900).",
        "Prednisone, splenectomy, platelets, local hemostasis (TOM p900)."
    ], "Press the spot: it blanches in telangiectasia, never in purpura (TOM p899).", [
        _lq([("S", "(a) **[TB]** Thrombocytopenia purpura; (b) Classification of platelet disorders; (c) Thrombotic thrombocytopenic purpura."), ("L", "Discuss etiology, clinical and oral features, diagnosis and management of thrombocytopenic purpura."), ("B", "(1) Petechiae and ecchymosis; (2) Werlhof's disease; (3) Congenital purpura.")],
            [("Purpura", "Purpura is defined as a purplish discoloration of the skin and mucous membrane due to subcutaneous and submucus extravasation of blood.", "TOM p898"), ("Thrombocytopenic purpura", "It is a disease in which there is an abnormal reduction in the number of circulating blood platelets with normal or raised number of megakaryocytes in the bone marrow.", "TOM p898")], _BOOK),
        _sec("2. Classification of Platelet Disorders", """### List *(TOM p898; DMR p709)*
* **Purpura:** idiopathic; secondary (drugs, infection, autoimmune, radiation, lymphoma); congenital; thrombotic; **thrombocytopathic:** von Willebrand's, Bernard-Soulier, (Wiskott-)Aldrich, Glanzmann's.
* **Thrombocytosis.**"""),
        _sec("3. Etiology", """### Causes *(TOM p898)*
Also **Werlhof's disease, purpura hemorrhagica, primary thrombocytopenic purpura**. Thought **autoimmune:** antibody to one's own platelets.
* **Unknown.** **Less production:** malignant marrow infiltration, cancer drugs, marrow replacement, radiation.
* **Destruction:** immune; **heparin**. **Consumption:** thrombotic type. **Spleen:** sequestration.
* **Disease:** lupus, HIV, leukemia, sarcoma, lymphoma, Hodgkin's, myelofibrosis, uremia, megaloblastic anemia.
* **Drugs:** barbiturates, phenylbutazone, salicylates, diphenhydramine, myelosuppressives.

Defective platelets or capillary fragility also give purpura."""),
        _sec("4. Clinical Features", """### Body *(TOM p898-899)*
* **Petechiae**, bruises, **ecchymosis**, rarely hematoma. Capillaries are not sealed by thrombi.
* Epistaxis, hematuria, melena, eye hemorrhage. **Intracranial** bleeding rare; children: headache, dizziness, confusion.
* **Congenital:** antibody crosses the placenta; seen at 1 to 2 weeks; often mild; platelets normal in **1 to 4 weeks**; intracranial bleeding may kill.
* **Thrombotic:** fibrin-platelet thrombi in arterioles; young adults, more **females**; thrombocytopenia, hemolytic anemia, fever, transient nerve signs, renal failure."""),
        _sec("5. Oral Manifestations", """### Mouth *(TOM p899)*
* Petechiae and ecchymosis at the **junction of hard and soft palate**; tongue.
* **Excessive bleeding after extraction** may be the first sign.
* Petechiae: grouped red spots, 1 mm or less, **do not blanch**.
* Spontaneous gingival bleeding, which may get infected. **Hemorrhagic bullae.**"""),
        _sec("6. Diagnosis and Management", """### Laboratory *(TOM p899-900)*
Platelets usually **below 60,000**; **bleeding time prolonged, clotting time normal**; marrow megakaryocytes increased; iron deficiency after severe bleeding.

### Treatment *(TOM p900)*
* **Young children:** seldom, unless intracranial bleeding.
* **Adults:** prednisone **60 mg** (printed mg/dL) until platelets are normal, then taper.
* No response in **3 to 4 days: splenectomy**. Platelet transfusion. Remove the cause.
* **Local:** fibrin foam, Gelfoam, absorbable cellulose with thrombin; **1.5 percent hydrogen peroxide** rinse."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Skin deep and at once: platelets. Joint deep and later: factors** (rule extra; see hemophilia *(TOM p903)*)."""),
    ], [
        _cmp("Purpura versus Telangiectasia (TOM p899, p905)", "Feature|Purpura|Telangiectasia", "Blanches|No|Yes", "Lesion|Blood outside the vessel|Dilated capillary"),
        _cmp("Purpura versus Hemophilia (TOM p899-903)", "Feature|Purpura|Hemophilia", "Bleeding time|Long|Normal", "Clotting time|Normal|Long", "Typical site|Skin, mucosa|Joint"),
        _cmp("Petechia versus Ecchymosis (TOM p898-899)", "Lesion|Size", "Petechia|1 mm or less", "Ecchymosis|Large"),
    ], "Palate with petechiae at the junction of hard and soft palate, glass slide test, and bars of bleeding and clotting time.", [
        "Define purpura?|Purplish discoloration from blood extravasated into skin and mucosa [TOM p898]", "At what platelet count do signs appear?|Below 100,000 per cubic mm [TOM p898]", "Other name?|Werlhof's disease [TOM p898]", "Megakaryocytes in the marrow?|Normal or raised [TOM p898]", "Commonest oral site of petechiae?|Junction of hard and soft palate [TOM p899]", "Do petechiae blanch?|No [TOM p899]", "First sign in the dental chair?|Excess bleeding after extraction [TOM p899]", "Bleeding time and clotting time?|Bleeding prolonged, clotting normal [TOM p899-900]", "Usual platelet count?|Below 60,000 per cubic mm [TOM p899]", "Drug of choice in adults?|Prednisone [TOM p900]", "When is splenectomy done?|No response to steroid in 3 to 4 days [TOM p900]", "Rinse that may stop gingival bleeding?|1.5 percent hydrogen peroxide [TOM p900]", "How long does congenital purpura last?|1 to 4 weeks [TOM p899]"]),

    _topic("von_willebrand_disease", "Von Willebrand Disease", _LONG, [
        "Pseudohemophilia, vascular hemophilia (TOM p901).",
        "Most common hereditary clotting disorder; autosomal dominant (TOM p901).",
        "Capillary, platelet and coagulation defects together (TOM p901).",
        "Bleeding time long, platelet count normal, factor VIII low (TOM p901).",
        "No aspirin; desmopressin, cryoprecipitate (TOM p901)."
    ], "A girl with heavy periods, nosebleeds and gingival bleeding: normal platelet count does not clear her (TOM p901).", [
        _lq([("L", "Discuss von Willebrand disease."), ("S", "(a) Von Willebrand disease; (b) Difference between von Willebrand disease and hemophilia."), ("B", "(1) Pseudohemophilia; (2) Why aspirin is avoided.")],
            [("Von Willebrand disease", "In it, there is quantitative and qualitative deficiency in larger molecule portion of factor VIII molecule.", "TOM p901")]),
        _sec("2. Defect", """### Three Faults *(TOM p901)*
* Autosomal **dominant**. Faults of **capillaries, platelets and coagulation**. Called rare, and also the most common hereditary clotting disorder.
* **Von Willebrand factor** makes platelets stick to subendothelium and keeps up plasma factor VIII activity."""),
        _sec("3. Clinical and Oral Features", """### Bleeding *(TOM p901)*
* Children and adults, more **females**. Begins early, eases in middle and old age.
* Spontaneous or after minor trauma: **nose, skin, gingiva**; gut, severe menorrhagia.
* **Mouth:** gingival and **post-extraction bleeding**; may be discovered there."""),
        _sec("4. Diagnosis and Management", """### Laboratory *(TOM p901)*
**Bleeding time prolonged; platelet count normal**; poor aggregation, adherence and retention on glass beads; **factor VIII (AHG) low**; prothrombin consumption normal; clotting time usually normal; capillary fragility increased.

### Treatment *(TOM p901)*
* Plasma or **cryoprecipitate** and local hemostasis (viral risk).
* **No aspirin.**
* **Desmopressin** nasal spray for nosebleed.
* **Factor VIII concentrate containing vWF** for major surgery or serious bleeding."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Glue is missing: platelets are there but do not stick** *(TOM p901)*."""),
    ], [
        _cmp("Von Willebrand versus Hemophilia A (TOM p901, p903)", "Feature|Von Willebrand|Hemophilia A", "Inheritance|Autosomal dominant|X-linked recessive", "Sex|Female more|Male", "Bleeding time|Long|Normal", "Factor VIII|Low|Low"),
        _cmp("Von Willebrand versus Thrombocytopenia (TOM p899-901)", "Feature|Von Willebrand|Thrombocytopenia", "Platelet count|Normal|Low", "Bleeding time|Long|Long"),
    ], "Torn vessel: normal platelets held by von Willebrand factor, beside a tear where platelets slide away.", [
        "Other names?|Pseudohemophilia and vascular hemophilia [TOM p901]", "Inheritance?|Autosomal dominant [TOM p901]", "Role of von Willebrand factor?|Platelet adhesion and support of factor VIII [TOM p901]", "Bleeding time?|Prolonged [TOM p901]", "Platelet count?|Normal [TOM p901]", "Which factor is low?|Factor VIII [TOM p901]", "Common bleeding sites?|Nose, skin and gingiva [TOM p901]", "Sex more affected?|Female [TOM p901]", "Which drug is forbidden?|Aspirin [TOM p901]", "What is used as a nasal spray?|Desmopressin [TOM p901]", "Product for major surgery?|Factor VIII concentrate containing vWF [TOM p901]", "Course with age?|Bleeding decreases in middle and old age [TOM p901]"]),

    _topic("platelet_function_disorders", "Wiskott-Aldrich Syndrome and Familial Thrombasthenia (Glanzmann's Disease)", _LONG, [
        "Aldrich: X-linked recessive; thrombocytopenia, eczema, infection (TOM p901).",
        "Aldrich platelets are small (TOM p902).",
        "Glanzmann's: autosomal recessive; aggregation fails (TOM p902).",
        "Glanzmann's: platelet count normal, clot retraction poor (TOM p902).",
        "Both: spontaneous gingival bleeding (TOM p902)."
    ], "Count normal but bleeding time long: ask whether the platelets aggregate (TOM p902).", [
        _lq([("S", "(a) Wiskott-Aldrich syndrome; (b) Glanzmann's disease; (c) Platelet aggregation defects."), ("B", "(1) Platelet size in Aldrich syndrome; (2) Clot retraction in thrombasthenia.")]),
        _sec("2. Aldrich (Wiskott-Aldrich) Syndrome", """### Features *(TOM p901-902)*
* **X-linked recessive** thrombocytopenia. Boils, otitis media, bloody diarrhea, respiratory infection, **eczema**. **Malignant lymphoma** is common.
* Bleeding of nose, skin, gut. **Mouth:** palatal petechiae, spontaneous gingival bleeding.
* **Laboratory:** long bleeding time, anisocytosis; platelets odd in shape and mostly **smaller**; megakaryocytes may be normal, production and maturation poor.
* **Treatment:** antibiotics, local hemostasis."""),
        _sec("3. Familial Thrombasthenia (Glanzmann's Disease)", """### Features *(TOM p902)*
* **Autosomal recessive**; membrane protein defect stops **aggregation**. Both sexes; **menarche** may be critical.
* Severe bleeding, purpura, epistaxis, gut bleeding, some **hemarthrosis**; spontaneous gingival bleeding.
* **Laboratory:** bleeding time long, **clot retraction impaired**, platelet count and clotting time normal; no aggregation with epinephrine, ADP, thrombin.
* **Treatment:** no specific; microfibrillar collagen with fibrinolytic inhibitor in oral surgery; platelet infusion is the heading."""),
        _sec("4. Viva Pearls & Must-Draw", """* **Aldrich: few and small. Glanzmann: enough but not holding hands** *(TOM p902)*."""),
    ], [
        _cmp("Aldrich versus Glanzmann (TOM p901-902)", "Feature|Aldrich|Glanzmann", "Inheritance|X-linked recessive|Autosomal recessive", "Platelet count|Low|Normal", "Infection|Yes|No", "Defect|Production, maturation|Aggregation"),
        _cmp("Glanzmann versus Von Willebrand (TOM p901-902)", "Disease|Platelet step lost", "Glanzmann|Aggregation", "Von Willebrand|Adhesion"),
    ], "Three smears: normal platelets, few tiny platelets, and normal platelets that do not clump.", [
        "Inheritance of Aldrich syndrome?|X-linked recessive [TOM p901]", "Skin disease in it?|Eczema [TOM p901]", "Tumor common in it?|Malignant lymphoma [TOM p901]", "Platelet size in it?|Smaller than normal [TOM p902]", "Oral sign of Aldrich syndrome?|Palatal petechiae [TOM p902]", "Other name of familial thrombasthenia?|Glanzmann's disease [TOM p902]", "Its inheritance?|Autosomal recessive [TOM p902]", "Its defect?|Failure of platelet aggregation from a membrane protein defect [TOM p902]", "Platelet count in it?|Normal [TOM p902]", "Clot retraction in it?|Impaired [TOM p902]", "Critical event in girls?|Menarche [TOM p902]", "Local hemostatic for surgery?|Microfibrillar collagen with fibrinolytic inhibitor [TOM p902]"]),

    _topic("onyalai_thrombocytosis", "Onyalai and Thrombocytosis", _SHORT, [
        "Onyalai means blood blister; variant of ITP in Africa (TOM p902).",
        "Second decade, more females (TOM p902).",
        "Thrombocytosis: too many platelets, yet bleeding (TOM p902-903).",
        "Elderly; epistaxis, gut bleeding, thrombosis (TOM p903).",
        "Radioactive phosphorus, cytotoxics, small aspirin dose (TOM p903)."
    ], "Too many platelets can bleed as badly as too few, because they do not work (TOM p903).", [
        _lq([("S", "(a) Onyalai; (b) Thrombocytosis."), ("B", "(1) Meaning of onyalai; (2) Bleeding time in thrombocytosis.")]),
        _sec("2. Onyalai", """### Features *(TOM p902)*
* **Blood blister.** Variant of idiopathic thrombocytopenic purpura; linked to traditional diet and life in Southern and East Africa.
* Any time after 6 months, mostly **second decade**, female predilection.
* Sudden **hemorrhagic bullae of skin and oral mucosa**, then epistaxis or frank oral bleeding. Subconjunctival, gut, urinary, vaginal and brain bleeding; repeated attacks cause anemia.
* **Treatment:** corticosteroid, blood and platelet transfusion."""),
        _sec("3. Thrombocytosis (Thrombocythemia)", """### Features *(TOM p902-903)*
* Platelets above the printed limit of 1000 x 10^6/dL. **Primary and secondary:** polycythemia, myeloid leukemia, anemia, tuberculosis, sarcoidosis, hyperadrenalism, rheumatoid arthritis, bronchial carcinoma.
* Rare, **elderly**; bleeding and thrombosis. Epistaxis, gut, genitourinary, brain and skin bleeding.
* **Mouth:** spontaneous gingival bleeding; prolonged bleeding after extraction.
* **Laboratory:** count high, aggregation abnormal; clotting and prothrombin time normal; **bleeding time often prolonged**.
* **Treatment:** cytotoxics, heparin, corticosteroid, small-dose aspirin; **radioactive phosphorus**."""),
        _sec("4. Viva Pearls & Must-Draw", """* **Many workers, no work** *(TOM p903)*."""),
    ], [
        _cmp("Onyalai versus Thrombocytosis (TOM p902-903)", "Feature|Onyalai|Thrombocytosis", "Platelets|Low|High", "Age|Second decade|Elderly", "Lesion|Hemorrhagic bulla|Gingival bleeding"),
        _cmp("Primary versus Secondary Thrombocytosis (TOM p902-903)", "Type|Cause", "Primary|Not stated", "Secondary|Polycythemia, leukemia, infection, carcinoma"),
    ], "Tongue and cheek with dark blood blisters; beside it a vessel crowded with platelets and a leaking gingiva.", [
        "Meaning of onyalai?|Blood blister [TOM p902]", "Where is it seen?|Southern and East Africa [TOM p902]", "Which disease is it a variant of?|Idiopathic thrombocytopenic purpura [TOM p902]", "Age most affected by onyalai?|Second decade [TOM p902]", "Typical lesion?|Sudden hemorrhagic bulla [TOM p902]", "Treatment of onyalai?|Corticosteroid with blood and platelet transfusion [TOM p902]", "Other name of thrombocytosis?|Thrombocythemia [TOM p902]", "Age in thrombocytosis?|Elderly [TOM p903]", "Bleeding time in thrombocytosis?|Often prolonged [TOM p903]", "Clotting time in thrombocytosis?|Normal [TOM p903]", "Radioactive treatment?|Radioactive phosphorus [TOM p903]", "Why does it bleed?|Aggregation is abnormal [TOM p903]"]),

    _topic("hemophilia", "Hemophilia A and B", _LONG, [
        "Hemophilia A: factor VIII; B (Christmas disease): factor IX (TOM p903).",
        "X-linked recessive: males suffer, females carry (TOM p903).",
        "A is 10 times commoner than B (TOM p903).",
        "Hemarthrosis is the commonest sign (TOM p903).",
        "Clotting time long; bleeding time, platelets, prothrombin time normal (TOM p903)."
    ], "A normal bleeding time does not rule out hemophilia: the platelet plug holds, the clot fails later (TOM p903).", [
        _lq([("L", "**[TB]** Enumerate clotting factors and discuss in detail hemophilia."), ("S", "(a) Christmas disease; (b) Oral manifestations of hemophilia; (c) Laboratory diagnosis of hemophilia."), ("B", "(1) Pseudotumor of hemophilia; (2) Grades of hemophilia; (3) DDAVP.")],
            [("Hemophilia", "It is a hereditary disorder of blood coagulation characterized by excessive hemorrhage due to a prolonged coagulation time.", "TOM p903")], _BOOK),
        _sec("2. Types", """### A and B *(TOM p903)*

| Feature | Hemophilia A | Hemophilia B |
| :--- | :--- | :--- |
| **Lack of** | Factor **VIII** | Factor **IX**, absent or not working |
| **Other name** | Classic (extra) | **Christmas disease** |
| **Frequency** | 10 times commoner | Very rare |
| **Inheritance** | X-linked recessive | X-linked recessive |

### Severity by AHG *(TOM p903)*

| Grade | AHG |
| :--- | :--- |
| **Mild** | Less than 4 percent |
| **Moderate** | 1 to 3 percent |
| **Moderate to severe** | 0.0 to 0.9 percent |
| **Severe** | 0 percent |"""),
        _sec("3. Clinical Features", """### Body *(TOM p903)*
* After **6 months**, when the child moves and falls.
* **Hemarthrosis:** commonest; spontaneous, warm, with muscle spasm; repeated bleeding cripples the joint.
* Bleeding under skin, into organs and muscle. Intracranial rare unless injured.
* **Pseudotumor of hemophilia:** tumor-like mass from tissue bleeding."""),
        _sec("4. Oral Manifestations", """### Mouth *(TOM p903)*
* Persistent bleeding sites: **frenum of the lip and tongue**. Oral injury may lead to the diagnosis.
* **Prolonged bleeding after extraction**; also with eruption and exfoliation; gingival injury.
* **Hematoma of the floor of the mouth** may spread to the larynx: airway danger."""),
        _sec("5. Diagnosis", """### Laboratory *(TOM p903)*
**Clotting time prolonged. Bleeding time, platelet count, prothrombin time normal.** Prothrombin consumption and partial thromboplastin time may be long in severe cases. A and B are separated by modified prothrombin consumption or partial thromboplastin tests."""),
        _sec("6. Management", """### Medical *(TOM p903-904)*
* **Fresh frozen plasma:** risks are hypovolemia (as printed), allergy, hepatitis, hemolytic anemia, factor VIII antibodies.
* **Factor VIII concentrate:** dose by site and type of bleeding.

| Bleeding | Factor VIII activity to reach |
| :--- | :--- |
| **Mild** | 30 to 40 percent |
| **Severe** | At least 50 percent |
| **Life threatening** | 80 to 100 percent |

* Before extraction: **DDAVP with tranexamic acid and epsilon aminocaproic acid** to spare blood products.
* Genetic counseling; rehabilitation."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Eight is A, nine is B, and the mother carries both** *(TOM p903)*."""),
    ], [
        _cmp("Hemophilia versus Purpura (TOM p899, p903)", "Feature|Hemophilia|Purpura", "Clotting time|Long|Normal", "Bleeding time|Normal|Long", "Sign|Joint bleeding|Petechiae"),
        _cmp("Hemophilia versus Parahemophilia (TOM p903-904)", "Feature|Hemophilia|Parahemophilia", "Factor|VIII or IX|V", "Sex|Male|Both", "Prothrombin time|Normal|Long"),
    ], "Family tree with carrier mother and affected son; swollen knee; bars showing long clotting time and normal bleeding time.", [
        "Factor lacking in hemophilia A?|VIII [TOM p903]", "Factor lacking in hemophilia B?|IX [TOM p903]", "Other name of hemophilia B?|Christmas disease [TOM p903]", "Inheritance?|X-linked recessive [TOM p903]", "Who carries the trait?|Females [TOM p903]", "Commonest manifestation?|Hemarthrosis [TOM p903]", "What is a pseudotumor of hemophilia?|A tumor-like mass from tissue hemorrhage [TOM p903]", "Oral sites of persistent bleeding?|Frenum of the lip and tongue [TOM p903]", "Danger of hematoma in the floor of the mouth?|Spread to the larynx with respiratory embarrassment [TOM p903]", "Clotting time?|Prolonged [TOM p903]", "Bleeding time?|Normal [TOM p903]", "AHG in the severe grade?|0 percent [TOM p903]", "Factor VIII level for severe bleeding?|At least 50 percent [TOM p904]", "Drugs that spare blood products?|DDAVP with tranexamic and epsilon aminocaproic acid [TOM p904]"]),

    _topic("hemophilia_dental", "Dental Management of Hemophilia", _LONG, [
        "No block without prior replacement in severe cases (TOM p904).",
        "Intrapulpal, intraligamentary, papillary injection (TOM p904).",
        "Endodontics preferred; stay inside the apex (TOM p904).",
        "Rubber dam; dentures well tolerated (TOM p904).",
        "No aspirin, NSAID, intramuscular injection or electrosurgery (TOM p904)."
    ], "Save the tooth by root canal treatment: the safest extraction is the one not done (TOM p904).", [
        _lq([("L", "Describe the dental management of a patient with hemophilia."), ("S", "(a) Local anesthesia in hemophilia; (b) Extraction in a hemophiliac; (c) Local hemostatic measures."), ("B", "(1) Drugs to avoid in hemophilia; (2) Why electrosurgery is avoided.")]),
        _sec("2. Anesthesia", """### Choice *(TOM p904)*
* Local anesthesia is contraindicated in severe hemophilia. The page prints with prior replacement; **without** prior replacement is meant (extra).
* If needed: **intrapulpal, intraligamentary, papillary**.
* Sedation: diazepam, or nitrous oxide and oxygen (printed NO2/O2)."""),
        _sec("3. By Procedure", """### Table *(TOM p904)*

| Branch | Rule |
| :--- | :--- |
| **Endodontics** | Acceptable; do not pass the apex. Canal bleeding: **1:1000 epinephrine** on a paper point |
| **Restorative** | **Rubber dam**; if not possible, epinephrine hemostatic cord in the sulcus before crown or inlay margins |
| **Prosthodontics** | Complete dentures well tolerated; partial dentures too, with meticulous hygiene, as clasps trap food |
| **Periodontics** | Conservative treatment rather than gingival or osseous surgery |
| **Oral surgery** | Pressure packs, oxidized cellulose with bovine thrombin, vasoconstrictor, suture, topical thrombin, absorbable hemostatic; then a **splint** over the socket, antifibrinolytic and **soft diet** |"""),
        _sec("4. What to Avoid", """### Four *(TOM p904)*
* **Aspirin and other NSAIDs:** inhibit platelets.
* **Intramuscular injection:** hematoma.
* **Electrosurgery:** necrosis and later bleeding.
* **Overinstrumentation** past the apex."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Replace, press, pack, splint, soft diet** *(TOM p904)*."""),
    ], [
        _cmp("Safe versus Unsafe Injection (TOM p904)", "Safer|Risky", "Intraligamentary|Nerve block without replacement (implied)", "Papillary, intrapulpal|Intramuscular"),
        _cmp("Endodontics versus Extraction (TOM p904)", "Choice|Bleeding risk", "Endodontics|Small, controlled on a paper point", "Extraction|High; needs replacement and local measures"),
    ], "Socket packed with oxidized cellulose and thrombin, sutured, covered by a splint; beside it a tooth isolated with rubber dam.", [
        "Preferred injections?|Intrapulpal, intraligamentary and papillary [TOM p904]", "Sedation allowed?|Diazepam or nitrous oxide with oxygen [TOM p904]", "How is bleeding in the canal stopped?|1:1000 epinephrine on a paper point [TOM p904]", "Why use rubber dam?|To prevent trauma to soft tissue [TOM p904]", "Are complete dentures tolerated?|Yes, well [TOM p904]", "Danger of a clasp?|Traps food and causes gingivitis with bleeding [TOM p904]", "Preferred periodontal treatment?|Conservative [TOM p904]", "What is put in the socket?|Oxidized cellulose with bovine thrombin [TOM p904]", "Why a splint?|To protect the clot [TOM p904]", "Which drugs are avoided?|Aspirin and other NSAIDs [TOM p904]", "Why no intramuscular injection?|Hematoma [TOM p904]", "Why no electrosurgery?|Tissue necrosis with later hemorrhage [TOM p904]"]),

    _topic("factor_v_fibrinogen", "Parahemophilia (Factor V Deficiency) and Hypofibrinogenemia", _SHORT, [
        "Parahemophilia: factor V, autosomal dominant, both sexes (TOM p904).",
        "Clotting and prothrombin time long; bleeding time normal (TOM p904).",
        "Hypofibrinogenemia: little or no fibrinogen (TOM p904).",
        "Congenital recessive, or acquired by consumption (TOM p904).",
        "Its clotting and prothrombin times are infinite (TOM p905)."
    ], "Blood in the tube that never clots at all: no fibrinogen (TOM p905).", [
        _lq([("S", "(a) Parahemophilia; (b) Hypofibrinogenemia."), ("B", "(1) Factor lacking in parahemophilia; (2) Clotting time in hypofibrinogenemia.")],
            [("Hypofibrinogenemia", "It is uncommon disease in which patient has little or no fibrinogen present, in either his plasma or tissue.", "TOM p904")]),
        _sec("2. Factor V Deficiency", """### Features *(TOM p904)*
* Lack of **proaccelerin**; autosomal **dominant**; both sexes; like hemophilia.
* Epistaxis, gut bleeding, menorrhagia; ecchymosis and hematomas (printed hamartomas); petechiae rare; eye and brain hemorrhage.
* **Mouth:** gingival bleeding, long bleeding after extraction.
* **Clotting and prothrombin time long; bleeding time normal.**
* **Transfusion, fresh frozen plasma.**"""),
        _sec("3. Hypofibrinogenemia", """### Features *(TOM p904-905)*
* **Congenital:** rare, autosomal recessive. **Acquired:** consumption in intravascular clotting, poor formation, or digestion by fibrinolytic or proteolytic enzymes.
* Both sexes, slightly more males. Severe bleeding for life; cannot be told from hemophilia clinically. Epistaxis, gut, brain; ecchymosis; petechiae rare.
* **Mouth:** as above.
* **Bleeding time normal or slightly long; prothrombin and clotting time infinite.**
* **Concentrated fibrinogen** in bleeding episodes."""),
        _sec("4. Viva Pearls & Must-Draw", """* **No fibrinogen, no net, no clot** *(TOM p905)*."""),
    ], [
        _cmp("Parahemophilia versus Hypofibrinogenemia (TOM p904-905)", "Feature|Factor V lack|Fibrinogen lack", "Inheritance|Dominant|Recessive or acquired", "Clotting time|Long|Infinite", "Treatment|Fresh frozen plasma|Fibrinogen"),
        _cmp("Prothrombin Time (TOM p903-905)", "Disease|Result", "Hemophilia|Normal", "Factor V lack|Long", "Hypofibrinogenemia|Infinite"),
    ], "Three tilted test tubes: firm clot, slow clot, and blood that stays liquid.", [
        "Factor lacking in parahemophilia?|Factor V, proaccelerin [TOM p904]", "Its inheritance?|Autosomal dominant [TOM p904]", "Sexes affected?|Both [TOM p904]", "Bleeding time in it?|Normal [TOM p904]", "Prothrombin time in it?|Prolonged [TOM p904]", "Its treatment?|Fresh frozen plasma [TOM p904]", "What is lacking in hypofibrinogenemia?|Fibrinogen [TOM p904]", "Inheritance of the congenital type?|Autosomal recessive [TOM p904]", "How is it acquired?|Consumption, poor formation or digestion of fibrinogen [TOM p904]", "Clotting time in it?|Infinite [TOM p905]", "Which disease does it resemble?|Hemophilia [TOM p905]", "Its treatment?|Concentrated fibrinogen [TOM p905]"]),

    _topic("macroglobulinemia", "Macroglobulinemia of Waldenstrom", _SHORT, [
        "Plasma cell dyscrasia with bleeding (TOM p905).",
        "IgM macroglobulin binds clotting factors (TOM p905).",
        "Over 50 years, both sexes (TOM p905).",
        "Oozing gingiva, bleeding painful ulcers (TOM p905).",
        "ESR extremely high; serum gels on cooling (TOM p905)."
    ], "Continuous ooze from the gums in an elderly patient with a very high ESR (TOM p905).", [
        _lq([("S", "(a) Macroglobulinemia; (b) Why macroglobulinemia bleeds."), ("B", "(1) Immunoglobulin in macroglobulinemia; (2) Bing-Neel syndrome.")]),
        _sec("2. Nature and Etiology", """### Mechanism *(TOM p905)*
Complex of abnormal **IgM** macroglobulin with **clotting factors** inactivates them.

### Views on Cause *(TOM p905)*
Variant of **multiple myeloma** or plasmacytoma; **Bing-Neel syndrome** (hyperglobulinemia with central nervous system involvement on a toxic-infectious basis); altered immunity."""),
        _sec("3. Features", """### Body *(TOM p905)*
Over **50 years**, seldom under 40; sexes equal. Weakness, weight loss, pallor, lymphadenopathy, hepatomegaly, epistaxis, subarachnoid and ocular hemorrhage.

### Mouth *(TOM p905)*
Spontaneous gingival hemorrhage with continued **oozing**; bleeding ulcers on tongue, palate, buccal mucosa or gingiva; painful hyperemic edematous areas."""),
        _sec("4. Diagnosis and Management", """### Laboratory *(TOM p905)*
Hemoglobin **4 to 6 g/dL**; **ESR extremely high**; euglobulins; serum **gels on cooling**; high viscosity. White count, clotting, bleeding and prothrombin times normal; sometimes lymphocytosis, neutropenia, thrombocytopenia.

### Treatment *(TOM p905)*
**Chlorambucil** in high dose; repeated **plasmapheresis** for the time being."""),
        _sec("5. Viva Pearls & Must-Draw", """* **The factors are there but handcuffed** *(TOM p905)*."""),
    ], [
        _cmp("Macroglobulinemia versus Hemophilia (TOM p903, p905)", "Feature|Macroglobulinemia|Hemophilia", "Age|Over 50|Infancy", "Factors|Inactivated|Lacking", "Clotting time|Normal|Long"),
        _cmp("Chlorambucil versus Plasmapheresis (TOM p905)", "Treatment|Effect", "Chlorambucil|Prolonged remission", "Plasmapheresis|Temporary"),
    ], "Star-shaped IgM holding clotting factors, tube of gelled serum, and gingiva oozing blood.", [
        "Which immunoglobulin?|IgM [TOM p905]", "Why does the patient bleed?|IgM complexes inactivate clotting factors [TOM p905]", "Age?|Over 50 years [TOM p905]", "ESR?|Extremely high [TOM p905]", "What happens to cooled serum?|It gels [TOM p905]", "Hemoglobin?|Near 4 to 6 g per dL [TOM p905]", "Clotting and bleeding time?|Normal [TOM p905]", "Gingival sign?|Spontaneous bleeding with continued oozing [TOM p905]", "Which tumor is it a variant of?|Multiple myeloma [TOM p905]", "Drug?|Chlorambucil [TOM p905]", "Temporary treatment?|Plasmapheresis [TOM p905]", "What is Bing-Neel syndrome?|Hyperglobulinemia with central nervous system involvement [TOM p905]"]),

    _topic("hereditary_hemorrhagic_telangiectasia", "Hereditary Hemorrhagic Telangiectasia (Osler-Rendu-Weber Syndrome)", _LONG, [
        "Osler, 1901; autosomal dominant (TOM p905).",
        "Dilated superficial capillaries of skin and mucosa (TOM p905).",
        "Blanches on pressure; like a crushed spider (TOM p905).",
        "Epistaxis; oral bleeding many times a day (TOM p905).",
        "Pressure, sclerosant, cautery, septal dermoplasty (TOM p906)."
    ], "Red dots on the lip that blanch under glass, with nosebleeds: warn everyone before scaling (TOM p905).", [
        _lq([("L", "Discuss hereditary hemorrhagic telangiectasia with its oral manifestations and management."), ("S", "(a) Osler-Rendu-Weber syndrome; (b) Telangiectasia and purpura."), ("B", "(1) Crushed spider appearance; (2) Septal dermoplasty.")],
            [("Telangiectasia", "Telangiectasia represents permanently enlarged capillaries that are localized superficially, just under the skin and mucosa.", "TOM p905")]),
        _sec("2. Clinical Features", """### Lesion *(TOM p905)*
* May be present in childhood; mostly from **puberty**, worse with age.
* **Face, fingers, toes, oral mucosa.**
* **Cherry-red to purplish macule or papule, like a crushed spider.** Blanches on pressure and refills.
* Bleeds at slight trauma from **rupture of weak capillaries**, not from factor lack. **Epistaxis**; severe gut bleeding."""),
        _sec("3. Oral Manifestations", """### Mouth *(TOM p905)*
**Lips and tongue** most. Cherry-red, slightly raised, pinpoint or larger. Severe bleeding several times a day for weeks; a **gush** on touching with cotton. Hemorrhage may meet dental treatment that enters the area."""),
        _sec("4. Diagnosis and Management", """### Basis *(TOM p906)*
Defect of **endothelial cells** that lets them detach, or of the perivascular tissue bed.

### Treatment *(TOM p906)*
* **Pressure packs**, chiefly nasal. **Septal dermoplasty:** mucosa replaced by skin graft.
* **Sclerosing agent:** sodium morrhuate or sodium tetradecyl sulfate.
* **Electrocautery**, also preventive; **laser**.
* Progesterone, estrogen, iron, transfusion if severe."""),
        _sec("5. Viva Pearls & Must-Draw", """* **The blood is normal; the pipe is weak** *(TOM p905-906)*."""),
    ], [
        _cmp("Telangiectasia versus Hemangioma (TOM p905-906)", "Feature|Telangiectasia|Hemangioma", "Size|Small|Larger", "Course|Worse with age|Tends to shrink at puberty", "Origin|Hereditary|Congenital malformation"),
        _cmp("Telangiectasia versus Purpura (TOM p899, p905)", "Feature|Telangiectasia|Purpura", "Pressure|Blanches|Does not", "Fault|Vessel wall|Platelets"),
    ], "Lip and tongue with cherry-red spider spots, one pressed under glass and blanched; enlarged capillary under thin epithelium.", [
        "Eponym?|Osler-Rendu-Weber syndrome [TOM p905]", "First described when?|1901 [TOM p905]", "Inheritance?|Autosomal dominant [TOM p905]", "What is telangiectasia?|Permanently enlarged superficial capillaries [TOM p905]", "What does the lesion resemble?|A crushed spider [TOM p905]", "Effect of pressure?|It blanches [TOM p905]", "Common oral sites?|Lips and tongue [TOM p905]", "Commonest bleeding?|Epistaxis [TOM p905]", "Is there a factor deficiency?|No, weak capillaries rupture [TOM p905]", "Two sclerosing agents?|Sodium morrhuate and sodium tetradecyl sulfate [TOM p906]", "What is septal dermoplasty?|Replacing nasal mucosa with a skin graft [TOM p906]", "Basic defect?|Endothelial cell or perivascular support [TOM p906]"]),

    _topic("rare_hemorrhagic_disorders", "Rare Hemorrhagic Disorders, DIC and Anticoagulant Bleeding", _LONG, [
        "Hemophilia C: factor XI, autosomal dominant, erratic (TOM p906).",
        "Factor XIII lack: bleeding delayed 24 to 36 hours (TOM p906).",
        "DIC: clotting factors and platelets used up (TOM p906).",
        "Hemangioma shrinks at puberty (TOM p906).",
        "Heparin: protamine. Coumarin: vitamin K1 in 12 to 24 hours (TOM p906)."
    ], "Bleeding that starts the day after a clean extraction: think of factor XIII (TOM p906).", [
        _lq([("L", "Discuss hemorrhage in patients on anticoagulant therapy and its management in dental practice."), ("S", "(a) Disseminated intravascular coagulation; (b) Hemophilia C; (c) Fibrin stabilizing factor deficiency."), ("B", "(1) Antidote of heparin; (2) Antidote of coumarin.")]),
        _sec("2. Factor Deficiencies", """### Table *(TOM p906)*

| Disorder | Key facts |
| :--- | :--- |
| **Hypoprothrombinemia** | Lack of prothrombin; also of V, VII, X, fibrinogen, or circulating inhibitors. Like mild hemophilia; after trauma |
| **Factor XI deficiency (hemophilia C)** | Autosomal dominant; erratic; may bleed severely after minor surgery though earlier operations were safe |
| **Factor XIII deficiency** | Autosomal recessive, **consanguinity**. Fibrin breaks up. Postsurgical bleeding **delayed 24 to 36 hours**, hemarthrosis, poor healing. **Bleeding and clotting time normal.** Factor XIII before surgery |"""),
        _sec("3. DIC and Hemangioma", """### Disseminated Intravascular Coagulation *(TOM p906)*
Acquired; usually acute and severe, sometimes chronic. **Fibrinogen, prothrombin, factors V and VIII, and platelets** are depleted.

### Hemangiomata *(TOM p906)*
Congenital malformations, larger than telangiectasia; tend to shrink at puberty; large ones persist. Macular or pedunculated; macules bleed less. Lip, gingiva, tongue, buccal mucosa or **within jaw bone:** mobile teeth, bleeding from the gingival crevice, cortical expansion. **Sclerosant** injection."""),
        _sec("4. Anticoagulant Bleeding", """### Iatrogenic *(TOM p906)*
Given for myocardial infarction, cerebrovascular accident, pulmonary embolism.

| Feature | Heparin | Bishydroxycoumarin group |
| :--- | :--- | :--- |
| **Use** | Less | Ambulatory patients |
| **Dental bleeding** | Topical thrombin | Topical thrombin |
| **Reversal** | **Protamine** (printed factor IV protamine) | **Vitamin K1** intramuscular, 12 to 24 hours |
| **Emergency** | Protamine | Plasma transfusion |

Dose changes only with the **physician**."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Protamine for heparin at once; vitamin K for coumarin by tomorrow** *(TOM p906)*."""),
    ], [
        _cmp("Heparin versus Coumarin (TOM p906)", "Drug|Antidote|Speed", "Heparin|Protamine|Fast (implied)", "Coumarin|Vitamin K1|12 to 24 hours"),
        _cmp("Hemophilia A, B, C (TOM p903, p906)", "Type|Factor|Inheritance", "A|VIII|X-linked", "B|IX|X-linked", "C|XI|Autosomal dominant"),
    ], "Time line after extraction with factor XIII bleeding at 24 to 36 hours, and two drug bottles joined to their antidotes.", [
        "Factor lacking in hemophilia C?|XI [TOM p906]", "Inheritance of hemophilia C?|Autosomal dominant [TOM p906]", "When does factor XIII bleeding start?|24 to 36 hours after surgery [TOM p906]", "Tests in factor XIII deficiency?|Bleeding and clotting time are normal [TOM p906]", "What is used up in DIC?|Fibrinogen, prothrombin, factors V and VIII and platelets [TOM p906]", "What happens to hemangioma at puberty?|It tends to shrink [TOM p906]", "Signs of hemangioma in the jaw?|Mobile teeth, crevicular bleeding and cortical expansion [TOM p906]", "Antidote of heparin?|Protamine [TOM p906]", "Antidote of coumarin?|Vitamin K1 [TOM p906]", "How long does vitamin K take?|12 to 24 hours [TOM p906]", "Emergency treatment in coumarin bleeding?|Plasma transfusion [TOM p906]", "Local agent for both?|Topical thrombin [TOM p906]", "Who changes the dose?|The physician [TOM p906]"]),
]
