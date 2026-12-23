# -*- coding: utf-8 -*-
"""
Oral Medicine and Radiology Pro - Part A: Oral Medicine
TOM Reference Chapter 23: Salivary Gland Disorders (PDF pages 624-661)
merged with DMR Reference Chapter 35: Salivary Gland Disorders (PDF pages 866-896)

Essay topics:
1. Development and Anatomy of the Major Salivary Glands
2. Minor Salivary Glands
3. Saliva: Composition, Collection and Functions
4. Examination of the Salivary Glands and Differential Diagnosis of Enlargement
5. Classification of Salivary Gland Disorders and Choice of Test
6. Plain Films and Sialography
7. Pathological Sialographic Appearances and Interventional Sialography
8. Ultrasonography, Scintigraphy and Flow-rate Studies
9. CT and MRI of the Salivary Glands
10. Developmental Disorders
11. Developmental Salivary Gland Defect (Stafne's Cyst)
12. Sialorrhea
13. Xerostomia: Etiology and Clinical Features
14. Xerostomia: Management
15. Sialolithiasis: Etiology and Clinical Features
16. Sialolithiasis: Radiology, Differential Diagnosis and Management
17. Mucus Plug, Stricture, Sialodochitis and Parotid Fistula
18. Mucocele, Salivary Duct Cyst and Imaging of Cysts
19. Ranula
20. Sialosis, Allergic Sialadenitis and Nutritional Enlargement
21. Mumps and Cytomegalovirus Disease
22. Acute Bacterial Sialadenitis
23. Chronic Bacterial and Chronic Sclerosing Sialadenitis
24. Sjogren's Syndrome: Pathogenesis and Clinical Features
25. Sjogren's Syndrome: Radiology, Investigations and Management
26. Mikulicz's Disease, Uveoparotid Fever and Recurrent Parotitis
27. Classification and Staging of Salivary Gland Tumors
28. Pleomorphic Adenoma
29. Warthin's Tumor and Oncocytoma
30. Basal Cell and Canalicular Adenoma, Myoepithelioma, Ductal Papilloma
31. Hemangioma and Other Connective Tissue Tumors
32. Mucoepidermoid Carcinoma: Peripheral and Central
33. Acinic Cell Tumor, Adenoid Cystic Carcinoma and Adenocarcinoma
34. Malignant Pleomorphic Adenoma, Other Carcinomas and Metastasis
35. Necrotizing Sialometaplasia and Minor Salivary Gland Tumors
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


_CAT = "Oral Medicine: Salivary Glands and Sinus"
_PRED = "### Likely Questions (Predicted - No Past University Papers in Workspace)"
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p661, Marked TB; Others Predicted)"
_VIEW = "View the vector diagram in the **Diagrams & Spotters** tab."


def _topic(tid, title, badge, points, pearl, sections, comparisons, must_draw, viva):
    words = sum(len(s["content"].split()) for s in sections)
    return {
        "id": "om_m23_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl, "sections": sections,
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [
    _topic("gland_anatomy", "Development and Anatomy of the Major Salivary Glands", _LONG, [
        "All three major glands arise from oral ectodermal epithelium buds growing into mesenchyme (TOM p625).",
        "Parotid and submandibular buds: 6th week; sublingual: 8th week (TOM p625).",
        "Parotid: largest, about 15 grams, inverted flattened pyramid, split by the facial nerve (TOM p625).",
        "Stensen's duct opens opposite the upper second molar; Wharton's duct at the sublingual papilla (TOM p625-626).",
        "Both ducts are about 5 cm long; the wall of Wharton's duct is much thinner (TOM p625-626)."
    ], "Stensen's duct opens opposite the upper second molar. Dry the cheek there, press the gland from behind forwards and watch the opening (TOM p625, p628).", [
        _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Long Essay (15 Marks):** Describe the development and surgical anatomy of the major salivary glands with their ducts.
* **Short Notes (5 Marks each):** (a) Parotid gland; (b) Stensen's duct; (c) Submandibular gland and Wharton's duct; (d) Sublingual gland; (e) Development of salivary glands.
* **Brief Answers (2 Marks each):** (1) Accessory parotid; (2) Bartholin's duct; (3) Nerve supply of the parotid; (4) Lymph drainage of the submandibular gland; (5) Exocrine gland.

### Say It Word for Word
* **Exocrine glands:** "These are the glands whose products are carried away by the ducts leading from the gland" *(TOM p625)*
* **Major salivary gland:** "These are large salivary glands which are located outside the oral cavity and convey their secretions through their ducts" *(TOM p625)*
* **Minor salivary gland:** "These are smaller salivary glands confined to the mucus and submucus coat of the oral cavity." *(TOM p625)*
* **Major glands (DMR):** "These are paired glands located at some distance from the oral mucosa with which they connect by extraglandular ducts." *(DMR p866)*"""),
        _sec("2. Development", """### Buds and Dates *(TOM p625)*
The parotid, submandibular and sublingual glands originate in a uniform manner: oral ectodermal epithelium buds invade the underlying mesenchyme.

| Gland | Site of the bud | Time | What happens next |
| :--- | :--- | :--- | :--- |
| **Parotid** | Lateral aspect of the stomodeum: inner cheek near the angles of the mouth | **6th week** of intrauterine life; first to appear | Grows back toward the ear; the cord branches and canalizes into acini and ducts. Lobules form in the stroma and become encapsulated. The adult duct traces the path of the embryonic cord |
| **Submandibular** | Floor of the stomodeum: grouped series of epithelial ridges on either side of the midline | **6th week** | The cord grows back beneath the developing mandible, branches and canalizes. The stroma separates off the lobules and gives the capsule |
| **Sublingual** | Floor of the stomodeum, just lateral to the submandibular anlage | **8th week**; about **ten** buds | Branches canalize to give a number of ducts that open independently beneath the tongue |
| **Minor glands** | Oral ectodermal and endodermal epithelium | **Third month** of life; labial glands in the **9th week**, mature by the **25th week** | See the topic on minor glands |"""),
        _sec("3. Classification of Salivary Glands", """### Groups *(TOM p625)*
1. **By route of secretion**
    * **Exocrine:** products carried away by ducts.
    * **Mesocrine:** the secretory products pass through the cell walls, losing the cytoplasm.
2. **By secretion**
    * **Serous:** thin watery secretion.
    * **Mucus:** thick, viscous substance called mucus.
    * **Seromucus:** serous and mucus in varying quantities.
3. **By size:** **major** (parotid, submandibular, sublingual) and **minor**."""),
        _sec("4. Parotid Gland", """### Anatomy *(TOM p625, DMR p866-867)*
The name comes from *para* (around) and *otic* (ear). It is the largest salivary gland, about **15 grams** each.

| Point | What it is | Why it matters |
| :--- | :--- | :--- |
| **Location** | Between the mastoid process and the ramus; bulk in the **retromandibular fossa**; below the external acoustic meatus, between mandible and sternocleidomastoid | A swelling lifts the ear lobule |
| **Shape** | Inverted flattened pyramid; wedge with the broad edge subcutaneous and the apex deep between the parotid fascias | The deep part is hard to feel and hard to see on ultrasound |
| **Lobes** | Superficial and deep, divided by the **facial nerve** and its branches | The nerve is at risk in surgery |
| **Accessory part** | Small, more or less detached part between the zygomatic arch above and the duct below | Any gland disease can start here, outside the usual territory |
| **Blood supply** | External carotid artery and its branches | |
| **Lymph** | Parotid nodes first, then upper deep cervical nodes | |
| **Nerves** | Auriculotemporal nerve, plexus around the external carotid artery and greater auricular nerve | |

### Stensen's Duct *(TOM p625)*
1. About **5 cm** long with **thick walls**.
2. Runs forward to the anterior border of the masseter, at the junction of its upper and middle thirds; receives the duct of the accessory lobe as it crosses the muscle.
3. Turns **sharply medially**, often in a furrow of the buccal fat pad.
4. Pierces the **buccinator** obliquely, forwards and medially.
5. Runs a short distance obliquely forward between buccinator and mucous membrane.
6. Opens on the cheek opposite the **upper second molar**."""),
        _sec("5. Submandibular Gland", """### Anatomy *(TOM p625-626, DMR p867)*
| Point | What it is | Why it matters |
| :--- | :--- | :--- |
| **Shape and size** | Round, biconvex, irregular; about the size of a **walnut** | |
| **Location** | Anterior part of the digastric triangle, enclosed by two layers of deep cervical fascia | A swollen gland breaks the contour of the lower border of the mandible |
| **Relations** | Behind: stylohyoid (DMR prints styloid), digastric, styloglossus. In front: hyoglossus and posterior border of mylohyoid | |
| **Arteries** | Lingual and facial branches of the external carotid | |
| **Veins** | Facial and lingual veins | |
| **Nerves** | Branches of the submandibular ganglion, which receives fibers from the **chorda tympani** | Cutting the chorda tympani reduces drooling |
| **Lymph** | Submandibular lymph nodes | |

### Wharton's Duct *(TOM p625-626)*
1. About **5 cm** long; wall **much thinner** than the parotid duct.
2. Leaves the middle of the deep surface of the superficial part.
3. Runs forward beneath the deep part, between **mylohyoid** and **hyoglossus**.
4. Then between the sublingual gland and **genioglossus**.
5. Opens at the summit of the **sublingual papilla**, beside the frenulum. The last few millimeters are often slightly widened."""),
        _sec("6. Sublingual Gland", """### Anatomy *(TOM p626, DMR p867-868)*
* **Location:** above the mylohyoid and below the mucosa of the floor of the mouth; medial to the sublingual fossa of the mandible, on either side of the symphysis menti, lateral to genioglossus.
* **Ducts:** about **15** ducts open directly into the floor of the mouth.
* **Bartholin's duct:** "The duct of sublingual gland is called as Bartholin's duct. They are eight to twenty in number." Some small ducts open into the sublingual fold (caruncula sublingualis in DMR) on either side of the frenum, some into the submandibular duct, and others unite as the principal sublingual duct, which opens in the floor.
* **Arteries:** sublingual and submental. **Nerves:** lingual and chorda tympani. **Lymph:** submandibular nodes.

DMR keeps the name Bartholin's duct for the united principal duct only *(DMR p868)*."""),
        _sec("7. Viva Pearls & Must-Draw", """* **6, 6, 8:** weeks for the parotid, submandibular and sublingual buds *(TOM p625)*.
* **Upper second molar** for Stensen, **papilla beside the frenum** for Wharton *(TOM p625-626)*.
* **Facial nerve** splits the parotid into two lobes *(TOM p625)*.

**Must-draw:** Side view of the face with the parotid, facial nerve, Stensen's duct over the masseter, submandibular gland, Wharton's duct and sublingual gland. """ + _VIEW),
    ], [
        _cmp("Stensen's Duct versus Wharton's Duct (TOM p625-626, DMR p873)", "Feature|Stensen's duct|Wharton's duct",
             "Gland|Parotid|Submandibular", "Length|About 5 cm|About 5 cm", "Wall|Thick|Much thinner",
             "Pierces or passes|Over masseter, through buccinator|Between mylohyoid and hyoglossus",
             "Opening|Opposite the upper second molar|Sublingual papilla beside the frenulum",
             "Normal width on sialogram (DMR)|1 to 2 mm|3 to 4 mm"),
        _cmp("The Three Major Glands (TOM p625-626)", "Feature|Parotid|Submandibular|Sublingual",
             "Bud|6th week|6th week|8th week", "Site|Retromandibular fossa|Digastric triangle|Floor of the mouth above mylohyoid",
             "Share of saliva|25 percent|70 percent|5 percent", "Lymph|Parotid, then upper deep cervical|Submandibular|Submandibular"),
    ], "Side view of the face showing the parotid gland, facial nerve, Stensen's duct, submandibular gland, Wharton's duct and sublingual gland.", [
        "From which tissue do the major glands develop?|Oral ectodermal epithelium buds that invade mesenchyme [TOM p625]",
        "Which salivary gland appears first?|The parotid, at the 6th week [TOM p625]",
        "When do sublingual buds appear?|8th week, as about ten buds [TOM p625]",
        "How heavy is the parotid?|About 15 grams [TOM p625]",
        "What divides the parotid into lobes?|The facial nerve and its branches [TOM p625]",
        "Length of Stensen's duct?|About 5 cm [TOM p625]",
        "Which muscle does Stensen's duct pierce?|Buccinator [TOM p625]",
        "Where does Stensen's duct open?|Opposite the upper second molar [TOM p625]",
        "Name the nerves of the parotid.|Auriculotemporal, plexus around the external carotid and greater auricular [TOM p625]",
        "Between which muscles does Wharton's duct first run?|Mylohyoid and hyoglossus [TOM p626]",
        "Where does Wharton's duct open?|Summit of the sublingual papilla beside the frenulum [TOM p626]",
        "Which nerve reaches the submandibular ganglion?|Chorda tympani [TOM p626]",
        "How many ducts of the sublingual gland open directly?|About 15 [TOM p626]",
        "What is Bartholin's duct?|The duct of the sublingual gland [TOM p626]"]),

    _topic("minor_glands", "Minor Salivary Glands", _SHORT, [
        "They keep the mucosa moist; they do not really supply saliva for food (TOM p626).",
        "Palatine, glossopalatine and posterior lingual glands are purely mucus (TOM p626).",
        "Von Ebner's glands are serous, below the vallate papillae (TOM p626).",
        "Blandin and Nuhn: anterior lingual glands near the tip of the tongue (TOM p626).",
        "Labial glands are mixed: mucus tubules with serous demilunes (TOM p626)."
    ], "Minor glands lie almost everywhere in the mouth, so a firm lump on the palate, upper lip or cheek may be a salivary gland tumor (TOM p626, p659; the advice is extra).", [
        _sec("1. Likely Exam Questions", _PRED + """
* **Short Notes (5 Marks each):** (a) Minor salivary glands; (b) Lingual glands; (c) Glands of von Ebner.
* **Brief Answers (2 Marks each):** (1) Function of minor glands; (2) Gland of Blandin and Nuhn; (3) Purely mucus glands; (4) Incisive glands; (5) Retromolar glands."""),
        _sec("2. General Points", """### Structure and Function *(TOM p626, DMR p866)*
* Located beneath the epithelium in almost all parts of the oral cavity.
* Several small groups of secretory units that open by **short ducts** directly into the mouth.
* **Function (TOM):** not really to produce saliva for mixing with food, but to secrete minor amounts onto the mucosal surface to keep it moist.
* **Function (DMR):** "not only to secrete saliva for digestion but also to keep the oral mucosa moist." *(DMR p866)*
* **Development:** begins in the third month of life, from oral ectodermal and endodermal epithelium *(TOM p625)*."""),
        _sec("3. The Named Glands", """### Site and Secretion *(TOM p626)*
| Gland | Where | Secretion | Point to remember |
| :--- | :--- | :--- | :--- |
| **Labial** | Submucosa of upper and lower lips; more near the midline | **Mixed:** mucus tubules with serous demilunes | Used for biopsy in Sjogren's syndrome (p647) |
| **Buccal** | Inner cheek; sparse and irregular in front | As labial glands | Group at the lower posterior corner of the cheek: **molar or retromolar glands** |
| **Palatine** | Soft palate and posterolateral hard palate | **Pure mucus** | Large duct openings, irregular contour |
| **Glossopalatine** | Isthmus of the glossopalatine fold; from the sublingual gland to the soft palate | **Pure mucus** | |
| **Blandin and Nuhn** (anterior lingual) | Near the apex of the tongue, under thin mucosa of the inferior surface | Chiefly mucus | Compact package that opens by several ducts |
| **Von Ebner** (posterior lingual serous) | Between the muscle fibers, below the vallate papillae | **Serous** | |
| **Posterior lingual mucus** | Lateral and posterior to the vallate papillae, with the lingual tonsils | **Purely mucus** | |
| **Incisive** | Floor of the mouth near the insertion of the lingual frenum, behind the lower incisors | Not stated | Small group |

DMR lists the anterior glands of the tongue, labial, small lingual (von Ebner, Blandin and Nuhn, posterior lingual), buccal, palatine, glossopalatine and incisive glands *(DMR p866)*."""),
        _sec("4. How to Examine Them", """### Lip Test *(TOM p628)*
1. Evert the lower lip with thumb and index finger.
2. Dry the mucosa with a cotton sponge.
3. Watch for small globules of fluid at the duct orifices.
4. In atrophy or marked loss of secretion, as in **Sjogren's syndrome**, the orifices are marked by a **small red spot** and no secretion appears."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Serous among the minor glands: von Ebner** *(TOM p626)*.
* **Pure mucus:** palatine, glossopalatine, posterior lingual *(TOM p626)*.

**Must-draw:** Map of the mouth and tongue with each group of minor glands. """ + _VIEW),
    ], [
        _cmp("Lingual Glands (TOM p626)", "Feature|Blandin and Nuhn|Von Ebner|Posterior lingual",
             "Site|Near the apex, inferior surface|Below the vallate papillae|Lateral and posterior to the vallate papillae",
             "Secretion|Chiefly mucus|Serous|Purely mucus"),
    ], "Open mouth and tongue with labels for labial, buccal, retromolar, palatine, glossopalatine, incisive, Blandin and Nuhn, von Ebner and posterior lingual glands.", [
        "Main function of minor glands?|To keep the mucosa moist [TOM p626]",
        "How do they open?|By short ducts directly into the mouth [TOM p626]",
        "What type are labial glands?|Mixed, with mucus tubules and serous demilunes [TOM p626]",
        "Where are labial glands more numerous?|Close to the midline [TOM p626]",
        "What are retromolar glands?|A group of buccal glands at the lower posterior corner of the cheek [TOM p626]",
        "Name three purely mucus glands.|Palatine, glossopalatine and posterior lingual [TOM p626]",
        "Name the serous minor glands.|Glands of von Ebner [TOM p626]",
        "Where are von Ebner's glands?|Between tongue muscle fibers below the vallate papillae [TOM p626]",
        "What are Blandin and Nuhn's glands?|Anterior lingual glands near the apex of the tongue [TOM p626]",
        "Where are incisive glands?|Floor of the mouth near the lingual frenum, behind the lower incisors [TOM p626]",
        "When do minor glands start to develop?|In the third month [TOM p625]",
        "When are labial glands mature?|By the 25th week [TOM p625]",
        "What does a red spot at the duct opening of the lower lip suggest?|Loss of secretion, as in Sjogren's syndrome [TOM p628]"]),

    _topic("saliva", "Saliva: Composition, Collection and Functions", _LONG, [
        "About 1.5 liters a day: submandibular 70, parotid 25, sublingual 5 percent (TOM p626).",
        "99.5 percent water, 0.5 percent solid; pH 6.7 to 7.4; specific gravity 1.002 to 1.012 (TOM p626-627).",
        "Resting flow 0.3 to 0.4 mL per minute (TOM p627).",
        "Stimulated flow in 15 minutes = 0.78 x age + 5.6 (TOM p626).",
        "Lashley cup for the parotid; Schneyer's segregator for the other two (TOM p627)."
    ], "Whole saliva is easy to collect by spitting, but only a cup over Stensen's duct gives clean parotid saliva. Name the collector together with the gland it serves (TOM p627).", [
        _sec("1. Likely Exam Questions", _PRED + """
* **Long Essay (15 Marks):** Describe the composition, functions and methods of collection of saliva.
* **Short Notes (5 Marks each):** (a) Functions of saliva; (b) Composition of saliva; (c) Collection of saliva; (d) Parotid collector; (e) Segregator.
* **Brief Answers (2 Marks each):** (1) Resting flow rate; (2) Share of each gland; (3) Inorganic ions; (4) Anti-carcinogenic action; (5) Formula for stimulated flow."""),
        _sec("2. Amount and Composition", """### Amount *(TOM p626-627)*
* **Total:** about **1.5 liters** daily: **70 percent** submandibular, **25 percent** parotid, **5 percent** sublingual. Minor glands of the palate, cheek and tongue add modest amounts.
* **DMR:** prints the total as "approximately 1000-15000 ml" a day (as printed; the upper figure looks like a slip for 1500), **90 percent** from the parotid and submandibular glands and **10 percent** from sublingual and minor glands *(DMR p868)*.
* **Resting flow:** 0.3 to 0.4 mL per minute.
* **Stimulated flow in 15 minutes** = 0.78 x age + 5.6, where 5.6 is the estimated stimulated flow of infants.
* **Control:** sympathetic and parasympathetic input *(DMR p868)*.

### Physical Characters *(TOM p626-627)*
Slightly cloudy from cells and mucin; slightly acidic, **pH 6.7 to 7.4**; specific gravity **1.002 to 1.012**; **99.5 percent water**, **0.5 percent solid**.

### Solids *(TOM p627, DMR p868)*
| Group | Contents |
| :--- | :--- |
| **Cellular** | Yeast cells, bacteria, protozoa, polymorphonuclear leukocytes, desquamated epithelial cells |
| **Major ions** | Sodium, potassium, chloride, bicarbonate |
| **Minor ions** | Calcium, magnesium, phosphate, iodide, thiocyanate, fluoride |
| **Secretory proteins and glycoproteins** | Enzymes, large carbohydrate-rich protein or mucin, antibacterial substance, proteins of the enamel pellicle and calcium phosphate |
| **Serum constituents** | Albumin, blood clotting factor, beta-2 microglobulin, immunoglobulin |"""),
        _sec("3. Collection Technique", """### Parotid Collector *(TOM p627)*
* Developed by **Lashley in 1916**; gives parotid fluid not contaminated by oral contents.
* Two **concentric circles** of plastic or metal. The center circle fits over Stensen's duct and leads to a graduated tube. The outer circle is attached to a **rubber bulb** that exhausts the air and holds the cheek.
* **Disadvantage:** cannot be used for the submandibular and sublingual glands because their anatomy differs.

### Segregator *(TOM p627)*
* Developed by **Schneyer** for submandibular and sublingual saliva; plastic or metal, made for each person on the stone model.
* **Steps:** cover the preformed plastic collector with rubber base material; place it on the floor of the mouth beneath the tongue; remove the impression in **5 minutes**; make a recess over the opening of Wharton's duct; attach a plastic collecting tube. It stays in place when the tongue rests against the lingual surface of the lower incisors.
* **Advantage:** may be stored (printed "sorted") and reused for the same patient.

### Whole Saliva *(TOM p627)*
1. **Stimulate:** sour candy or sour grapes; chewing paraffin (printed "cimer paraffin") or rubber bands; or swab **2 percent citric acid** on the back and side of the tongue every **15 seconds**.
2. **Drain:** head inclined forward, saliva collects in the anterior floor and flows over the lip into a funnel.
3. **Spit:** the subject spits into the funnel at regular intervals.
4. **Suction:** saliva ejector near the lower incisors, for fixed time periods."""),
        _sec("4. Functions of Saliva", """### Fifteen Jobs *(TOM p627-628)*
| Function | How |
| :--- | :--- |
| **Digestive** | Fluid for solubilizing food and taste substances; amylase and lipase; helps form the bolus |
| **Lubricating** | Mucus glycoproteins keep tissues moist, help swallowing and speech, protect from chemical and thermal insults |
| **Protection of teeth** | Cleansing and buffering; controls calcium and phosphate around the teeth |
| **Protection from injury** | Dilutes hot or irritant substances |
| **Mucous membrane integrity** | Mucin has low solubility, high viscosity, elasticity and adhesiveness: a barrier against desiccation, natural "water proofing". Glycosylated mucins resist proteolysis and neutralize bacterial and PMN proteases |
| **Antibacterial** | Glycoproteins, lysozyme, IgA, IgG, IgM and lactoferrin |
| **Debridement and lavage** | Flow with lip and tongue action removes bacteria |
| **Anti-carcinogenic** | Mucins limit penetration of irritants and toxins from food, drinks and tobacco smoke |
| **Soft tissue repair** | Nerve growth factor and epidermal growth factor in submandibular saliva speed wound healing |
| **Tooth integrity** | Calcium, phosphorus, magnesium and fluoride diffuse into new enamel: harder, less permeable, more resistant to caries. Pellicle is made of salivary proteins and lipids |
| **pH** | Bicarbonates keep mouth and esophagus neutral and neutralize plaque acids |
| **Excretory** | Many drugs and alcohol leave in saliva |
| **Water balance** | A dry mouth activates receptors and starts thirst |
| **Hormonal** | Epidermal growth factor, identical with human urogastrone, in submandibular and parotid saliva |

DMR prints "anticariogenic activity" in the place where TOM prints anti-carcinogenic activity *(DMR p868)*."""),
        _sec("5. Viva Pearls & Must-Draw", """* **70, 25, 5** for submandibular, parotid and sublingual *(TOM p626)*.
* **Lashley for the parotid, Schneyer for the floor of the mouth** *(TOM p627)*.

**Must-draw:** Pie of gland shares and a cross section of the Lashley cup over Stensen's duct. """ + _VIEW),
    ], [
        _cmp("Parotid Collector versus Segregator (TOM p627)", "Feature|Parotid collector|Segregator",
             "Developed by|Lashley, 1916|Schneyer", "Collects from|Parotid|Submandibular and sublingual",
             "Design|Two concentric circles with a rubber bulb|Custom plastic on a stone model with rubber base",
             "Held by|Suction on the cheek|Tongue against the lower incisors"),
        _cmp("Amount of Saliva in the Two Books", "Point|TOM p626|DMR p868",
             "Daily total|About 1.5 liters|1000-15000 ml (as printed)", "Shares|70, 25 and 5 percent|90 percent parotid and submandibular; 10 percent sublingual and minor"),
    ], "Pie chart of the share of each gland and a section of the Lashley cup on Stensen's duct.", [
        "How much saliva is made each day?|About 1.5 liters [TOM p626]",
        "Which gland gives most?|Submandibular, 70 percent [TOM p626]",
        "pH of saliva?|6.7 to 7.4 [TOM p626]",
        "Specific gravity?|1.002 to 1.012 [TOM p627]",
        "Resting flow rate?|0.3 to 0.4 mL per minute [TOM p627]",
        "Formula for stimulated flow in 15 minutes?|0.78 x age + 5.6 [TOM p626]",
        "Water content?|99.5 percent [TOM p627]",
        "Major ions of saliva?|Sodium, potassium, chloride and bicarbonate [TOM p627]",
        "Who developed the parotid collector?|Lashley in 1916 [TOM p627]",
        "Who developed the segregator?|Schneyer [TOM p627]",
        "Which acid stimulates saliva and how often?|2 percent citric acid every 15 seconds [TOM p627]",
        "Name antibacterial substances in saliva.|Lysozyme, lactoferrin, IgA, IgG and IgM [TOM p627]",
        "Which factors speed wound healing?|Nerve growth factor and epidermal growth factor [TOM p627]",
        "What keeps the pH neutral?|Salivary bicarbonates [TOM p628]",
        "Which salivary hormone is identical with urogastrone?|Epidermal growth factor [TOM p628]"]),

    _topic("examination_enlargement", "Examination of the Salivary Glands and Differential Diagnosis of Enlargement", _LONG, [
        "Milk the parotid from behind forwards and watch Stensen's duct (TOM p628).",
        "A lymph node moves laterally under the finger; the submandibular gland stays still (TOM p628).",
        "Rapid growth, facial palsy, rock hard feel and older age suggest malignancy (DMR p869).",
        "Swelling at meals: obstruction. Discrete mass: tumor or cyst (DMR p869-870).",
        "The smaller the gland, the greater the chance that its tumor is malignant (DMR p870)."
    ], "Ask one question first: does the swelling come up at meals? If yes, look for a stone or stricture (DMR p870).", [
        _sec("1. Likely Exam Questions", _PRED + """
* **Long Essay (15 Marks):** Describe the examination of the major salivary glands. Add the differential diagnosis of parotid swelling.
* **Short Notes (5 Marks each):** (a) Bimanual palpation; (b) Bilateral parotid enlargement; (c) Submandibular swellings.
* **Brief Answers (2 Marks each):** (1) Milking of the duct; (2) Node or gland; (3) Signs of malignancy in a parotid mass; (4) Painful bilateral parotid swelling; (5) Causes of acute intermittent swelling."""),
        _sec("2. Parotid Gland", """### Steps *(TOM p628)*
1. **Look:** the swelling pushes the lobe of the ear laterally; opening the jaw widely is difficult.
2. **Feel:** lateral surface of the mandible and the soft tissue below and medial to the angle.
3. **Bimanual palpation:** mouth closed, masseter relaxed, from the side or behind. Index finger along the teeth to the most posterior part of the cheek, pressing laterally against the thumb on the face.
4. **Stensen's duct:** find the small fold or flap in the cheek beside the upper molars. Dry it with a cotton sponge.
5. **Milk the gland:** firm pressure beneath the auricle first, then forwards and downwards along the duct.
6. **Normal secretion:** clear, colorless and fluid enough to flow rapidly."""),
        _sec("3. Submandibular and Sublingual Glands", """### Submandibular *(TOM p628)*
1. **Look:** enlargement extends medially and downwards and breaks the contour at the inferior border of the mandible.
2. **External palpation:** fingers toward the midline, thumb on the body of the mandible; press upwards and laterally while moving beneath the lower border.
3. **Node or gland?** The tongue is relaxed. Enlarged **lymph nodes** (except malignant ones) move laterally with the finger; the **gland stays stationary**.
4. **Bimanual palpation:** second finger of one hand in the floor of the mouth beneath the tongue, teeth resting on it; other hand on the skin medial to the mandible. Press down inside and up from outside, so that everything lies between the hands.

### Sublingual *(TOM p628)*
In the floor of the mouth near the middle third of the tongue. The duct pattern is extremely variable: a series of small orifices rather than collecting ducts."""),
        _sec("4. Differential Diagnosis: Parotid Area", """### Think by Pattern *(DMR p868-870)*
| Pattern | Think of |
| :--- | :--- |
| **Unilateral, no mass** | Sialadenitis, primary or secondary to obstruction (retrograde); sialodochitis |
| **Mass inside the gland** | Neoplasm, cyst, intraglandular lymph node, hamartoma |
| **Rapid growth, facial palsy, rock hard, older age** | **Malignant neoplasm** |
| **Bilateral, painless** | Benign lymphoepithelial lesion, Sjogren's syndrome, alcoholism, medication (iodine, certain heavy metals), Warthin tumor |
| **Bilateral, painful** | Radiation treatment; bacterial or viral sialadenitis including mumps, with systemic symptoms |
| **Diffuse, not from the gland** | Masseter hypertrophy, accessory parotid, TMJ or bone lesions, osteomyelitis of the ramus, HIV-associated multicentric cysts (bilateral) |
| **Mass superficial to the gland** | Lymphadenitis, infected preauricular or sebaceous cyst, benign lymphoid hyperplasia, extraparotid tumor |"""),
        _sec("5. Differential Diagnosis: Submandibular Area", """### Think by Pattern *(DMR p870-871)*
| Pattern | Think of |
| :--- | :--- |
| **Unilateral with tender nodes** | Sialadenitis, primary or secondary to obstruction or low flow |
| **Unilateral without tender nodes** | Neoplasm, cyst, lymphoepithelial lesion, fibrosis |
| **Mass inside the gland** | Neoplasm, cyst |
| **Rapid growth, pain, rock hard, older age** | Malignancy |
| **Mass superficial or adjacent** | Lymph nodes, extraglandular neoplasms |
| **Bilateral** | Bacterial or viral sialadenitis (mumps may involve it), sialodochitis |
| **Other causes** | Sjogren's syndrome, enlarged nodes, submandibular space infection, branchial cleft cyst |

**Rule:** submandibular neoplasms are more often malignant than parotid ones, and sublingual neoplasms more often still *(DMR p870)*."""),
        _sec("6. Complaint and Cause", """### Table 35.5 *(DMR p870)*
| Complaint | Causes |
| :--- | :--- |
| **Acute intermittent generalized swelling** | Sialolithiasis; stricture or stenosis, usually after surgery, stones or infection; recurrent parotitis of childhood |
| **Acute generalized swelling** | Viral infection such as mumps; bacterial, such as ascending sialadenitis |
| **Chronic generalized swelling** | Sjogren's syndrome, sialosis, cystic fibrosis, sarcoidosis |
| **Discrete swelling** | Intrinsic tumor, extrinsic tumor, cyst, overlying lymph nodes |
| **Dry mouth** | Sjogren's syndrome, post-radiation damage, mouth breathing, dehydration, drugs such as tricyclic antidepressants, neurosis with chronic anxiety |
| **Excess salivation** | Psychological (false ptyalism), reflex from local stimulation, heavy metal poisoning |"""),
        _sec("7. Viva Pearls & Must-Draw", """* **Node moves, gland stays** *(TOM p628)*.
* **Meals bring it up: obstruction** *(DMR p870)*.
* **Hard, fast, facial palsy: cancer** *(DMR p869)*.

**Must-draw:** Bimanual palpation of the submandibular gland and a decision chart for parotid swelling. """ + _VIEW),
    ], [
        _cmp("Submandibular Gland versus Lymph Node on Palpation (TOM p628)", "Feature|Gland|Lymph node",
             "Under the finger|Stays stationary|Moves laterally, except when malignant", "Bimanual palpation|Felt between both hands|Felt from outside (extra)"),
        _cmp("Benign versus Malignant Swelling (DMR p869-870)", "Feature|Suggests benign (extra)|Suggests malignant",
             "Growth|Slow|Rapid", "Facial nerve|Intact|Paralysis", "Feel|Rubbery or soft|Rock hard", "Age|Any|Older"),
    ], "Bimanual palpation of the submandibular gland in frontal section and a flowchart from the pattern of parotid swelling to its cause.", [
        "How does a parotid swelling change the ear?|It pushes the ear lobe laterally [TOM p628]",
        "How is the parotid milked?|Pressure beneath the auricle, moving forwards and downwards along the duct [TOM p628]",
        "What is normal parotid secretion like?|Clear, colorless and freely flowing [TOM p628]",
        "How do you tell a node from the submandibular gland?|The node moves laterally and the gland stays still [TOM p628]",
        "Which finger goes into the floor of the mouth?|The second finger of one hand [TOM p628]",
        "Four signs of a malignant parotid mass?|Rapid growth, facial paralysis, rock hard texture and older age [DMR p869]",
        "Causes of painless bilateral parotid swelling?|Lymphoepithelial lesion, Sjogren's syndrome, alcoholism, drugs and Warthin tumor [DMR p869]",
        "Causes of painful bilateral parotid swelling?|Radiation and bacterial or viral sialadenitis [DMR p869]",
        "Which muscle enlargement mimics a parotid swelling?|Masseter hypertrophy [DMR p869]",
        "Which systemic infection gives bilateral multicentric parotid cysts?|HIV [DMR p869]",
        "Submandibular swelling with tender nodes?|Sialadenitis [DMR p870]",
        "Which major gland has the highest chance of malignancy in a tumor?|Sublingual [DMR p870]",
        "Causes of acute intermittent swelling?|Stone, stricture and recurrent parotitis of childhood [DMR p870]",
        "What is false ptyalism?|Excess salivation of psychological origin [DMR p870]"]),

    _topic("classification_tests", "Classification of Salivary Gland Disorders and Choice of Diagnostic Test", _SHORT, [
        "Eight groups: developmental, functional, obstructive, cysts, asymptomatic enlargement, infection, autoimmune, neoplasms (TOM p629, DMR p867).",
        "Sialography shows ducts; scintigraphy shows function (TOM p628, DMR p877).",
        "Ultrasound finds radiolucent stones and separates solid from cystic (TOM p628, DMR p876).",
        "CT for bone and stones; MRI for soft tissue before tumor surgery (DMR p879-880).",
        "DMR adds lymphoepithelial and branchial cysts, Frey's syndrome and salivary fistula (DMR p867)."
    ], "Match the test to the question: ducts need a sialogram, function needs a scan, a lump needs ultrasound, CT or MRI (TOM p628-629, DMR p871-881).", [
        _sec("1. Likely Exam Questions", _BOOK + """
* **Long Essay (15 Marks):** TB (first part): Classify salivary gland disorders.
* **Short Notes (5 Marks each):** (a) Diagnostic tests of the salivary glands; (b) Salivary gland biopsy; (c) Obstructive disorders in outline.
* **Brief Answers (2 Marks each):** (1) Two functional disorders; (2) Four autoimmune disorders; (3) Asymptomatic enlargements; (4) Arteriography; (5) Frey's syndrome."""),
        _sec("2. Classification", """### TOM p629 with the Additions of DMR Table 35.1 (p867)
| Group | Disorders | Added by DMR |
| :--- | :--- | :--- |
| **Developmental** | Aberrancy, aplasia and hypoplasia, hyperplasia, atresia, accessory ducts, diverticuli, congenital fistula | |
| **Functional** | Sialorrhea, xerostomia | |
| **Obstructive** | Sialolithiasis, mucus plug, stricture and stenosis, foreign bodies, extraductal causes | |
| **Cyst** | Mucocele, ranula | Lymphoepithelial cyst, branchial cyst |
| **Asymptomatic enlargement** | Sialosis, allergic, with malnutrition and alcoholism | |
| **Infection** | Viral, bacterial, mycotic | |
| **Autoimmune** | Sjogren's syndrome, Mikulicz's disease, uveoparotid fever, recurrent non-specific parotitis | |
| **Neoplasms** | Classified separately in TOM (p649) | Benign seldom recurrent, benign often recurrent, malignant, lymphomas, metastatic tumors |
| **Others** | | Frey's syndrome (injury to the auriculotemporal nerve), Melkersson-Rosenthal syndrome (sarcoidosis), post-irradiation complications, stomatitis nicotina, salivary fistula |"""),
        _sec("3. Diagnostic Tests in Outline", """### What Each Test Answers *(TOM p628-629)*
| Test | What it is | Best for |
| :--- | :--- | :--- |
| **Sialography** | Radiopaque medium injected backwards into the duct, then a radiograph | Duct system |
| **Scintigraphy** | Gland takes up group VII elements: iodine, bromine, technetium | Function; all four major glands compared at one time |
| **Ultrasonography** | Reflected sound recorded | Radiolucent stones; different echoes from different tumors |
| **CT** | Shows small differences in soft tissue | Discrete swellings, intrinsic and extrinsic |
| **Arteriography** | Shows the vessels | Vasculature of a tumor and the origin of its supply |
| **Biopsy** | Tissue diagnosis | "the most significant advancement in diagnosis and appropriate treatment of major salivary gland tumors" |
| **Flow rate studies** | Comparison of flow over time | Function |
| **MRI** | Excellent soft tissue detail | Discrete swellings; normal versus abnormal |

### Say It Word for Word
* **Sialography:** "It is defined as a method of studying the salivary gland and the alveoli of the parotid and submandibular salivary gland radiographically. It is done by injecting radiopaque contrast medium or a retrograde injection of a radiopaque material into the duct system of a salivary gland and the study of its distribution by roentgenogram" *(TOM p628)*"""),
        _sec("4. Viva Pearls & Must-Draw", """* **Ducts: sialogram. Function: scan. Lump: ultrasound, CT, MRI.**
* **Two functional disorders:** too much and too little saliva *(TOM p629)*.

**Must-draw:** Tree of the eight groups with two examples each. """ + _VIEW),
    ], [
        _cmp("Which Test Shows What (DMR p871-881)", "Test|Duct anatomy|Function|Mass|Ionizing radiation",
             "Sialography|Best|No|Indirect|Yes", "Scintigraphy|No|Best|Warthin and oncocytoma hot|Yes",
             "Ultrasound|No fine detail|No|Solid or cystic|No", "CT|Not fine|No|Yes, with bone|Yes", "MRI|With MR sialography|No|Best soft tissue|No"),
    ], "Classification tree of salivary gland disorders with eight branches.", [
        "Name the eight groups of salivary disorders.|Developmental, functional, obstructive, cysts, asymptomatic enlargement, infection, autoimmune and neoplasms [DMR p867]",
        "Two functional disorders?|Sialorrhea and xerostomia [TOM p629]",
        "Four autoimmune disorders listed?|Sjogren's, Mikulicz's, uveoparotid fever and recurrent non-specific parotitis [TOM p629]",
        "Three asymptomatic enlargements?|Sialosis, allergic, and with malnutrition and alcoholism [TOM p629]",
        "Which cysts does DMR add?|Lymphoepithelial and branchial [DMR p867]",
        "What causes Frey's syndrome?|Injury to the auriculotemporal nerve [DMR p867]",
        "Which elements does the gland take up in a scan?|Group VII: iodine, bromine and technetium [TOM p628]",
        "Which test shows radiolucent stones?|Ultrasonography [TOM p628]",
        "Which test defines tumor vessels?|Arteriography [TOM p628]",
        "What was the greatest advance for major gland tumors?|Biopsy [TOM p628]",
        "When is CT usually done?|For discrete swellings, intrinsic or extrinsic [TOM p628]",
        "Which test compares all four major glands at one time?|Scintigraphy [TOM p628]"]),

    _topic("plain_film_sialography", "Plain Films and Sialography", _LONG, [
        "Plain films come first when pain and swelling suggest a stone (DMR p871).",
        "Sialography: contrast instilled backwards into the duct (DMR p872).",
        "Contraindications: active infection and allergy to contrast (DMR p873).",
        "Do not do it if a stone lies in the distal duct: it may be pushed back (DMR p873).",
        "Normal parotid: tree in winter. Normal submandibular: bush in winter (DMR p873-874)."
    ], "Take a plain film before every sialogram. A stone near the duct opening is a reason not to inject, because the dye may push it deeper (DMR p873).", [
        _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Long Essay (15 Marks):** Define sialography. Describe its indications, contraindications, contrast media and normal appearances.
* **Short Notes (5 Marks each):** (a) Contrast media in sialography; (b) Contraindications; (c) Tree in winter appearance; (d) Plain films for salivary stones.
* **Brief Answers (2 Marks each):** (1) Width of the normal parotid duct; (2) Bush in winter; (3) Leafless tree; (4) Film for a parotid duct stone; (5) Post-procedure film.

### Say It Word for Word
* **Sialography:** "Sialography is the radiographic visualization of the salivary gland following retrograde instillation of soluble contrast material into the ducts." *(DMR p872)*"""),
        _sec("2. Plain Film Radiology", """### Which View for Which Gland *(DMR p871-872)*
Pain with swelling suggests obstruction and calls for plain films to look for radiopaque stones.

| Gland | Views | Limit |
| :--- | :--- | :--- |
| **Parotid** | Panoramic or lateral oblique, and anteroposterior | Panoramic view overlaps structures that may mask a stone |
| **Parotid duct near the orifice** | Occlusal or periapical film placed inside the mouth next to the duct | Does not show the entire gland |
| **Submandibular** | Panoramic, occlusal or lateral oblique | A stone on one film may be missing on another |

* Small or poorly calcified stones may not be seen. If the history suggests obstruction and the film is negative, more images are needed.
* **TOM:** standard mandibular occlusal view for the submandibular duct; periapical view in the buccal vestibule for the parotid. **Reduce the exposure** to avoid burnout of the stone *(TOM p634)*."""),
        _sec("3. Indications and Contraindications", """### Indications *(DMR p872)*
* Technique of choice for **ductal anatomy** and for finding and localizing sialoliths.
* Intrinsic and acquired abnormalities of the ducts; gives the clearest view of branching ducts and acinar end-pieces.
* Presurgical planning before removal of salivary masses.
* Rapid, acute, painful swelling of a **single gland, brought on by eating**.

### Contraindications *(DMR p873)*
1. **Active infection.**
2. **Allergy to contrast media.** Iodine may cause an allergic reaction. It also interferes with thyroid function tests and with nuclear medicine evaluation of thyroid cancer.
3. **Radiopaque stone in the distal part of the duct** on the plain film: it may be displaced proximally and complicate removal."""),
        _sec("4. Contrast Media", """### Oil or Water *(DMR p873)*
| Point | Oil based | Water based |
| :--- | :--- | :--- |
| **In saliva** | Not diluted, not absorbed across mucosa | Soluble; diffuses into the gland |
| **Image** | Maximum opacification of ducts and acini | Lower density, poor view of peripheral ducts |
| **If it leaks** | Stays at the site and spoils later CT; inflammatory response, even granulomas | Not a residue problem (extra) |
| **Improved form** | | Higher viscosity water soluble agents show ducts better |"""),
        _sec("5. Procedure", """### Order of Work *(DMR p873)*
1. **Plain films first:** show radiopaque stones and bone destruction from malignant lesions, and give a background for reading the sialogram.
2. **Fill the duct** backwards with contrast.
3. **Films:** panoramic, lateral oblique, AP and **puffed cheek AP** views.
4. **Clear the gland:** massage, or suck on lemon drops.
5. **Post-procedure film** about **one hour later**. If much contrast remains, follow up until it empties or is resorbed.

**Causes of incomplete clearing:** obstruction, extraductal or extravasated contrast, contrast in abscess cavities, impaired secretory function."""),
        _sec("6. Normal Appearances", """### Parotid and Submandibular *(DMR p873-874)*
| Point | Parotid | Submandibular |
| :--- | :--- | :--- |
| **Main duct** | Even diameter, **1 to 2 mm** wide, filled completely and uniformly | Even diameter, **3 to 4 mm** wide, filled completely and uniformly |
| **Branches** | Regular, taper gradually to the periphery | Similar, but the gland is smaller and the change in caliber is **more abrupt** |
| **Name** | **Tree in winter** | **Bush in winter** |

The normal ductal architecture is also described as a **leafless tree** appearance *(DMR p873)*. TOM uses "leafless tree" for **sialosis** *(TOM p641)*."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Parotid tree, submandibular bush** *(DMR p873-874)*.
* **Three reasons not to inject:** infection, allergy, distal stone *(DMR p873)*.

**Must-draw:** Normal parotid sialogram and normal submandibular sialogram side by side, with duct widths. """ + _VIEW),
    ], [
        _cmp("Oil versus Water Based Contrast (DMR p873)", "Feature|Oil based|Water based", "Opacification|Maximum|Less", "Diluted by saliva|No|Yes", "Danger|Granuloma, residue on later CT|Poor peripheral filling"),
        _cmp("Normal Sialogram (DMR p873-874)", "Feature|Parotid|Submandibular", "Duct width|1 to 2 mm|3 to 4 mm", "Change of caliber|Gradual|More abrupt", "Nickname|Tree in winter|Bush in winter"),
    ], "Two normal sialograms: parotid as a tree in winter with a 1 to 2 mm duct and submandibular as a bush in winter with a 3 to 4 mm duct.", [
        "Define sialography.|Radiographic visualization of the salivary gland after retrograde instillation of soluble contrast into the ducts [DMR p872]",
        "Which films show the parotid?|Panoramic or lateral oblique and anteroposterior [DMR p871]",
        "Which film shows a stone near the parotid orifice?|Occlusal or periapical film placed inside the cheek [DMR p872]",
        "Why is exposure reduced for a stone?|To avoid burnout of the sialolith [TOM p634]",
        "Two standard contraindications of sialography?|Active infection and allergy to contrast [DMR p873]",
        "Why avoid it with a stone in the distal duct?|The stone may be displaced proximally [DMR p873]",
        "Which tests does iodine contrast disturb?|Thyroid function tests and thyroid nuclear medicine [DMR p873]",
        "Advantage of oil based contrast?|Not diluted or absorbed, so opacification is maximum [DMR p873]",
        "Danger of oil based contrast?|Residue, inflammation and granuloma after leakage [DMR p873]",
        "Which films are taken?|Panoramic, lateral oblique, AP and puffed cheek AP [DMR p873]",
        "When is the post-procedure film taken?|About one hour later [DMR p873]",
        "Normal width of the parotid duct?|1 to 2 mm [DMR p873]",
        "Normal width of the submandibular duct?|3 to 4 mm [DMR p873]",
        "What is bush in winter?|The normal submandibular sialogram [DMR p874]"]),

    _topic("sialographic_signs", "Pathological Sialographic Appearances and Interventional Sialography", _LONG, [
        "Stone: filling defect, dilatation behind it, contrast held on the emptying film (DMR p874).",
        "Sialodochitis: sausage link appearance of the main duct (DMR p874).",
        "Sialadenitis and Sjogren's: dots and blobs (sialectasis) with a usually normal main duct (DMR p875).",
        "Intrinsic tumor: underfilling and ball in hand (DMR p875-876).",
        "Balloon catheter dilates strictures; Dormia basket pulls out stones (DMR p876)."
    ], "Sialadenitis and Sjogren's syndrome both give dots. In sialadenitis the acinus is dilated. In Sjogren's the dye leaks out through a weak duct lining and stays on the emptying film (DMR p875).", [
        _sec("1. Likely Exam Questions", _PRED + """
* **Long Essay (15 Marks):** Describe the sialographic appearances in diseases of the salivary glands.
* **Short Notes (5 Marks each):** (a) Sialectasis; (b) Sausage link appearance; (c) Snowstorm appearance; (d) Ball in hand appearance; (e) Interventional sialography.
* **Brief Answers (2 Marks each):** (1) Filling defect; (2) Three grades of sialectasis; (3) Dormia basket; (4) Emptying film; (5) Underfilling."""),
        _sec("2. Two Groups of Change", """### Systematic Reading *(DMR p874)*
1. **Ductal changes:** calculi; sialodochitis (ductal inflammation or infection).
2. **Glandular changes:** sialadenitis (glandular inflammation or infection); Sjogren's syndrome; intrinsic tumors."""),
        _sec("3. Appearances", """### Sign, Mechanism, Meaning *(DMR p873-876)*
| Disease | What is seen | Main duct | Why |
| :--- | :--- | :--- | :--- |
| **Calculus** | **Filling defect**; ductal dilatation proximal to the stone; contrast retained behind the stone on the emptying film | Blocked | Non-opaque stones appear as voids |
| **Sialodochitis** | Segmented sacculation or dilatation with stricture: **sausage link**; associated calculi or stenosis | Abnormal | Inflammation of the duct with fibrosis |
| **Sialadenitis** | Dots or blobs within the gland: **sialectasis** | Usually normal | Inflammation causes **saccular dilatation of the acini** |
| **Sjogren's syndrome** | Widespread dots or blobs: **punctate sialectasis or snowstorm**; considerable retention on emptying | Usually normal | Weak epithelium of the **intercalated ducts** lets contrast escape |
| **Intrinsic tumor** | **Underfilling**; ducts stretched round the tumor: **ball in hand**; retention in the displaced ducts | Displaced | Compression by the mass |

**Sialectasis:** "the appearance of focal collections of contrast medium within the gland, seen in cases of sialadenitis and Sjogren's syndrome." Severity: **punctate, globular, cavitary** *(DMR p873)*."""),
        _sec("4. Interventional Sialography", """### Minimally Invasive Treatment *(DMR p876)*
* Uses **balloon catheters** and small **Dormia baskets** under **fluoroscopic guidance**.
* **Balloon catheter:** inflated inside the duct to dilate a **stricture**.
* **Dormia basket:** retrieves **mobile ductal stones**. Steps: closed basket passed beyond the stone; opened; drawn back over the stone; closed around it; withdrawn along the duct.
* Both relieve obstruction **without surgery**."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Sausage: duct. Snow: gland. Hand with ball: tumor.**
* **Main duct normal** in sialadenitis and Sjogren's syndrome *(DMR p875)*.

**Must-draw:** Four sialograms: stone, sausage link, snowstorm, ball in hand. """ + _VIEW),
    ], [
        _cmp("Sialadenitis versus Sjogren's Syndrome on Sialography (DMR p875, p884)", "Feature|Sialadenitis|Sjogren's syndrome",
             "Dots come from|Dilated acini|Leak from weak intercalated ducts", "Spread|Within the gland|Widespread, even",
             "Emptying|Not stressed|Considerable retention", "Ducts|Normal caliber|Thin and few in number", "Nickname|Apple tree in blossom|Snowstorm"),
        _cmp("Sialadenitis versus Sialodochitis (DMR p884)", "Feature|Sialadenitis|Sialodochitis",
             "Dilated part|Acini and sometimes terminal ducts|Main and interlobular ducts", "Normal part|Main and interlobular ducts|Acini and terminal ducts"),
    ], "Four panels: filling defect with proximal dilatation, sausage link duct, snowstorm dots, ball in hand displacement.", [
        "Three sialographic signs of a stone?|Filling defect, dilatation proximal to it and retained contrast on the emptying film [DMR p874]",
        "What is the sausage link appearance?|Segmental dilatation and stricture of the main duct in sialodochitis [DMR p874]",
        "Define sialectasis.|Focal collections of contrast medium within the gland [DMR p873]",
        "Three grades of sialectasis?|Punctate, globular and cavitary [DMR p873]",
        "What makes the dots in sialadenitis?|Saccular dilatation of the acini [DMR p875]",
        "What makes the dots in Sjogren's syndrome?|Escape of contrast through weakened intercalated ducts [DMR p875]",
        "How is the main duct in both?|Usually normal [DMR p875]",
        "What is the snowstorm appearance?|Widespread punctate sialectasis of Sjogren's syndrome [DMR p875]",
        "What is ball in hand?|Ducts stretched around an intrinsic tumor [DMR p876]",
        "Another tumor sign on sialography?|An area of underfilling [DMR p875]",
        "What is a Dormia basket for?|Retrieving mobile ductal stones [DMR p876]",
        "What does a balloon catheter do?|Dilates ductal strictures [DMR p876]",
        "What guides interventional sialography?|Fluoroscopy [DMR p876]"]),

    _topic("ultrasound_scintigraphy", "Ultrasonography, Scintigraphy and Flow-rate Studies", _LONG, [
        "Ultrasound: no radiation, cheap, tells cystic from solid, shows stones with acoustic shadow (DMR p876).",
        "The ramus hides the deep lobe of the parotid from ultrasound (DMR p876).",
        "Scintigraphy with Tc 99m pertechnetate, 10 to 20 mCi, is the functional test (DMR p877-878).",
        "Three phases: flow 15 to 20 seconds, concentration, washout with lemon (DMR p878).",
        "Warthin's tumor and oncocytoma are hot; other tumors are cold (DMR p878)."
    ], "A parotid lump that glows on the technetium scan and keeps glowing after lemon is a Warthin's tumor or an oncocytoma (DMR p878).", [
        _sec("1. Likely Exam Questions", _PRED + """
* **Long Essay (15 Marks):** Describe radionuclide imaging of the salivary glands.
* **Short Notes (5 Marks each):** (a) Ultrasonography of salivary glands; (b) Time activity curve; (c) Flow-rate studies.
* **Brief Answers (2 Marks each):** (1) Acoustic shadow; (2) Dose of technetium; (3) Washout phase; (4) Two hot tumors; (5) Limits of ultrasound."""),
        _sec("2. Ultrasonography", """### Role *(DMR p876-877)*
Non invasive and cost effective. Parotid and submandibular glands are easily seen because they are superficial; the deep parotid lobe is hidden by the ramus. Best at separating **intraglandular from extraglandular** masses and **cystic from solid** lesions.

| Lesion | Look |
| :--- | :--- |
| **Solid benign** | Well circumscribed, **hypoechoic**, intraglandular |
| **Sialolith** | **Echogenic density with acoustic shadowing** |
| **Abscess** | Can be shown in an acutely inflamed gland |

* **Indications:** discrete and generalized swellings, intrinsic and extrinsic; salivary obstruction.
* **Advantages:** no ionizing radiation; good for superficial masses; solid versus cystic, nature and margins; different echo signals from different tumors; **radiolucent stones**; lithotripsy of stones; ultrasound-guided **FNA**; intraoral use with small probes.
* **Disadvantages:** sound is blocked by bone; no information on fine ductal architecture."""),
        _sec("3. Scintigraphy: Principle", """### What It Measures *(DMR p877-878)*
* **Tc 99m pertechnetate** is a pure gamma emitter given **intravenously**, taken up by the glands, carried through and secreted into the mouth. Dynamic and minimally invasive.
* It is the **only** salivary imaging technique that gives **functional** information.
* Uptake means functional epithelial tissue is present and correlates well with salivary output.
* Tc 99m replaces **chloride** in the sodium-potassium/2 chloride transport pump, so it measures fluid movement in the acini. Duct cells also accumulate it.
* **Dose:** 10 to 20 mCi. A gamma detector records number and location of gamma particles, for computer analysis or static films.
* **Reading:** visual interpretation, time activity curve, numeric indices, or a semiquantitative region of interest (ROI). No standard rating method exists. ROI studies are slow and mostly for research."""),
        _sec("4. Time Activity Curve", """### Three Phases *(DMR p878)*
| Phase | Time | What happens |
| :--- | :--- | :--- |
| **Flow** | First **15 to 20 seconds** | Isotope equilibrates in blood; gland takes it up at a submaximal rate |
| **Concentration** | Starts at about **1 minute**, rises over the next **10 minutes** | Active transport into the gland. Tracer appears in the mouth without stimulation at **10 to 15 minutes** |
| **Washout (excretory)** | After about 15 minutes, with a lemon drop or citric acid on the tongue | Clearing should be **prompt, uniform and symmetrical** |

* **Normal image:** symmetrical uptake by both parotid and submandibular glands.
* **Activity left after stimulation:** obstruction, certain tumors, inflammation.
* **Tumors:** most do not concentrate Tc 99m and look **cold**. **Warthin's tumor and oncocytoma** arise from ductal tissue, concentrate it, and hold it because they do not communicate with the ducts: **hot**, more so after washout."""),
        _sec("5. Scintigraphy: Uses and Limits", """### Indications *(DMR p877-879)*
* When sialography is contraindicated or not possible: acute infection, iodine allergy, duct cannot be cannulated.
* Ductal obstruction, sialolithiasis, aplasia, Bell's palsy, Sjogren's syndrome.
* Dry mouth; assessment of function; PET for salivary tumors.

**Advantages:** shows function; bilateral comparison of all four major glands at one time; computer analysis; possible in acute infection; PET can be combined with CT or MRI.

**Disadvantages:** no anatomy or ductal detail; relatively high whole body radiation dose; images are not disease-specific."""),
        _sec("6. Flow-rate Studies", """### Simple Function Test *(DMR p879)*
Comparative flow from the major glands over a period of time.

* **Indications:** dry mouth, poor flow, excess salivation.
* **Advantages:** no ionizing radiation; simple; gives function.
* **Disadvantages:** limited information, no clue to the disease; time consuming."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Hot: Warthin and oncocytoma. Cold: the rest** *(DMR p878)*.
* **Stone on ultrasound: bright spot, dark shadow** *(DMR p876)*.

**Must-draw:** Time activity curve with three phases for normal, obstructed and Sjogren's glands. """ + _VIEW),
    ], [
        _cmp("Ultrasound versus Scintigraphy (DMR p876-879)", "Feature|Ultrasound|Scintigraphy", "Shows|Structure|Function", "Radiation|None|Relatively high whole body dose",
             "Acute infection|Allowed|Allowed", "Weak point|Blocked by bone|No anatomy, not disease-specific"),
        _cmp("Hot versus Cold on Technetium Scan (DMR p878, p891)", "Feature|Hot|Cold", "Tumors|Warthin's tumor, oncocytoma|Pleomorphic adenoma and most others", "Reason|Arise from duct tissue, no link to ducts|Do not concentrate the tracer"),
    ], "Time activity curve with flow, concentration and washout phases, and a scan with a hot nodule.", [
        "What does ultrasound separate best?|Cystic from solid and intraglandular from extraglandular masses [DMR p876]",
        "Why is the deep parotid lobe hard to see?|The mandibular ramus lies over it [DMR p876]",
        "How does a stone look on ultrasound?|Echogenic density with acoustic shadowing [DMR p876]",
        "Which isotope is used for salivary scans?|Technetium 99m pertechnetate [DMR p877]",
        "What dose is injected?|10 to 20 mCi [DMR p878]",
        "Which ion does technetium replace?|Chloride [DMR p877]",
        "Name the phases of the curve.|Flow, concentration and washout [DMR p878]",
        "How long is the flow phase?|15 to 20 seconds [DMR p878]",
        "When should tracer appear in the mouth?|After 10 to 15 minutes [DMR p878]",
        "How is washout started?|Lemon drop or citric acid on the tongue [DMR p878]",
        "What does retained activity mean?|Obstruction, certain tumors or inflammation [DMR p878]",
        "Which tumors are hot?|Warthin's tumor and oncocytoma [DMR p878]",
        "Main disadvantage of flow studies?|No indication of the nature of the disease [DMR p879]",
        "Name two uses of scintigraphy when sialography is not allowed.|Acute gland infection and iodine allergy [DMR p878]"]),

    _topic("ct_mri", "CT and MRI of the Salivary Glands", _LONG, [
        "CT is better for bone, calcified stones and inflammatory disease (DMR p879).",
        "MRI is the modality of choice before surgery for salivary tumors (DMR p880).",
        "T1 parotid: brighter than muscle, darker than fat; the same order on T2 (DMR p880).",
        "Dark on both T1 and T2: calcification, rapid blood flow, fibrous tissue (DMR p880).",
        "Neither CT nor MRI shows gland function (DMR p880-881)."
    ], "Signal void in a parotid mass on MRI means calcification, and that favors a pleomorphic adenoma (DMR p880, p891).", [
        _sec("1. Likely Exam Questions", _PRED + """
* **Long Essay (15 Marks):** Compare CT and MRI in the evaluation of salivary gland disease.
* **Short Notes (5 Marks each):** (a) CT of the parotid; (b) MRI of the parotid; (c) Contraindications of MRI.
* **Brief Answers (2 Marks each):** (1) Lower limit of axial cuts; (2) Signal void; (3) Semiaxial position; (4) CT sialography; (5) MR sialography."""),
        _sec("2. Computed Tomography", """### Technique and Value *(DMR p879-880)*
* Coronal and axial images with **continuous cuts** through the gland. Axial cuts run from the superior aspect of the glands to the **hyoid bone**, including suprahyoid nodes.
* Dental restorations may need a **semiaxial** position.
* **Without contrast first:** stones, masses, enlargement or asymmetry, nodes, loss of tissue planes. **Then with contrast:** tumors, abscesses and inflamed nodes enhance abnormally.
* Shows the relation to the **facial nerve**, **retromandibular vein**, **carotid artery** and deep nodes.
* **Erosion and sclerosis of bone** and calcified structures are better seen than on MRI, so it suits inflammatory disease with stones.
* **Abscess:** hypervascular wall. CT defines cyst walls and separates a cyst from an abscess.
* Chronic disease changes the density of the gland and makes masses harder to find.
* **Ultra fast CT and 3D CT sialography:** for masses poorly defined on MRI, and for patients who cannot lie still (pediatric, geriatric, claustrophobic, challenged) or cannot have MRI.

**Indication:** discrete swellings, intrinsic and extrinsic.
**Advantages:** accurate localization, especially in the **deep lobe**; nature of the lesion often clear; contrast in ducts or, more commonly, intravenous; can be combined with PET; CT sialography.
**Disadvantages:** no function; risk of intravenous contrast; poor fine duct detail; radiation; scatter from restorations."""),
        _sec("3. Magnetic Resonance Imaging", """### Technique and Value *(DMR p880-881)*
* **Modality of choice for preoperative evaluation of salivary tumors:** excellent soft tissue separation and multiplanar images.
* Works on the varying **water content** of tissue. Tissues absorb and re-emit electromagnetic energy in a strong field; T1 and T2 name the relaxation rates.
* **T1:** normal parotid is brighter than muscle and darker than fat or subcutaneous tissue.
* **T2:** parotid is brighter than adjacent muscle and darker than fat.
* **Dark on both:** calcifications, rapid blood flow, fibrous tissue.
* Intravenous contrast helps define neoplasms in specific cases.

**Indication:** discrete and generalized swellings, intrinsic and extrinsic.
**Contraindications:** pacemakers or metallic implants such as aneurysmal clips; patients who cannot keep still; claustrophobic patients.
**Advantages:** no ionizing radiation; excellent soft tissue detail; no routine contrast; accurate localization; **facial nerve may be identifiable**; all planes; combination with PET; MR sialography; few artifacts from restorations.
**Disadvantages:** no function; limited information on hard tissue; may not separate a benign lesion with high water content from a cyst."""),
        _sec("4. Viva Pearls & Must-Draw", """* **CT for bone and stones, MRI for tumors** *(DMR p879-880)*.
* **Fat brightest, parotid next, muscle darkest** *(DMR p880)*.

**Must-draw:** Axial section at the parotid with ramus, facial nerve, retromandibular vein and a mass in the superficial lobe. """ + _VIEW),
    ], [
        _cmp("CT versus MRI for Salivary Glands (DMR p879-881)", "Feature|CT|MRI", "Best for|Bone, stones, inflammation|Soft tissue, tumors before surgery", "Radiation|Yes|No",
             "Contrast|Usually needed for masses|Not routine", "Restorations|Scatter|Minimal artifact", "Not suitable|Contrast allergy (extra)|Pacemaker, metal clips, claustrophobia", "Function|No|No"),
    ], "Axial section through the parotid: ramus, masseter, facial nerve, retromandibular vein, superficial and deep lobes with a mass.", [
        "Which study is best for bone erosion by a salivary lesion?|CT [DMR p879]",
        "Which is the modality of choice before surgery for salivary tumors?|MRI [DMR p880]",
        "Down to which bone do axial CT cuts run?|The hyoid bone [DMR p879]",
        "Why use a semiaxial position?|To avoid interference from dental restorations [DMR p879]",
        "How does an abscess look on CT?|It has a hypervascular wall [DMR p879]",
        "Which lobe is well localized by CT?|The deep lobe of the parotid [DMR p880]",
        "Parotid signal on T1?|Brighter than muscle and darker than fat [DMR p880]",
        "What is dark on both T1 and T2?|Calcification, rapid blood flow and fibrous tissue [DMR p880]",
        "Three contraindications of MRI?|Pacemaker or metal implant, inability to keep still and claustrophobia [DMR p881]",
        "Which nerve may be seen on MRI?|The facial nerve [DMR p881]",
        "What can MRI confuse with a cyst?|Benign lesions with high water content [DMR p881]",
        "Which patients benefit from ultra fast CT?|Children, elderly, claustrophobic or challenged patients who cannot lie still [DMR p880]"]),
]


CHAPTERS += [
    _topic("developmental", "Developmental Disorders of the Salivary Glands", _LONG, [
        "Aberrancy: gland tissue where it is not normally found; also called ectopic (TOM p629).",
        "Aplasia: congenital absence, first described by Gruber in 1885 (TOM p629).",
        "Palatal hyperplasia looks like a tumor, so it is excised for microscopy (TOM p630).",
        "Atresia: newborn with a submandibular swelling within 2 or 3 days (TOM p630).",
        "Accessory parotid lobe: commonest anomaly, up to 20 percent of subjects (TOM p630)."
    ], "Rampant caries with a dry mouth in a young child who takes no drugs: count the salivary glands on imaging. One or more may be missing (TOM p629; the advice is extra).", [
        _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Long Essay (15 Marks):** Classify and describe the developmental disorders of the salivary glands.
* **Short Notes (5 Marks each):** (a) Aberrant salivary gland; (b) Aplasia of salivary glands; (c) Hyperplasia of palatal glands; (d) Congenital fistula.
* **Brief Answers (2 Marks each):** (1) Gingival salivary gland choristoma; (2) Atresia; (3) Accessory parotid duct; (4) Diverticuli; (5) Causes of hyperplasia.

### Say It Word for Word
* **Aberrancy:** "It is defined as the situation in which the salivary gland tissue develops at a site where it is not normally found." *(TOM p629)*
* **Aplasia:** "Aplasia or agenesis is the congenital absence of the salivary gland." *(TOM p629)*
* **Hyperplasia:** "Hyperplasia is the increase in the size of salivary gland." *(TOM p630)*
* **Atresia:** "It is the congenital occlusion or absence of one or two major salivary gland ducts." *(TOM p630)*
* **Diverticuli:** "They are small pouches or out pocketing of the ductal system of one of the major salivary glands." *(TOM p630)*"""),
        _sec("2. Aberrancy (Ectopic Salivary Gland)", """### Features *(TOM p629)*
* Can develop anywhere in the territory of the **first and second branchial arches**: lateral neck, pharynx or middle ear.
* **Site:** most often the cervical region near the parotid, or the body of the mandible. In the mandible it lies **posterior to the first molar** and often has a small communication with a major gland.
* **Developmental lingual mandibular salivary gland depression** is an extreme example: gland tissue within, or more commonly next to, the lingual surface of the mandible in a deep well-circumscribed depression. First described by **Stafne in 1942**: "Stafne's cyst".
* **Neck:** salivary tissue is regularly found in lymph nodes and may be mistaken for **metastatic disease** in a neck dissection specimen.
* **Gingival salivary gland choristoma:** ectopic gland tissue in the gingiva.
* **Significance:** a retention cyst or neoplasm may develop in it."""),
        _sec("3. Aplasia and Hypoplasia", """### Features and Care *(TOM p629-630)*
* First described by **Gruber in 1885**. Goes with **atresia of the lacrimal puncta** and congenital malformation of the temporomandibular component. **MacDonald** suggested an ectodermal origin.
* **Sites:** any one gland or group may be missing, on one or both sides. Hypoplasia is rare; hypoplasia of the parotid is reported with **Melkersson-Rosenthal syndrome**.
* **Symptoms:** xerostomia, even constant sipping of water all day, above all at meals.
* **Results:** rampant dental caries, early loss of deciduous and permanent teeth.
* **Mucosa:** dry, smooth, sometimes pebbly; collects debris. Lips crack and the corners of the mouth fissure.
* **Radiology:** CT shows one gland missing or very small compared with the other side. Often found by chance, as most cases are asymptomatic.
* **Diagnosis:** suspect it when saliva is reduced without any other visible anomaly; confirm by CT.
* **Management:** scrupulous oral hygiene to reduce caries and keep the teeth as long as possible."""),
        _sec("4. Hyperplasia", """### Causes *(TOM p630)*
| Group | Causes |
| :--- | :--- |
| **Hormonal** | Endocrine disorders, menopause |
| **Metabolic** | Gout, diabetes mellitus |
| **Autoimmune** | Sjogren's syndrome, Waldenstrom macroglobulinemia |
| **Syndromes** | Aglossia-adactylia, Heerfordt's, Felty's |
| **Miscellaneous** | Hepatic disease, starvation, alcoholism, inflammation, benign lymphoepithelial lesion, adiposity, hyperthermia, oligomenorrhea, certain drugs |

### Features *(TOM p630)*
* More common in **minor glands of the palate**: small localized swelling, several millimeters to **1 cm**, on the hard palate or at the junction of hard and soft palate.
* Surface intact, firm, sessile, normal color, usually asymptomatic.
* Clinical diagnosis is not specific. CT will diagnose the condition.
* **Management:** **excision for microscopic examination**, because it cannot be told from a minor salivary gland tumor."""),
        _sec("5. Atresia, Accessory Duct, Diverticuli and Congenital Fistula", """### Four Short Notes *(TOM p630-631)*
* **Atresia:** the submandibular duct in the floor of the mouth usually fails to cannulate. The newborn shows a submandibular swelling on that side within **2 or 3 days** from a retention cyst. May cause relatively severe xerostomia.
* **Accessory duct and lobe:** an accessory parotid lobe is the **most common** developmental anomaly, in as many as **20 percent**. It arises from the horizontal part of the parotid duct as it crosses the masseter. Any gland disease may start in it, and the signs then lie outside the normal parotid territory. Additional ducts have also been reported.
* **Diverticuli:** cause recurrent episodes of **acute parotitis**.
* **Congenital fistula:** branchial cleft anomaly with a unilateral (rarely bilateral), painless swelling in the parotid region. **Sinus tracts** open in the crease behind the pinna or in front of the tragus and discharge saliva intermittently. An abscess may form from secondary infection. **Management:** complete surgical excision of the tract; often extensive, and full dissection of the facial nerve may be required."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Stafne 1942, Gruber 1885** *(TOM p629)*.
* **Accessory lobe: 20 percent** *(TOM p630)*.
* **Palatal lump: excise and look** *(TOM p630)*.

**Must-draw:** Side view of the face with the sites of ectopic tissue, accessory lobe, fistula openings and missing gland. """ + _VIEW),
    ], [
        _cmp("Aplasia, Atresia and Hyperplasia (TOM p629-630)", "Feature|Aplasia|Atresia|Hyperplasia",
             "What is wrong|Gland absent|Duct absent or closed|Gland too large", "Shows as|Dry mouth, caries|Swelling in a newborn|Palatal lump", "Treatment|Oral hygiene|Not stated|Excision for microscopy"),
    ], "Side view of the face marking ectopic sites, accessory parotid lobe on the masseter, fistula openings behind the pinna and in front of the tragus.", [
        "Define aberrancy.|Salivary gland tissue at a site where it is not normally found [TOM p629]",
        "In which arches does ectopic tissue occur?|First and second branchial arches [TOM p629]",
        "What can salivary tissue in a neck node be mistaken for?|Metastatic disease [TOM p629]",
        "What is a gingival salivary gland choristoma?|Ectopic salivary tissue in the gingiva [TOM p629]",
        "Who first described aplasia?|Gruber in 1885 [TOM p629]",
        "Which syndrome is linked to parotid hypoplasia?|Melkersson-Rosenthal syndrome [TOM p629]",
        "Dental effect of aplasia?|Rampant caries and early loss of teeth [TOM p629]",
        "Where is hyperplasia commonest?|Minor glands of the palate [TOM p630]",
        "Why excise a hyperplastic palatal gland?|It cannot be told from a minor gland tumor without microscopy [TOM p630]",
        "When does atresia show?|Within 2 or 3 days of life [TOM p630]",
        "Which duct is usually affected in atresia?|The submandibular duct [TOM p630]",
        "Commonest developmental anomaly?|Accessory parotid lobe, up to 20 percent [TOM p630]",
        "What do diverticuli cause?|Recurrent acute parotitis [TOM p630]",
        "Where does a congenital fistula open?|Behind the pinna or in front of the tragus [TOM p630]"]),

    _topic("stafne", "Developmental Salivary Gland Defect (Stafne's Cyst, Static Bone Cavity)", _SHORT, [
        "Synonyms: static bone cavity, Stafne's cyst, lingual mandibular bone cavity, latent bone cyst (TOM p631).",
        "Gland tissue in or beside the lingual surface of the mandible; described by Stafne in 1942 (TOM p631).",
        "Round or ovoid, 1 to 3 cm, below the mandibular canal near the angle (TOM p631).",
        "Dense corticated border because rays pass tangentially through its thick wall (TOM p631).",
        "Asymptomatic; no treatment (TOM p631)."
    ], "Below the canal means not odontogenic. A well corticated oval below the canal near the angle needs no surgery (TOM p631; the first sentence is extra).", [
        _sec("1. Likely Exam Questions & Definition", _PRED + """
* **Short Notes (5 Marks each):** (a) Stafne's bone cyst; (b) Static bone cavity; (c) Radiolucencies below the mandibular canal.
* **Brief Answers (2 Marks each):** (1) Synonyms; (2) Why static; (3) Anterior variant; (4) Reason for the dense border; (5) Treatment.

### Say It Word for Word
* **Definition:** "It is the developmental inclusion of glandular tissue within or more commonly, adjacent to the lingual surface of the body of mandible." *(TOM p631)*"""),
        _sec("2. Origin and Names", """### Points *(TOM p631)*
* **Synonyms:** static bone cavity or cyst, Stafne's cyst or defect, lingual mandibular bone cavity, lingual cortical mandibular defect, latent bone cyst.
* Recognized by **Stafne in 1942**. The mandible develops around the lobe of the gland.
* It remains **stable in size**, hence "static"."""),
        _sec("3. Clinical Features", """### Features *(TOM p631)*
* Rare; **males** more than females.
* **Site:** posterior body of the mandible. A cortical defect may also occur in the **anterior** region, related to the **sublingual gland**.
* **Asymptomatic**; found only on radiographs. Sometimes a notch or depression is palpable in the posterior area."""),
        _sec("4. Radiographic Features", """### Reading the Film *(TOM p631)*
| Feature | Finding |
| :--- | :--- |
| **Site** | Below the **mandibular canal**, above the inferior border, just anterior to the angle, below and just posterior to the second or third molar |
| **Size and shape** | Round or ovoid, **1 to 3 cm**; occasionally bilateral |
| **Border** | Well defined by a **dense radiopaque** line, because rays pass tangentially through the thick wall of the depression |
| **Sublingual variant** | Round or ovoid, rather **poorly circumscribed**, between the first premolar and the central incisor; from impingement of the sublingual gland |"""),
        _sec("5. Diagnosis, Differential Diagnosis and Management", """### Decide *(TOM p631)*
* It cannot be suspected clinically. A round radiolucency **below the canal in the molar area** makes the diagnosis.
* **Radicular cyst:** carious tooth; radiolucency attached to the root.
* **Residual cyst:** pre-extraction film shows a tooth with deep caries.
* **Management:** none necessary."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Below the canal, above the border, in front of the angle** *(TOM p631)*.
* **Static in size, silent in symptoms.**

**Must-draw:** Mandible from the side with the canal and the oval below it, and a cross section with the lingual depression holding gland tissue. """ + _VIEW),
    ], [
        _cmp("Stafne's Defect versus Radicular Cyst (TOM p631)", "Feature|Stafne's defect|Radicular cyst", "Site|Below the mandibular canal|Attached to a root", "Tooth|Sound|Carious", "Border|Dense and thick|Corticated (extra)", "Treatment|None|Treat the tooth and cyst (extra)"),
    ], "Lateral view of the mandible with a corticated oval below the mandibular canal, plus a cross section of the lingual depression.", [
        "Give four synonyms of Stafne's cyst.|Static bone cavity, lingual mandibular bone cavity, lingual cortical mandibular defect and latent bone cyst [TOM p631]",
        "Who recognized it and when?|Stafne in 1942 [TOM p631]",
        "Why is it called static?|It remains stable in size [TOM p631]",
        "Which sex is more affected?|Males [TOM p631]",
        "Where does it lie in relation to the canal?|Below it [TOM p631]",
        "Its usual size?|1 to 3 cm [TOM p631]",
        "Why is the border so dense?|Rays pass tangentially through the thick wall of the depression [TOM p631]",
        "Which gland causes the anterior variant?|Sublingual [TOM p631]",
        "Between which teeth is the anterior variant?|First premolar and central incisor [TOM p631]",
        "Is it symptomatic?|No, it is found on radiographs [TOM p631]",
        "How do you exclude a residual cyst?|A pre-extraction film with a deeply carious tooth points to a residual cyst [TOM p631]",
        "Treatment?|None [TOM p631]"]),

    _topic("sialorrhea", "Sialorrhea (Ptyalism)", _LONG, [
        "Increased salivary secretion; the parasympathetic system drives it (TOM p631).",
        "Drugs: lithium and cholinergic agonists. Toxins: mercury and other metals (TOM p631, DMR p870).",
        "Drooling in infants is poor swallowing, not overproduction (TOM p631).",
        "Oral motor training for at least six months before any surgery (TOM p632).",
        "Atropine 0.4 mg every 4 to 6 hours; not in asthma, glaucoma or synechia (TOM p632)."
    ], "Ask whether the patient makes too much saliva or swallows too little. In infants and in many neuromuscular patients the fault is swallowing (TOM p631).", [
        _sec("1. Likely Exam Questions & Definition", _BOOK + """
* **Long Essay (15 Marks):** TB (second part): Write in detail about mechanism, etiology, clinical features and management of ptyalism.
* **Short Notes (5 Marks each):** (a) Causes of sialorrhea; (b) Management of drooling; (c) Antisialogogues.
* **Brief Answers (2 Marks each):** (1) Water brash; (2) Biofeedback; (3) Dose of atropine; (4) Bilateral tympanic neurectomy; (5) Sialogogue.

### Say It Word for Word
* **Definition:** "An increased salivary secretion is termed as sialorrhea or ptyalism." *(TOM p631)*"""),
        _sec("2. Mechanism", """### Nerve Control *(TOM p631)*
Secretion is mainly under the **parasympathetic** system; its stimulation gives profuse **watery** saliva. Some people cannot swallow their saliva fast enough and drool."""),
        _sec("3. Etiology", """### Causes in TOM *(p631)*
* **Drugs (sialogogues):** act on parasympathetic and sympathetic receptors, by direct CNS stimulation, or by irritating nose and oropharynx, which stimulates the salivary nuclei. Examples: **lithium** and **cholinergic agonists**.
* **Local:** stomatitis, ANUG, erythema multiforme.
* **Systemic:** paralysis, alcoholic neuritis, Parkinson's disease, epilepsy, Down's syndrome, undetermined neuromuscular disorders, head injury, stroke.
* **Protective buffering:** episodic hypersecretion or **water brash** neutralizes stomach acid in gastroesophageal reflux disease.
* **Miscellaneous:** psychic factor, metal poisoning, facial paralysis.

### DMR Table 35.4 *(p870)*
1. **Acute inflammation of the oral mucosa:** stomatitis, glossitis, pharyngitis, tonsillitis.
2. **Eruption of teeth** in infants.
3. **Mental retardation** (book's term), neurosis, psychosis.
4. **Parkinsonism**, schizophrenia, epilepsy.
5. **Poisoning:** acrodynia (mercury poisoning).
6. **Epilepsy** (listed a second time).
7. **Rabies.**
8. **Familial dysautonomia** (printed Riley Rey syndrome): excess salivation and sweating.
9. **Local oral diseases:** herpetic stomatitis, ANUG, aphthous ulcer, carcinoma of the oral cavity.
10. **Fracture of the jaw bones.**"""),
        _sec("4. Clinical Features", """### Effects *(TOM p631-632)*
* Flow is higher in infancy and childhood, but infant drooling comes from inadequate swallowing.
* Problem ranges from mild embarrassment to emotional and physical impairment; numerous changes of clothing or bibs each day.
* **Signs:** cheek scarring, lip chapping, infection from constant contact with saliva.
* Soiling of clothes, furniture, books and people leads to social rejection, employment difficulties and stigma."""),
        _sec("5. Management: Non-surgical", """### Steps *(TOM p632)*
1. **Children under four years** with mild or moderate drooling: no treatment; it may improve spontaneously.
2. **Oral motor training:** key non-surgical method, for a minimum of **six months** before any surgery is considered.
3. **Biofeedback:** conditioning to swallow more often; for aware patients with modest drooling and motivated parents.
4. **Remove local factors:** dental disease, nasal airway obstruction, poor seating, inappropriate medication.
5. **Atropine sulfate:** reduces resting secretion, oral accumulation and pharyngeal-laryngeal pooling in **more than 50 percent** of patients.
    * **Action:** competitive antagonist of the muscarinic action of acetylcholine; it does not stop its release.
    * **Time:** effect in 30 minutes to one hour, peak within two hours, may last four hours.
    * **Dose:** adults **0.4 mg** orally every 4 to 6 hours; children **0.01 mg/kg**, not above 0.4 mg, every 4 to 6 hours.
    * **Contraindications:** asthma, glaucoma, synechia between iris and lens.
6. **Other antisialogogues:** scopolamine **0.4 to 0.6 mg**, methantheline **50 to 100 mg**, propantheline **15 to 30 mg**."""),
        _sec("6. Management: Surgical", """### When and What *(TOM p632)*
* **Primary choice** in people with cognitive delay and profuse drooling; **secondary** after failure of non-surgical therapy for at least six months.
* **Relocation of the duct:** submandibular and parotid ducts moved posteriorly to the tonsillar fossa.
* **Bilateral tympanic neurectomy:** cutting the chorda tympani destroys the parasympathetic supply."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Four and six:** no treatment under four years; six months of training before surgery *(TOM p632)*.
* **Atropine: no in asthma and glaucoma** *(TOM p632)*.

**Must-draw:** Management ladder from observation to neurectomy, and the block of acetylcholine at the acinus. """ + _VIEW),
    ], [
        _cmp("Sialorrhea versus Xerostomia (TOM p631-633)", "Feature|Sialorrhea|Xerostomia", "Saliva|Increased or not swallowed|Reduced", "Typical drugs|Lithium, cholinergic agonists|Antihistamines, antihypertensives, anticonvulsants",
             "Mouth|Chapped lips, wet skin|Dry mucosa, caries, candidiasis", "Drug treatment|Atropine|Pilocarpine", "Asthma|Avoid atropine|Avoid pilocarpine"),
    ], "Ladder of treatment: observe, oral motor training, biofeedback, remove local factors, atropine, duct relocation, neurectomy.", [
        "Define sialorrhea.|Increased salivary secretion, also called ptyalism [TOM p631]",
        "Which nerve system drives watery saliva?|Parasympathetic [TOM p631]",
        "Two drugs that cause sialorrhea?|Lithium and cholinergic agonists [TOM p631]",
        "What is water brash?|Episodic hypersecretion that neutralizes stomach acid in reflux disease [TOM p631]",
        "Which poisoning causes salivation?|Mercury poisoning or acrodynia [DMR p870]",
        "Which infection causes salivation?|Rabies [DMR p870]",
        "Why do infants drool?|Inadequate swallowing rather than overproduction [TOM p631]",
        "Below which age is mild drooling left alone?|Four years [TOM p632]",
        "How long is oral motor training given?|At least six months [TOM p632]",
        "Adult dose of atropine?|0.4 mg every 4 to 6 hours by mouth [TOM p632]",
        "Three contraindications of atropine?|Asthma, glaucoma and synechia [TOM p632]",
        "How does atropine work?|Competitive antagonist of acetylcholine at muscarinic receptors [TOM p632]",
        "Dose of propantheline?|15 to 30 mg [TOM p632]",
        "Where are the ducts relocated?|To the tonsillar fossa [TOM p632]",
        "Which nerve is cut in tympanic neurectomy?|Chorda tympani [TOM p632]"]),

    _topic("xerostomia_features", "Xerostomia: Etiology and Clinical Features", _LONG, [
        "Subjective dryness of the mouth; a sign of salivary gland dysfunction (TOM p632).",
        "About 500 drugs can cause it, mostly by an antimuscarinic action (TOM p632).",
        "Radiation: parotid is most sensitive, serous acini before mucus (TOM p632).",
        "Dry, pale, thin mucosa; the tongue blade sticks; caries and candidiasis rise (TOM p633).",
        "Remaining saliva is foamy, thick and ropey (TOM p633)."
    ], "Press a tongue blade against the cheek. If it sticks, the mouth is dry. Then ask for the list of medicines (TOM p632-633).", [
        _sec("1. Likely Exam Questions & Definition", _BOOK + """
* **Long Essay (15 Marks):** TB: What is xerostomia? Write in detail about etiology, clinical features and management of xerostomia.
* **Short Notes (5 Marks each):** (a) Causes of xerostomia; (b) Radiation and salivary glands; (c) Oral signs of xerostomia.
* **Brief Answers (2 Marks each):** (1) Number of drugs; (2) Order of radiosensitivity; (3) Tongue blade sign; (4) Type of residual saliva; (5) Vitamin deficiency that causes it.

### Say It Word for Word
* **Definition:** "It is the subjective clinical condition of less than normal amount of saliva. It is dryness of mouth, which is a clinical manifestation of salivary gland dysfunction." *(TOM p632)*"""),
        _sec("2. Etiology in TOM", """### Causes *(TOM p632)*
* **Radiation:** damage depends on dose, time and volume; acinar damage is noted after a **single 100 rads** dose. Sensitivity falls in this order: **parotid, submandibular, sublingual, minor glands**. Serous acini are more sensitive than mucus cells. With more dose the acini break up and are replaced by fibrous or fatty tissue (printed "faulty"). Stimulated and unstimulated flow both fall dramatically.
* **Drugs:** about **500**. Anticonvulsants, antiemetics, antihistaminics, antihypertensives, antispasmodics. Mostly **antimuscarinic**; also vasoconstriction in the gland, fluid and electrolyte change, altered acinar or ductal function.
* **Local:** decreased mastication, smoking, mouth breathing.
* **Developmental and others:** gland anomalies, tumors, autoimmune states, disease of the afferent or efferent nerve path.
* **Systemic**
    * **Nutritional:** pernicious anemia, iron deficiency anemia, deficiency of vitamin A and hormones.
    * **Fluid loss:** hemorrhage, sweating, diarrhea, vomiting.
    * **Diabetes mellitus; Sjogren's syndrome.**
    * **Others:** high temperature with dehydration, HIV infection, sarcoidosis, graft versus host reaction."""),
        _sec("3. Etiology in DMR", """### Table 35.3 *(DMR p869)*
| Group | Causes |
| :--- | :--- |
| **A. Pharmaceuticals** | Anticholinergics, antidepressants, sympathomimetics, opium derivatives, barbiturates, antihistaminics, antipsychotics, diuretics, sedatives, hypnotics and tranquilizers, digitalis, chemotherapeutics, steroids |
| **B. Radiation therapy** | External beam; internal radionuclide therapy |
| **C. Oncologic chemotherapy** | |
| **D. Systemic diseases** | Sjogren's syndrome, sarcoidosis, tuberculosis, graft versus host reaction, cystic fibrosis, Bell's palsy, diabetes, amyloidosis, HIV, thyroid disease (hyper and hypo), congestive cardiac failure, ascites, liver cirrhosis, encephalitis, brain tumors, iron deficiency and pernicious anemia |
| **E. Psychological** | Emotional disturbance (stress and strain), depression, hysteria, neurosis |
| **F. Fluid or electrolyte change** | Malnutrition, anorexia, bulimia, dehydration, diarrhea, vomiting |
| **G. Salivary gland disorders** | Aplasia, inflammation and infection, tumors, atrophy, obstruction, excision or irradiation |
| **H. Miscellaneous** | Menopause, toxemia, mouth breathing, poisoning, chronic alcoholism, smoking, local snuff, betel nut chewing, neurological operations |"""),
        _sec("4. Clinical Features", """### Symptoms *(TOM p632-633)*
* Thirst, more fluids, above all at meals; use of chewing gum and sour candy.
* Difficulty in swallowing, speech and eating dry food.
* Burning and tingling, frequent oral infections, intolerance to dental appliances, abnormal taste.
* Painful salivary gland enlargement.
* **Other glands:** blurred vision, dry eyes with itching, burning and sandy feeling; dry pharynx and skin; itching and burning of the vagina.

### Signs *(TOM p633)*
* Mucosa thin, pale and dry; **tongue blade may adhere**.
* Tongue: atrophy of papillae, inflammation, fissures, cracks, denudation.
* More dental caries.
* **Candidiasis:** pseudomembranous and hyperplastic, because cleansing and antimicrobial action is lost.
* **Residual saliva:** foamy, thick and ropey."""),
        _sec("5. Viva Pearls & Must-Draw", """* **500 drugs** *(TOM p632)*.
* **Radiation hits serous before mucus, parotid before all** *(TOM p632)*.

**Must-draw:** Dry mouth with labelled signs surrounded by the groups of causes. """ + _VIEW),
    ], [
        _cmp("Drug-induced versus Radiation-induced Xerostomia (TOM p632)", "Feature|Drug|Radiation", "Mechanism|Antimuscarinic block|Destruction of acini with fibrosis", "Gland tissue|Intact (extra)|Lost", "First step|Stop or change the drug (p633)|Substitutes and protection (extra)"),
    ], "Face and open mouth with dry fissured tongue, caries and candida, ringed by the cause groups.", [
        "Define xerostomia.|Subjective condition of less than normal saliva, a sign of gland dysfunction [TOM p632]",
        "How many drugs can cause it?|About 500 [TOM p632]",
        "Usual mechanism of drugs?|Antimuscarinic effect [TOM p632]",
        "Which gland is most radiosensitive?|The parotid [TOM p632]",
        "Which acini are more sensitive to radiation?|Serous [TOM p632]",
        "Dose at which acinar damage is noted?|A single dose of 100 rads [TOM p632]",
        "Which vitamin deficiency causes xerostomia?|Vitamin A [TOM p632]",
        "Name three local causes.|Decreased mastication, smoking and mouth breathing [TOM p632]",
        "Name three cardiac or fluid drugs that cause it.|Digitalis, diuretics and antihypertensives [DMR p869, TOM p632]",
        "Which chewing habit is listed by DMR?|Betel nut chewing [DMR p869]",
        "What is the tongue blade sign?|The blade sticks to the dry mucosa [TOM p633]",
        "Which forms of candidiasis occur?|Pseudomembranous and hyperplastic [TOM p633]",
        "How is residual saliva?|Foamy, thick and ropey [TOM p633]",
        "Why is candidiasis common?|Loss of cleansing and antimicrobial activity of saliva [TOM p633]"]),

    _topic("xerostomia_management", "Xerostomia: Management", _LONG, [
        "Stimulate what is left, substitute what is lost, protect the teeth (TOM p633).",
        "Pilocarpine 5 mg three times a day; effect lasts 3 hours; not in asthma (TOM p633).",
        "Bromhexine 8 mg TDS; anethole trithione 25 mg, 1 to 2 tablets TDS (TOM p633).",
        "Substitutes are based on carboxymethylcellulose or hydroxyethylcellulose (TOM p633).",
        "Stop the drug that causes the dryness (TOM p633)."
    ], "Citric acid makes saliva flow but also dissolves enamel. In a dry mouth choose sugar-free gum and candy without citric acid (TOM p633).", [
        _sec("1. Likely Exam Questions", _BOOK + """
* **Long Essay (15 Marks):** TB (last part): Management of xerostomia.
* **Short Notes (5 Marks each):** (a) Pilocarpine; (b) Salivary substitutes; (c) Advice to a patient with a dry mouth.
* **Brief Answers (2 Marks each):** (1) Dose of bromhexine; (2) Anethole trithione; (3) Composition of artificial saliva; (4) Disadvantages of local stimulation; (5) Enzymes in oral hygiene products."""),
        _sec("2. Stimulation of Salivary Production", """### Local *(TOM p633)*
Chewing gums, mints, paraffin, citric acid lozenges and rinses.
**Disadvantages:** short-lived; frequent application is inconvenient; citric acid may irritate mucosa; continuous use may demineralize teeth.

### Systemic *(TOM p633)*
| Drug | Action | Dose |
| :--- | :--- | :--- |
| **Bromhexine** | Mucolytic and mucokinetic; thin copious bronchial secretions | Adults **8 mg TDS**; 1 to 5 years **4 mg BD**; 5 to 10 years **4 mg TDS** |
| **Anethole trithione (ANTT)** | Directly acting cholinergic agonist | **1 to 2 tablets (25 mg) TDS** |
| **Pilocarpine** | Cholinergic parasympathomimetic; raises secretion of sweat, salivary, lacrimal, gastric, pancreatic, intestinal glands and respiratory mucosa | **5 mg TDS**; increases flow for **3 hours**; avoid in **asthma** |"""),
        _sec("3. Symptomatic Treatment", """### Salivary Substitutes *(TOM p633)*
Contain **carboxymethylcellulose** or **hydroxyethylcellulose** as lubricants, with sweeteners, preservative and chloride or fluoride salts.
**Disadvantages:** regular use is inconvenient; more viscous than saliva; expensive; no antimicrobial or other protective action.

### Artificial Saliva *(TOM p633)*
| Ingredient | g/L |
| :--- | :--- |
| Carboxymethylcellulose | 10 |
| Sorbitol | 30 |
| Potassium chloride | 1.2 |
| Sodium chloride | 0.843 |
| Magnesium chloride | 0.051 |
| Calcium chloride | 0.146 |
| Dipotassium hydrogen phosphate | 0.342 |

* **Oral hygiene products** with **lactoperoxidase, lysozyme and lactoferrin**.
* **Discontinue** the drug that causes xerostomia."""),
        _sec("4. Advice to the Patient", """### Seven Suggestions *(TOM p633)*
1. Very sweet or tart foods and drinks such as lemonade (not with sensitive teeth or a sore throat).
2. Sugar-free hard candy **without citric acid**, popsicles or sugar-free gum.
3. Ice cubes or home-made ice lollies of fresh juice.
4. **Avoid** chewable vitamin C and acidic sugared lozenges; dry foods such as cookies, toast and crackers unless softened; chocolate, peanut butter and pastry, which stick to the palate; over-salty foods.
5. Take soft and liquid foods.
6. Sip water every few minutes; carry a small bottle.

Items 1 and 2 pull in different directions: sweet or tart food helps flow but harms teeth, so sugar-free is safer in a dentate patient (extra)."""),
        _sec("5. Viva Pearls & Must-Draw", """* **5 mg, three times, three hours** for pilocarpine *(TOM p633)*.
* **Substitute wets, but does not protect** *(TOM p633)*.

**Must-draw:** Flowchart: stop the drug, stimulate if gland tissue remains, substitute if not, protect the teeth. """ + _VIEW),
    ], [
        _cmp("Stimulants versus Substitutes (TOM p633)", "Feature|Stimulants|Substitutes", "Needs working gland|Yes (extra)|No (extra)", "Examples|Gum, pilocarpine, bromhexine, ANTT|Carboxymethylcellulose solutions", "Main drawback|Short-lived; asthma excludes pilocarpine|Viscous, costly, no protection"),
    ], "Flowchart of xerostomia care: remove cause, stimulate, substitute, protect.", [
        "Dose of pilocarpine?|5 mg three times a day [TOM p633]",
        "How long does pilocarpine act?|About 3 hours [TOM p633]",
        "In which disease is pilocarpine avoided?|Asthma [TOM p633]",
        "Adult dose of bromhexine?|8 mg three times a day [TOM p633]",
        "What is ANTT?|Anethole trithione, a directly acting cholinergic agonist [TOM p633]",
        "Dose of ANTT?|1 to 2 tablets of 25 mg three times a day [TOM p633]",
        "Lubricant in salivary substitutes?|Carboxymethylcellulose or hydroxyethylcellulose [TOM p633]",
        "How much sorbitol is in artificial saliva?|30 g per liter [TOM p633]",
        "How much carboxymethylcellulose?|10 g per liter [TOM p633]",
        "Four disadvantages of substitutes?|Inconvenient, viscous, expensive and not protective [TOM p633]",
        "Which proteins should oral hygiene products contain?|Lactoperoxidase, lysozyme and lactoferrin [TOM p633]",
        "Disadvantage of citric acid stimulation?|Irritates mucosa and may demineralize teeth [TOM p633]",
        "Which foods stick to the palate?|Chocolate, peanut butter and pastry [TOM p633]"]),

    _topic("sialolithiasis_features", "Sialolithiasis: Composition, Causes and Clinical Features", _LONG, [
        "Calcific concretions in the parenchyma or ducts of a salivary gland (TOM p633).",
        "Submandibular 83, parotid 10, sublingual 7 percent (TOM p634, DMR p882).",
        "Chiefly hydroxyapatite with octacalcium phosphate, in concentric shells (TOM p633).",
        "Pain and swelling at meals that settle afterwards (TOM p634).",
        "Swab test: the swab over the blocked duct stays dry (TOM p634)."
    ], "Lemon and two swabs: one stays dry. That is the side with the stone (TOM p634).", [
        _sec("1. Likely Exam Questions & Definition", _BOOK + """
* **Long Essay (15 Marks):** Define sialolithiasis. Describe etiology, clinical features, radiographic features and management.
* **Short Notes (5 Marks each):** (a) TB: Sialolithiasis; (b) Why stones are common in the submandibular gland; (c) Swab test.
* **Brief Answers (2 Marks each):** (1) Composition of a sialolith; (2) Site frequency; (3) Ductal and glandular stones; (4) Stones in minor glands; (5) Neurohumoral mechanism.

### Say It Word for Word
* **Definition:** "It is the formation of calcific concretions within the parenchyma or ductal system of the major or minor salivary glands." *(TOM p633; same wording in DMR p882)*"""),
        _sec("2. Composition and Pathogenesis", """### What a Stone Is *(TOM p633)*
* Also called salivary gland stone or calculus. "These are the most common calcifications found in soft tissues of oro-orbital region."
* **Structure:** laminated layers of organic material covered with concentric shells of calcified material.
* **Crystal:** chiefly **hydroxyapatite**, with octacalcium phosphate.
* **Chemistry:** mainly calcium phosphate and carbon, traces of magnesium, potassium, chloride and ammonium.

### How It Forms *(TOM p633)*
1. **Neurohumoral mechanism:** a condition that leads to salivary stagnation makes a **nidus and matrix**.
2. **Metabolic mechanism:** with coexisting inflammation, salivary salts precipitate into the matrix."""),
        _sec("3. Why the Submandibular Gland", """### Prevalence *(TOM p634, DMR p882)*
**Submandibular 83 percent, parotid 10 percent, sublingual 7 percent.**

| Anatomic factors | Physicochemical factors (physiological in DMR) |
| :--- | :--- |
| Long and irregular course of Wharton's duct | High mucin content |
| Gland and ducts in a dependent position | Alkaline saliva with a high percentage of organic matter |
| Greater size and position of the orifice | More calcium and phosphate salts |
| Orifice much smaller than the duct lumen | Low carbon dioxide |
| | Rich in phosphatase enzyme |

**Types:** ductal and glandular sialoliths."""),
        _sec("4. Clinical Features", """### Symptoms *(TOM p634)*
* **Middle-aged**, slightly more **men**.
* Stones inside the gland cause less severe symptoms than extraglandular or intraductal ones; there may be none at all, and the stone is then a chance finding on a radiograph *(DMR p882)*.
* **Pain:** moderately severe, from saliva under pressure behind the block.
* **Swelling:** intermittent and transient, **during meals**, resolves afterwards. The stone rarely blocks the duct completely, so saliva seeps past as demand falls.
* **Untreated:** acute suppuration with fever and malaise. DMR: chronic retrograde infection from reduced flow *(DMR p882)*.

### Signs *(TOM p634)*
* **Pus** from the duct orifice; swelling, redness and tenderness around the duct.
* Peripheral duct stones of sufficient size may be **palpated**.
* The mucosa may **ulcerate**, letting the stone extend into the floor of the mouth.
* **No saliva** from the duct.
* Usually solitary; a few millimeters to several centimeters.

### Swab Test *(TOM p634)*
1. Place a dry swab on each duct orifice.
2. Drop lemon juice on the dorsum of the tongue.
3. After **one minute** ask the patient to raise the tongue.
4. The swab over the blocked duct stays **dry**; the other is wet."""),
        _sec("5. Stones in Minor Glands", """### Rare Form *(TOM p634)*
Most common in the **buccal mucosa**, near the commissure or the mandibular mucobuccal fold; more common after **39 years**. Firm, freely movable, deeply placed masses."""),
        _sec("6. Viva Pearls & Must-Draw", """* **83, 10, 7** *(TOM p634)*.
* **Long duct, uphill flow, thick alkaline saliva** *(TOM p634)*.

**Must-draw:** Floor of the mouth with a stone in Wharton's duct and the dilated duct behind it, and the two-swab test. """ + _VIEW),
    ], [
        _cmp("Ductal versus Glandular Stone (TOM p634, p637)", "Feature|Ductal|Glandular", "Symptoms|More severe|Less severe", "Felt by|Palpation or probe|Often not felt (extra)", "Treatment|Incision over the stone if near the orifice|Excision of the gland"),
    ], "Floor of the mouth with a stone in Wharton's duct, dilatation behind it, and the two-swab test.", [
        "Define sialolithiasis.|Formation of calcific concretions within the parenchyma or ducts of salivary glands [TOM p633]",
        "Main crystal of a sialolith?|Hydroxyapatite [TOM p633]",
        "Share in the submandibular gland?|83 percent [TOM p634]",
        "Share in the parotid and sublingual?|10 and 7 percent [TOM p634]",
        "Four anatomic reasons for submandibular stones?|Long irregular duct, dependent position, position of the orifice and an orifice smaller than the lumen [TOM p634]",
        "Which enzyme is rich in submandibular saliva?|Phosphatase [TOM p634]",
        "When does the swelling appear?|During meals [TOM p634]",
        "Why does it subside?|The block is partial and saliva seeps past as demand falls [TOM p634]",
        "How is the swab test read?|The swab on the blocked duct stays dry after lemon juice [TOM p634]",
        "Which stones cause milder symptoms?|Intraglandular stones [TOM p634]",
        "Common site of minor gland stones?|Buccal mucosa near the commissure or mandibular fold [TOM p634]",
        "After which age are minor gland stones more common?|39 years [TOM p634]",
        "What happens without treatment?|Acute suppuration with fever and malaise [TOM p634]",
        "Name the two mechanisms of stone formation.|Neurohumoral and metabolic [TOM p633]"]),

    _topic("sialolithiasis_radiology", "Sialolithiasis: Radiology, Differential Diagnosis and Management", _LONG, [
        "Submandibular duct stone: mandibular occlusal view. Parotid: periapical in the buccal vestibule (TOM p634).",
        "Oval or cylindrical, smooth, laminated; pinhead to an inch or more, girth about 5 mm (TOM p635, DMR p882).",
        "Radiolucent stone: filling defect on the sialogram (DMR p882).",
        "Tonsilloliths are multiple and punctate; nodes look like cauliflower (DMR p883).",
        "Stone near the orifice: incise over it. Stone in the gland: remove the gland (TOM p637)."
    ], "Take two films at right angles. A stone that hides behind a root on the panoramic film may be missing on the occlusal film and the other way round (DMR p871, p883).", [
        _sec("1. Likely Exam Questions", _BOOK + """
* **Long Essay (15 Marks):** Radiographic features, differential diagnosis and management of salivary calculi.
* **Short Notes (5 Marks each):** (a) TB: Sialolithiasis; (b) Differential diagnosis of a radiopacity near the angle; (c) Lithotripsy.
* **Brief Answers (2 Marks each):** (1) Views for a stone; (2) Filling defect; (3) Phlebolith; (4) Tonsillolith; (5) Sialendoscopy."""),
        _sec("2. Radiographic Features", """### The Stone *(TOM p634-635, DMR p882-883)*
| Feature | Finding |
| :--- | :--- |
| **Views** | Standard mandibular occlusal for the submandibular duct; periapical in the buccal vestibule for the parotid; reduce the exposure to avoid burnout |
| **Density** | TOM: almost all radiopaque, even small ones on a good film. DMR: radiopaque or radiolucent, depending on calcification; homogeneous when visible |
| **Number** | Solitary or multiple |
| **Shape** | Usually oval; cylindrical with multiple layers of calcification (TOM); long cigar, oval or round (DMR) |
| **Border** | Smooth, even radiodensity |
| **Size** | Little more than a pinhead to an inch or more; girth about **5 mm** |

### Other Imaging *(TOM p634-635, DMR p882-883)*
* **Sialography:** for radiolucent stones: **filling defect**, dilatation proximal to the stone, contrast behind it. The dye usually flows around the stone. Dense contrast may hide a small stone. Dilatation suggests obstruction even when the stone is not visible.
* **CT:** dense area; finds minimally calcified stones missed on plain films.
* **Ultrasound:** larger stones are echo-dense spots with acoustic shadows."""),
        _sec("3. Diagnosis", """### At the Chair *(TOM p635)*
* **Palpation is indispensable:** the gland is larger or firmer than on the other side. Milk it and inspect the saliva. **Stretch** the soft tissue over the duct: the shape of the stone shows, and its yellow color may be seen through thin mucosa.
* **Metallic duct probe:** confirms the stone and its position.
* **Radiographs**, then **sialography** for stones not seen on standard films."""),
        _sec("4. Differential Diagnosis", """### Radiopacity near the Gland *(TOM p635, DMR p883)*
| Lesion | How it differs |
| :--- | :--- |
| **Gas bubble** in sialography | More circular, easily removed |
| **Hyoid bone** | Bilateral on the panoramic film |
| **Myositis ossificans** | Restricted mandibular movement |
| **Phlebolith** | No sialadenitis; rounded, with laminations or a central dark area |
| **Calcified submandibular node** | Cauliflower shaped; painful swelling favors a sialolith |
| **Palatine tonsillolith** | Over the ramus like a parotid stone, but multiple and punctate |
| **Chondrodystrophia calcificans congenita** | Calcification in the neck that resembles submaxillary calculi |"""),
        _sec("5. Management", """### From Simple to Surgical *(TOM p635-637, DMR p883)*
1. **Small stone:** gentle massage toward the orifice, **sialogogues**, moist heat, more fluids. Oil-based sialography may also stimulate discharge (DMR).
2. **Stone near the orifice:** incision through the mucosa directly over it.
3. **Stone in the submandibular gland:** excision of the gland.
4. **Acute infection:** antibiotics.
5. **Salivary gland endoscopy:** newer method of removal.
6. **Lithotripsy:** the stone is broken in the gland; **extracorporeal shock wave lithotripsy** has succeeded in many patients."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Occlusal film for Wharton, cheek film for Stensen** *(TOM p634)*.
* **Dark center: phlebolith. Cauliflower: node. Punctate cluster: tonsil** *(DMR p883)*.

**Must-draw:** Mandibular occlusal film with an oval stone, and small drawings of the look-alikes. """ + _VIEW),
    ], [
        _cmp("Sialolith and Its Look-alikes (TOM p635, DMR p883)", "Feature|Sialolith|Phlebolith|Calcified node|Tonsillolith",
             "Shape|Oval or cigar|Round|Cauliflower|Punctate, multiple", "Inside|Layers or homogeneous|Laminated, dark center|Irregular (extra)|Small specks", "Swelling at meals|Yes|No|No|No"),
        _cmp("Radiopaque or Radiolucent Stones in the Two Books", "Point|TOM p635|DMR p882", "Density|Almost all radiopaque|Radiopaque or radiolucent with the degree of calcification", "Shape|Oval, cylindrical, layered|Long cigar, oval or round"),
    ], "Mandibular occlusal view with an oval stone in Wharton's duct, and the look-alikes: phlebolith, node, tonsilloliths, hyoid.", [
        "Best view for a submandibular duct stone?|Standard mandibular occlusal view [TOM p634]",
        "Best view for a parotid duct stone?|Periapical film in the buccal vestibule [TOM p634]",
        "Usual shape of a stone?|Oval or cylindrical with layers [TOM p635]",
        "Girth of a stone?|About 5 mm [TOM p635]",
        "How does a radiolucent stone show?|As a ductal filling defect on the sialogram [DMR p882]",
        "Which way does the duct dilate?|Proximal to the obstruction [DMR p882]",
        "How do you exclude a gas bubble?|It is more circular and easily removed [TOM p635]",
        "How does a phlebolith differ?|Round, laminated or with a dark center, and no sialadenitis [TOM p635]",
        "Shape of a calcified node?|Cauliflower [DMR p883]",
        "How do tonsilloliths look?|Multiple and punctate over the ramus [DMR p883]",
        "Treatment of a stone near the orifice?|Incision through the mucosa directly over it [TOM p637]",
        "Treatment of a stone within the submandibular gland?|Excision of the gland [TOM p637]",
        "What is lithotripsy?|Fragmentation of the stone, now by extracorporeal shock waves [TOM p637]",
        "What helps a small stone pass?|Massage, sialogogues, moist heat and fluids [TOM p635]"]),

    _topic("other_obstruction", "Mucus Plug, Stricture, Sialodochitis and Parotid Fistula", _LONG, [
        "Mucus plug: an incompletely mineralized sialolith (TOM p637).",
        "Papillary obstruction: acute ulcerative or chronic fibrotic (TOM p637).",
        "Healthy gland with a scarred duct: dilate with lacrimal probes, then ductoplasty (TOM p637).",
        "Sialodochitis: sausage-string duct from alternating strictures and dilatations (DMR p885).",
        "Parotid fistula: discharge on the cheek only during meals (TOM p638)."
    ], "Swelling at meals with no stone on any film: think of a mucus plug, a stricture or a denture flange over the duct (TOM p637).", [
        _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Long Essay (15 Marks):** Describe the obstructive disorders of the salivary glands other than sialolithiasis.
* **Short Notes (5 Marks each):** (a) Parotid fistula; (b) Strictures of the salivary duct; (c) Sialodochitis; (d) Mucus plug.
* **Brief Answers (2 Marks each):** (1) Foreign bodies in the duct; (2) Extraductal causes; (3) Ductoplasty; (4) External fistula; (5) Sausage-string appearance.

### Say It Word for Word
* **Mucus plugs:** "These are incompletely mineralized sialoliths." *(TOM p637)*
* **Sialodochitis:** "This is an inflammation of the ductal system of the salivary glands." *(DMR p885)*"""),
        _sec("2. Mucus Plug, Foreign Body and Extraductal Causes", """### Points *(TOM p637)*
* **Mucus plug:** symptoms and signs of a stone. Diagnosis from history, radiographs and sialograms: obstruction by a **non-mineralized** object.
* **Foreign bodies:** rare; in **Wharton's duct** more than Stensen's. Toothbrush bristles, toothpicks, spikes of wheat, fish bone, fingernail. They cause obstruction and inflammation.
* **Extraductal:** muscle pressure, tumors, enlarged lymph nodes, **denture flanges**."""),
        _sec("3. Strictures and Stenosis", """### Etiology *(TOM p637)*
* **Irritation** from prostheses, maloccluded or malpositioned teeth.
* **Acute trauma** with edema or scarring.
* **Tumor** inside the duct.

### Types and Treatment *(TOM p637)*
| Type | Cause | Treatment |
| :--- | :--- | :--- |
| **Papillary, acute ulcerative** | Acute trauma to the papilla | Saline rinses and gland massage; heals without scarring |
| **Papillary, chronic fibrotic** | Recurrent irritation; scar present | Not stated separately |
| **Duct, after acute trauma** | Edema | Keep the duct patent until edema resolves |
| **Duct, from irritation or scar** | Contracture | Sialogram first; if the gland is healthy, repeated dilatation with **lacrimal probes**; if that fails, **ductoplasty** |"""),
        _sec("4. Sialodochitis (Ductal Sialadenitis)", """### Features *(DMR p885)*
* Common in both parotid and submandibular glands.
* **Sialogram:** dilatation of the ductal system. With interstitial fibrosis the main duct and major branches show a **sausage-string appearance**: alternating strictures and dilatations. Similar change on thin section MRI.
* **MR sialography:** heavily **T2-weighted** images without contrast injection. Shows the main and secondary ducts, not the finer ones; useful when the duct cannot be cannulated.
* **Management:** same as for sialadenitis: oral hygiene, fluids, sialogogues and an appropriate antibiotic."""),
        _sec("5. Parotid Fistula", """### Features and Care *(TOM p637-638)*
* From the gland or the duct. **Internal** opens inside the mouth, **external** on the skin.
* **Causes:** penetrating injury, particularly glass splinters; rupture of a parotid abscess; inadvertent incision while draining an abscess; complication of superficial parotidectomy.
* **Symptoms:** opening in the cheek with discharge, **only during meals**. The skin around may be excoriated.
* **Sialogram:** shows whether the fistula belongs to the main duct, a ductule or the gland.
* **Management:** surgical **reconstruction of the duct**."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Lacrimal probe before ductoplasty** *(TOM p637)*.
* **Leaks at lunch: parotid fistula** *(TOM p638)*.

**Must-draw:** Duct with a plug, a stricture, a denture flange pressing on it, and an external fistula on the cheek. """ + _VIEW),
    ], [
        _cmp("Stone, Plug and Stricture (TOM p634-637)", "Feature|Stone|Mucus plug|Stricture", "Plain film|Usually radiopaque|Negative|Negative", "Sialogram|Filling defect|Filling defect (extra)|Narrow segment (extra)", "Treatment|Remove the stone|As for a stone (extra)|Dilate, then ductoplasty"),
        _cmp("Internal versus External Parotid Fistula (TOM p637)", "Feature|Internal|External", "Opens|Inside the mouth|On the skin of the cheek", "Trouble|Little (extra)|Wet, excoriated skin at meals"),
    ], "Stensen's duct with a mucus plug, a stricture, a denture flange pressing from outside, and an external fistula.", [
        "What is a mucus plug?|An incompletely mineralized sialolith [TOM p637]",
        "Which duct lodges foreign bodies more often?|Wharton's duct [TOM p637]",
        "Name three foreign bodies.|Toothbrush bristle, toothpick and fish bone [TOM p637]",
        "Name a prosthetic cause of obstruction.|Denture flange pressing on the duct [TOM p637]",
        "Two types of papillary obstruction?|Acute ulcerative and chronic fibrotic [TOM p637]",
        "Treatment of acute ulcerative obstruction?|Saline rinses and gland massage [TOM p637]",
        "What dilates a scarred duct?|Lacrimal probes [TOM p637]",
        "What if dilatation fails?|Ductoplasty [TOM p637]",
        "Define sialodochitis.|Inflammation of the ductal system of the salivary glands [DMR p885]",
        "Its sialographic sign?|Sausage-string appearance [DMR p885]",
        "When is MR sialography useful?|When the duct cannot be cannulated [DMR p885]",
        "When does a parotid fistula discharge?|Only during meals [TOM p638]",
        "Commonest object in traumatic fistula?|Glass splinters [TOM p637]",
        "Treatment of parotid fistula?|Reconstruction of the duct [TOM p638]"]),

    _topic("mucocele_duct_cyst", "Mucocele, Salivary Duct Cyst and Imaging of Salivary Cysts", _LONG, [
        "Mucocele: saliva pooled at an injured minor gland; no epithelial lining, so not a true cyst (TOM p638).",
        "Lower lip, young patients, 5 to 10 mm, bluish and dome-shaped (TOM p638).",
        "Remove the feeding minor glands with it to prevent recurrence (TOM p638-639).",
        "Salivary duct cyst: true cyst from obstruction, in older patients (TOM p641).",
        "Cysts are low on T1, high on T2 and do not enhance inside (DMR p888)."
    ], "Lateral to the midline of the lower lip, bluish, comes and goes: mucocele. The same lump on the upper lip should make you think of a tumor (TOM p638, p652; the comparison is extra).", [
        _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Long Essay (15 Marks):** Describe the cysts of the salivary glands with their imaging and management.
* **Short Notes (5 Marks each):** (a) Mucocele; (b) Mucus retention cyst; (c) Superficial mucocele; (d) Parotid cysts in HIV.
* **Brief Answers (2 Marks each):** (1) Muciphage; (2) Why a mucocele is blue; (3) True and false cyst; (4) Aspirate; (5) Cryosurgery.

### Say It Word for Word
* **Mucocele:** "It is a term used to describe the swelling caused by pooling of saliva at the site of injured minor salivary gland." *(TOM p638)*
* **Salivary duct cyst:** "It is true cyst as it is lined by epithelium." *(TOM p641)*
* **Salivary cysts (DMR):** "Cysts of the salivary glands most commonly occur unilaterally in the parotid gland." *(DMR p887)*"""),
        _sec("2. Mucocele: Pathogenesis", """### How It Forms *(TOM p638)*
Also called mucus extravasation phenomenon or mucus escape reaction.
1. **Trauma** tears a minor gland duct.
2. Mucus escapes into the connective tissue.
3. Pooling continues and makes a clear cavity **without epithelial lining**."""),
        _sec("3. Mucocele: Clinical Features", """### Features *(TOM p638)*
* **Age and sex:** young people, more prone to trauma; equal in both sexes.
* **Site:** inner aspect of the **lower lip** most often; also palate, cheek, tongue, floor of the mouth.
* **Symptoms:** painless swelling, often recurrent; may appear suddenly at meals and drain at intervals.
* **Size:** 1 to 2 mm, but mostly **5 to 10 mm**.
* **Superficial:** bluish, because the thin mucosa lets the mucus absorb most of the visible light. If inflamed: fluctuant, soft, nodular, dome-shaped.
* **Deep:** color of normal mucosa and firmer.
* **Shape:** round, oval or dome. **Consistency:** soft or hard with the tension of the fluid. **Cannot be emptied** by finger pressure.
* **Aspirate:** sticky, viscous, clear.
* **Superficial mucocele:** single or multiple tense vesicles **1 to 4 mm** on the soft palate and posterior buccal mucosa; bursts to a shallow painful ulcer that heals in a few days.
* **Recurrence:** ruptures and reappears."""),
        _sec("4. Mucocele: Diagnosis and Management", """### Decide and Treat *(TOM p638-639)*
* **Clinical:** dome-shaped soft swelling on the lower lip lateral to the midline.
* **Biopsy:** vacuolated macrophages, called **muciphages**.
* **Differential diagnosis:** vascular lesion and superficial non-keratin cyst (aspirate); early mucoepidermoid tumor and adenocarcinoma (induration).
* **Excision** under local anesthesia, with the **adjacent minor glands** that feed it. **Cryosurgery** also helps."""),
        _sec("5. Salivary Duct Cyst", """### Retention Cyst *(TOM p641)*
* Also mucus retention cyst, mucus duct cyst, sialocyst.
* **Obstruction** of a minor gland duct backs up saliva; pressure dilates the duct.
* **Older patients**, no sex predilection. Commonest in the **parotid**; in the mouth: floor, buccal mucosa, lips.
* Slow growing, soft, fluctuant, bluish; looks like a mucocele. Some patients have multiple painful nodules with dilated duct orifices.
* **Biopsy:** lining of cuboidal, columnar or atrophic squamous epithelium around thin or mucoid secretion.
* **Management:** conservative excision; erythromycin and chlorhexidine mouthwash help the pain of multiple cysts; sialogogues prevent accumulation of mucin."""),
        _sec("6. Cystic Lesions on Imaging", """### DMR View *(p887-888)*
* **Congenital (branchial), lymphoepithelial, dermoid, or acquired** (mucous retention). Intraglandular or extraglandular.
* Extravasation pseudocysts lack a lining and come from ductal rupture.
* **Benign lymphoepithelial cysts:** from cystic degeneration of salivary inclusions in lymph nodes.
* **Multicentric parotid cysts:** often **HIV**; superficial part of the gland, with bilateral lymphadenopathy; secondary parotitis may develop.

| Study | Finding |
| :--- | :--- |
| **Sialogram** | Ducts arch around the mass |
| **CT** | Well circumscribed, non-enhancing, low density |
| **MRI T1 / T2** | Low / high signal, well circumscribed; no enhancement inside after gadolinium. Rim enhancement of cysts on post-contrast T1; solid masses enhance throughout |
| **Ultrasound** | Sharp margin, echo free |

* **Differential diagnosis:** neoplasm, vascular lesion (aspirate), early mucoepidermoid tumor and adenocarcinoma (induration), sublingual dermoid (midline, not translucent), submandibular nodes (hard and firm).
* **Management:** removal of the cyst or total excision of the gland."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Extravasation: young, trauma, no lining. Retention: old, block, lining** *(TOM p638, p641)*.
* **Take the feeding glands too** *(TOM p639)*.

**Must-draw:** Two sections side by side: torn duct with a mucus pool and granulation wall, and a dilated duct with its epithelial lining. """ + _VIEW),
    ], [
        _cmp("Mucocele versus Salivary Duct Cyst (TOM p638-641)", "Feature|Mucocele (extravasation)|Salivary duct cyst (retention)",
             "Cause|Trauma to the duct|Obstruction of the duct", "Lining|None|Cuboidal, columnar or squamous epithelium", "Age|Young|Older", "Common site|Lower lip|Parotid; floor of the mouth", "Treatment|Excision with feeding glands|Conservative excision"),
    ], "Section of a mucus extravasation cyst with a torn duct and no lining beside a retention cyst with an epithelial lining.", [
        "Why is a mucocele not a true cyst?|It has no epithelial lining [TOM p638]",
        "Usual cause of a mucocele?|Trauma to a minor gland duct [TOM p638]",
        "Commonest site?|Inner aspect of the lower lip [TOM p638]",
        "Usual size?|5 to 10 mm [TOM p638]",
        "Why is it bluish?|Mucus under thin mucosa absorbs most visible light [TOM p638]",
        "What does aspiration give?|Sticky, viscous, clear fluid [TOM p638]",
        "What is a muciphage?|A vacuolated macrophage in a mucocele [TOM p638]",
        "How is recurrence prevented?|By removing the adjacent feeding minor glands [TOM p638]",
        "Where do superficial mucoceles occur?|Soft palate and posterior buccal mucosa [TOM p638]",
        "Which salivary cyst is a true cyst?|Salivary duct or retention cyst [TOM p641]",
        "Which age gets retention cysts?|Older patients [TOM p641]",
        "Which infection gives multicentric parotid cysts?|HIV [DMR p887]",
        "MRI signal of a cyst?|Low on T1 and high on T2, without inner enhancement [DMR p888]",
        "How does a cyst look on ultrasound?|Sharp margin and echo free [DMR p888]",
        "What suggests a tumor instead of a mucocele?|Induration [TOM p638]"]),

    _topic("ranula", "Ranula", _LONG, [
        "Mucocele of the floor of the mouth from the sublingual or submandibular ducts (TOM p639).",
        "Blue dome like a frog's belly, on one side of the frenum (TOM p639).",
        "Fluctuant and brilliantly translucent (TOM p640).",
        "Plunging ranula extends into the neck; test by bidigital palpation (TOM p640).",
        "MRI: low on T1, very high on T2 (TOM p640)."
    ], "Shine a light through it. A ranula glows; a sublingual dermoid in the midline does not (TOM p640).", [
        _sec("1. Likely Exam Questions & Definition", _BOOK + """
* **Long Essay (15 Marks):** Describe ranula: types, clinical features, imaging, differential diagnosis and management.
* **Short Notes (5 Marks each):** (a) TB: Ranula; (b) Plunging ranula; (c) Swellings of the floor of the mouth.
* **Brief Answers (2 Marks each):** (1) Origin of the name; (2) Transillumination; (3) Bidigital palpation; (4) Marsupialization; (5) MRI of ranula.

### Say It Word for Word
* **Definition:** "The term ranula is used for the mucoceles occurring in the floor of the mouth, in association with ducts of submandibular or sublingual glands." *(TOM p639)*"""),
        _sec("2. Name and Types", """### Points *(TOM p639)*
* From the Latin **Rana tigerina**, frog belly. On the same page the book also says the word is Greek.
* **Superficial:** retention or extravasation after trauma to one or more excretory ducts of the **sublingual gland**.
* **Plunging or cervical:** ramifies deeply into the neck.
* DMR calls ranulas **retention cysts**, usually secondary to obstruction of the sublingual duct *(DMR p887)*."""),
        _sec("3. Clinical Features", """### Features *(TOM p639-640)*
* **Children and young adults**, no sex predilection.
* **Site:** floor of the mouth, below the tongue, beside the frenum; usually unilateral.
* **Symptoms:** slowly enlarging and painless; sudden growth may hurt; a big one hinders speech and eating.
* **Appearance:** blue, spherical or dome-shaped, only the superficial half visible; overlying mucosa normal.
* **Size:** smaller in the **early morning**, largest **just before meals**.
* **Consistency:** soft, fluctuant, non-pulsatile, cannot be emptied by pressure.
* **Fluctuation and transillumination:** both positive: a **brilliant translucent** swelling.
* **Aspirate:** sticky clear fluid."""),
        _sec("4. Plunging Ranula", """### The Neck Extension *(TOM p640)*
* An intrabuccal ranula with a cervical prolongation. The book says it is derived from the cervical sinus.
* Lies along the **posterior border of the mylohyoid** and appears in the submandibular region. It sometimes herniates **through** the mylohyoid and swells the suprahyoid or infrahyoid region.
* **Bidigital palpation:** one finger on the ranula inside the mouth, the other on the submandibular swelling. Fluctuation passed from one to the other proves it."""),
        _sec("5. Radiology, Differential Diagnosis and Management", """### Imaging *(TOM p640)*
* **CT:** homogeneous, water density, clear boundary.
* **MRI:** low on T1, **very high on T2**.
* **Ultrasound** of a plunging ranula: well-delineated but not round, **anechoic**.

### Differential Diagnosis *(TOM p640)*
* **Sublingual dermoid:** usually midline, not translucent.
* **Submandibular nodes:** hard or firm.

### Management *(TOM p640-641)*
* **Surgical excision** with a portion of the surrounding tissue.
* **Partial excision with marsupialization:** most of the cyst wall and its overlying mucosa are removed."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Small at dawn, big before dinner** *(TOM p640)*.
* **Side and glowing: ranula. Middle and dull: dermoid** *(TOM p640)*.

**Must-draw:** Frontal section of the floor of the mouth: simple ranula above the mylohyoid and plunging ranula passing round it into the neck. """ + _VIEW),
    ], [
        _cmp("Ranula versus Sublingual Dermoid (TOM p640)", "Feature|Ranula|Sublingual dermoid", "Position|Beside the frenum|Midline", "Transillumination|Positive|Negative", "Color|Blue|Normal mucosa (extra)"),
        _cmp("Simple versus Plunging Ranula (TOM p639-640)", "Feature|Simple|Plunging", "Place|Above the mylohyoid (extra)|Behind or through the mylohyoid into the neck", "Test|Transillumination|Bidigital fluctuation"),
    ], "Frontal section of the floor of the mouth with a simple ranula above the mylohyoid and a plunging ranula in the neck.", [
        "Define ranula.|Mucocele in the floor of the mouth related to the submandibular or sublingual ducts [TOM p639]",
        "Why the name?|It looks like a frog's belly [TOM p639]",
        "Which gland gives the superficial type?|Sublingual [TOM p639]",
        "Where does it lie?|On one side of the frenum in the floor of the mouth [TOM p639]",
        "When is it largest?|Just before meals [TOM p640]",
        "Two positive tests?|Fluctuation and transillumination [TOM p640]",
        "What is a plunging ranula?|An intrabuccal ranula with a cervical prolongation [TOM p640]",
        "Which muscle does it pass?|Mylohyoid, along its posterior border or through it [TOM p640]",
        "How is a plunging ranula tested?|Bidigital palpation for transmitted fluctuation [TOM p640]",
        "MRI signal on T2?|Very high [TOM p640]",
        "Ultrasound look?|Well-delineated, not round, anechoic [TOM p640]",
        "How does a dermoid differ?|Midline and not translucent [TOM p640]",
        "What is removed in marsupialization?|The major part of the cyst wall with its overlying mucosa [TOM p641]"]),
]


CHAPTERS += [
    _topic("sialosis_allergic", "Sialosis, Allergic Sialadenitis and Nutritional Enlargement", _LONG, [
        "Sialosis: non-neoplastic, non-inflammatory enlargement (TOM p641).",
        "Bilateral, painless, recurrent, parotid; more in females (TOM p641).",
        "Linked to cirrhosis, diabetes, alcoholism, thyroid and ovarian insufficiency, anorexia nervosa (TOM p641).",
        "Saliva: potassium up, sodium down (TOM p642).",
        "Allergic type: drug, swollen parotids, conjunctivitis and rash; self-limiting (TOM p642)."
    ], "Painless fullness in front of both ears in a well patient is a reason to check blood sugar, liver, thyroid, diet and drugs before thinking of surgery (TOM p641; the order is extra).", [
        _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Long Essay (15 Marks):** Describe the asymptomatic enlargements of the salivary glands.
* **Short Notes (5 Marks each):** (a) Sialosis; (b) Allergic sialadenitis; (c) Parotid enlargement in alcoholism.
* **Brief Answers (2 Marks each):** (1) Leafless tree appearance; (2) Salivary electrolytes in sialosis; (3) Drugs in allergic sialadenitis; (4) Hormonal sialadenosis; (5) Role of surgery.

### Say It Word for Word
* **Sialosis:** "It is characterized by non-neoplastic non-inflammatory enlargement of the salivary gland." *(TOM p641)*
* **Sialadenosis (DMR):** "This is a nonneoplastic, noninflammatory enlargement of primarily the parotid salivary gland." *(DMR p887)*"""),
        _sec("2. Sialosis: Causes and Mechanism", """### Etiology *(TOM p641, DMR p887)*
| Group | TOM | DMR name |
| :--- | :--- | :--- |
| **Endocrine** | Diabetes, ovarian and thyroid insufficiency | **Hormonal** sialadenoses |
| **Nutritional and metabolic** | Cirrhosis, alcoholism, malnutrition, anorexia nervosa | **Dystrophic metabolic**: protein deficiency, malnutrition in alcoholics; also vitamin deficiencies |
| **Nerve and drugs** | Antihypertensive, psychotropic and sympathomimetic drugs | **Neurogenic**: neurologic disorders |

**Mechanism:** dysregulated autonomic supply of the acini gives an aberrant intracellular secretory cycle (printed "intercellular") *(TOM p641)*."""),
        _sec("3. Sialosis: Features and Imaging", """### Clinical *(TOM p641)*
* More in **females**; no age predilection.
* Usually **bilateral**, recurrent and painless; **parotid** most often. Swelling in front of the ear is the commonest complaint; the retromandibular part may also swell.

### Imaging
* **TOM:** sialogram shows a **leafless tree**, because swollen acini compress the finer ducts *(TOM p641)*.
* **DMR:** sialogram shows enlargement or a normal picture; in enlarged glands the ducts are **splayed**. CT and MRI show the size better but are nonspecific *(DMR p887)*.

### Laboratory *(TOM p642)*
Significant rise of salivary **potassium** with a fall of **sodium**."""),
        _sec("4. Sialosis: Management", """### Treat the Cause *(TOM p642, DMR p887)*
* Control the underlying disease; correct the deficiency.
* **Partial parotidectomy** if the swelling is a cosmetic concern."""),
        _sec("5. Allergic Sialadenitis", """### Features *(TOM p642)*
* May not be a true hypersensitivity but a **toxic or idiosyncratic** reaction that lowers flow and leads to secondary infection.
* **Drugs:** sulfisoxazole, phenothiazines, iodine compounds, mercury, thiouracil, phenylbutazone.
* **Mechanism:** not known exactly. Most change capillary permeability (printed as a decrease); others retain sodium and chloride, with edema.
* **Clinical:** usually **bilateral parotid** enlargement after the drug; may be painful; with **conjunctivitis and skin rashes**.
* **Management:** self-limiting. Treat secondary bacterial infection if it develops."""),
        _sec("6. Malnutrition or Alcoholism", """### Features *(TOM p642)*
* Nutritional deficiency, especially **vitamin A**, and alcoholism.
* Long-term, gradual, asymptomatic swelling, may be bilateral; normal tone, non-tender. Submandibular swelling at the same time is rare.
* Flow is reported to be **increased**; composition unchanged except for raised **amylase**."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Potassium up, sodium down** *(TOM p642)*.
* **Drug, rash, red eye, big parotids: allergic** *(TOM p642)*.

**Must-draw:** Face with bilateral preauricular swelling and the leafless tree sialogram. """ + _VIEW),
    ], [
        _cmp("Sialosis, Allergic and Nutritional Enlargement (TOM p641-642)", "Feature|Sialosis|Allergic|Malnutrition or alcohol",
             "Pain|None|May be painful|None", "Clue|Endocrine or liver disease|Drug, rash, conjunctivitis|Vitamin A lack, alcohol", "Saliva|Potassium up, sodium down|Reduced flow|Flow up, amylase up", "Treatment|Cause; partial parotidectomy|Self-limiting|Correct the cause (extra)"),
    ], "Front view of the face with bilateral parotid swelling and a leafless tree sialogram.", [
        "Define sialosis.|Non-neoplastic, non-inflammatory enlargement of the salivary gland [TOM p641]",
        "Which gland is most affected?|The parotid, usually on both sides [TOM p641]",
        "Which sex is more affected?|Females [TOM p641]",
        "Name five associated diseases.|Cirrhosis, diabetes, alcoholism, thyroid insufficiency and anorexia nervosa [TOM p641]",
        "Which drugs cause sialosis?|Antihypertensive, psychotropic and sympathomimetic drugs [TOM p641]",
        "Sialographic sign in TOM?|Leafless tree appearance [TOM p641]",
        "Sialographic sign in DMR?|Splayed ducts in an enlarged gland, or normal [DMR p887]",
        "Salivary electrolytes in sialosis?|Potassium raised and sodium reduced [TOM p642]",
        "Three groups of sialadenosis in DMR?|Hormonal, dystrophic metabolic and neurogenic [DMR p887]",
        "Name three drugs in allergic sialadenitis.|Phenothiazines, iodine compounds and phenylbutazone [TOM p642]",
        "Which signs go with allergic sialadenitis?|Conjunctivitis and skin rashes [TOM p642]",
        "Its treatment?|None, as it is self-limiting [TOM p642]",
        "What is raised in alcoholic enlargement?|Salivary amylase [TOM p642]"]),

    _topic("mumps_cmv", "Viral Infection: Mumps and Cytomegalovirus Inclusion Disease", _LONG, [
        "Mumps: paramyxovirus, spread by infected saliva; incubation 2 to 3 weeks (TOM p642).",
        "Boys, 5 to 15 years; bilateral parotid swelling, one side 24 to 48 hours after the other (TOM p642).",
        "Rubbery swelling, no pus, ear lobule raised, papilla red and puffy (TOM p642).",
        "Orchitis in 20 percent of adult males; may cause sterility (TOM p642).",
        "Vaccine at 12 to 15 months, repeated at 4 to 5 years (TOM p643)."
    ], "Clear saliva from a swollen parotid in a feverish child means mumps; pus means bacterial infection (TOM p642-644).", [
        _sec("1. Likely Exam Questions & Definition", _PRED + """
* **Long Essay (15 Marks):** Describe mumps: etiology, clinical features, complications and management.
* **Short Notes (5 Marks each):** (a) Mumps; (b) Complications of mumps; (c) Cytomegalovirus inclusion disease.
* **Brief Answers (2 Marks each):** (1) Incubation period; (2) Orchitis; (3) Mumps vaccine; (4) Viruses that infect salivary glands; (5) Serum lipase.

### Say It Word for Word
* **Mumps:** "It is an acute contagious viral infection, characterized chiefly by unilateral or bilateral swelling of the salivary glands." *(TOM p642)*"""),
        _sec("2. Cause and Spread", """### Points *(TOM p642)*
* **Viruses of salivary glands:** paramyxovirus, cytomegalovirus, parainfluenza type 3, coxsackievirus.
* Mumps, or **epidemic parotitis**, is caused by **paramyxovirus**. It also affects testis, meninges, pancreas, heart and mammary glands.
* Incidence has fallen since the vaccine of **1967**.
* **Spread:** airborne, from infected saliva and possibly urine; the reservoir is human."""),
        _sec("3. Clinical Features", """### Course *(TOM p642)*
1. **Age and sex:** 5 to 15 years, more in boys.
2. **Incubation:** 2 to 3 weeks; contagious from **one day before** the swelling.
3. **Prodrome:** headache, chills, moderate fever, vomiting and pain below the ear, for about one week.
4. **Swelling:** sudden, firm, rubbery or elastic, **without pus**. Usually bilateral parotid; both at one time, or more often the second **24 to 48 hours** after the first. Submandibular involvement is less noticeable and less painful. Sublingual glands swell on both sides, in the floor of the mouth.
5. **Pain** on chewing, especially sour food.
6. **Signs:** ear lobule lifted; swelling may reach the posterior border of the mandible; papilla puffy and red.
7. **Course:** settles within a week in most cases."""),
        _sec("4. Complications", """### Beyond the Gland *(TOM p642-643)*
* **Orchitis:** adult males, **20 percent**; may cause sterility.
* **Pancreatitis:** raised serum **lipase**.
* **Meningitis and encephalitis.**
* **Others:** deafness, mastoiditis, meningoencephalitis, epididymitis, myocarditis."""),
        _sec("5. Diagnosis and Management", """### Diagnosis *(TOM p643)*
* Parotitis with systemic signs of viral infection. Salivary **amylase** raised.
* Virus in saliva from 6 days before "up to 99 days after" the swelling (as printed; doubtful).

### Management *(TOM p643)*
* **Prevention:** live attenuated vaccine at **12 to 15 months**, repeated at **4 to 5 years**.
* **Symptoms:** **non-aspirin** analgesic and antipyretic.
* **Bed rest** to reduce the risk of orchitis.
* **Diet:** no sour food or drink."""),
        _sec("6. Cytomegalovirus Inclusion Disease", """### Salivary Gland Virus Disease *(TOM p643)*
* Caused by **cytomegalovirus**, a herpes virus; common in immunosuppressed adults; usually secondary to a debilitating disease.
* Mainly newborns and children. In newborns it is generalized and usually **fatal**: liver, lungs, central nervous system.
* Survivors may have permanent CNS damage: mental retardation (book's term) and seizures.
* Hepatosplenomegaly, hemolytic anemia, hemorrhagic tendency, enlargement of the salivary gland."""),
        _sec("7. Viva Pearls & Must-Draw", """* **2 to 3 weeks in, 1 week sick, 1 week swollen** *(TOM p642)*.
* **No sour, no aspirin, stay in bed** *(TOM p643)*.

**Must-draw:** Child with bilateral swelling and raised ear lobule, with arrows to testis, pancreas, meninges and heart. """ + _VIEW),
    ], [
        _cmp("Mumps versus Acute Bacterial Sialadenitis (TOM p642-644)", "Feature|Mumps|Acute bacterial", "Age|5 to 15 years|Mostly adults", "Side|Usually bilateral|Usually unilateral", "Duct|Clear, papilla red|Pus", "Skin|Normal (extra)|Warm and red", "Cause|Paramyxovirus|Staphylococcus aureus, Streptococcus viridans", "Treatment|Symptomatic|Antibiotics, fluids, drainage"),
    ], "Child's face with bilateral parotid swelling and raised ear lobules, and arrows to the organs affected by complications.", [
        "Which virus causes mumps?|Paramyxovirus [TOM p642]",
        "Another name for mumps?|Epidemic parotitis [TOM p642]",
        "Incubation period?|2 to 3 weeks [TOM p642]",
        "Typical age?|5 to 15 years [TOM p642]",
        "Gap between the two sides?|24 to 48 hours [TOM p642]",
        "Is there pus at the duct?|No [TOM p642]",
        "What happens to the ear lobule?|It is elevated [TOM p642]",
        "How often does orchitis occur in adult males?|20 percent [TOM p642]",
        "Which enzyme rises in pancreatitis?|Serum lipase [TOM p642]",
        "Which salivary enzyme rises in mumps?|Amylase [TOM p643]",
        "When is the vaccine given?|12 to 15 months, repeated at 4 to 5 years [TOM p643]",
        "Why is bed rest advised?|To reduce the chance of orchitis [TOM p643]",
        "Another name for cytomegalovirus inclusion disease?|Salivary gland virus disease [TOM p643]",
        "Which organs are hit in newborns?|Liver, lungs and central nervous system [TOM p643]"]),

    _topic("acute_bacterial", "Acute Bacterial Sialadenitis", _LONG, [
        "Acute suppurative parotitis: ascending infection with duct block or low flow (TOM p643).",
        "Penicillin resistant Staphylococcus aureus or Streptococcus viridans (TOM p643).",
        "Unilateral, tender, red parotid; pus milked from the duct (TOM p643-644).",
        "Postoperative parotitis comes 5 to 7 days after surgery (TOM p644).",
        "Sialography is contraindicated in the acute stage (DMR p885)."
    ], "An elderly, dehydrated, post-surgical patient with a hot parotid can die of it. Hydrate, culture the pus and start parenteral antibiotics at once (TOM p644).", [
        _sec("1. Likely Exam Questions & Definition", _PRED + """
* **Long Essay (15 Marks):** Describe the etiology, clinical features, spread, investigations and management of acute bacterial sialadenitis.
* **Short Notes (5 Marks each):** (a) Postoperative parotitis; (b) Subacute necrotizing sialadenitis; (c) Parotid abscess on imaging.
* **Brief Answers (2 Marks each):** (1) Organisms; (2) Routes of spread; (3) Drugs that predispose; (4) Sialogogue in treatment; (5) When to drain.

### Say It Word for Word
* **Bacterial sialadenitis:** "This is an acute or chronic bacterial infection of the terminal acini or parenchyma of the salivary glands." *(DMR p883)*"""),
        _sec("2. Etiology", """### Causes *(TOM p643, DMR p883)*
* Organisms spread from the oral flora **up the duct** when flow falls or the duct is blocked.
* **Organisms:** penicillin resistant **Staphylococcus aureus** or **Streptococcus viridans**.
* **Host:** low resistance, low secretion, less bactericidal saliva.
* **Predisposing:** dehydration, malnutrition, cancer, surgical infection; major surgery with **poor oral hygiene**.
* **Drugs:** anti-Parkinson's, diuretics, antihistaminic.
* **DMR groups:** older adults, postoperative patients, debilitated patients with poor oral hygiene."""),
        _sec("3. Clinical Features", """### Features *(TOM p643-644, DMR p883-884)*
* Mostly adults; also neonates and children. Usually **unilateral parotid**.
* Starts with fever and sudden pain at the angle of the jaw, intense while infection is held inside the parotid capsule. Fever, leukocytosis, malaise.
* Gland tender and enlarged; **ear lobule raised**; skin warm and red.
* **Duct:** flecks of pus early; papilla inflamed; pus on milking.
* **Nodes:** cervical lymphadenopathy.
* **Untreated:** abscess (DMR).

### Spread of Pus *(TOM p644)*
1. **Downward** into the deep fascial planes of the neck (printed "facial plane").
2. **Backward** into the external auditory canal.
3. **Outward** into the skin of the face."""),
        _sec("4. Two Special Forms", """### Postoperative Parotitis *(TOM p644)*
* **5 to 7 days** after the operation. Sudden warm, firm or indurated swelling at the angle and over the cheek; pain, tenderness, trismus; brawny edema; raised ear lobule; pus from the duct.
* **Prevention:** fluid and electrolyte balance after surgery; good oral hygiene before and after.

### Subacute Necrotizing Sialadenitis *(TOM p644)*
Teenagers and young adults; **minor** glands; painful nodule under intact red mucosa."""),
        _sec("5. Radiology", """### Imaging *(TOM p644, DMR p884-885)*
* **Ultrasound:** swelling and increased vascularity; echo level not decreased (TOM). Diffuse inflammation gives an echo-free light image and suppuration a less echo-free darker image, as printed (DMR); abscess cavities are shown.
* **CT:** swollen gland with blurred contour in cellulitis; higher CT values after contrast from vascularity. **Abscess:** walled-off area of lower attenuation with an enhancing rim; streaks in the overlying fat.
* **MRI:** inflamed gland low on T1, high on T2; low signal is possible if cells dominate over edema. After gadolinium: moderate diffuse enhancement, or a rim only (abscess).
* **Sialography:** **contraindicated** in acute cases."""),
        _sec("6. Management", """### Steps *(TOM p644, DMR p885)*
1. **Culture and sensitivity** of the pus at once.
2. **High-dose parenteral antibiotics** active against penicillin resistant Staphylococcus.
3. **Fluids and electrolytes** intravenously.
4. **Oral hygiene:** debridement and irrigation. **Soft diet.**
5. **Stimulate saliva** with sour hard candy (citrus wedges in DMR) for drainage.
6. **Surgical drainage** if there is no improvement.

Neither book names the antibiotic or its dose for this stage."""),
        _sec("7. Viva Pearls & Must-Draw", """* **Day 5 to 7** after surgery *(TOM p644)*.
* **Down, back, out:** neck, ear, skin *(TOM p644)*.

**Must-draw:** Parotid with three arrows of spread and pus at Stensen's duct. """ + _VIEW),
    ], [
        _cmp("Acute versus Chronic Bacterial Sialadenitis (TOM p643-645)", "Feature|Acute|Chronic", "Pain|Severe|Minimal", "Age|Mostly adults|Childhood, 3 to 5 years; also adults", "Organism|Staphylococcus aureus, Streptococcus viridans|Streptococcus viridans, E. coli, Proteus", "Sialography|Contraindicated|Ectasia and dilated main duct", "Treatment|Parenteral antibiotics, drainage|Intraductal antibiotic, duct ligation, gland removal"),
    ], "Swollen parotid with raised ear lobule, pus at the duct and arrows of spread to neck, ear canal and skin.", [
        "Another name for acute bacterial sialadenitis?|Acute suppurative parotitis [TOM p643]",
        "Which organisms cause it?|Penicillin resistant Staphylococcus aureus or Streptococcus viridans [TOM p643]",
        "Which drugs predispose?|Anti-Parkinson's drugs, diuretics and antihistaminic [TOM p643]",
        "Is it unilateral or bilateral?|Usually unilateral [TOM p643]",
        "Why is the pain intense?|Infection is confined within the parotid capsule [TOM p643]",
        "What comes out of the duct?|Flecks of pus [TOM p644]",
        "Three routes of spread?|Deep planes of the neck, external auditory canal and skin of the face [TOM p644]",
        "When does postoperative parotitis start?|5 to 7 days after surgery [TOM p644]",
        "How is it prevented?|Fluid balance and good oral hygiene before and after surgery [TOM p644]",
        "What is subacute necrotizing sialadenitis?|Painful nodule of minor glands in teenagers and young adults [TOM p644]",
        "Is sialography done in the acute stage?|No, it is contraindicated [DMR p885]",
        "CT look of an abscess?|Walled-off low attenuation area with an enhancing rim [DMR p884-885]",
        "First laboratory step?|Culture and sensitivity of the pus [TOM p644]",
        "When is surgical drainage done?|If there is no improvement with medical treatment [TOM p644]"]),

    _topic("chronic_sialadenitis", "Chronic Bacterial and Chronic Sclerosing Sialadenitis", _LONG, [
        "Chronic type: Streptococcus viridans, E. coli or Proteus with recurrent obstruction (TOM p644).",
        "Child of 3 to 5 years, unilateral, minimal pain, flecks of pus (TOM p645).",
        "Sialogram: multiple ectasias with a dilated main duct (TOM p645).",
        "Intraductal erythromycin or tetracycline at 15 mg/mL (TOM p645).",
        "Kuttner's disease: hard submandibular mass after stones and infection (TOM p645)."
    ], "A hard submandibular gland may be Kuttner's disease, but it feels like a tumor. Image it and look for the stone (TOM p645; the advice is extra).", [
        _sec("1. Likely Exam Questions", _PRED + """
* **Long Essay (15 Marks):** Describe chronic bacterial sialadenitis with its sialographic features and management.
* **Short Notes (5 Marks each):** (a) Kuttner's disease; (b) Intraductal antibiotics; (c) Sialectasis.
* **Brief Answers (2 Marks each):** (1) Organisms; (2) Ligation of Stensen's duct; (3) Risk of radiation treatment; (4) Sausage-link appearance; (5) Apple tree in blossom."""),
        _sec("2. Chronic Bacterial Sialadenitis: Causes and Features", """### Causes *(TOM p644-645, DMR p884-885)*
* Organisms: **Streptococcus viridans, E. coli, Proteus**. Seen in otherwise normal children or in adults.
* **Recurrent or persistent ductal obstruction;** also congenital stenosis, Sjogren's syndrome, previous viral infection or allergy.
* DMR: untreated acute sialadenitis; stone, noncalcified organic debris or stricture; block may be congenital or follow trauma, infection or neoplasia.

### Features *(TOM p645, DMR p884-885)*
* **3 to 5 years**, usually unilateral at the angle of the jaw, with similar episodes before.
* **Minimal pain**; antibiotics clear it within a week. DMR: pain and swelling with eating; pus during painful periods.
* Flecks of pus in the saliva. After several recurrences: **fibrosis** and less flow.
* Any major gland, most often the parotid. Advanced disease may combine stones, sialodochitis, abscess and fistula."""),
        _sec("3. Radiology", """### Imaging *(TOM p645, DMR p884-885)*
* **Sialogram:** multiple ectasias and dilatation of the main excretory duct (TOM). **Sialectasia:** epithelial flattening with mildly dilated terminal ducts and sac-like acini (DMR). Allowed in chronic cases.
* Sialadenitis: **apple tree in blossom**; main and interlobular ducts of normal caliber *(DMR p884)*.
* **Abscess cavities** joined to the ducts fill with contrast; on CT they are walled-off areas of low attenuation.
* Contrast CT may show enlargement of the gland."""),
        _sec("4. Management", """### Choices *(TOM p645, DMR p885)*
1. **General (DMR):** oral hygiene, fluids, sialogogues, appropriate antibiotic.
2. **Intraductal antibiotic:** cannulate the duct, infuse lidocaine into the duct system, then **erythromycin or tetracycline 15 mg/mL**.
3. **Ligation of Stensen's duct:** simple; leads to fibrosis.
4. **Total removal of the parotid** in intractable cases; risk of **facial nerve palsy**.
5. **Radiation:** causes fibrosis, but raises the incidence of **head and neck tumors**."""),
        _sec("5. Chronic Sclerosing Sialadenitis (Kuttner's Disease)", """### Features *(TOM p645)*
* Chronic inflammatory disease, common in the **submandibular** gland.
* **Pathogenesis:** ductal calculi, then pyogenic infection, then chronic inflammation: atrophy of mucus and serous cells with hyperplasia of connective tissue, giving **tumor-like fibrous masses**.
* **Sialogram:** sialectasis (dots or blobs); **sausage-link** duct; **absence of terminal branches**.
* Clinical diagnosis is not specific; the sialogram makes it.
* **Management:** no specific treatment; removal of the gland in some cases."""),
        _sec("6. Viva Pearls & Must-Draw", """* **15 mg/mL into the duct** *(TOM p645)*.
* **Kuttner: submandibular, stone, hard** *(TOM p645)*.

**Must-draw:** Sialogram of chronic sialadenitis beside that of Kuttner's disease with missing terminal branches. """ + _VIEW),
    ], [
        _cmp("Chronic Bacterial versus Chronic Sclerosing Sialadenitis (TOM p644-645)", "Feature|Chronic bacterial|Chronic sclerosing (Kuttner's)", "Gland|Parotid|Submandibular", "Feel|Recurrent swelling|Tumor-like fibrous mass", "Sialogram|Ectasias, dilated main duct|Sausage link, no terminal branches", "Treatment|Intraductal antibiotic and others|None specific; gland removal"),
    ], "Two sialograms: ectasias with a wide main duct, and a sausage-link duct without terminal branches.", [
        "Organisms in chronic bacterial sialadenitis?|Streptococcus viridans, E. coli or Proteus [TOM p644]",
        "Typical childhood age?|3 to 5 years [TOM p645]",
        "How severe is the pain?|Usually minimal [TOM p645]",
        "What follows repeated attacks?|Fibrosis of the parenchyma with reduced flow [TOM p645]",
        "Sialographic signs?|Multiple ectasias and dilated main duct [TOM p645]",
        "Which antibiotics are injected into the duct?|Erythromycin or tetracycline at 15 mg/mL [TOM p645]",
        "Danger of radiation treatment?|More head and neck tumors [TOM p645]",
        "Danger of total parotidectomy?|Facial nerve palsy [TOM p645]",
        "What does ligation of Stensen's duct do?|Leads to fibrosis of the gland [TOM p645]",
        "Another name for chronic sclerosing sialadenitis?|Kuttner's disease [TOM p645]",
        "Which gland does it affect?|Submandibular [TOM p645]",
        "What starts it?|Ductal calculi with pyogenic infection [TOM p645]",
        "What is missing on its sialogram?|Terminal ductal branches [TOM p645]",
        "What is apple tree in blossom?|The sialographic picture of sialadenitis with saccular acini [DMR p884]"]),

    _topic("sjogren_features", "Sjogren's Syndrome: Types, Pathogenesis and Clinical Features", _LONG, [
        "Primary: dry eyes and dry mouth. Secondary: plus a connective tissue disease (TOM p646).",
        "Described by Henrik Sjogren in 1933; about 90 percent are females (TOM p646).",
        "Periductal lymphocytes destroy exocrine glands; B cells are hyperactive (TOM p646).",
        "Primary: HLA-B8 and DR3. Secondary: HLA-B8, DR4 and BW44 (TOM p646).",
        "Glazed wrinkled mucosa, red lobulated tongue, severe caries, clicking speech (TOM p646)."
    ], "A middle-aged woman with sandy eyes, burning mouth and new cervical caries needs a Schirmer test before new crowns (TOM p646-647; the scene is extra).", [
        _sec("1. Likely Exam Questions & Definition", _BOOK + """
* **Long Essay (15 Marks):** TB: What is Sjogren's syndrome? Write in detail about types, etiopathogenesis, clinical features, oral manifestations, radiological features, laboratory investigations and management.
* **Short Notes (5 Marks each):** (a) Oral manifestations; (b) Primary and secondary types; (c) Pathogenesis.
* **Brief Answers (2 Marks each):** (1) Sicca syndrome; (2) Keratoconjunctivitis sicca; (3) HLA types; (4) Pseudolymphoma; (5) Clicking speech.

### Say It Word for Word
* **Definition:** "It is a chronic inflammatory disease that predominately affects salivary, lacrimal and other exocrine glands." *(TOM p646)*
* **Autoimmune sialadenitis (DMR):** "These are a group of disorders that affect the salivary glands and share an autosensitivity." *(DMR p886)*"""),
        _sec("2. Types", """### Primary and Secondary *(TOM p646, DMR p886)*
* **Primary (sicca syndrome):** xerophthalmia and xerostomia.
* **Secondary:** dry eyes, dry mouth and a collagen disorder, usually **rheumatoid arthritis** or **systemic lupus erythematosus**. DMR adds progressive systemic sclerosis and polymyositis.
* DMR places Sjogren's syndrome, benign lymphoepithelial lesion, Mikulicz disease, sicca syndrome and autoimmune sialosis in one group (**myoepithelial sialadenitis**): stages of the same immune process that differ only in extent and intensity.
* **DMR rule:** a presumptive diagnosis needs any **two of three**: dry mouth, dry eyes, rheumatoid disease."""),
        _sec("3. Etiology and Pathogenesis", """### Immune Findings *(TOM p646)*
| Aspect | Finding |
| :--- | :--- |
| **Lesion** | Immunologically mediated inflammatory **exocrinopathy**; starts with periductal mononuclear cells |
| **Autoantibodies** | B cell hyperactivity from lack of suppressor T lymphocytes. Antinuclear antibodies, mostly to DNA histone. Secondary type: antibodies to the EBV-associated antigen **RANA** (rheumatoid arthritis nuclear antigen) |
| **Immunoglobulins** | Polyclonal rise of IgG and IgM |
| **Beta-2 microglobulin** | Raised in a minority; correlates with the lymphocytic infiltrate |
| **Immune complexes** | Circulating in both types |
| **Cell-mediated** | Skin test response more depressed in the secondary type; lymphokine production to salivary antigen increased |
| **Natural killer cells** | Activity impaired in some; role unclear |
| **Virus** | Raised antibody only to **cytomegalovirus** |
| **Genes** | Primary: **HLA-B8 and DR3**. Secondary: **HLA-B8, DR4 and BW44**. Relatives often have connective tissue disease |
| **Malignancy** | Massive glands with nodes: **pseudolymphoma**. Malignant B cell proliferation may follow |"""),
        _sec("4. General Features", """### Outside the Mouth *(TOM p646, DMR p886)*
* **Age and sex:** middle-aged; **90 percent** female. DMR: 40 to 60 years.
* **Eyes:** **keratoconjunctivitis sicca:** dryness, continuous irritation; corneal ulcer and conjunctivitis when severe.
* **Joints (secondary):** long-standing rheumatoid arthritis: small joints, ulnar deviation, rheumatoid nodules.
* **Other dryness:** pharynx, larynx, nose; pneumonia from dry airways; vagina.
* **Glands:** recurrent painless swelling, mostly parotid, also lacrimal; cavitation and fibrosis; may progress to a benign lymphoepithelial lesion of tumor size (DMR)."""),
        _sec("5. Oral Manifestations", """### In the Mouth *(TOM p646-647)*
* **Symptoms:** dry mouth; or unpleasant taste, difficulty with dry food, soreness, loose dentures.
* **Glands:** parotid enlargement on one or both sides in about **one-third**, may be intermittent; submandibular too.
* **Saliva:** normal pool lost later; **frothy** along the lines of contact.
* **Mucosa:** glazed, dry, fine wrinkles; red and sore from **candida**.
* **Speech:** **clicking**, as the tongue sticks to the palate.
* **Tongue:** **lobulated, red**, partly or fully depapillated; fewer taste buds and impaired taste.
* **Teeth:** severe caries, gross plaque; periodontal disease.
* **Angular stomatitis and denture stomatitis**; pus from the duct.
* **Acute bacterial sialadenitis:** Sjogren's syndrome is its commonest underlying cause in ambulant patients (staphylococcal or pneumococcal); skin red, tender and shiny; nodes enlarged."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Eyes and mouth: primary. Plus joints: secondary** *(TOM p646)*.
* **B8 in both; DR3 primary, DR4 secondary** *(TOM p646)*.

**Must-draw:** Triangle of dry eye, dry mouth and arthritis, with the oral signs beside it. """ + _VIEW),
    ], [
        _cmp("Primary versus Secondary Sjogren's Syndrome (TOM p646)", "Feature|Primary|Secondary", "Other name|Sicca syndrome|None", "Parts|Dry eyes and dry mouth|Dry eyes, dry mouth and collagen disease", "HLA|B8, DR3|B8, DR4, BW44", "Antibody|Antinuclear|RANA also", "Skin test response|Depressed|More depressed"),
    ], "Triangle of dry eyes, dry mouth and rheumatoid arthritis, with a red lobulated tongue and cervical caries.", [
        "Who described Sjogren's syndrome?|Henrik Sjogren in 1933 [TOM p646]",
        "Components of the primary type?|Dry eyes and dry mouth [TOM p646]",
        "Commonest disease in the secondary type?|Rheumatoid arthritis [TOM p646]",
        "What share of patients are female?|90 percent [TOM p646]",
        "Which HLA types go with the primary type?|HLA-B8 and DR3 [TOM p646]",
        "Which HLA types go with the secondary type?|HLA-B8, DR4 and BW44 [TOM p646]",
        "What is RANA?|Rheumatoid arthritis nuclear antigen, associated with EBV [TOM p646]",
        "Name the eye disease.|Keratoconjunctivitis sicca [TOM p646]",
        "What is pseudolymphoma?|Massive salivary enlargement with enlarged regional nodes [TOM p646]",
        "How often is the parotid enlarged?|About one-third of patients [TOM p646]",
        "Why does speech click?|The tongue sticks to the palate [TOM p646]",
        "Describe the tongue.|Red, lobulated and depapillated [TOM p646]",
        "Presumptive diagnosis in DMR?|Any two of dry mouth, dry eyes and rheumatoid disease [DMR p886]",
        "Which virus shows raised antibodies?|Cytomegalovirus [TOM p646]",
        "Which malignancy may develop?|Malignant B cell lymphoproliferation [TOM p646]"]),

    _topic("sjogren_diagnosis", "Sjogren's Syndrome: Radiology, Investigations and Management", _LONG, [
        "Sialogram: snowstorm; also cherry blossom or branchless fruit laden tree (TOM p647).",
        "Schirmer: below 5 mm in 5 minutes in the text, below 8 mm in Table 23.1 (TOM p647).",
        "Rose Bengal stains the damaged cornea pink (TOM p647).",
        "Lower lip minor gland biopsy mirrors the major glands (TOM p647).",
        "Punctate under 1 mm, globular 1 to 2 mm, cavitary over 2 mm (DMR p887)."
    ], "Biopsy the lower lip, not the parotid. The minor glands show the same change and are safe and easy to reach (TOM p647).", [
        _sec("1. Likely Exam Questions", _BOOK + """
* **Long Essay (15 Marks):** TB (last part): Radiological features, laboratory investigations and management of Sjogren's syndrome.
* **Short Notes (5 Marks each):** (a) Sialography in Sjogren's syndrome; (b) Schirmer test; (c) San Diego criteria; (d) Minor gland biopsy.
* **Brief Answers (2 Marks each):** (1) Rose Bengal test; (2) Snowstorm; (3) Sialometry; (4) Sialochemistry; (5) Cevimeline."""),
        _sec("2. Radiology", """### Sialography *(TOM p647, DMR p887)*
* **Snowstorm (sialectasia):** contrast leaks out of the ducts. Ductal tree atrophied; emptying delayed. Some show **cherry blossom** (printed "cheery") or a **fruit laden branchless tree**.
* **Stages (DMR)**

| Stage | Size of contrast collection | Pattern |
| :--- | :--- | :--- |
| **Punctate** | Less than **1 mm** | Early; even spread |
| **Globular** | **1 to 2 mm** | Early; even spread |
| **Cavitary** | More than **2 mm** | Irregular, fewer, uneven |
| **End stage** | | Destruction of the gland |

* Main duct may look normal while intraglandular ducts are narrow or not evident. Sialectasia **remains after a sialogogue**: the contrast lies outside the ducts.

### Other Imaging *(DMR p887, TOM p647)*
* **CT and MRI:** normal at first. **T1:** multiple punctate low signal areas, the earliest sign. **T2:** punctate **high** signal from watery saliva; later globular, cavitary, destructive. End stage: **honeycomb** with multiple cysts and dense parenchyma.
* **MR sialography** correlates with sialography and labial biopsy.
* **Scintigraphy** (technetium pertechnetate): impaired function; correlates with flow and labial gland change."""),
        _sec("3. Laboratory Investigations", """### Tests *(TOM p647)*
| Test | Method and result |
| :--- | :--- |
| **Rose Bengal** | Corneal keratotic lesions stain pink |
| **Schirmer** | Filter paper between eye and lid. Positive below **5 mm in 5 minutes** (text); less than **8 mm** in 5 minutes in Table 23.1 |
| **Sialometry** | Stimulated flow usually below **0.5 to 1.0 mL/minute** (normal 1 to 1.5) |
| **Sialochemistry** | Twice the total lipid; more phospholipids and glycolipids; sodium chloride raised |
| **Immunologic** | Autoantibody profile: rheumatoid and antinuclear factors |
| **Blood** | Exclude anemia; ESR or plasma viscosity; leukopenia at times |
| **Microbiology** | Swab for candida; pus examined if acute sialadenitis develops |
| **Biopsy** | Minor glands of the **lower lip** |"""),
        _sec("4. San Diego Criteria", """### Table 23.1 *(TOM p647, read from the page image)*
**Primary**
1. **Ocular dryness:** Schirmer's test less than 8 mm wetting per 5 minutes, positive rose Bengal staining of the cornea.
2. **Dry mouth:** decreased parotid flow by the Lashley cup method.
3. **Systemic autoimmunity:** elevated Rh factors (rheumatoid factor), elevated antinuclear antibody, anti-SS-A (printed "anti-SS") and anti-SS-B antibodies.

**Secondary**
1. Signs and symptoms of primary Sjogren's syndrome.
2. Rheumatoid arthritis, SLE, polymyositis, scleroderma or biliary cirrhosis.
3. **Exclude:** sarcoidosis, pre-existing lymphoma, HIV, hepatitis B or C, primary fibromyalgia, and known causes of keratitis sicca and salivary enlargement."""),
        _sec("5. Differential Diagnosis and Management", """### Differential Diagnosis *(DMR p887)*
* Chronic bacterial or granulomatous infection.
* **HIV parotid cysts:** diffuse cervical lymphadenopathy is common in HIV and uncommon in Sjogren's syndrome.

### Management *(TOM p647-648)*
1. **Eyes:** ocular lubricants, artificial tears with methylcellulose.
2. **Mouth:** saliva substitutes; stimulants **bromhexine, pilocarpine, cevimeline**.
3. **Teeth:** scrupulous oral hygiene and frequent **fluoride**.
4. **Surgery** on an enlarged gland only when it causes discomfort.

DMR: treatment aims at relief of symptoms."""),
        _sec("6. Viva Pearls & Must-Draw", """* **1 and 2 mm** divide punctate, globular and cavitary *(DMR p887)*.
* **Five in five** for Schirmer in the text; the table says eight *(TOM p647)*.

**Must-draw:** Schirmer strip in the lower lid and the snowstorm sialogram. """ + _VIEW),
    ], [
        _cmp("Sjogren's Syndrome versus HIV Parotid Disease (DMR p887)", "Feature|Sjogren's syndrome|HIV", "Parotid|Punctate to cavitary change|Multiple cysts", "Cervical nodes|Uncommon|Diffuse and common", "Dry eyes|Yes|Not typical (extra)"),
        _cmp("Snowstorm versus Ball in Hand (TOM p647, p651)", "Feature|Snowstorm|Ball in hand", "Disease|Sjogren's syndrome|Pleomorphic adenoma and other tumors", "Ducts|Leak|Pushed aside"),
    ], "Schirmer strip in the lower eyelid with a millimeter scale, and a snowstorm sialogram with a normal main duct.", [
        "Typical sialogram of Sjogren's syndrome?|Snowstorm appearance [TOM p647]",
        "Other names of the picture?|Cherry blossom and branchless fruit laden tree [TOM p647]",
        "Size of punctate sialectasis?|Less than 1 mm [DMR p887]",
        "Size of cavitary sialectasis?|More than 2 mm [DMR p887]",
        "Earliest MRI sign?|Punctate low signal areas on T1 [DMR p887]",
        "What does rose Bengal stain?|Corneal keratotic lesions, pink [TOM p647]",
        "Positive Schirmer test in the text?|Less than 5 mm in 5 minutes [TOM p647]",
        "Schirmer value in the San Diego table?|Less than 8 mm in 5 minutes [TOM p647]",
        "Stimulated flow in Sjogren's syndrome?|Usually below 0.5 to 1.0 mL per minute [TOM p647]",
        "What rises in the saliva?|Lipids, phospholipids and sodium chloride [TOM p647]",
        "Which site is biopsied?|Minor glands of the lower lip [TOM p647]",
        "Which antibodies are listed?|Rheumatoid factor, antinuclear, anti-SS-A and anti-SS-B [TOM p647]",
        "Name three salivary stimulants.|Bromhexine, pilocarpine and cevimeline [TOM p648]",
        "When is surgery done?|Only when enlargement causes discomfort [TOM p648]",
        "Why does the contrast remain after a sialogogue?|It lies outside the ducts [DMR p887]"]),

    _topic("mikulicz_uveoparotid", "Mikulicz's Disease, Uveoparotid Fever and Recurrent Nonspecific Parotitis", _LONG, [
        "Mikulicz 1888: painless bilateral enlargement of lacrimal and salivary glands (TOM p648).",
        "Biopsy of Mikulicz's disease: epimyoepithelial islands (TOM p648).",
        "Heerfordt's syndrome: uveitis, parotid swelling, facial palsy; a form of sarcoidosis (TOM p648).",
        "Uveitis comes before the parotid swelling (TOM p648).",
        "Recurrent parotitis: onset at 3 to 4 years, males, may stop at puberty (TOM p649)."
    ], "Facial palsy with a parotid mass usually means cancer. Facial palsy with firm swelling of both parotids and red eyes means Heerfordt's syndrome (TOM p648, p651; the contrast is extra).", [
        _sec("1. Likely Exam Questions & Definitions", _BOOK + """
* **Long Essay (15 Marks):** Describe the autoimmune disorders of the salivary glands other than Sjogren's syndrome.
* **Short Notes (5 Marks each):** (a) TB: Mikulicz's disease; (b) Uveoparotid fever; (c) Recurrent parotitis.
* **Brief Answers (2 Marks each):** (1) Triad of Heerfordt's syndrome; (2) Epimyoepithelial islands; (3) Mikulicz's syndrome versus disease; (4) Commonest nerve in uveoparotid fever; (5) Steroids in uveoparotid fever.

### Say It Word for Word
* **Mikulicz's disease:** described "as symmetric or bilateral, chronic, painless enlargement of lacrimal and salivary glands." *(TOM p648)*"""),
        _sec("2. Mikulicz's Disease (Benign Lymphoepithelial Lesion)", """### Disease or Syndrome *(TOM p648)*
* Shows both **inflammatory and neoplastic** characters.
* **Mikulicz's syndrome:** the same swelling caused by leukemia or tuberculosis. **Mikulicz's disease:** only the benign lymphoepithelial lesion of parotid and lacrimal glands.

### Features *(TOM p648)*
* Women of middle and later life. Unilateral or bilateral swelling of the parotid, submandibular gland or both.
* Onset sometimes with fever, upper respiratory or oral infection, tooth extraction or local inflammation.
* Mild discomfort, occasional pain, xerostomia.
* **Diffuse, poorly outlined** enlargement, not a discrete nodule; a few centimeters; size goes up and down; lasts months or many years.

### Diagnosis and Management *(TOM p648)*
* **Biopsy:** solid nests or clumps of poorly defined epithelial cells: **epimyoepithelial islands**.
* **Surgical removal** of the gland; prognosis good."""),
        _sec("3. Uveoparotid Fever (Heerfordt's Syndrome)", """### Triad *(TOM p648)*
1. **Uveitis:** inflammation of the uveal tract.
2. **Parotid swelling:** firm, painless, bilateral.
3. **Facial palsy.**

### Features *(TOM p648)*
* A form of **sarcoidosis**. Tuberculosis was once thought to be the cause; hereditary and autoimmune factors are suggested.
* **3rd and 4th decades.** Prodrome of days to weeks: fever, malaise, weakness, nausea, night sweats.
* Parotid swelling lasts months to years; submandibular, sublingual and lacrimal glands may swell; sarcoid lesions in the mouth.
* **Uveitis** usually bilateral and appears **before** the parotid swelling.
* **Nerves:** facial nerve most common, one or both sides, before, after or with the swelling. Also trigeminal paresthesia, ptosis, polyneuritis, intercostal neuralgia, spinal nerve impairment with weakness and atrophy.

### Diagnosis and Management *(TOM p648)*
* Sialogram only shows severity and duration. Biopsy: **sarcoid nodule**.
* May remit by itself. **Corticosteroids** for acute exacerbation."""),
        _sec("4. Recurrent Nonspecific Parotitis", """### Features *(TOM p649)*
* Children and adults; average onset **3 to 4 years**; may stop at **puberty** but often goes on into adult life; males more.
* Suggested causes: congenital defect, allergy.
* Sudden parotid swelling, one or both sides; lasts a few days to a year.
* Flow reduced in attacks and between them. Serum protein moderately raised; gammaglobulin may be raised."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Eye, ear, face:** uveitis, parotid, facial nerve *(TOM p648)*.
* **Disease is benign lymphoepithelial; syndrome has another cause** *(TOM p648)*.

**Must-draw:** Two faces: lacrimal with parotid swelling, and the Heerfordt triad. """ + _VIEW),
    ], [
        _cmp("Mikulicz's Disease versus Heerfordt's Syndrome (TOM p648)", "Feature|Mikulicz's disease|Heerfordt's syndrome", "Eye|Lacrimal gland swelling|Uveitis", "Facial nerve|Spared|Palsy", "Age and sex|Women, middle and later life|3rd and 4th decades", "Biopsy|Epimyoepithelial islands|Sarcoid nodule", "Treatment|Surgical removal|None or corticosteroid"),
    ], "Two faces: swollen lacrimal and parotid glands in Mikulicz's disease; red eyes, parotid swelling and facial palsy in Heerfordt's syndrome.", [
        "Who described Mikulicz's disease and when?|Mikulicz in 1888 [TOM p648]",
        "Which glands swell?|Lacrimal and salivary glands [TOM p648]",
        "What is Mikulicz's syndrome?|The same swelling from leukemia or tuberculosis [TOM p648]",
        "Histological hallmark?|Epimyoepithelial islands [TOM p648]",
        "Who is mostly affected?|Women in middle and later life [TOM p648]",
        "Treatment?|Surgical removal of the gland with good prognosis [TOM p648]",
        "Triad of uveoparotid fever?|Uveitis, parotid swelling and facial palsy [TOM p648]",
        "It is a form of which disease?|Sarcoidosis [TOM p648]",
        "Which appears first, eye or parotid?|The ocular symptoms [TOM p648]",
        "Commonest nerve involved?|Facial nerve [TOM p648]",
        "When are steroids used?|In acute exacerbation [TOM p648]",
        "Average onset of recurrent parotitis?|3 to 4 years [TOM p649]",
        "Which sex is more affected by it?|Males [TOM p649]",
        "Which serum proteins may rise?|Total protein and gammaglobulin [TOM p649]"]),

    _topic("tumor_classification", "Classification, Firmness and Staging of Salivary Gland Tumors", _LONG, [
        "WHO 1991: adenomas, carcinomas, non-epithelial, lymphoma, secondary, unclassified, tumor-like (TOM p649).",
        "Firm: pleomorphic, adenoid cystic, high grade mucoepidermoid. Soft: Warthin, low grade mucoepidermoid (TOM p650).",
        "Spiro: T1 up to 3 cm, T2 up to 6 cm, T3 larger or fixed or facial palsy (TOM p649).",
        "Malignant share: sublingual 90, minor 60 to 75, submandibular 50 to 60, parotid 20 percent (DMR p893).",
        "Ill-defined margin, fat invasion and bone destruction suggest malignancy (DMR p895)."
    ], "Smaller gland, bigger danger: the parotid has most tumors but the lowest malignant share (DMR p888, p893).", [
        _sec("1. Likely Exam Questions", _PRED + """
* **Long Essay (15 Marks):** Classify salivary gland tumors. Add a note on their staging.
* **Short Notes (5 Marks each):** (a) WHO classification; (b) Spiro staging; (c) Firm and soft tumors; (d) Imaging of benign and malignant tumors.
* **Brief Answers (2 Marks each):** (1) Benign tumors that often recur; (2) Tumor-like lesions; (3) T4b; (4) Malignant share of sublingual tumors; (5) Why a tumor is firm."""),
        _sec("2. WHO Classification 1991", """### Table 23.2 *(TOM p649)*
* **Adenoma:** pleomorphic adenoma, myoepithelioma, basal cell adenoma, Warthin's tumor, oncocytoma, canalicular adenoma, sebaceous adenoma, **ductal papilloma** (inverted ductal papilloma, intraductal papilloma, sialadenoma papilliferum), **cystadenoma** (papillary, mucinous). The table then also prints an older list: monomorphic adenoma (adenolymphoma, oxyphilic adenoma, basal cell and canalicular adenoma), mucoepidermoid tumor and acinic cell tumor.
* **Carcinoma:** acinic cell, mucoepidermoid, adenoid cystic, polymorphous low grade adenocarcinoma, epithelial myoepithelial, basal cell adenocarcinoma, sebaceous, papillary cystadenocarcinoma, mucinous adenocarcinoma, oncocytic, salivary duct, adenocarcinoma, malignant myoepithelioma, carcinoma in pleomorphic adenoma, squamous cell, small cell, undifferentiated, others.
* **Non-epithelial tumors. Malignant lymphoma. Secondary tumors. Unclassified tumors.**
* **Tumor-like lesions:** sialadenosis, oncocytosis, necrotizing sialometaplasia, benign lymphoepithelial lesions, salivary gland cyst, chronic sclerosing sialadenitis of the submandibular gland, cystic lymphoid hyperplasia in AIDS.

### DMR Table 35.2 *(p868)*
**A. Epithelial:** adenoma (pleomorphic, monomorphic, adenolymphoma, oxyphilic, other types), mucoepidermoid tumor, acinic cell tumor, carcinoma (adenoid cystic, adenocarcinoma, epidermoid, undifferentiated, in pleomorphic adenoma). **B. Nonepithelial. C. Unclassified. D. Allied conditions:** benign lymphoepithelial lesion, sialosis, oncocytosis."""),
        _sec("3. Clinical Classification", """### Table 23.3 *(TOM p649, DMR p867)*
| Behavior | Tumors |
| :--- | :--- |
| **Benign, seldom recurrent** | Warthin's tumor, oncocytoma, monomorphic adenomas |
| **Benign, often recurrent** | Pleomorphic adenoma, mucoepidermoid tumor (low grade), acinic cell tumor |
| **Malignant** | Carcinoma in pleomorphic adenoma, adenoid cystic carcinoma, acinic cell tumor, mucoepidermoid tumor (high grade), squamous carcinoma, adenocarcinoma, undifferentiated carcinoma |

Acinic cell tumor stands in two groups in both books."""),
        _sec("4. Firmness", """### Table 23.4 *(TOM p649-650, DMR p889)*
| Firm | Soft |
| :--- | :--- |
| Pleomorphic adenoma | Well-differentiated mucoepidermoid tumor |
| Adenoid cystic carcinoma | Papillary cyst adenoma |
| Mucoepidermoid tumor of high grade | Mucus producing adenocarcinoma |
| Carcinoma in pleomorphic adenoma | Warthin's tumor |
| Acinic cell carcinoma | |
| Oncocytoma | |

* **Firm:** dense nests and cords of tumor, fibrous tissue, hyaline, cartilage-like and bone-like tissue.
* **Soft:** fluid production and retention."""),
        _sec("5. Staging", """### Spiro *(TOM p649, DMR p894)*
* **T1:** 0 to 3 cm, solitary, freely mobile, facial nerve intact.
* **T2:** 3.1 to 6 cm, solitary, freely mobile or skin fixation, facial nerve intact.
* **T3:** 6 cm, or multiple nodules, ulceration, deep fixation or facial nerve dysfunction.
* **Stage I** = T1; **Stage II** = T2; **Stage III** = T3 or any node metastasis.

### American Joint Committee *(TOM p649-650, DMR p894)*
| T | Meaning | N and M | Meaning |
| :--- | :--- | :--- | :--- |
| **Tx** | Cannot be assessed | **Nx** | Nodes cannot be assessed |
| **T0** | No primary | **N0** | No node metastasis |
| **T1** | 2 cm or less, no significant local extension | **N1** | Positive nodes, clinical or histological |
| **T2** | 2 to 4 cm, no extension | **Mx** | Cannot be assessed |
| **T3** | Over 4 to 6 cm, no extension | **M0** | No distant metastasis |
| **T4a** | Over 6 cm, no extension | **M1** | Distant metastasis |
| **T4b** | Any size with significant local extension | | |

* **Stage I:** T1 or T2, N0 M0. **Stage II:** T3 N0 M0. **Stage III:** T1 or T2 with N1 M0; or T4a or T4b with N0 M0.
* **Stage IV:** T3 N1 M0 (TOM) or T4 N1 M0 (DMR); T4a or T4b with N1 M0; any T, any N, M1."""),
        _sec("6. General Facts and Imaging", """### Benign or Low Grade *(DMR p888-889)*
* Relatively uncommon; parotid most often, superficial part; most are benign or low grade.
* **CT, MRI:** well defined margin. Submandibular gland is as dense as the tumor or denser, so intravenous contrast is needed.
* **Ultrasound:** sharp margin, less echogenic than the gland, homogeneous.
* **Sialogram:** **ball in hand**.

### Malignant *(DMR p893-895)*
* **Share that is malignant:** sublingual **90**, minor **60 to 75**, submandibular **50 to 60**, parotid **20 percent**.
* Ill defined margins, invasion of fat spaces, destruction of adjacent bone.
* **Management:** surgery with radiation and chemotherapy; high grade tumors may need **radical neck dissection**."""),
        _sec("7. Viva Pearls & Must-Draw", """* **3 and 6 cm for Spiro; 2, 4 and 6 cm for the Joint Committee** *(TOM p649)*.
* **90, 60 to 75, 50 to 60, 20** *(DMR p893)*.

**Must-draw:** Bars of the malignant share by gland and circles of Spiro's T1, T2 and T3. """ + _VIEW),
    ], [
        _cmp("Benign versus Malignant Tumor on Imaging (DMR p888-895)", "Feature|Benign or low grade|Malignant", "Margin|Sharp|Ill defined", "Fat planes|Kept|Invaded", "Bone|Pressed (extra)|Destroyed", "Sialogram|Ball in hand|Cavitary sialectasia and displacement (high grade mucoepidermoid)", "Facial nerve|Works|Paralysis"),
        _cmp("Spiro versus American Joint Committee (TOM p649)", "Feature|Spiro|Joint Committee", "T1|0 to 3 cm|2 cm or less", "T2|3.1 to 6 cm|2 to 4 cm", "T3|6 cm, fixed, ulcerated or facial palsy|Over 4 to 6 cm", "Stages|Three|Four"),
    ], "Bar chart of malignant share by gland, and circles for Spiro T1, T2 and T3.", [
        "Which adenomas are in the WHO list?|Pleomorphic, myoepithelioma, basal cell, Warthin's, oncocytoma, canalicular, sebaceous, ductal papilloma and cystadenoma [TOM p649]",
        "Name three tumor-like lesions.|Sialadenosis, oncocytosis and necrotizing sialometaplasia [TOM p649]",
        "Benign tumors that seldom recur?|Warthin's tumor, oncocytoma and monomorphic adenomas [TOM p649]",
        "A benign tumor that often recurs?|Pleomorphic adenoma [TOM p649]",
        "Name four soft tumors.|Low grade mucoepidermoid, papillary cyst adenoma, mucus producing adenocarcinoma and Warthin's tumor [TOM p650]",
        "Why is a tumor firm?|Dense cell nests, fibrous, hyaline, cartilage-like and bone-like tissue [TOM p649]",
        "Spiro T1?|0 to 3 cm, solitary, mobile, facial nerve intact [TOM p649]",
        "Spiro T3?|6 cm or multiple, ulcerated, deeply fixed or with facial nerve dysfunction [TOM p649]",
        "Joint Committee T4b?|Any size with significant local extension [TOM p649]",
        "Stage II in the Joint Committee system?|T3 N0 M0 [TOM p650]",
        "Malignant share of parotid tumors?|20 percent [DMR p893]",
        "Malignant share of sublingual tumors?|90 percent [DMR p893]",
        "Three imaging signs of malignancy?|Ill defined margin, invasion of fat and destruction of bone [DMR p895]",
        "Why is contrast needed for submandibular tumors on CT?|The gland is as dense as or denser than the tumor [DMR p888]"]),
]


CHAPTERS += [
    _topic("pleomorphic_adenoma", "Pleomorphic Adenoma (Benign Mixed Tumor)", _LONG, [
        "Commonest salivary gland tumor; term suggested by Willis (TOM p650).",
        "Parotid 90 percent (TOM) or 80 percent (DMR), superficial part (TOM p650, DMR p889).",
        "Slow, painless, firm, rubbery, bosselated and not fixed (TOM p650).",
        "Sialogram: ball in hand; scan: cold spot (TOM p651, DMR p891).",
        "Recurrence 5 to 30 percent (TOM) or nearly 50 percent (DMR) after excision (TOM p651, DMR p889)."
    ], "A mobile parotid lump that has been there for years and suddenly grows, hurts or drops the face has turned malignant (TOM p651).", [
        _sec("1. Likely Exam Questions & Definition", _BOOK + """
* **Long Essay (15 Marks):** Describe pleomorphic adenoma: pathogenesis, clinical features, imaging, histology and management.
* **Short Notes (5 Marks each):** (a) TB: Pleomorphic adenoma; (b) Signs of malignant change; (c) Ball in hand appearance; (d) Dumbbell tumor.
* **Brief Answers (2 Marks each):** (1) Synonyms; (2) Why called pleomorphic; (3) Role of myoepithelial cells; (4) Causes of recurrence; (5) Signal void on MRI.

### Say It Word for Word
* **Definition (DMR):** "The benign mixed tumor is a neoplasm arising from the ductal epithelium of major and minor salivary glands exhibiting epithelial and mesenchymal components." *(DMR p889)*"""),
        _sec("2. Names and Pathogenesis", """### Points *(TOM p650)*
* **Synonyms:** benign mixed tumor, iceberg tumor, endothelioma, branchioma, enchondroma. **Willis** chose "pleomorphic" for its mixed histology.
* **Theories:**
    1. **Myoepithelial cells** make the fibrous, mucinous, chondroid and osseous parts.
    2. **Intercalated duct reserve cells** differentiate into ductal and myoepithelial cells; the latter undergo mesenchymal metaplasia.
    3. A single **neoplastically altered epithelial cell** able to differentiate in many directions."""),
        _sec("3. Clinical Features", """### Features *(TOM p650-651, DMR p889)*
* **Sex and age:** women to men **6:4**; 4th to 6th decades, also young adults and children. DMR: fifth decade, slight female predilection; **75 percent** of all salivary tumors.
* **Site:** parotid **90 percent** (DMR 80), mostly the superficial part; in the mouth, palatal glands and lip.
* **Symptoms:** small, painless, quiet nodule that slowly grows, sometimes in spurts.
* **Shape:** round or oval, later lobulated. **Surface:** smooth, sometimes bosselated with deep furrows. **Consistency:** firm, rubbery; cystic change at times.
* **Fixation:** none to skin or deep tissue.
* **Size:** may reach a cricket ball and weigh pounds; intraoral ones not more than **1 to 2 cm**.
* **Dumbbell shape:** grows medially between the ascending ramus and the **stylomandibular ligament**.
* **Palate:** lateral aspect, smooth, dome-shaped; may erode bone.

### Signs of Malignant Change *(TOM p651)*
Accelerated growth, irregular feel, necrosis and painful ulceration, **facial nerve involvement**."""),
        _sec("4. Imaging", """### Findings *(TOM p650-651, DMR p889-891)*
| Study | Finding |
| :--- | :--- |
| **Plain film** | Erosion of underlying bone in some |
| **Sialogram** | **Ball in hand**; underfilling |
| **CT** | Sharp, round, homogeneous, rarely lobulated, denser than the gland; calcifications well shown; exact extent |
| **MRI** | T1 relatively low; proton density intermediate; T2 homogeneous high; dark foci are fibrosis or dystrophic calcification. After gadolinium: variable, mild to moderate; small tumors even, large lobulated ones uneven |
| **Scintigraphy** | **Cold spot**; solid tumors over **5 mm** are seen |

* **Differential diagnosis:** other parotid masses. A calcification (**signal void**) on MRI favors a mixed tumor."""),
        _sec("5. Histology and Management", """### Histology *(TOM p651)*
Cuboidal cells in tubes or duct-like structures that resemble normal ductal epithelium; duct-like spaces with eosinophilic coagulum.

### Surgery by Site *(TOM p651)*
| Site | Operation |
| :--- | :--- |
| **Parotid** | Tumor with the involved lobe |
| **Submaxillary gland** | Gland and tumor in continuity |
| **Intraoral** | Extracapsular incision (as printed) |
| **Hard palate** | Excision with the overlying mucosa |
| **Lip, soft palate** | Enucleation or extracapsular excision |

* **Recurrence:** TOM **5 to 30 percent**, from hypocellularity, incomplete resection and encapsulation. DMR nearly **50 percent**."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Iceberg:** more lies deep than shows (the reason is extra).
* **Four alarms:** faster, irregular, ulcer, facial palsy *(TOM p651)*.

**Must-draw:** Dumbbell tumor in axial section between ramus and stylomandibular ligament, and the ball in hand sialogram. """ + _VIEW),
    ], [
        _cmp("Pleomorphic Adenoma in the Two Books", "Point|TOM p650-651|DMR p889", "Share in the parotid|90 percent|80 percent", "Age|4th to 6th decades|Fifth decade", "Recurrence|5 to 30 percent|Nearly 50 percent"),
        _cmp("Pleomorphic Adenoma versus Warthin's Tumor (TOM p650-653, DMR p889-891)", "Feature|Pleomorphic adenoma|Warthin's tumor", "Sex|Women|Men", "Side|One|Often both", "Feel|Firm, rubbery|Doughy, soft", "Scan|Cold|Hot", "Surgery|Lobe with tumor|Superficial parotidectomy"),
    ], "Axial view of a dumbbell parotid tumor passing between the ramus and stylomandibular ligament, and a ball in hand sialogram.", [
        "Commonest salivary gland tumor?|Pleomorphic adenoma [TOM p650]",
        "Who gave the name?|Willis [TOM p650]",
        "Name three synonyms.|Iceberg tumor, endothelioma and branchioma [TOM p650]",
        "Which cells explain its varied tissue?|Myoepithelial cells [TOM p650]",
        "Women to men ratio?|6 to 4 [TOM p650]",
        "Is it fixed to the skin?|No, neither to skin nor to deeper tissue [TOM p650]",
        "How does the dumbbell form?|It grows medially between the ramus and the stylomandibular ligament [TOM p650]",
        "Where on the palate does it occur?|Lateral aspect [TOM p650]",
        "Signs of malignant change?|Rapid growth, irregularity, painful ulceration and facial nerve involvement [TOM p651]",
        "Sialographic sign?|Ball in hand [TOM p651]",
        "Look on the technetium scan?|Cold spot [DMR p891]",
        "What does a signal void suggest?|Calcification, favoring a mixed tumor [DMR p891]",
        "Recurrence rate in the two books?|5 to 30 percent in TOM and nearly 50 percent in DMR [TOM p651, DMR p889]",
        "Why does it recur?|Hypocellularity, incomplete resection and encapsulation [TOM p651]",
        "Parotid operation?|Removal of the tumor with the involved lobe [TOM p651]"]),

    _topic("warthin_oncocytoma", "Warthin's Tumor and Oncocytoma", _LONG, [
        "Warthin's: adenolymphoma, men 5:1, 6th decade, lower pole of the parotid (TOM p652).",
        "Second commonest benign salivary lesion (DMR p891).",
        "Doughy, compressible, 1 to 3 cm, may be bilateral or multifocal (TOM p652).",
        "Oncocytoma: under 1 percent, older women, 3 to 5 cm (TOM p653).",
        "Both are hot on the technetium scan (DMR p878, p891)."
    ], "Elderly man, soft lump at the angle of the jaw, perhaps on both sides, hot on the scan: Warthin's tumor (TOM p652, DMR p891).", [
        _sec("1. Likely Exam Questions & Definitions", _BOOK + """
* **Long Essay (15 Marks):** Describe Warthin's tumor and compare it with oncocytoma.
* **Short Notes (5 Marks each):** (a) TB: Warthin's tumor; (b) Oncocytoma; (c) Oncocytosis.
* **Brief Answers (2 Marks each):** (1) Synonyms; (2) Theories of origin; (3) Hot nodule; (4) Oncocyte; (5) Germinal centers.

### Say It Word for Word
* **Warthin tumor (DMR):** "This is a benign tumor arising from proliferating salivary ducts trapped in lymph nodes during embryogenesis of the salivary glands." *(DMR p891)*"""),
        _sec("2. Warthin's Tumor: Origin", """### Names and Theories *(TOM p652)*
* **Synonyms:** adenolymphoma, papillary cystadenoma lymphomatosum (TOM prints "primary cystadenoma lymphomatosum"). First described by **Albrecht and Arzt**; named after Warthin, who described it in the USA in **1929**.
* **Heterotopic gland tissue** trapped in para-parotid or intraparotid lymph nodes.
* **Delayed hypersensitivity:** lymphocytes react to ducts that undergo oncocytic change.
* **Exaggerated secretory immune response** (Hsu).
* **Smoking** and **Epstein-Barr virus**."""),
        _sec("3. Warthin's Tumor: Features", """### Clinical *(TOM p652, DMR p891)*
* **Men 5:1**, **6th decade**; DMR: males over 40.
* Almost only in the **parotid**, always the **lower portion**; superficial, just beneath or through the capsule. DMR prints "2 to 6% of these occur in the parotid, usually in the inferior lobe" (as printed; probably means 2 to 6 percent of parotid tumors).
* Painless, slow, over the angle of the jaw; may be **bilateral** or multifocal.
* **1 to 3 cm**, spherical, smooth, movable. TOM says both **doughy and compressible** and "firm on palpation"; Table 23.4 lists it as soft.

### Imaging *(TOM p653, DMR p891)*
* **CT and MRI:** round or oval, smooth outline, **cystic parts**. DMR: soft tissue or cystic density on CT; heterogeneous on MRI with possible hemorrhagic foci.
* **Ultrasound:** very clear mass with multiple cystic areas and rich blood flow (TOM); solid hypoechoic unless cystic (DMR).
* **Technetium scan:** **intensely hot**.

### Histology and Management *(TOM p653)*
* **Cysts** with papillary projections and a **lymphoid** matrix with **germinal centers**.
* **Superficial parotidectomy.**"""),
        _sec("4. Oncocytoma", """### Features *(TOM p653, DMR p891)*
* **Oxyphilic or acidophilic adenoma**; less than **1 percent**. Named after **oncocytes**, seen in the ducts of elderly people.
* **Women** more, almost only older people (DMR: over 70 years); usually the parotid; less likely to be bilateral.
* **3 to 5 cm**, discrete, encapsulated, painless, sometimes nodular.
* **Oncocytosis:** nodules of oncocytes through the whole gland or much of it; usually bilateral.
* **Biopsy:** large cells with eosinophilic cytoplasm and distinct membrane in rows and cords.
* **Ultrasound:** well-defined hypoechoic. **CT:** isodense. **Scan:** may be hot.
* **Management:** excision with preservation of the **facial nerve**."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Old man, lower pole, soft, both sides, hot** *(TOM p652, DMR p891)*.
* **Old woman, one side, hot: oncocytoma** *(TOM p653)*.

**Must-draw:** Histology of Warthin's tumor: papillae with double layered epithelium (the double layer is extra) and germinal centers, beside a hot nodule scan. """ + _VIEW),
    ], [
        _cmp("Warthin's Tumor versus Oncocytoma (TOM p652-653, DMR p891)", "Feature|Warthin's tumor|Oncocytoma", "Sex|Men 5:1|Women", "Age|6th decade|Over 70 (DMR)", "Both sides|Often|Less likely", "Size|1 to 3 cm|3 to 5 cm", "Feel|Soft, doughy|Firm", "Histology|Cysts, lymphoid tissue|Rows of eosinophilic cells", "Scan|Hot|Hot"),
    ], "Warthin's tumor: cystic space with papillae and germinal centers; scan with a hot nodule at the lower pole of the parotid.", [
        "Synonym of Warthin's tumor?|Adenolymphoma [TOM p652]",
        "Who first described it?|Albrecht and Arzt [TOM p652]",
        "When did Warthin describe it?|1929 [TOM p652]",
        "Male to female ratio?|5 to 1 [TOM p652]",
        "Which part of the parotid?|The lower portion [TOM p652]",
        "Name two factors linked to it.|Smoking and Epstein-Barr virus [TOM p652]",
        "How does it feel?|Doughy and compressible [TOM p652]",
        "Histological hallmark?|Cysts with papillae and lymphoid tissue with germinal centers [TOM p653]",
        "Look on the technetium scan?|Intensely hot [DMR p891]",
        "Treatment?|Superficial parotidectomy [TOM p653]",
        "Synonym of oncocytoma?|Oxyphilic adenoma [TOM p653]",
        "How common is oncocytoma?|Less than 1 percent of salivary tumors [TOM p653]",
        "What is oncocytosis?|Nodules of oncocytes through the whole or much of the gland [TOM p653]",
        "What must be preserved in surgery?|The facial nerve [TOM p653]"]),

    _topic("other_benign", "Basal Cell and Canalicular Adenoma, Myoepithelioma and Ductal Papilloma", _LONG, [
        "Monomorphic adenoma now means basal cell and canalicular adenoma (TOM p652).",
        "Basal cell adenoma: women over 60, parotid; upper lip in the mouth (TOM p652).",
        "Canalicular adenoma: only minor glands, upper lip, double row of cells, party wall (TOM p652).",
        "Myoepithelioma: parotid and palate; spindle or plasmacytoid cells (TOM p653).",
        "Ductal papillomas: intraductal, inverted, sialadenoma papilliferum (TOM p653)."
    ], "A nodule of the upper lip in a person over 60 is more likely a canalicular adenoma than a mucocele (TOM p638, p652; the comparison is extra).", [
        _sec("1. Likely Exam Questions", _PRED + """
* **Long Essay (15 Marks):** Describe the monomorphic adenomas of the salivary glands.
* **Short Notes (5 Marks each):** (a) Basal cell adenoma; (b) Canalicular adenoma; (c) Ductal papillomas; (d) Myoepithelioma.
* **Brief Answers (2 Marks each):** (1) Party wall; (2) Membranous basal cell adenoma; (3) Sialadenoma papilliferum; (4) Plasmacytoid cell; (5) Groups of monomorphic adenoma."""),
        _sec("2. The Term Monomorphic Adenoma", """### Then and Now *(TOM p652)*
WHO had three groups: **adenolymphoma**, **oxyphilic adenoma**, and other patterns such as **basal cell** and **canalicular adenoma**. The first two are now separate entities, so only the last two remain."""),
        _sec("3. Basal Cell Adenoma", """### Features *(TOM p652)*
* Named after the **baseloid** look of its cells.
* **Females**, usually over **60 years**. Major glands, particularly the **parotid**; in the mouth, the **upper lip**.
* Painless, slow growth.
* **Membranous type:** goes with skin appendage tumors: **dermal cylindroma** and **trichoepithelioma**.
* **Biopsy:** fairly well-defined capsule; isomorphic baseloid cells with round to oval nuclei.
* **Management:** excision; recurrence seldom."""),
        _sec("4. Canalicular Adenoma", """### Features *(TOM p652)*
* Exclusively in **minor glands**; over **60 years**; no sex predilection.
* **Upper lip**, then palate, buccal mucosa and lower lip.
* Slow, well-circumscribed nodule, described as firm and fluctuant.
* **Biopsy:** long strands or cords of epithelial cells in a **double row**: **party wall**.
* **Management:** enucleation or excision; recurrence rare."""),
        _sec("5. Myoepithelioma and Ductal Papillomas", """### Myoepithelioma *(TOM p653)*
Uncommon; adults, equal sexes; **parotid**, and **palate** in the mouth. Clinical features as pleomorphic adenoma. **Spindle-shaped or plasmacytoid** cells, or both, in a scanty or copious myxomatous background. Surgical excision.

### Ductal Papillomas *(TOM p653-654)*
| Type | Site | Look |
| :--- | :--- | :--- |
| **Simple or intraductal** | Buccal mucosa or palate | Listed as a submucosal swelling; under clinical features as exophytic, papillary, pedunculated, reddish, ill-defined |
| **Inverted** | Lip | Asymptomatic nodule of adults; may show a pit or indentation |
| **Sialadenoma papilliferum** | Hard palate | Exophytic papillary lesion of adults |

* **Biopsy:** multiple papillary projections covered by stratified squamous epithelium.
* **Management:** conservative excision."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Upper lip:** canalicular first, basal cell too *(TOM p652)*.
* **Double row: party wall** *(TOM p652)*.

**Must-draw:** Four histology fields: baseloid nests with capsule, double row strands, spindle and plasmacytoid cells, papillary folds. """ + _VIEW),
    ], [
        _cmp("Basal Cell versus Canalicular Adenoma (TOM p652)", "Feature|Basal cell adenoma|Canalicular adenoma", "Gland|Major, mainly parotid|Minor only", "Sex|Females|No predilection", "Oral site|Upper lip|Upper lip", "Histology|Baseloid cells with capsule|Double row strands, party wall"),
    ], "Four microscope fields: basal cell adenoma, canalicular adenoma, myoepithelioma and ductal papilloma.", [
        "Which tumors remain under monomorphic adenoma?|Basal cell adenoma and canalicular adenoma [TOM p652]",
        "Usual age for basal cell adenoma?|Over 60 years [TOM p652]",
        "Its main site?|Parotid gland [TOM p652]",
        "Which skin tumors go with the membranous type?|Dermal cylindroma and trichoepithelioma [TOM p652]",
        "Where does canalicular adenoma occur?|Only in minor salivary glands, mostly the upper lip [TOM p652]",
        "What is the party wall?|Epithelial cells arranged in a double row [TOM p652]",
        "Oral site of myoepithelioma?|Palate [TOM p653]",
        "Cells of myoepithelioma?|Spindle-shaped or plasmacytoid cells [TOM p653]",
        "Three types of ductal papilloma?|Intraductal, inverted and sialadenoma papilliferum [TOM p653]",
        "Common site of inverted ductal papilloma?|Lip [TOM p653]",
        "Common site of sialadenoma papilliferum?|Palate [TOM p653]",
        "Clue to an inverted ductal papilloma?|A pit or indentation of the surface [TOM p654]",
        "Treatment of ductal papilloma?|Conservative excision [TOM p654]"]),

    _topic("hemangioma", "Hemangioma and Other Connective Tissue Tumors of the Salivary Glands", _SHORT, [
        "Commonest non-epithelial salivary tumor; infants, female, unilateral (DMR p893, TOM p659).",
        "85 percent are in the parotid (DMR p893).",
        "Blue skin over a soft enlarged gland (TOM p659).",
        "MRI: like muscle on T1, very bright on T2, intense enhancement (DMR p893).",
        "Phleboliths: small stones with a radiolucent center (DMR p893)."
    ], "A soft parotid swelling with a birthmark in a baby is a hemangioma. Wait first, because it may go away by itself (DMR p893).", [
        _sec("1. Likely Exam Questions & Definition", _PRED + """
* **Short Notes (5 Marks each):** (a) Parotid hemangioma; (b) Phleboliths; (c) Connective tissue tumors of salivary glands.
* **Brief Answers (2 Marks each):** (1) Share in the parotid; (2) MRI of hemangioma; (3) Treatment; (4) Neural tumor of the parotid; (5) Lipoma.

### Say It Word for Word
* **Definition:** "This is a benign neoplasm of proliferating endothelial cells (congenital hemangioma) and vascular malformations, including lesions resulting from abnormal vessel morphologies." *(DMR p891-893)*"""),
        _sec("2. Clinical Features", """### Features *(DMR p893, TOM p659)*
* Over **50 percent** of non-epithelial neoplasms; **85 percent** arise in the parotid.
* **Infancy and childhood**, female predilection, usually unilateral and asymptomatic.
* Gland looks hypertrophied; **blue discoloration** of the skin.
* **Phleboliths** are common."""),
        _sec("3. Radiographic Features", """### Imaging *(DMR p893)*
| Study | Finding |
| :--- | :--- |
| **Sialogram** | Ducts curve around the mass |
| **CT** | Soft tissue mass, lobulated, isodense to muscle, enhancing; one or both sides, single or multiple |
| **MRI** | T1 like adjacent muscle; T2 very high; intense enhancement after gadolinium |
| **Ultrasound** | Well defined; strongly hypoechoic lesions may look complex because of many interfaces; phleboliths are multiple hyperechoic areas |
| **Plain film** | Phleboliths: calculi with a **radiolucent center**; best on plain film and CT |"""),
        _sec("4. Management and Other Tumors", """### Management *(DMR p893)*
Local excision for those that do not undergo **spontaneous remission**.

### Others *(TOM p659)*
* **Lipoma** may occur in the parotid.
* **Neural tumor** occasionally arises from the facial nerve.
* **True sarcoma** is extremely rare.
* DMR also lists **lymphomas** (Hodgkin's and non-Hodgkin's) in its classification *(DMR p867)*."""),
        _sec("5. Viva Pearls & Must-Draw", """* **85 percent parotid, over 50 percent of non-epithelial tumors** *(DMR p893)*.

**Must-draw:** Infant with a unilateral swelling, and phleboliths with dark centers. """ + _VIEW),
    ], [
        _cmp("Phlebolith versus Sialolith (DMR p883, p893)", "Feature|Phlebolith|Sialolith", "Center|Radiolucent|Homogeneous", "Number|Often multiple|Usually solitary", "Duct|Free|Blocked", "Setting|Hemangioma|Swelling at meals"),
    ], "Infant's face with a bluish parotid swelling and an enlarged view of phleboliths with radiolucent centers.", [
        "Commonest connective tissue tumor of the salivary glands?|Hemangioma [TOM p659]",
        "Which age group?|Infants and children [DMR p893]",
        "Which gland?|The parotid in 85 percent [DMR p893]",
        "Sex predilection?|Female [DMR p893]",
        "Skin sign?|Blue discoloration [TOM p659]",
        "Look of a phlebolith?|Calculus with a radiolucent center [DMR p893]",
        "MRI on T2?|Very high signal [DMR p893]",
        "After gadolinium?|Intense enhancement [DMR p893]",
        "Sialographic sign?|Displaced ducts curving around the mass [DMR p893]",
        "Treatment?|Local excision if it does not remit [DMR p893]",
        "Which nerve can give a neural tumor?|The facial nerve [TOM p659]",
        "How common is sarcoma?|Extremely rare [TOM p659]"]),

    _topic("mucoepidermoid", "Mucoepidermoid Carcinoma: Peripheral and Central", _LONG, [
        "Mucus, epidermoid and intermediate cells; term from Stewart, Foote and Becker, 1945 (TOM p654-655).",
        "6 to 9 percent of salivary tumors, one-third of the malignant ones (TOM p654).",
        "Low grade mimics pleomorphic adenoma; high grade hurts, fixes and spreads (TOM p655, DMR p895).",
        "Central type: mandible, premolar-molar, above the canal, soap bubble or honeycomb (TOM p656).",
        "High grade: 50 percent recurrence and poor prognosis (DMR p895)."
    ], "A blue or red painless lump on the palate or retromolar pad can pass for a mucocele. Mucoceles are rare there, so take a biopsy (TOM p655; the advice is extra).", [
        _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Long Essay (15 Marks):** Describe mucoepidermoid carcinoma of the salivary glands with its imaging and management.
* **Short Notes (5 Marks each):** (a) Central mucoepidermoid carcinoma; (b) Low grade versus high grade; (c) MRI of high grade tumor.
* **Brief Answers (2 Marks each):** (1) Three cell types; (2) Origin of the central type; (3) Site of distant metastasis; (4) Treatment of an early tumor; (5) Effect on the mandibular canal.

### Say It Word for Word
* **Mucoepidermoid carcinoma (DMR):** "This is a malignant tumor of epidermoid intermediate, and mucous cells of the salivary glands." *(DMR p895)*
* **Central type:** "It is an epithelial tumor originating in the bone and is believed to be derived from salivary gland." *(TOM p656)*"""),
        _sec("2. Peripheral Type: Clinical Features", """### Features *(TOM p654-655, DMR p895)*
* **6 to 9 percent** of salivary gland tumors, one-third of malignant ones. DMR calls it "the most common tumor of the salivary glands", which conflicts with its own 75 percent for mixed tumor (p889).
* TOM speaks of benign and malignant types by clinical nature and histology.
* **Age and sex:** 3rd and 5th decades, equal sexes (TOM); fifth decade, slight female predilection (DMR).
* **Site:** **60 percent** parotid, **30 percent** minor glands, above all the palate; also cheek, tongue, retromolar area.
* Slow painless mass; pain and facial palsy in some; also lacrimation, trismus, nasal discharge, blood tinged saliva.
* **Minor gland tumors:** asymptomatic, blue or red.

| Feature | Low grade | High grade |
| :--- | :--- | :--- |
| **Growth** | Slow, painless; mimics pleomorphic adenoma | Rapid; early pain; facial paralysis |
| **Size** | Seldom over **5 cm** (TOM); 1 to 4 cm (DMR) | Any |
| **Mobility** | Movable | Fixed, ill-defined |
| **Spread** | Rarely metastasizes | Regional nodes; lungs, bones, brain, subcutaneous tissue |
| **Outlook** | Good | Poor; **50 percent** recur |"""),
        _sec("3. Peripheral Type: Imaging and Histology", """### Imaging *(DMR p895)*
* **Low grade:** plain films normal unless bone is destroyed. Other studies look like a benign tumor. CT: lobulated or irregular but sharp; cysts and calcifications possible.
* **High grade:** CT irregular, homogeneous, little denser than the gland; sharply defined and much denser after contrast; shows bone invasion. MRI: irregular margins; **low on T1**, which suggests high grade; T2 brighter and heterogeneous, slightly darker than its surroundings. Sialogram: cavitary sialectasia and ductal displacement.

### Biopsy *(TOM p655)*
Mucus-secreting, epidermoid and intermediate cells; sheets or nests in a glandular pattern with microcysts."""),
        _sec("4. Peripheral Type: Management", """### By Stage *(TOM p655)*
* **Early:** subtotal parotidectomy with preservation of the facial nerve.
* **Advanced:** total removal of the parotid.
* **Node metastasis:** radical neck dissection.
* **Radiotherapy:** some tumors of intermediate type."""),
        _sec("5. Central (Intraosseous) Type", """### Origin *(TOM p656)*
* **Retromolar mucus glands** trapped in the mandible, or **embryonic remnants of the submaxillary gland**, with neoplastic change; also of mucus cells in the lining of a **dentigerous cyst**.

### Clinical *(TOM p656)*
Middle age, females. Mandible, premolar-molar area; not in front of the premolars. Painless swelling, facial asymmetry, tenderness, **paresthesia of the inferior alveolar nerve**, enlarged nodes.

### Radiograph *(TOM p656)*
* Above the **mandibular canal**; unilocular or multilocular, expansile.
* Well-defined, corticated, often **crenated** or undulating margin; **soap bubble or honeycomb**.
* Cortices, lower border and alveolar crest thinned and displaced; canal pushed down or sideways; lamina dura lost.

### Differential Diagnosis and Management *(TOM p656)*
* **Ameloblastoma:** needs histology. **Odontogenic myxoma:** history of a missing tooth. **Central giant cell granuloma:** often crosses the midline.
* Excision; neck dissection for metastasis; postoperative radiotherapy if needed.

The radiology of the central type from DMR Ch 27 is in the malignant tumors module."""),
        _sec("6. Viva Pearls & Must-Draw", """* **60 parotid, 30 minor** *(TOM p655)*.
* **Three cells:** mucus, epidermoid, intermediate *(TOM p655)*.

**Must-draw:** Histology with three cell types and a mandible with a soap bubble lesion above the canal. """ + _VIEW),
    ], [
        _cmp("Peripheral versus Central Mucoepidermoid Carcinoma (TOM p654-656)", "Feature|Peripheral|Central", "Site|Parotid, palate|Mandible, premolar-molar", "Sex|Equal|Females", "Origin|Gland duct cells (extra)|Entrapped gland tissue, dentigerous cyst lining", "Film|Normal unless bone is eroded|Soap bubble or honeycomb"),
    ], "Histology with mucus, epidermoid and intermediate cells; mandible with a multilocular lesion above the canal.", [
        "Who introduced the term mucoepidermoid tumor?|Stewart, Foote and Becker in 1945 [TOM p654]",
        "Its share among malignant salivary tumors?|About one-third [TOM p654]",
        "Three cell types?|Mucus-secreting, epidermoid and intermediate [TOM p655]",
        "How often in the parotid?|About 60 percent [TOM p655]",
        "Commonest minor gland site?|Palate [TOM p655]",
        "Color of minor gland tumors?|Blue or red [TOM p655]",
        "Which tumor does the low grade type mimic?|Pleomorphic adenoma [TOM p655]",
        "Distant metastases of the high grade type?|Lungs, bones, brain and subcutaneous tissue [TOM p655]",
        "Recurrence of high grade tumors?|50 percent [DMR p895]",
        "What does low T1 signal suggest?|High grade malignancy [DMR p895]",
        "Treatment of an early parotid tumor?|Subtotal parotidectomy with facial nerve preservation [TOM p655]",
        "Two origins of the central type?|Entrapped retromolar glands and embryonic submaxillary gland remnants [TOM p656]",
        "Radiographic look of the central type?|Soap bubble or honeycomb, expansile, crenated margin [TOM p656]",
        "Position in relation to the canal?|Above it [TOM p656]",
        "Which nerve sign may occur?|Paresthesia of the inferior alveolar nerve [TOM p656]"]),

    _topic("acinic_adenoid_adenocarcinoma", "Acinic Cell Tumor, Adenoid Cystic Carcinoma and Adenocarcinoma", _LONG, [
        "Acinic cell tumor: about 1 percent, women 2:1, superficial lobe and tail of the parotid (TOM p656).",
        "Adenoid cystic carcinoma: cylindroma; Swiss cheese or cribriform pattern (TOM p657).",
        "It runs along nerve sheaths; best seen on post-contrast MRI (DMR p896).",
        "Recurrence: adenoid cystic 60 to 92, acinic cell 8 to 59 percent (TOM p657).",
        "PLGA: palate, mean age 59, females; first described in 1984 (TOM p657)."
    ], "Pain or facial weakness out of proportion to a small lump suggests adenoid cystic carcinoma tracking along a nerve. Ask for a contrast MRI (TOM p657, DMR p896).", [
        _sec("1. Likely Exam Questions", _PRED + """
* **Long Essay (15 Marks):** Describe adenoid cystic carcinoma. Compare it with acinic cell tumor and polymorphous low grade adenocarcinoma.
* **Short Notes (5 Marks each):** (a) Cylindroma; (b) Acinic cell tumor; (c) PLGA; (d) Perineural spread.
* **Brief Answers (2 Marks each):** (1) Swiss cheese pattern; (2) Why cylindroma; (3) Site of acinic cell tumor; (4) Synonyms of PLGA; (5) Metastasis of adenoid cystic carcinoma."""),
        _sec("2. Acinic Cell Tumor", """### Features *(TOM p656-657)*
* Acinic or serous cell adenoma; about **1 percent** of salivary tumors; serous acinar differentiation.
* **Middle age**, twice as common in **women**.
* Arises "exclusively" in the superficial lobe and tail of the parotid (as printed); most common intraoral sites are the buccal mucosa and lip.
* Painless, slow; outline hard to define; may attach to skin and muscle. Some run a rapid course with blood and lymph metastases; local invasion in some.
* DMR: **pain** is not as grave a sign here as in other malignant salivary tumors *(DMR p896)*.
* **Biopsy:** thin capsule; well-differentiated cells look like normal acinar cells, less differentiated ones like embryonic ducts and immature acini.
* **Management:** excision of the **superficial lobe**. Recurrence **8 to 59 percent**."""),
        _sec("3. Adenoid Cystic Carcinoma", """### Features *(TOM p657, DMR p895-896)*
* **Cylindroma**, adenocystic carcinoma, baseloid mixed tumor; "best recognized salivary gland malignancy". DMR: **23 percent** of salivary malignancies, usually minor glands.
* **5th and 6th decades.** Parotid, submaxillary and accessory glands of palate and tongue.
* **Symptoms:** mass, then local pain; facial paralysis with parotid tumors; tenderness.
* **Signs:** surface ulceration; nasal obstruction, proptosis, sinusitis, ear infection, epistaxis, cranial nerve signs, visual disturbance.
* **Metastasis:** cervical nodes, lungs, brain, liver, kidneys.

### Imaging
* CT: destructive lesion *(TOM p657)*. MRI after contrast: **enhanced and enlarged nerves** from perineural spread. Ultrasound may show echo free cysts *(DMR p896)*.

### Histology and Management *(TOM p657)*
* Basal cells in anastomosing cords, or around mucoid material: **cribriform, honeycomb or Swiss cheese**. Hyalinized stroma forms the **cylinders** that gave the name.
* **Surgical excision** with **radiotherapy**; recurrence **60 to 92 percent**; long follow-up."""),
        _sec("4. Adenocarcinoma and PLGA", """### Features *(TOM p657-658, DMR p896)*
* **Adenocarcinoma:** tubules or papillary glandular formation; highly malignant; spreads to nodes and viscera. DMR: **6.4 percent** of salivary malignancies.
* **PLGA** (polymorphous low-grade adenocarcinoma): rare, first described in **1984**. Other names: lobular carcinoma, low grade papillary carcinoma of the palate, terminal duct carcinoma of the minor glands. Probably once misdiagnosed as adenoid cystic carcinoma.
* Minor glands, **palate**; mean age **59**; females.
* Firm, irregular, usually non-tender swelling; nasal stuffiness, sinusitis.
* **CT:** well-defined mass; floor of the maxillary sinus may be involved.
* **Management:** excision."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Swiss cheese along the nerve** *(TOM p657, DMR p896)*.
* **Acinic: women, tail of the parotid** *(TOM p656)*.

**Must-draw:** Cribriform nests with a surrounded nerve, and acinar-like cells of the acinic cell tumor. """ + _VIEW),
    ], [
        _cmp("Three Malignant Tumors (TOM p656-658)", "Feature|Acinic cell|Adenoid cystic|PLGA", "Site|Superficial parotid|Parotid, submaxillary, palate, tongue|Palate", "Age|Middle age|5th and 6th decades|Mean 59", "Histology|Acinar-like cells|Cribriform, cylinders|Tubules, papillae", "Special|Pain less grave|Nerve spread|Low grade", "Recurrence|8 to 59 percent|60 to 92 percent|Not stated"),
    ], "Histology of adenoid cystic carcinoma with cribriform nests round a nerve, beside acinic cell tumor.", [
        "Share of acinic cell tumors?|About 1 percent of salivary gland tumors [TOM p656]",
        "Sex predilection of acinic cell tumor?|Twice as common in women [TOM p656]",
        "Its site in the parotid?|Superficial lobe and tail [TOM p656]",
        "Its recurrence rate?|8 to 59 percent [TOM p657]",
        "Synonym of adenoid cystic carcinoma?|Cylindroma [TOM p657]",
        "Its typical histology?|Cribriform, honeycomb or Swiss cheese pattern [TOM p657]",
        "Why the name cylindroma?|Hyalinized stroma surrounds the cells and forms cylinders [TOM p657]",
        "How does it spread locally?|Along nerve sheaths [DMR p896]",
        "Best study for nerve spread?|Post-contrast MRI [DMR p896]",
        "Its recurrence rate?|60 to 92 percent [TOM p657]",
        "Its share of salivary malignancies in DMR?|23 percent [DMR p895]",
        "What is PLGA?|Polymorphous low-grade adenocarcinoma [TOM p657]",
        "Commonest site of PLGA?|Palate [TOM p657]",
        "Mean age for PLGA?|59 years [TOM p657]",
        "In which tumor is pain not a grave sign?|Acinic cell carcinoma [DMR p896]"]),

    _topic("malignant_mixed_metastatic", "Malignant Pleomorphic Adenoma, Other Carcinomas and Metastatic Tumors", _LONG, [
        "Malignant mixed tumor: 1 percent of parotid tumors, 7 percent of malignant ones (TOM p658).",
        "Patients are about ten years older than those with the benign form (TOM p658).",
        "DMR types: carcinoma ex mixed, true malignant mixed, metastasizing mixed tumor (DMR p895).",
        "Slow mass that suddenly grows, with pain and facial paralysis (DMR p895).",
        "Parotid metastases: mostly melanoma and squamous carcinoma of scalp, temple and ear (TOM p659)."
    ], "When a parotid lump looks malignant, examine the scalp, temple and ear for a melanoma or squamous carcinoma (TOM p659).", [
        _sec("1. Likely Exam Questions", _PRED + """
* **Long Essay (15 Marks):** Describe malignant pleomorphic adenoma with its types, imaging and management.
* **Short Notes (5 Marks each):** (a) Carcinoma ex pleomorphic adenoma; (b) Metastatic tumors of the parotid; (c) Squamous cell carcinoma of salivary glands.
* **Brief Answers (2 Marks each):** (1) Three types; (2) Fixation; (3) Lymph follicles in the parotid; (4) Undifferentiated carcinoma; (5) Blood-borne metastases."""),
        _sec("2. Malignant Pleomorphic Adenoma: Types", """### Definition by Type *(DMR p895)*
1. **Carcinoma ex mixed tumor:** from the epithelial part of a pre-existing benign mixed tumor.
2. **True malignant mixed tumor:** from both epithelial and mesenchymal parts.
3. **Metastasizing mixed tumor:** looks benign but behaves as malignant.

TOM: it is uncertain whether these are old benign tumors that changed or were malignant from the start *(TOM p658)*."""),
        _sec("3. Malignant Pleomorphic Adenoma: Features", """### Clinical *(TOM p658, DMR p895)*
* **1 percent** of parotid tumors, **7 percent** of malignant tumors.
* 2nd to 9th decades, mostly **5th and 6th**; about **ten years older** than benign cases.
* **Pain** more often than in the benign form; larger; **fixed** to deep structures and to skin or mucosa.
* DMR: slow mass with sudden rapid growth, pain and facial paralysis; early metastasis; poor prognosis.

### Imaging
CT and MRI show malignant change *(TOM p658)*; like high grade mucoepidermoid carcinoma, and MRI defines it better than CT *(DMR p895)*.

### Histology and Management *(TOM p658)*
* Malignant component with nuclear hyperchromatism, pleomorphism, increased or abnormal mitosis and destruction of normal tissue.
* **Excision with local node dissection.** High recurrence and high rate of node involvement."""),
        _sec("4. Epidermoid and Undifferentiated Carcinoma", """### Two Uncommon Carcinomas *(TOM p659)*
* **Epidermoid (squamous cell) carcinoma:** probably ductal, since ducts readily undergo squamous metaplasia. Uncommon, mostly major glands. Infiltrates, metastasizes early, recurs readily. **Surgery with radiotherapy** is better than either alone (wording extra).
* **Undifferentiated carcinoma:** round or spindle, poorly differentiated cells; infiltrates and spreads to cervical nodes."""),
        _sec("5. Metastatic Tumors", """### To the Parotid *(TOM p659, DMR p896)*
* The parotid holds **20 to 30 lymph follicles**.
* Primary: **temple, scalp, ear**; sometimes face, neck and palate. Mostly **melanoma** and **squamous cell carcinoma**; DMR adds lymphoma.
* **Blood-borne** (fewer): lung, breast, kidney, gastrointestinal tract.
* **High grade tumors:** pain, paresthesia and paralysis. Imaging as high grade mucoepidermoid carcinoma."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Old lump, new growth, pain, palsy** *(DMR p895)*.
* **Look at the scalp** *(TOM p659)*.

**Must-draw:** Head from the side with scalp, temple and ear draining to parotid nodes, and the three types of malignant mixed tumor. """ + _VIEW),
    ], [
        _cmp("Benign versus Malignant Pleomorphic Adenoma (TOM p650-658)", "Feature|Benign|Malignant", "Age|4th to 6th decades|About ten years older", "Pain|Absent|Frequent", "Fixation|None|To skin and deep tissue", "Size|Smaller|Larger", "Facial nerve|Intact|May be paralysed", "Treatment|Excision with the lobe|Excision with node dissection"),
    ], "Side view of the head with arrows from scalp, temple and ear to the parotid nodes, and three boxes for the malignant mixed tumor types.", [
        "Share of malignant pleomorphic adenoma among parotid tumors?|1 percent [TOM p658]",
        "Its share among malignant tumors?|7 percent [TOM p658]",
        "How much older are the patients?|About ten years [TOM p658]",
        "Three types in DMR?|Carcinoma ex mixed tumor, true malignant mixed tumor and metastasizing mixed tumor [DMR p895]",
        "Which type looks benign under the microscope?|Metastasizing mixed tumor [DMR p895]",
        "Typical history?|Slow mass that suddenly grows fast with pain and facial paralysis [DMR p895]",
        "Treatment?|Excision with local node dissection [TOM p658]",
        "Origin of salivary squamous carcinoma?|Ductal, by squamous metaplasia [TOM p659]",
        "Best treatment of epidermoid carcinoma?|Surgery and radiotherapy together [TOM p659]",
        "How many lymph follicles are in the parotid?|20 to 30 [TOM p659]",
        "Commonest metastases to the parotid?|Melanoma and squamous cell carcinoma [TOM p659]",
        "From which skin areas?|Temple, scalp and ear [TOM p659]",
        "Blood-borne sources?|Lung, breast, kidney and gastrointestinal tract [DMR p896]"]),

    _topic("necrotizing_sialometaplasia", "Necrotizing Sialometaplasia and Minor Salivary Gland Tumors", _LONG, [
        "Self-healing inflammatory lesion that looks like cancer (TOM p659).",
        "Cause: ischemia of minor glands from trauma, surgery or dentures (TOM p659).",
        "Palate, males, 4th and 5th decades; deep crater 1 to 3 cm, little pain (TOM p659).",
        "Heals in six to twelve weeks without treatment (TOM p659).",
        "Minor gland tumors: posterior hard palate, women; often malignant (TOM p659-660, DMR p893)."
    ], "Big ugly palatal ulcer, almost no pain, recent injection or loose denture: biopsy it, but do not resect it. It heals in 6 to 12 weeks (TOM p659; the injection is extra).", [
        _sec("1. Likely Exam Questions & Definition", _PRED + """
* **Long Essay (15 Marks):** Describe necrotizing sialometaplasia with differential diagnosis of palatal ulcers.
* **Short Notes (5 Marks each):** (a) Necrotizing sialometaplasia; (b) Minor salivary gland tumors; (c) Palatal ulcers.
* **Brief Answers (2 Marks each):** (1) Cause; (2) Histology; (3) Healing time; (4) Saucer-like depression; (5) Commonest site of minor gland tumors.

### Say It Word for Word
* **Definition:** "It is a non-neoplastic inflammatory self-healing reaction of salivary gland tissues, which both clinically and histologically mimics a salivary gland malignancy." *(TOM p659)*"""),
        _sec("2. Etiology", """### Causes *(TOM p659)*
* **Local ischemia:** physical, chemical, infective, or local vasculitis.
* **Trauma:** denture wearing, recent surgery.
* **Others:** smoking, alcohol, upper respiratory tract infection."""),
        _sec("3. Clinical Features", """### Features *(TOM p659)*
* **Males**, 4th and 5th decades. **Palate** mostly; also lip, retromolar pad.
* **Onset:** mild swelling without ulcer at first.
* **Symptoms:** painless or slight pain; numb or "loose" palate; pieces of tissue may fall out; pain referred to ear or pharynx.
* **Signs:** large ulcer or ulcerated nodule, on one or both sides; well demarcated with inflamed edge, sometimes indurated; exudate and necrotic debris on top; margins clean and sharp, with granulation tissue.
* **Size:** deep, crater-like, non-draining, **1 to 3 cm**."""),
        _sec("4. Diagnosis and Management", """### Biopsy *(TOM p659)*
**Acinar necrosis** and **squamous metaplasia of the ducts**.

### Differential Diagnosis *(TOM p659)*
| Lesion | How it differs |
| :--- | :--- |
| **Traumatic ulcer** | Short duration, history |
| **Aphthous ulcer** | Painful, heals in 2 to 3 weeks |
| **Squamous cell carcinoma** | Rare on the palate, older age, biopsy |
| **Syphilis** | Painless indurated edema, painless nodes, serology |
| **Non-Hodgkin's lymphoma** | Biopsy |

### Management *(TOM p659)*
Self-limiting: heals in **6 to 12 weeks** by secondary intention. Debridement and saline rinses may help. A mistaken diagnosis of cancer leads to unnecessary surgery."""),
        _sec("5. Minor Salivary Gland Tumors", """### Features *(TOM p659-660)*
* Early: nodular or dome-shaped, smooth; mucosa normal or glossy from tension. After trauma, a persistent ulcer that becomes necrotic.
* **Site:** posterior hard palate; then upper lip, buccal mucosa, retromolar region, tongue, floor of the mouth.
* **Women.** Benign at **30 to 39**, malignant at **40 to 49** years.
* **Mucoepidermoid carcinoma and adenocarcinoma** are common types; **lung** is the common distant site.

### Imaging *(TOM p660)*
* **Benign:** well-defined **saucer-like depression** of bone.
* **Malignant:** invades bone: **ragged radiolucent defect**.
* **Sialogram** (as printed under this heading): underfilling, **ball in hand**, contrast held in the displaced ducts on emptying."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Crater without pain that heals alone** *(TOM p659)*.
* **Saucer: benign. Ragged: malignant** *(TOM p660)*.

**Must-draw:** Palate with a crater ulcer beside the midline, and bone under a benign and a malignant palatal tumor. """ + _VIEW),
    ], [
        _cmp("Necrotizing Sialometaplasia versus Palatal Carcinoma (TOM p659-660)", "Feature|Necrotizing sialometaplasia|Carcinoma", "Start|Sudden after ischemia|Slow (extra)", "Pain|Slight|Later (extra)", "Course|Heals in 6 to 12 weeks|Grows", "Biopsy|Acinar necrosis, duct metaplasia|Malignant cells", "Bone|Not stated|Ragged destruction"),
    ], "Palate with a crater-like ulcer beside the midline, and two bone sections: saucer-like depression and ragged defect.", [
        "Define necrotizing sialometaplasia.|Non-neoplastic, self-healing inflammatory reaction of salivary tissue that mimics malignancy [TOM p659]",
        "Basic cause?|Ischemia of the minor salivary glands [TOM p659]",
        "Commonest site?|Palate [TOM p659]",
        "Which sex and age?|Males in the 4th and 5th decades [TOM p659]",
        "Size of the ulcer?|1 to 3 cm, deep and crater-like [TOM p659]",
        "Strange symptom patients report?|Numbness or looseness of the palate, or tissue falling out [TOM p659]",
        "Histology?|Acinar necrosis and squamous metaplasia of ducts [TOM p659]",
        "Healing time?|Six to twelve weeks [TOM p659]",
        "Treatment?|None; debridement and saline rinses may help [TOM p659]",
        "Commonest site of minor gland tumors?|Posterior hard palate [TOM p659]",
        "Age for benign and malignant minor gland tumors?|30 to 39 and 40 to 49 years [TOM p660]",
        "Common distant metastasis?|Lung [TOM p660]",
        "Bone change under a benign palatal tumor?|Saucer-like depression [TOM p660]",
        "Bone change under a malignant one?|Ragged radiolucent defect [TOM p660]"]),
]
