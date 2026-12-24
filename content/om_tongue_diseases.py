# -*- coding: utf-8 -*-
"""
Oral Medicine and Radiology Pro - Part A: Oral Medicine
TOM Reference Chapter 19: Diseases of Tongue (PDF pages 525-546)

Essay topics:
1. Development and Surface Anatomy of the Tongue; Papillae
2. Muscles, Vessels, Nerves and Lymphatics
3. Functions and Specialized Examination
4. Classification of Tongue Disorders
5. Aglossia, Microglossia and Macroglossia
6. Ankyloglossia, Cleft Tongue and Ankyloglossum Superius Syndrome
7. Lingual Thyroid Nodule and Thyroglossal Duct Cyst
8. Lingual Varices, Movement Variations, Thrusting, Lymphoid Aggregate and Lingual Cyst
9. Fissured Tongue
10. Median Rhomboid Glossitis
11. Benign Migratory Glossitis
12. Hairy Tongue
13. Crenated Tongue, Foliate Papillitis and Smoker's Tongue
14. Depapillation: Local Causes
15. Depapillation: Systemic Causes
16. Glossodynia
17. Dyskinesia of the Tongue
18. Paralysis, Dysphagia and Taste Disorders
19. Leukoplakia of the Tongue
20. Carcinoma and Pigmentation of the Tongue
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


_CAT = "Oral Medicine: Tongue, Lip and TMJ"
_PRED = "### Likely Questions (Predicted - No Past University Papers Available)"
_BOOK = "### Likely Questions (The Textbook's Own Questions, p546, Marked TB; Others Predicted)"
_VIEW = "View the vector diagram in the **Diagrams & Spotters** tab."

CHAPTERS = [
    {
        "id": "om_m19_development_anatomy",
        "title": "Development, Surface Anatomy and Papillae of the Tongue",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "9 min read",
        "key_points": [
            "The tongue comes from the first, second and third branchial arches and the occipital myotomes (TOM p525).",
            "Anterior two-thirds: tuberculum impar plus two lateral lingual swellings; posterior third: the copula (TOM p526).",
            "Sulcus terminalis is an inverted V with the foramen cecum at its apex (TOM p526).",
            "Circumvallate papillae number 8 to 12 and are the largest; filiform are the smallest and most numerous (TOM p526).",
            "Taste buds are most numerous on the sides of the circumvallate papillae (TOM p526)."
        ],
        "clinical_pearl": "Most midline lesions of the dorsum are explained by development: the foramen cecum marks where the thyroid started and where the tuberculum impar was buried (TOM p525, p532, p535).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Terms",
                "content": _PRED + """
* **Long Essay (15 Marks):** Describe the development and surface anatomy of the tongue. Add a note on the lingual papillae.
* **Short Notes (5 Marks each):** (a) Development of the tongue; (b) Lingual papillae; (c) Sulcus terminalis and foramen cecum; (d) Ventral surface of the tongue.
* **Brief Answers (2 Marks each):** (1) Tuberculum impar; (2) Copula; (3) Lingual tonsil; (4) Plica fimbriata; (5) Papillae simplices.

### Terms *(TOM p525-526)*
* **Lingua** is Latin and **glossa** Greek for tongue.
* Partly **oral** (anterior two-thirds) and partly **pharyngeal** (posterior one-third); a movable **body** and an attached **base**.
* A muscular organ in the floor of the mouth, associated with **deglutition, taste and speech**. It has a base, body and tip, and dorsal and ventral surfaces. The dorsal surface has oral and pharyngeal parts; the ventral surface is confined to the oral cavity."""
            },
            {
                "title": "2. Embryology",
                "content": """### Steps of Development *(TOM p525-526)*
| Structure | What it is | What it forms |
| :--- | :--- | :--- |
| **Origin** | Ventral wall of the primitive oropharynx | First, second and third branchial arches and occipital myotomes |
| **Tuberculum impar** | Three centrally placed elevations on the ventromedial portion; elevations of the 1st arch arise on each side and merge | Part of the anterior two-thirds |
| **Foramen cecum** | Blind pit marking a transient elevation on the caudal border of the tuberculum impar | Apex of the sulcus terminalis |
| **Lateral lingual swellings** | Paired mesenchymal thickenings on the internal aspect of the 1st arch, in the **4th week** | Merge, overgrow the tuberculum impar and form the oral part |
| **Copula** | Central mound from fusion of the **3rd branchial arches** | With endodermal mucosa of the 2nd to 4th arches, the posterior third |
| **Sulcus terminalis** | V-shaped groove | Site of union of base and body |
| **Occipital myotomes** | Migrate anteriorly in the **5th to 7th week** | Muscle of the tongue |

* Papillae differentiate in the dorsal mucosa of the body at a later stage.
* **Nerves:** the 9th and 12th are carried along with the migrating mass, which picks up the 7th and 5th as it approaches the oral cavity."""
            },
            {
                "title": "3. Surface Landmarks",
                "content": """### Landmark and Significance *(TOM p526)*
| Landmark | What it is | Why it matters |
| :--- | :--- | :--- |
| **Sulcus terminalis** | Inverted V-shaped sulcus | Divides oral from pharyngeal part |
| **Foramen cecum** | Depression at the apex of the sulcus | Lingual thyroid and median rhomboid glossitis lie near it |
| **Anterior part** | Thin mucosa, reduced lamina propria, closely attached to muscle; pink | Papillae give the characteristic roughness; halved by the median lingual sulcus |
| **Posterior part (base)** | Behind the palatoglossal arch | No papillae |
| **Lingual tonsil** | Lymphoid tissue under a slightly corrugated surface | Site of reactive lymphoid aggregates (p533) |
| **Root** | Attached to the epiglottis by the medial **glossoepiglottic fold** and lateral **pharyngoepiglottic (glossopharyngeal) folds** | Attached to the hyoid below and the mandible above |
| **Ventral surface** | Smooth, purplish, no papillae | Lingual veins show as bluish streaks |
| **Lingual frenulum** | Sickle-shaped fold to the floor of the mouth | Caruncles of the submandibular ducts lie on either side of it |
| **Plica fimbriata** | Fringed fold lateral to the vein | Normal; not to be taken for a lesion (extra: last remark is not in the source) |"""
            },
            {
                "title": "4. Papillae and Taste Buds",
                "content": """### The Papillae *(TOM p526)*
| Papilla | Number and size | Form and site |
| :--- | :--- | :--- |
| **Circumvallate** | 8 to 12; 1 to 3 mm; **largest** | Row parallel and close to the sulcus terminalis; flattened with a circular depression; moat-like trough |
| **Fungiform** | About 100/cm2 at the tip, 50/cm2 in the middle | Round, mushroom-shaped, bright red; mostly anterior; carry taste buds |
| **Filiform** | About 500/cm2; **smallest, most numerous** | Conical, whitish from marked keratinization; rows parallel to the sulcus terminalis, transverse at the tip; densest at the center of the dorsum |
| **Foliate** | Vertical mucosal folds | Margins, just anterior to the palatoglossal arch |
| **Papillae simplices** | Connective tissue papillae, like those of the dermis | Beneath the whole surface, including the mucosal papillae |

### Taste Buds *(TOM p526)*
Peripheral gustatory organs of modified epithelial cells. Most numerous on the sides of the circumvallate papillae, fewer on the walls surrounding the foliate papillae. More numerous in infants than adults; they atrophy with age."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Body from the first arch, base from the third** *(TOM p525-526)*.
* **Largest is circumvallate, smallest is filiform** *(TOM p526)*.

**Must-draw:** Dorsum of the tongue with sulcus terminalis, foramen cecum, papillae and lingual tonsil; beside it the swellings that form the parts. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Anterior versus Posterior Part of the Tongue (TOM p525-527)", "Feature|Anterior two-thirds|Posterior one-third",
                 "Origin|Tuberculum impar and lateral lingual swellings|Copula, third arches",
                 "Surface|Papillae, rough, pink|No papillae; lingual tonsil",
                 "General sensation|Lingual nerve|Glossopharyngeal nerve",
                 "Taste|Chorda tympani|Glossopharyngeal nerve"),
            _cmp("Filiform versus Fungiform Papillae (TOM p526)", "Feature|Filiform|Fungiform",
                 "Shape|Conical, broad base|Round, mushroom",
                 "Color|Whitish, keratinized|Bright red",
                 "Number|About 500/cm2|100/cm2 at the tip, 50/cm2 in the middle"),
        ],
        "must_draw": "Dorsal view of the tongue: median sulcus, filiform and fungiform papillae, row of circumvallate papillae, foliate papillae, foramen cecum, sulcus terminalis, lingual tonsil and epiglottis; small inset of tuberculum impar, lateral swellings and copula.",
        "viva_questions": _vq(
            "Which branchial arches form the tongue?|First, second and third, with the occipital myotomes [TOM p525]",
            "What forms the anterior two-thirds?|Fusion of the tuberculum impar and two lateral lingual swellings [TOM p526]",
            "What is the copula?|A central mound formed by fusion of the 3rd branchial arches [TOM p526]",
            "When do the lateral lingual swellings appear?|During the 4th week [TOM p525]",
            "When do the occipital myotomes migrate?|Fifth to seventh week [TOM p526]",
            "What is the foramen cecum?|A depression at the apex of the sulcus terminalis [TOM p526]",
            "Which nerves are carried with the migrating tongue mass?|Ninth and twelfth [TOM p526]",
            "How many circumvallate papillae are there?|8 to 12 [TOM p526]",
            "Which papillae are the smallest and most numerous?|Filiform [TOM p526]",
            "Why are filiform papillae whitish?|Marked keratinization [TOM p526]",
            "Where are taste buds most numerous?|On the sides of the circumvallate papillae [TOM p526]",
            "Where are foliate papillae?|At the margins, just anterior to the palatoglossal arch [TOM p526]",
            "What is the lingual tonsil?|Lymphoid tissue under the corrugated surface of the posterior tongue [TOM p526]",
            "Which duct opens beside the lingual frenulum?|The submandibular duct [TOM p526]"
        )
    },
    {
        "id": "om_m19_muscles_supply",
        "title": "Muscles, Blood Supply, Nerves and Lymphatics of the Tongue",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "8 min read",
        "key_points": [
            "Extrinsic: genioglossus, hyoglossus, styloglossus, palatoglossus (TOM p526).",
            "Intrinsic: superior and inferior longitudinal, transverse and vertical (TOM p527).",
            "The hypoglossal nerve supplies every tongue muscle except the palatoglossus (TOM p527).",
            "The lingual artery, from the external carotid, is the main vessel (TOM p527).",
            "Tip drains to the submental nodes, posterior third bilaterally to the jugulo-omohyoid nodes (TOM p527)."
        ],
        "clinical_pearl": "The palatoglossus is the odd one out: it belongs to the palate and is supplied by the pharyngeal plexus (TOM p527).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": _PRED + """
* **Long Essay (15 Marks):** Describe the muscles, blood supply, nerve supply and lymphatic drainage of the tongue.
* **Short Notes (5 Marks each):** (a) Extrinsic muscles; (b) Intrinsic muscles; (c) Nerve supply; (d) Lymphatic drainage and its importance in carcinoma.
* **Brief Answers (2 Marks each):** (1) Action of genioglossus; (2) Nerve of palatoglossus; (3) Deep lingual vein; (4) Taste from the anterior two-thirds; (5) Drainage of the tip."""
            },
            {
                "title": "2. Muscles",
                "content": """### Extrinsic Muscles *(TOM p526)*
| Muscle | Origin | Insertion | Action |
| :--- | :--- | :--- | :--- |
| **Genioglossus** (largest) | Upper mental spine | Fan-like, from tip to root | Draws the tongue forward; both together flatten it and make it concave from side to side |
| **Hyoglossus** | Hyoid bone; flat and quadrilateral | Joins styloglossus fibers, enters lateral to genioglossus | Depresses the tongue |
| **Styloglossus** | Styloid process | Side of the tongue, joining hyoglossus fibers | Draws the tongue upward and backward |
| **Palatoglossus** | Palate | Through the palatoglossal arch to the side and dorsum | Action not stated in the source |

### Intrinsic Muscles *(TOM p527)*
They form the greater part of the organ.

| Muscle | Course | Action |
| :--- | :--- | :--- |
| **Superior longitudinal** | From submucous fibrous layer near the epiglottis and median septum, forward to the edges | Shortens; dorsum **concave**, tip and sides turned up |
| **Inferior longitudinal** | Narrow band between genioglossus and hyoglossus, root to apex; some fibers to the hyoid body; blends with styloglossus | Shortens; dorsum **convex**, tip pulled down |
| **Transverse** | Median septum to the lateral submucous tissue | **Narrow and elongated** |
| **Vertical** | Dorsal to ventral surface, mainly near the lateral borders of the anterior part | **Broad and flattened** |"""
            },
            {
                "title": "3. Blood Supply",
                "content": """### Arteries *(TOM p527)*
* **Lingual artery**, branch of the external carotid: main supply. It gives a branch to the hyoid area before reaching the posterior edge of the hyoglossus.
* **Dorsal lingual artery:** arises under the hyoglossus, runs steeply up to the base and posterior dorsum.
* **Ascending pharyngeal** and **tonsillar** arteries: also supply the root.
* **Sublingual artery:** given off at the lower border of the anterior part of the hyoglossus, to the region medial to the sublingual gland.

### Veins *(TOM p527)*
* **Deep lingual vein:** largest and principal; begins near the tip and runs back close to the ventral mucosa.
* **Vena comitans of the hypoglossal nerve:** formed with the sublingual vein; drains to the facial or internal jugular vein.
* **Dorsal lingual vein:** from the dorsum and sides (the book prints "drains into"); joins the sublingual veins and enters the internal jugular near the hyoid.
* The source prints "hypoglossal muscle" where the hyoglossus is meant; recorded as printed."""
            },
            {
                "title": "4. Nerves and Lymphatics",
                "content": """### Nerve Supply *(TOM p527)*
| Function | Anterior two-thirds | Posterior one-third |
| :--- | :--- | :--- |
| **General sensation** | Lingual branch of the mandibular nerve | Glossopharyngeal nerve |
| **Taste** | Chorda tympani of the facial nerve | Glossopharyngeal nerve |

* **Most posterior part:** vagus, through the internal laryngeal nerve.
* **Motor:** hypoglossal nerve to all muscles **except the palatoglossus** (pharyngeal plexus).

### Lymphatic Drainage *(TOM p527)*
| Area | Nodes |
| :--- | :--- |
| **Tip** | Submental, bilaterally |
| **Rest of the anterior two-thirds** | Submandibular, unilaterally; a few central vessels drain laterally to the same nodes |
| **Lateral margins (some vessels)** | Jugulodigastric |
| **Posterior one-third** | Jugulo-omohyoid, bilaterally; most lymph of the tongue drains here |

**In-book difference:** for carcinoma of the posterior third the book names the **jugulodigastric** group of the upper deep cervical nodes on both sides *(TOM p544)*."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Transverse makes it long, vertical makes it flat** *(TOM p527)*.
* **Posterior third drains to both sides** *(TOM p527)*.

**Must-draw:** Side view of the four extrinsic muscles, and a tongue map of nerves and lymph nodes. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Superior versus Inferior Longitudinal Muscle (TOM p527)", "Feature|Superior|Inferior",
                 "Position|Under the dorsal mucosa|Near the inferior surface",
                 "Dorsum becomes|Concave|Convex",
                 "Tip moves|Upward|Downward"),
        ],
        "must_draw": "Lateral view: genioglossus from the mental spine, hyoglossus from the hyoid, styloglossus from the styloid process and palatoglossus from the palate, each with its line of pull; dorsal map of sensation, taste and lymph nodes.",
        "viva_questions": _vq(
            "Name the extrinsic muscles.|Genioglossus, hyoglossus, styloglossus and palatoglossus [TOM p526]",
            "Which is the largest extrinsic muscle?|Genioglossus [TOM p526]",
            "Origin of genioglossus?|Upper mental spine [TOM p526]",
            "Action of hyoglossus?|Depresses the tongue [TOM p526]",
            "Action of styloglossus?|Draws the tongue upward and backward [TOM p526]",
            "Which muscle makes the dorsum convex?|Inferior longitudinal [TOM p527]",
            "Which muscle makes the tongue broad and flat?|Vertical muscle [TOM p527]",
            "Which muscle is not supplied by the hypoglossal nerve?|Palatoglossus; pharyngeal plexus [TOM p527]",
            "Main artery of the tongue?|Lingual artery, a branch of the external carotid [TOM p527]",
            "Principal vein of the tongue?|Deep lingual vein [TOM p527]",
            "General sensation of the anterior two-thirds?|Lingual branch of the mandibular nerve [TOM p527]",
            "Taste from the anterior two-thirds?|Chorda tympani of the facial nerve [TOM p527]",
            "Nerve of the most posterior part?|Vagus, through the internal laryngeal nerve [TOM p527]",
            "Where does the tip drain?|Bilaterally to the submental nodes [TOM p527]"
        )
    },
    {
        "id": "om_m19_functions_examination",
        "title": "Functions and Specialized Examination of the Tongue",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "7 min read",
        "key_points": [
            "Main functions: speech, mastication, deglutition, taste, cleansing and defense (TOM p527-528).",
            "Tip: sweet; margins: sour; base: bitter; salty: widespread, greatest at the tip (TOM p527).",
            "Lingual serous glands secrete salivary lipase (TOM p527).",
            "Taste testing divides the tongue into four quadrants (TOM p528).",
            "Isotope scanning finds specialized tissue such as thyroid (TOM p528)."
        ],
        "clinical_pearl": "Test each of the four quadrants separately: it separates right from left and 5th from 9th nerve function (TOM p528).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": _PRED + """
* **Long Essay (15 Marks):** Enumerate the functions of the tongue and describe the special methods of examining it.
* **Short Notes (5 Marks each):** (a) Functions of the tongue; (b) Role in deglutition; (c) Taste testing; (d) Imaging of the tongue.
* **Brief Answers (2 Marks each):** (1) Taste map; (2) Cineradiography; (3) Real time ultrasound; (4) Isotopic scanning; (5) Salivary lipase."""
            },
            {
                "title": "2. Functions",
                "content": """### Functions and How They Work *(TOM p527-528)*
| Function | How |
| :--- | :--- |
| **Speech** | Interrupts the air passage to produce consonants (c, d, j, i, n, t, z, l, g); small changes in position or shape disturb speech |
| **Mastication** | Crushes food against the hard palate, pushes it onto the occluding surfaces, mixes saliva; sensory endings select food ready to swallow |
| **Digestion** | Slight: salivary lipase of the serous lingual glands |
| **Taste** | Special sense through the taste buds |
| **Barrier** | Protects deeper tissue from mechanical damage; stops organisms and toxins |
| **Jaw development** | Muscular pressure shapes the mandibular arch |
| **Thermal regulation** | More pronounced in dogs |
| **Secretion** | Salivary glands keep the mucosa moist |
| **Defense** | Secretory immunoglobulin system |
| **Oral hygiene** | Reaches all parts and removes debris |
| **Sucking** | Bottle feeding and breastfeeding |
| **General sensitivity** | Heat, cold, pressure and chemical discrimination, through simple and organized endings |
| **Symbolic** | No anatomic or physiologic basis: "speaking with a forked tongue", "speaking in different tongue"; may influence how a patient perceives a lingual abnormality |

### Taste Map *(TOM p527)*
* **Tip:** sweet. **Lateral margins:** sour. **Base:** bitter. **Salty:** more widespread, greatest at the tip."""
            },
            {
                "title": "3. Deglutition Step by Step",
                "content": """### Sequence *(TOM p527)*
1. Food is **voluntarily** collected on the dorsum and pressed lightly against the hard palate just behind the incisors.
2. The bolus is pushed backward by raising the back of the tongue.
3. Tongue and pharyngeal constrictors close the palatal vault and the epiglottis.
4. Rapid relaxation of tongue and pharyngeal muscles, with the airways still closed, creates **negative pressure** that sucks the bolus into the pharynx.
5. The bolus passes to the esophagus without regurgitation into the nose or lower airway.

**Muscles named:** mylohyoid and the pharyngeal constrictors."""
            },
            {
                "title": "4. Specialized Examination",
                "content": """### Methods and Uses *(TOM p528)*
| Method | Use |
| :--- | :--- |
| **Cineradiography** | Position and shape in motion (drinking, chewing, suckling, phonation); abnormal swallowing and phonation after congenital or surgical defects |
| **Computed tomography** | Space-occupying lesion deep in the base; atrophy after hypoglossal damage |
| **Pulse (Doppler) ultrasound** | Arterial flow; abnormal pulse wave in the lingual artery when other carotid branches are compromised |
| **Real time ultrasound** | Small probe on the ventral surface: cyst or other lesion, tongue size |
| **Isotopic scanning** | Specialized secretory tissue or thyroid that concentrates intravenous radioactive elements |
| **Electromyography** | Action potentials in contracting muscle |
| **Scanning electron microscope** | Surface topography and papillae |
| **Transmission electron microscope** | Taste buds in xerostomia and lesions of the 7th and 9th nerves |

### Taste Testing *(TOM p528)*
1. The midline and the V of the vallate papillae make **four quadrants**.
2. **Anterior two:** fungiform papillae, through the lingual branches of the 5th nerve to the chorda tympani and facial nerve.
3. **Posterior two:** vallate papillae and pharyngeal surface, through the glossopharyngeal and possibly the vagus nerve.
4. Dry or rinse the tongue between applications.
5. Apply drops with a **pipette**, not a cotton swab, with the tongue held out until the patient answers.
6. Let the patient rinse with tap water, retract the tongue and relax between tastes."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Sweet at the tip, bitter at the base** *(TOM p527)*.
* **Pipette, not swab** *(TOM p528)*.

**Must-draw:** Taste map with the four test quadrants. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Doppler versus Real Time Ultrasound of the Tongue (TOM p528)", "Feature|Pulse Doppler|Real time",
                 "Studies|Arterial blood flow|Structure of the tongue",
                 "Finds|Abnormal pulse wave in the lingual artery|Cyst, other lesion, tongue size"),
        ],
        "must_draw": "Dorsum of the tongue divided by the midline and the V of vallate papillae into four test quadrants with their nerves, and the sweet, salty, sour and bitter areas marked.",
        "viva_questions": _vq(
            "Which enzyme do lingual glands secrete?|Salivary lipase [TOM p527]",
            "Where is sweet taste best felt?|Tip of the tongue [TOM p527]",
            "Where is sour taste best felt?|Lateral margins [TOM p527]",
            "Where is bitter taste best felt?|Base of the tongue [TOM p527]",
            "Which taste is most widespread?|Salty, greatest at the tip [TOM p527]",
            "How is the bolus sucked into the pharynx?|By negative pressure from rapid relaxation of tongue and pharynx with the airways closed [TOM p527]",
            "Which muscles act in deglutition?|Mylohyoid and the pharyngeal constrictors [TOM p527]",
            "What does tongue pressure shape?|The mandibular arch [TOM p528]",
            "Which test studies the tongue in motion?|Cineradiography [TOM p528]",
            "Which scan identifies thyroid tissue in the tongue?|Isotopic scanning [TOM p528]",
            "What does electromyography record?|Action potentials in actively contracting muscle [TOM p528]",
            "How many quadrants are tested for taste?|Four [TOM p528]",
            "Why use a pipette for taste testing?|Drops are best applied with it rather than a cotton swab [TOM p528]"
        )
    },
    {
        "id": "om_m19_classification",
        "title": "Classification of Tongue Disorders",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "8 min read",
        "key_points": [
            "TOM Reference gives three classifications: Tables 19.1, 19.2 and 19.3 (TOM p529-530).",
            "Table 19.3 is the working list: congenital, local, depapillation, neurological, cyst, benign, premalignant, malignant, miscellaneous (TOM p530).",
            "Papillary changes are atrophic or hypertrophic (TOM p529).",
            "Table 19.2 separates minor from major developmental variations (TOM p529).",
            "Metastases to the tongue come from kidney, liver, stomach and lung (TOM p529)."
        ],
        "clinical_pearl": "Learn Table 19.3 for the essay: it follows the order of the chapter, so each heading leads to the next paragraph of your answer (TOM p530).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": _BOOK + """
* **Long Essay (15 Marks):** TB: Classify different tongue disorders. Write in detail about etiology, classification, clinical features, differential diagnosis and management of benign migratory glossitis.
* **Short Notes (5 Marks each):** (a) Developmental disorders of the tongue; (b) Papillary changes in the tongue; (c) TB: Causes of depapillation of the tongue; (d) Red and white lesions of the tongue.
* **Brief Answers (2 Marks each):** (1) Cysts of the tongue; (2) Benign tumors of the tongue; (3) Neurological disorders; (4) Primary sites of metastases to the tongue; (5) Minor variations."""
            },
            {
                "title": "2. Working Classification (Table 19.3)",
                "content": """### Table 19.3 *(TOM p530)*
| Group | Members |
| :--- | :--- |
| **1. Congenital and developmental** | Aglossia and microglossia, macroglossia, ankyloglossia, cleft tongue, ankyloglossum superius syndrome, lingual varices, lingual thyroid nodule, variations in tongue movement, patent thyroglossal duct cyst, tongue thrusting, lingual polyp, reactive lymphoid aggregate, lingual cyst |
| **2. Local tongue disorders** | Fissured tongue, median rhomboidal glossitis, benign migratory glossitis, hairy tongue, crenated tongue, foliate papillitis, leukokeratosis nicotina glossi |
| **3. Depapillation, local disease** | Eosinophilic granuloma, traumatic injuries, automutilation, allergic stomatitis, facial hemiatrophy, cranial arteritis, chronic candidiasis |
| **4. Depapillation, systemic disease** | Iron deficiency anemia, Plummer-Vinson syndrome, pernicious anemia, niacin deficiency, folic acid deficiency, peripheral vascular disease, dermatomyositis, diabetes, syphilis, zoster infection, tuberculosis |
| **5. Neurological disease** | Glossodynia, dyskinesia, paralysis, oropharyngeal dysphagia |
| **6. Cyst** | Anterior median lingual, bronchogenic, epidermoid and dermoid, gastric mucosal, parasitic, thyroglossal duct |
| **7. Benign tumor** | Fibroma, glomus tumor, granular cell tumor, leiomyoma, rhabdomyoma, plasmacytoma |
| **8. Premalignant lesions and conditions** | Leukoplakia, lichen planus, oral submucous fibrosis |
| **9. Malignant tumor** | Squamous cell carcinoma, malignant lymphoma, malignant melanoma, metastatic tumor, sarcoma |
| **10. Miscellaneous** | Pigmentation of tongue, phlebectasia |"""
            },
            {
                "title": "3. Classification by Cause (Table 19.1)",
                "content": """### Table 19.1 *(TOM p529)*
| Group | Members |
| :--- | :--- |
| **Developmental** | Aglossia or hypoglossia, ankyloglossia, bifid tongue, lingual polyp, macroglossia, midline fistula, teratoma, median rhomboid glossitis |
| **Infectious** | Bacterial, fungal and saprophytic, parasitic, viral |
| **Cystic** | Epidermoid, dermoid, lymphoepithelial, mucus, anterior median lingual, gastric mucosal, parasitic, bronchogenic |
| **Neoplastic, benign** | Fibroma, granular cell myoblastoma, glomus tumor, leiomyoma, rhabdomyoma, rhabdomyosarcoma, neurofibroma, keratoacanthoma, traumatic neuroma, papilloma, adenoma, hemangioma, lymphangioma |
| **Neoplastic, malignant** | Squamous cell carcinoma, adenocarcinoma, transitional cell, verrucous, mucoepidermoid and reticular cell carcinoma |
| **Metastatic from** | Kidney, liver, stomach, lung |
| **Fissured tongue** | Congenital, syphilis, amyloidosis, Melkersson-Rosenthal syndrome, Papillon-Lefevre syndrome, traumatic bite, lymphosarcoma, angiosarcoma, Kaposi's sarcoma, melanoma |
| **Red and white lesions** | Leukoplakia, erythroplakia, lichen planus, OSMF, candidiasis, psoriasis, focal epithelial hyperplasia, white sponge nevus, pemphigus, syphilitic mucus patches, verruca vulgaris |
| **Neurologic** | Dyskinesia (involuntary movements), glossodynia, trigeminal neuralgia, glossopharyngeal neuralgia, polyneuritis, neurofibromatosis, tongue thrusting, dysgeusia |
| **Papillary changes, atrophic** | Median rhomboid glossitis, geographic tongue, pernicious anemia, protein deficiency, lichen planus, OSMF, scleroderma |
| **Papillary changes, hypertrophic** | White and black hairy tongue; after antibiotic or steroid therapy; hydrogen peroxide mouthwash; immunosuppressive drugs; smoking; high fever; constipation; hyperacidity |
| **Systemic diseases manifested in the tongue** | Infections (bacterial, viral, fungal), blood, metabolic, dermatological, collagen and autoimmune disorders |

**As printed:** rhabdomyosarcoma stands in the benign list, and four malignant tumors stand under fissured tongue. Do not repeat these as facts in an answer; the positions are the book's."""
            },
            {
                "title": "4. Classification by Structure (Table 19.2)",
                "content": """### Table 19.2 *(TOM p529)*
**A. Inherited, congenital and developmental anomalies**
* **Minor:** partial ankyloglossia, variation in tongue movement, tongue thrusting, fissured tongue, patent thyroglossal duct and cyst, lingual thyroid, median rhomboidal glossitis.
* **Major:** cleft, lobed, bifurcated and tetrafurcated tongue; aglossia, hypoglossia and macroglossia; hamartoma and dermoid; bald and depapillated tongue; papillomatous changes.

**B. Disorders of the lingual mucosa**
* **Changes in papillae:** geographic tongue; coated or hairy tongue; neuromuscular disorders; sleep apnea syndrome; MPDS; vascular disorders.
* **Non-keratotic lesions:** thrush; white sponge nevus; vesiculobullous and other desquamative disorders.
* **Keratotic white lesions:** lichen planus; leukoplakia.
* **Depapillation and atrophic lesions:** chronic trauma; nutritional deficiency; hematological abnormalities; medication; peripheral vascular disease; diabetes and chronic candidiasis; tertiary syphilis and interstitial glossitis.
* **Pigmentation:** ulcer and infectious disease; superficial vascular disease.

**C. Disorders affecting the body of the "mandible"** (as printed): amyloidosis; infection.

**D. Tumors of the tongue:** squamous cell carcinoma; benign."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Atrophic or hypertrophic:** every papillary change falls in one of the two *(TOM p529)*.
* **Four primaries that seed the tongue:** kidney, liver, stomach, lung *(TOM p529)*.

**Must-draw:** Tree of the ten groups of Table 19.3. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Atrophic versus Hypertrophic Papillary Changes (TOM p529)", "Feature|Atrophic|Hypertrophic",
                 "Look|Bald, smooth, red|Long, coated, hairy",
                 "Examples|Geographic tongue, median rhomboid glossitis, pernicious anemia|Black hairy tongue, after antibiotics or steroids",
                 "Other causes|Protein deficiency, scleroderma, OSMF|Smoking, fever, constipation, hyperacidity"),
        ],
        "must_draw": "Classification tree with ten branches: congenital, local, depapillation local, depapillation systemic, neurological, cyst, benign tumor, premalignant, malignant, miscellaneous, with two examples each.",
        "viva_questions": _vq(
            "How many classification tables does the book give?|Three, Tables 19.1 to 19.3 [TOM p528]",
            "Name five congenital disorders of the tongue.|Aglossia, macroglossia, ankyloglossia, cleft tongue and lingual thyroid [TOM p530]",
            "Name the local tongue disorders.|Fissured, median rhomboid, geographic, hairy and crenated tongue, foliate papillitis, leukokeratosis nicotina glossi [TOM p530]",
            "Name atrophic papillary changes.|Median rhomboid glossitis, geographic tongue, pernicious anemia, protein deficiency, lichen planus, OSMF, scleroderma [TOM p529]",
            "Name two drugs groups that give hypertrophic papillae.|Antibiotics and steroids [TOM p529]",
            "Which mouthwash causes papillary hypertrophy?|Hydrogen peroxide [TOM p529]",
            "Which organs send metastases to the tongue?|Kidney, liver, stomach and lung [TOM p529]",
            "Name the neurological disorders in Table 19.3.|Glossodynia, dyskinesia, paralysis and oropharyngeal dysphagia [TOM p530]",
            "Name the premalignant entries.|Leukoplakia, lichen planus and oral submucous fibrosis [TOM p530]",
            "Name three cysts of the tongue.|Anterior median lingual, epidermoid and gastric mucosal cyst [TOM p530]",
            "Name major developmental variations in Table 19.2.|Cleft or lobed tongue, aglossia, macroglossia, hamartoma, bald tongue and papillomatous changes [TOM p529]",
            "What stands under miscellaneous?|Pigmentation of the tongue and phlebectasia [TOM p530]"
        )
    },
    {
        "id": "om_m19_macroglossia",
        "title": "Aglossia, Microglossia and Macroglossia",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "8 min read",
        "key_points": [
            "Aglossia is complete absence; microglossia is a small rudimentary tongue (TOM p528).",
            "Macroglossia is congenital or acquired: hypertrophic, inflammatory or neoplastic (TOM p529).",
            "Relative: normal tongue in a small mouth. Apparent: poor muscular control (TOM p529).",
            "It is most prominent in infants and may improve as the hyoid descends (TOM p530).",
            "Procedure of choice: partial glossectomy (TOM p530)."
        ],
        "clinical_pearl": "Before calling a tongue large, ask whether the mouth is small (relative) or the muscles weak (apparent) (TOM p529).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": _PRED + """
* **Long Essay (15 Marks):** Define and classify macroglossia. Describe its etiology, clinical features and management.
* **Short Notes (5 Marks each):** (a) Macroglossia; (b) Aglossia and microglossia; (c) Causes of macroglossia; (d) Beckwith's hypoglycemic syndrome.
* **Brief Answers (2 Marks each):** (1) Relative macroglossia; (2) Apparent macroglossia; (3) Crenated border; (4) Indications for glossectomy; (5) Oromandibular limb hypogenesis syndrome.

### Formal Verbatim Definitions
> **Aglossia (TOM p528):** "It is the complete absence of tongue at birth."

> **Microglossia (TOM p528):** "It is the presence of small rudimentary tongue."

> **Macroglossia (TOM p528):** "Macroglossia is tongue enlargement, which leads to functional and cosmetic problems.\""""
            },
            {
                "title": "2. Aglossia and Microglossia",
                "content": """### Clinical Features *(TOM p528)*
* **Symptoms:** difficulty in eating and speaking.
* **Signs:** high arched palate; narrow constricted mandible.
* **Airway:** obstruction from negative pressure generated by deglutition and inspiration.
* **Syndromes:** oromandibular limb hypogenesis syndrome (hypodactylia, hypomelia) and Pierre Robin syndrome.

**Diagnosis:** clinical examination.

**Management:** non-surgical measures to prevent airway obstruction: positioning, nasogastric intubation, temporary endotracheal intubation."""
            },
            {
                "title": "3. Macroglossia: Classification and Etiology",
                "content": """### Classification *(TOM p529)*
1. **Congenital.**
2. **Acquired:**
   * **Hypertrophic:** muscle hypertrophy, usually in mentally retarded patients.
   * **Inflammatory:** partial or complete; syphilis, Ludwig's angina.
   * **Neoplastic:** benign and malignant tumors.
3. **Relative macroglossia:** a normal-sized tongue appears abnormally large, particularly in a small oral cavity.
4. **Apparent macroglossia:** appears large from poor muscular control, with no increase in bulk.

### Etiology *(TOM p529-530)*
| Cause | Examples |
| :--- | :--- |
| **Congenital** | Hemangioma, lymphangioma, lingual thyroid, cretinism, Down syndrome, neurofibromatosis, multiple endocrine neoplasia type 2B |
| **Inflammatory** | Tuberculosis, actinomycosis, dental infection, syphilitic gumma, Riga disease, ranula, sublingual calculus |
| **Traumatic** | Dental irritation, hematoma, postoperative edema |
| **Neoplastic, malignant** | Carcinoma, sarcoma |
| **Neoplastic, benign** | Granular cell tumor, neurofibroma, leiomyoma, lipoma |
| **Metabolic** | Myxedema, amyloidosis, lipoid proteinosis, chronic steroid therapy, acromegaly |
| **Muscular hypertrophy** | With or without generalized muscular hypertrophy or hemihypertrophy |

**Why function suffers:** normal swallowing and articulation need normal tongue bulk; articulation depends on changing the impedance of air and the resonance of the upper airway *(TOM p528-529)*."""
            },
            {
                "title": "4. Macroglossia: Clinical Features and Management",
                "content": """### Clinical Features *(TOM p530)*
* **Age:** most prominent in infants; may stay above normal in childhood and adolescence; may improve as the hyoid descends with age.
* **Symptoms:** noisy breathing, drooling, difficulty in eating, speech, feeding and airway problems; recurrent upper respiratory infection because the protruded tongue dries the mucosa.
* **Signs:** displaced teeth and malocclusion from muscle strength and pressure.
* **Crenated lateral border:** scallops whose tips fit the interproximal spaces.
* **Beckwith's hypoglycemic syndrome:** neonatal hypoglycemia, mild microcephaly, umbilical hernia, fetal visceromegaly, postnatal somatic gigantism.

**Diagnosis:** clinical, by the large size.

### Management *(TOM p530)*
1. **Remove the primary cause.**
2. **Orofacial therapy:** palatal device to stimulate muscular tone and proper tongue position.
3. **Surgery,** needed in the majority. **Indications:** airway obstruction, speech difficulty, dysphagia, cosmetics. **Procedure of choice: partial glossectomy.**
4. **Orthodontic treatment** of arch deformity and malocclusion.
5. **Speech therapy** for defective articulation."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Big tongue, low sugar, umbilical hernia:** Beckwith's syndrome *(TOM p530)*.
* **Danger in both extremes is the airway** *(TOM p528, p530)*.

**Must-draw:** Normal, true, relative and apparent macroglossia side by side, with the crenated border. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("True, Relative and Apparent Macroglossia (TOM p529)", "Feature|True|Relative|Apparent",
                 "Tongue bulk|Increased|Normal|Normal",
                 "Reason|Congenital or acquired disease|Small oral cavity|Poor muscular control"),
            _cmp("Microglossia versus Macroglossia (TOM p528-530)", "Feature|Microglossia|Macroglossia",
                 "Jaw|Narrow constricted mandible|Displaced teeth, malocclusion",
                 "Syndrome|Oromandibular limb hypogenesis, Pierre Robin|Beckwith's hypoglycemic, Down",
                 "Treatment|Positioning, intubation|Partial glossectomy"),
        ],
        "must_draw": "Four small coronal mouths: normal tongue; true macroglossia overlapping the teeth with a crenated border; normal tongue in a small arch; flat low-tone tongue.",
        "viva_questions": _vq(
            "Define aglossia.|Complete absence of the tongue at birth [TOM p528]",
            "Define microglossia.|Presence of a small rudimentary tongue [TOM p528]",
            "What happens to the palate and mandible in microglossia?|High arched palate and narrow constricted mandible [TOM p528]",
            "Name two syndromes with microglossia.|Oromandibular limb hypogenesis and Pierre Robin syndrome [TOM p528]",
            "What is relative macroglossia?|A normal-sized tongue that looks large in a small oral cavity [TOM p529]",
            "What is apparent macroglossia?|Tongue looks large from poor muscular control without increased bulk [TOM p529]",
            "Name congenital causes of macroglossia.|Hemangioma, lymphangioma, lingual thyroid, cretinism, Down syndrome [TOM p529-530]",
            "Name metabolic causes.|Myxedema, amyloidosis, lipoid proteinosis, steroid therapy, acromegaly [TOM p530]",
            "Why may macroglossia improve with age?|The hyoid descends [TOM p530]",
            "Why are respiratory infections recurrent?|The protruded tongue lets the mucosa dry [TOM p530]",
            "What are the features of Beckwith's syndrome?|Neonatal hypoglycemia, mild microcephaly, umbilical hernia, visceromegaly and gigantism [TOM p530]",
            "Procedure of choice for macroglossia?|Partial glossectomy [TOM p530]",
            "Indications for surgery?|Airway obstruction, speech difficulty, dysphagia and cosmetics [TOM p530]"
        )
    },
    {
        "id": "om_m19_ankyloglossia_cleft",
        "title": "Ankyloglossia, Cleft Tongue and Ankyloglossum Superius Syndrome",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "7 min read",
        "key_points": [
            "Ankyloglossia is tongue-tie: a short or anteriorly placed lingual frenulum (TOM p530).",
            "Complete: tongue fused to the floor of the mouth. Partial: short frenum (TOM p531).",
            "A V-shaped notch appears at the tip when the tongue is put out (TOM p531).",
            "Cleft (bifid) tongue: the two lateral lingual swellings fail to merge (TOM p531).",
            "Ankyloglossum superius: tongue attached to the hard palate, with limb malformation (TOM p532)."
        ],
        "clinical_pearl": "Do not snip a newborn's frenum casually: it can bleed, and a tongue made too mobile may be swallowed and cause asphyxia (TOM p531).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": _BOOK + """
* **Long Essay (15 Marks):** Describe the developmental anomalies of tongue attachment and fusion with their management.
* **Short Notes (5 Marks each):** (a) TB: Ankyloglossia; (b) Cleft tongue; (c) Ankyloglossum superius syndrome; (d) Complications of frenectomy.
* **Brief Answers (2 Marks each):** (1) V-shaped notch; (2) Indications for frenectomy; (3) Syndromes with tongue-tie; (4) Bifid tongue; (5) Sounds affected.

### Formal Verbatim Definitions
> **Ankyloglossia (TOM p530):** "It is a condition in which the lingual frenulum is either too short or anteriorly placed limiting the mobility of the tongue."

> **Cleft tongue (TOM p531):** "It is the condition in which there is cleavage of the tongue due to lack of fusion of the lateral halves."

> **Ankyloglossum superius syndrome (TOM p532):** "It is characterized by the attachment of the tongue to the hard palate and by limb malformation.\""""
            },
            {
                "title": "2. Ankyloglossia: Cause and Clinical Features",
                "content": """### Cause *(TOM p530-531)*
Incomplete degeneration of cells while the body of the tongue is freed, so the tip stays tied to the floor of the mouth. Traumatic or congenital. Partial cases over several generations suggest a genetic basis for the attachment of the **genioglossus**.

### Types *(TOM p531)*
* **Complete:** fusion of tongue and floor of the mouth.
* **Partial:** short lingual frenum.

### Clinical Features *(TOM p531)*
| Problem | Detail |
| :--- | :--- |
| **Movement** | Restricted |
| **Feeding** | Poor sucking and nursing in extreme cases; cannot chew some food |
| **Speech** | Lisping; difficulty with t, d, n, l, as, ta, te, time |
| **Biting** | Recurrent in some cases |
| **V-shaped notch** | At the tip when the patient tries to stick the tongue out |
| **Occlusion** | Anterior open bite; midline mandibular diastema |
| **Hygiene** | Cannot clean the teeth or lick the lips |
| **Periodontal** | Problems from high frenum attachment |

**Syndromes:** ankyloglossum superius, Rainbow, Fraser's and orofacial digital syndromes. **Diagnosis:** clinical."""
            },
            {
                "title": "3. Ankyloglossia: Management",
                "content": """### Counseling *(TOM p531)*
Physician education, parental education and reassurance.

### Indications for Frenectomy *(TOM p531)*
1. Complete fusion of the tongue.
2. Nursing and feeding become a problem.
3. Child of **2 to 4 years** with poor speech development and anxious parents who want treatment.
4. Recurrence after snipping.

### Complications *(TOM p531)*
* **Newborn, injudicious cut:** hemorrhage; tongue too mobile, swallowed, **asphyxia**.
* **Later:** infection at the base of the tongue with a large ulcer and spreading stomatitis."""
            },
            {
                "title": "4. Cleft Tongue and Ankyloglossum Superius",
                "content": """### Cleft (Bifid) Tongue *(TOM p531-532)*
* **Pathogenesis:** the two lateral lingual swellings fail to merge; mesenchymal proliferation does not obliterate the groove and the masses move apart as they grow.
* **Incidence:** complete cleft is rare.
* **Appearance:** partial cleft is a deep groove in the midline of the dorsum.
* **Symptoms:** debris and organisms collect in the base and irritate.
* **Syndrome:** orofacial-digital syndrome, with thick fibrous bands in the lower anterior mucobuccal fold that eliminate the sulcus, and clefting of a hypoplastic mandibular alveolar process.
* **Management:** regular cleaning of the tongue.

### Ankyloglossum Superius Syndrome *(TOM p532)*
* **Cause:** genetic and intrauterine environmental factors; very rare.
* **Associated:** jejunal and ileal atresias.
* **Features:** difficulty in speech, mastication and swallowing.
* **Treatment:** surgical separation of the tongue from the palate."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Tied down or tied up:** ankyloglossia ties to the floor, ankyloglossum superius to the palate *(TOM p530, p532)*.
* **Too free is also a danger** *(TOM p531)*.

**Must-draw:** Raised tongue with a short frenum and V-notch, bifid tongue, and tongue fixed to the palate. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Ankyloglossia versus Ankyloglossum Superius (TOM p530-532)", "Feature|Ankyloglossia|Ankyloglossum superius",
                 "Attached to|Floor of the mouth|Hard palate",
                 "Associated|Diastema, open bite, notch|Limb malformation, jejunal and ileal atresia",
                 "Treatment|Counseling; frenectomy when indicated|Surgical separation"),
            _cmp("Complete versus Partial Ankyloglossia (TOM p531)", "Feature|Complete|Partial",
                 "Nature|Fusion with the floor of the mouth|Short lingual frenum",
                 "Surgery|Required|Only for feeding, speech or recurrence"),
        ],
        "must_draw": "Tongue lifted to show a short thick frenum reaching the tip with a V-shaped notch; bifid tongue with a deep midline groove; sagittal section with the tongue joined to the hard palate.",
        "viva_questions": _vq(
            "What is tongue-tie called?|Ankyloglossia [TOM p530]",
            "Name its two types.|Complete, with fusion to the floor of the mouth, and partial, with a short frenum [TOM p531]",
            "What sign appears on protrusion?|V-shaped notch at the tip [TOM p531]",
            "Which sounds are affected?|t, d, n, l, as, ta, te, time [TOM p531]",
            "Which diastema occurs?|Midline mandibular diastema [TOM p531]",
            "Name syndromes with ankyloglossia.|Ankyloglossum superius, Rainbow, Fraser's and orofacial digital syndromes [TOM p531]",
            "At what age is speech a reason for frenectomy?|2 to 4 years [TOM p531]",
            "Danger of cutting the frenum in a newborn?|Hemorrhage, and asphyxia if the tongue is swallowed [TOM p531]",
            "Which muscle attachment is involved in familial cases?|Genioglossus [TOM p530-531]",
            "What causes cleft tongue?|Failure of the two lateral lingual swellings to merge [TOM p531]",
            "Which syndrome shows cleft tongue and fibrous bands?|Orofacial-digital syndrome [TOM p531]",
            "Management of cleft tongue?|Regular cleaning of the tongue [TOM p532]",
            "Which bowel defects go with ankyloglossum superius?|Jejunal and ileal atresias [TOM p532]"
        )
    },
    {
        "id": "om_m19_lingual_thyroid",
        "title": "Lingual Thyroid Nodule and Thyroglossal Duct Cyst",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "8 min read",
        "key_points": [
            "Lingual thyroid: failure of the primitive thyroid to descend from the foramen cecum (TOM p532).",
            "Females to males 7:1; peak in the 2nd decade (TOM p532).",
            "Scintigraphy with 131I and 99Tc locates the thyroid tissue (TOM p532).",
            "First give suppressive thyroxin for 6 months (TOM p533).",
            "Thyroglossal duct cyst: midline neck mass near the hyoid that yields yellow fluid (TOM p533)."
        ],
        "clinical_pearl": "Look for a normal gland in the neck before excising a midline mass at the base of the tongue. If the neck gland is absent, the tissue must be reimplanted (TOM p533).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": _PRED + """
* **Long Essay (15 Marks):** Describe the pathogenesis, clinical features, investigations and management of lingual thyroid nodule.
* **Short Notes (5 Marks each):** (a) Lingual thyroid nodule; (b) Thyroglossal duct cyst; (c) Scintigraphy in lingual thyroid; (d) Midline swellings of the tongue and neck.
* **Brief Answers (2 Marks each):** (1) Ectopic thyroid; (2) Sex ratio of lingual thyroid; (3) Why no contrast in CT; (4) Suppressive thyroxin; (5) Aspirate of thyroglossal cyst.

### Formal Verbatim Definition
> **Ectopic thyroid gland (TOM p532):** "Presence of thyroid tissue in any region other than normal is called as ectopic thyroid gland.\""""
            },
            {
                "title": "2. Pathogenesis",
                "content": """### Lingual Thyroid *(TOM p532)*
1. The thyroid develops from the ventral floor of the pharynx by an **ectodermal** invagination or diverticulum, at the median end of the two mandibular arches, separated by the tuberculum impar.
2. The tongue forms at the same time and stays joined to the gland by the **thyroglossal tract**; its lingual remnant is the **foramen cecum**.
3. If the gland fails to descend, thyroid follicles remain in the substance of the tongue.

### Thyroglossal Duct Cyst *(TOM p533)*
1. The gland develops from an analogue of **endothelial** cells in the midline of the pharyngeal floor, between the 1st and 2nd arches, just behind the tuberculum impar.
2. The cells sink into the tongue base, descend into the neck and proliferate below the larynx.
3. Remnants of the path form the thyroglossal duct; its **cystic degeneration** is the cyst.

**As printed:** the two accounts name different germ cells (ectodermal, p532; endothelial, p533)."""
            },
            {
                "title": "3. Clinical Features",
                "content": """### Side by Side *(TOM p532-533)*
| Feature | Lingual thyroid | Thyroglossal duct cyst |
| :--- | :--- | :--- |
| **Sex** | Females 7:1, hormonal influence | No predilection |
| **Age** | Birth to 6th decade, peak in the 2nd | Young persons |
| **Site** | Base of the tongue, near the foramen cecum; often but not always midline | Midline of the neck above the thyroid, near the hyoid |
| **Symptoms** | Dysphagia, dysphonia, dyspnea, hemorrhage with pain, tightness or fullness of the throat; pain may refer to the ear | Dysphagia in some |
| **Signs** | Nodular mass; mucosa thin and smooth with prominent vessels | Firm, compressible cystic mass; fistula may form |
| **Aspiration** | Not described | **Yellow fluid** |"""
            },
            {
                "title": "4. Investigations and Management",
                "content": """### Lingual Thyroid: Investigations *(TOM p532-533)*
* **Scintigraphy** with **131I** and **99Tc:** locates normal and ectopic tissue; uptake measured after 131I.
* **CT:** no contrast agent is used, as the nodule contains iodine.
* **Ultrasound** of the neck; **Doppler** shows low resistance arterial flow.

### Lingual Thyroid: Management *(TOM p533)*
1. **Suppressive thyroxin for 6 months** to reduce the swelling.
2. **Excision or radioiodine ablation** if difficulty continues in spite of thyroxin.
3. **Excision with reimplantation** when no gland is present in the neck.
4. **Laser** as an alternative to the scalpel.

### Thyroglossal Duct Cyst *(TOM p533)*
* **Histology:** columnar, respiratory or stratified squamous lining; thyroid follicles often lie beside it.
* **Treatment:** surgical excision or enucleation."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Three Ds:** dysphagia, dysphonia, dyspnea *(TOM p532)*.
* **Iodine inside, so no contrast outside** *(TOM p532)*.

**Must-draw:** Midline section with the thyroid path from the foramen cecum to the neck, marking the lingual thyroid and the cyst. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Lingual Thyroid versus Thyroglossal Duct Cyst (TOM p532-533)", "Feature|Lingual thyroid|Thyroglossal duct cyst",
                 "Fault|Gland did not descend|Duct did not disappear",
                 "Site|Base of the tongue|Midline of the neck near the hyoid",
                 "Sex|Female 7:1|No predilection",
                 "Treatment|Thyroxin, then excision|Excision or enucleation"),
        ],
        "must_draw": "Midsagittal tongue and neck: foramen cecum, dotted thyroglossal tract passing the hyoid, thyroid gland; nodule at the tongue base and cyst near the hyoid.",
        "viva_questions": _vq(
            "What is ectopic thyroid?|Thyroid tissue in any region other than normal [TOM p532]",
            "What causes lingual thyroid?|Failure of descent of the primitive thyroid from the foramen cecum [TOM p532]",
            "Sex ratio of lingual thyroid?|Females to males 7:1 [TOM p532]",
            "Peak age?|2nd decade [TOM p532]",
            "Commonest site of undescended thyroid?|Base of the tongue [TOM p532]",
            "Name its three Ds.|Dysphagia, dysphonia and dyspnea [TOM p532]",
            "Which isotopes are used?|131I and 99Tc [TOM p532]",
            "Why is CT done without contrast?|The nodule already contains iodine [TOM p532]",
            "What does Doppler show?|Low resistance arterial blood flow [TOM p532]",
            "First treatment?|Suppressive thyroxin for 6 months [TOM p533]",
            "What if there is no thyroid in the neck?|Excision with reimplantation [TOM p533]",
            "Where is a thyroglossal cyst seen?|Midline of the neck, above the thyroid, near the hyoid [TOM p533]",
            "What does its aspiration yield?|Yellow fluid [TOM p533]",
            "What lines the thyroglossal cyst?|Columnar, respiratory or stratified squamous epithelium [TOM p533]"
        )
    },
    {
        "id": "om_m19_minor_developmental",
        "title": "Lingual Varices, Tongue Movement Variations, Thrusting, Lymphoid Aggregate and Lingual Cyst",
        "badge": "Short Notes Model",
        "category": _CAT,
        "reading_time": "6 min read",
        "key_points": [
            "A varix is a dilated tortuous vessel, most commonly a vein, under raised hydrostatic pressure (TOM p532).",
            "Curling the tongue into a tube: 65 percent of Caucasians, autosomal dominant (TOM p533).",
            "Gorlin sign: the tongue touches the tip of the nose and reaches back into the pharynx (TOM p533).",
            "Tongue thrusting is an infantile swallowing pattern with anterior open bite (TOM p533).",
            "Lingual cyst: anterior midline, movable, compressible; excise (TOM p533)."
        ],
        "clinical_pearl": "Purple shot-like clusters under the tongue of an older patient are varices. They do not predict varicose veins of the leg (TOM p532).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": _PRED + """
* **Long Essay (15 Marks):** Enumerate the developmental disorders of the tongue and describe the minor variations.
* **Short Notes (5 Marks each):** (a) Lingual varices; (b) Tongue thrusting; (c) Variations in tongue movement; (d) Lingual cyst.
* **Brief Answers (2 Marks each):** (1) Gorlin sign; (2) Trefoil tongue; (3) Reactive lymphoid aggregate; (4) Curling of the tongue; (5) Varix.

### Formal Verbatim Definition
> **Varix (TOM p532):** "A varix is a dilated, tortous vessel, most commonly a vein, which is subjected to increased hydrostatic pressure and is poorly supported by the surrounding tissues.\""""
            },
            {
                "title": "2. Lingual Varices",
                "content": """### Features *(TOM p532)*
* Relatively common in the lingual veins.
* Red or purple **shot-like clusters** of vessels on the **ventral surface** and **lateral borders** and in the floor of the mouth.
* **No significant relationship** between leg varicosities and sublingual varices."""
            },
            {
                "title": "3. Movement Variations and Tongue Thrusting",
                "content": """### Variations in Movement *(TOM p533)*
| Variation | What it is |
| :--- | :--- |
| **Curling** | Lateral borders curl up into a tube; 65 percent of Caucasians; autosomal dominant |
| **Folding back the tip** | Tip of the extended tongue folds back without help from the teeth |
| **Trefoil tongue** | Clover leaf pattern |
| **Gorlin sign** | Extensible forward to the tip of the nose and backward into the pharynx |

### Tongue Thrusting *(TOM p533)*
* Tongue lies **between the anterior teeth** during swallowing, speaking or at rest.
* An **infantile swallowing pattern**; may be associated with macroglossia, and then **anterior open bite** is present."""
            },
            {
                "title": "4. Reactive Lymphoid Aggregate and Lingual Cyst",
                "content": """### Reactive Lymphoid Aggregate *(TOM p533)*
* Lingual tonsils are among the **largest oral lymphoid aggregates**, on the posterior tongue, dorsolateral aspect.
* Also reported on the gingiva, buccal mucosa, tongue and floor of the mouth.

### Lingual Cyst *(TOM p533)*
* Rare; **anterior, in the midline**; movable and compressible.
* **Origin:** epithelium trapped during fissural closure of the lateral lingual processes.
* **Treatment:** surgical excision."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Nose to pharynx:** Gorlin sign *(TOM p533)*.
* **Tongue between teeth, bite left open** *(TOM p533)*.

**Must-draw:** Ventral tongue with varices, curled and trefoil tongue, and tongue thrust with open bite. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Lingual Cyst versus Lingual Thyroid (TOM p532-533)", "Feature|Lingual cyst|Lingual thyroid",
                 "Site|Anterior midline|Base of the tongue",
                 "Feel|Movable, compressible|Nodular mass",
                 "Origin|Epithelium trapped between the lateral processes|Undescended thyroid"),
        ],
        "must_draw": "Ventral tongue with clusters of varices beside the frenulum; front views of curled, folded and trefoil tongue; profile with the tongue between open incisors.",
        "viva_questions": _vq(
            "What is a varix?|A dilated tortuous vessel, most commonly a vein [TOM p532]",
            "How do lingual varices look?|Red or purple shot-like clusters [TOM p532]",
            "Where are lingual varices seen?|Ventral surface, lateral borders and floor of the mouth [TOM p532]",
            "Are they related to leg varicosities?|No significant relationship [TOM p532]",
            "What percentage of Caucasians can curl the tongue?|65 percent [TOM p533]",
            "Inheritance of tongue curling?|Autosomal dominant [TOM p533]",
            "What is trefoil tongue?|A clover leaf pattern [TOM p533]",
            "What is Gorlin sign?|Tongue extends to the tip of the nose and back into the pharynx [TOM p533]",
            "What is tongue thrusting?|Tongue between the anterior teeth in swallowing, speaking or rest [TOM p533]",
            "Which malocclusion goes with it?|Anterior open bite [TOM p533]",
            "Where are the lingual tonsils?|Posterior tongue, dorsolateral aspect [TOM p533]",
            "How does a lingual cyst arise?|Epithelial entrapment during closure of the lateral lingual processes [TOM p533]",
            "Treatment of a lingual cyst?|Surgical excision [TOM p533]"
        )
    },
    {
        "id": "om_m19_fissured_tongue",
        "title": "Fissured Tongue",
        "badge": "Short Notes Model",
        "category": _CAT,
        "reading_time": "5 min read",
        "key_points": [
            "Synonyms: scrotal tongue, plicated tongue, lingua dissecta (TOM p534).",
            "Types: foliaceus, cribriform and plicated (TOM p534).",
            "Fissures increase in number, width and depth with age (TOM p534).",
            "Six patterns of fissuring are described (TOM p534).",
            "Part of Melkersson-Rosenthal syndrome (TOM p534)."
        ],
        "clinical_pearl": "Fissured tongue with a facial palsy and a swollen lip is Melkersson-Rosenthal syndrome until proved otherwise (TOM p534).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definition",
                "content": _PRED + """
* **Long Essay (15 Marks):** Enumerate the local disorders of the tongue. Describe fissured tongue with its types, patterns, features and management.
* **Short Notes (5 Marks each):** (a) Fissured tongue; (b) Patterns of tongue fissuring; (c) Melkersson-Rosenthal syndrome.
* **Brief Answers (2 Marks each):** (1) Synonyms; (2) Types; (3) Etiology; (4) Effect of age; (5) Treatment.

### Formal Verbatim Definition
> **Fissured tongue (TOM p534):** "In this condition, tongue with or without a central fissure shows parallel fissures lateral to the midline or fissures at right angle to the long axis of the tongue."

The furrows run one anteroposteriorly and others laterally over the entire anterior surface."""
            },
            {
                "title": "2. Types and Etiology",
                "content": """### Types *(TOM p534)*
Foliaceus, cribriform and plicated.

### Etiology *(TOM p534)*
* **Genetic:** noticed through generations.
* **Psychological:** mentally retarded and psychotic individuals.
* **Trauma:** chronic trauma.
* **Nutritional:** some cases of vitamin deficiency.
* Table 19.1 also lists syphilis, amyloidosis, Melkersson-Rosenthal and Papillon-Lefevre syndromes, and traumatic bite *(TOM p529)*."""
            },
            {
                "title": "3. Clinical Features",
                "content": """### Features *(TOM p534)*
* **Age:** any age; number, width and depth of fissures increase with age.
* **Symptoms:** usually painless; food debris in the grooves may irritate.
* **Appearance:** small furrows or grooves on the dorsum, often radiating from the central groove.

### Six Patterns *(TOM p534)*
1. Plication.
2. Central longitudinal fissuring.
3. Double fissures.
4. Transverse fissuring arising from a central fissure.
5. Transverse fissuring with a central fissure.
6. Lateral longitudinal fissuring.

### Melkersson-Rosenthal Syndrome *(TOM p534)*
Cheilitis granulomatosa, facial paralysis, fissured tongue, and non-pitting, non-inflammatory painless edema of the face."""
            },
            {
                "title": "4. Diagnosis and Management",
                "content": """* **Diagnosis:** clinical *(TOM p534)*.
* **Management:** tongue hygiene; clean the debris with a brush *(TOM p534)*."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Harmless until debris collects** *(TOM p534)*.
* **Lip, face, nerve, tongue:** the four parts of Melkersson-Rosenthal *(TOM p534)*.

**Must-draw:** The six fissure patterns on six small tongues. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Fissured Tongue versus Cleft Tongue (TOM p531-534)", "Feature|Fissured tongue|Cleft tongue",
                 "Grooves|Many furrows, central and lateral|One deep midline groove",
                 "Cause|Genetic, trauma, nutrition|Failed fusion of the lateral swellings",
                 "Syndrome|Melkersson-Rosenthal|Orofacial-digital"),
        ],
        "must_draw": "Six small tongues: plication, central longitudinal, double, transverse from a central fissure, transverse with a central fissure, lateral longitudinal.",
        "viva_questions": _vq(
            "Give three synonyms of fissured tongue.|Scrotal tongue, plicated tongue and lingua dissecta [TOM p534]",
            "Name the three types.|Foliaceus, cribriform and plicated [TOM p534]",
            "Name the etiological factors.|Genetic, psychological, trauma and nutritional deficiency [TOM p534]",
            "How do fissures change with age?|Number, width and depth increase [TOM p534]",
            "Is it painful?|Usually painless unless debris irritates [TOM p534]",
            "How many patterns are described?|Six [TOM p534]",
            "What is plication?|One of the six patterns of fissuring [TOM p534]",
            "Which syndrome includes fissured tongue?|Melkersson-Rosenthal syndrome [TOM p534]",
            "Name the parts of that syndrome.|Cheilitis granulomatosa, facial paralysis, fissured tongue and painless facial edema [TOM p534]",
            "Is the facial edema pitting?|No, it is non-pitting and non-inflammatory [TOM p534]",
            "How is it diagnosed?|On clinical examination [TOM p534]",
            "Management?|Cleaning the debris with a brush [TOM p534]"
        )
    },
    {
        "id": "om_m19_median_rhomboid",
        "title": "Median Rhomboid Glossitis",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "6 min read",
        "key_points": [
            "Also called central papillary atrophy of the tongue (TOM p535).",
            "Midline, just anterior to the foramen cecum and circumvallate papillae (TOM p535).",
            "Persistent tuberculum impar and Candida albicans are both blamed (TOM p535).",
            "Males 3:1; ages 15 to 84 years; commoner in diabetics (TOM p535).",
            "Kissing lesion: erythema of the palate where it touches (TOM p535)."
        ],
        "clinical_pearl": "A red bald diamond in the midline in front of the vallate papillae is rarely cancer, which prefers the lateral border. Scrape it for Candida (TOM p535, p543).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definition",
                "content": _BOOK + """
* **Long Essay (15 Marks):** Describe the etiopathogenesis, clinical features, diagnosis and management of median rhomboid glossitis.
* **Short Notes (5 Marks each):** (a) TB: Median rhomboid glossitis; (b) Central papillary atrophy; (c) Role of Candida in tongue lesions.
* **Brief Answers (2 Marks each):** (1) Kissing lesion; (2) Site; (3) Tuberculum impar; (4) Histology; (5) Treatment of long-standing cases.

### Formal Verbatim Definition
> **Median rhomboid glossitis (TOM p535):** "It is a benign lesion of the tongue, characterized by rhomboid or oval in shape, changes occur in the tongue mucosa in the midline, just anterior to the foramen cecum.\""""
            },
            {
                "title": "2. Pathogenesis and Etiology",
                "content": """### Pathogenesis *(TOM p535)*
The tuberculum impar fails to retract before the lateral halves fuse, so a structure **without papillae** is trapped between them.

### Etiology *(TOM p535)*
* **Developmental:** persistent tuberculum impar.
* **Fungal:** Candida albicans is often found; then called **posterior midline atrophic candidiasis**.
* **Metabolic:** commoner in diabetic than non-diabetic subjects."""
            },
            {
                "title": "3. Clinical Features",
                "content": """### Features *(TOM p535)*
| Feature | Detail |
| :--- | :--- |
| **Age and sex** | Adults, 15 to 84 years; males 3:1 |
| **Site** | Dorsum, midline, anterior to the foramen cecum and circumvallate papillae |
| **Symptoms** | Generally none; pain and ulceration reported; rest of the tongue may be coated or matted |
| **Appearance** | Ovoid, diamond or rhomboidal reddish patch or plaque; flat or slightly raised |
| **Surface** | Dusky red, devoid of filiform papillae, usually smooth; may be granular, lobulated or indurated |
| **Kissing lesion** | Soft palate erythema where the lesion touches it |"""
            },
            {
                "title": "4. Diagnosis and Management",
                "content": """### Diagnosis *(TOM p535)*
* **Clinical:** rhomboidal lesion in the posterior part of the tongue.
* **Biopsy:** loss of papillae; varying **hyperparakeratosis**; proliferation of the spinous layer; elongated rete pegs that may branch and anastomose.

### Management *(TOM p535)*
1. **Antifungal agent** if candidal organisms are found (drug and dose are not given here; see oral candidiasis, TOM Chapter 8).
2. **Cryosurgery or excisional biopsy** only in long-standing cases."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **In front of the V, in the midline** *(TOM p535)*.
* **Look up:** the palate may carry the matching lesion *(TOM p535)*.

**Must-draw:** Dorsum with the red rhomboid in front of the circumvallate row, and the kissing lesion of the palate. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Median Rhomboid Glossitis versus Geographic Tongue (TOM p535-536)", "Feature|Median rhomboid glossitis|Geographic tongue",
                 "Site|Midline, before the foramen cecum|Dorsum and lateral border",
                 "Number|Single|Single or multiple",
                 "Behavior|Fixed|Migrates",
                 "Border|No white rim described|Raised gray, white or yellow rim",
                 "Sex|Males 3:1|Females"),
        ],
        "must_draw": "Dorsal tongue: red depapillated rhomboid in the midline, just anterior to the foramen cecum and circumvallate row; small sagittal view of the kissing lesion on the soft palate.",
        "viva_questions": _vq(
            "Give the synonym of median rhomboid glossitis.|Central papillary atrophy of the tongue [TOM p535]",
            "Which embryonic structure persists?|Tuberculum impar [TOM p535]",
            "Which fungus is found?|Candida albicans [TOM p535]",
            "What is it called when Candida is present?|Posterior midline atrophic candidiasis [TOM p535]",
            "Which metabolic disease favors it?|Diabetes [TOM p535]",
            "Sex ratio?|Males to females 3:1 [TOM p535]",
            "Exact site?|Midline of the dorsum, just anterior to the foramen cecum and circumvallate papillae [TOM p535]",
            "Color and surface?|Dusky red, smooth, without filiform papillae [TOM p535]",
            "What is a kissing lesion?|Erythema of the soft palate where the lesion touches it [TOM p535]",
            "Name the biopsy findings.|Loss of papillae, hyperparakeratosis, elongated branching rete pegs [TOM p535]",
            "When are antifungals given?|When candidal organisms are found [TOM p535]",
            "Treatment of long-standing cases?|Cryosurgery or excisional biopsy [TOM p535]"
        )
    },
    {
        "id": "om_m19_geographic_tongue",
        "title": "Benign Migratory Glossitis (Geographic Tongue)",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "9 min read",
        "key_points": [
            "Synonyms: geographic tongue, wandering rash, glossitis areata exfoliativa, erythema migrans (TOM p536).",
            "Red depapillated areas with a raised whitish-yellow rim that heal and reappear elsewhere (TOM p536).",
            "Four types; type IV has no tongue lesion (TOM p536).",
            "Histology shows Monro's abscess near the surface (TOM p536).",
            "Treatment is reassurance, topical anesthetics and steroids; zinc may help (TOM p537)."
        ],
        "clinical_pearl": "Photograph or draw the map at the first visit. If the pattern has moved at the next visit, the diagnosis is made (extra; the migration itself is TOM p536).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definition",
                "content": _BOOK + """
* **Long Essay (15 Marks):** TB: Classify different tongue disorders. Write in detail about etiology, classification, clinical features, differential diagnosis and management of benign migratory glossitis.
* **Short Notes (5 Marks each):** (a) TB: Geographic tongue; (b) Classification of benign migratory glossitis; (c) Ectopic geographic tongue; (d) Differential diagnosis of geographic tongue.
* **Brief Answers (2 Marks each):** (1) Synonyms; (2) Monro's abscess; (3) Abortive form; (4) Role of zinc; (5) Why "migratory".

### Formal Verbatim Definition
> **Benign migratory glossitis (TOM p536):** "It refers to irregularly shaped reddish areas of depapillation and thinning of dorsal tongue epithelium which is surrounded by a narrow zone of regenerating papillae that are whiter than the surrounding tongue surface.\""""
            },
            {
                "title": "2. Etiology and Classification",
                "content": """### Etiology *(TOM p536)*
* **Hypersensitivity:** high frequency of asthma, eczema and hay fever.
* **Others:** immunological reaction, emotional stress, heredity, infection, nutritional deficiency.

### Classification *(TOM p536)*
| Type | Description |
| :--- | :--- |
| **I** | Confined to the tongue, with active and remission phases; no other oral lesion |
| **II** | As type I, with similar lesions elsewhere in the mouth |
| **III** | Tongue lesions not typical; may be accompanied by lesions elsewhere |
| **III, fixed form** | A few areas, no movement; may disappear only to recur at the same place |
| **III, abortive form** | Yellow-white patches that disappear before the typical look develops |
| **IV** | No tongue lesion; geographic areas elsewhere in the mouth |"""
            },
            {
                "title": "3. Clinical Features",
                "content": """### Features *(TOM p536)*
* **Age and sex:** young and middle-aged adults, range 5 to 84 years; females.
* **Site:** dorsum and lateral border; may occur on the ventral surface.
* **Size:** extremely variable; single or multiple.
* **Symptoms:** none, or burning made worse by spicy or citrus food.
* **Start:** small erythematous, non-indurated atrophic lesion with a slightly elevated gray, white or light yellow rim.
* **Color:** pink to red, smooth and shiny from loss of filiform papillae.
* **Signs:** multiple irregular circinate areas of desquamation; center may look inflamed; border outlined by a thin yellowish-white line.
* **Fungiform papillae** persist as small elevated red rods.
* **Migration:** each area stays a short time, heals and appears in another place.
* **Course:** weeks or months, spontaneous regression, later recurrence.
* **Ectopic geographic tongue** (erythema circinate migrans, annulus migrans): similar lesions elsewhere in the mouth."""
            },
            {
                "title": "4. Diagnosis and Differential Diagnosis",
                "content": """### Laboratory *(TOM p536)*
Loss of filiform papillae, hyperparakeratosis, acanthosis, and **Monro's abscess** near the surface.

### Differential Diagnosis *(TOM p536)*
| Condition | How it differs |
| :--- | :--- |
| **Psoriasis** | Skin lesions present |
| **Reiter's syndrome** | Skin, ocular and urethral lesions with arthritis |
| **Pityriasis rosea** | Skin lesions present |
| **Lichen planus** | No raised whitish-yellow rim |
| **Strong mouthwash** | History |
| **Anemia** | Blood study; no raised yellowish-white border |"""
            },
            {
                "title": "5. Management",
                "content": """### Treatment *(TOM p537)*
1. **Burning:** topical lidocaine, dyclonine hydrochloride or diphenhydramine.
2. **General:** bland diet, removal of irritants, psychological reassurance.
3. **Topical:** corticosteroids; salicylic acid and tretinoin (retinoic acid) for external use.
4. **Zinc supplement:** reported effective in symptomatic geographic tongue.

Concentrations and durations are not given in the source."""
            },
            {
                "title": "6. Viva Pearls & Must-Draw",
                "content": """* **Red island, white shore** *(TOM p536)*.
* **Type IV is a geographic tongue without a tongue lesion** *(TOM p536)*.

**Must-draw:** Tongue map on two visits showing migration, with the rim and the red fungiform dots. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Geographic Tongue versus Atrophic Lichen Planus versus Anemic Glossitis (TOM p536, p539)", "Feature|Geographic tongue|Lichen planus|Anemia",
                 "Rim|Raised whitish yellow|Absent|Absent",
                 "Course|Migrates, recurs|Does not migrate (extra)|Tip and borders first, then the whole dorsum",
                 "Test|Clinical; Monro's abscess|Biopsy (extra)|Hematological study"),
            _cmp("Fixed versus Abortive Form of Type III (TOM p536)", "Feature|Fixed|Abortive",
                 "Start|A few areas|Yellow-white patches",
                 "Behavior|No movement; recurs at the same site|Disappears before the typical look"),
        ],
        "must_draw": "Two dorsal tongues, first visit and a later visit: irregular red depapillated areas with a raised white-yellow rim and red fungiform dots, in different places; arrow for migration.",
        "viva_questions": _vq(
            "Give synonyms of geographic tongue.|Wandering rash, glossitis areata exfoliativa, erythema migrans [TOM p536]",
            "Which allergic histories are frequent?|Asthma, eczema and hay fever [TOM p536]",
            "Which papillae are lost?|Filiform [TOM p536]",
            "Which papillae persist?|Fungiform, as small elevated red rods [TOM p536]",
            "What is type II?|Tongue lesions with similar lesions elsewhere in the mouth [TOM p536]",
            "What is type IV?|No tongue lesion, but geographic areas elsewhere in the mouth [TOM p536]",
            "What is the abortive form?|Yellow-white patches that disappear before the typical look [TOM p536]",
            "Which sex is affected more?|Females [TOM p536]",
            "What makes the burning worse?|Spicy or citrus food [TOM p536]",
            "Which abscess is seen on biopsy?|Monro's abscess near the surface [TOM p536]",
            "How is lichen planus excluded?|It has no raised whitish-yellow rim [TOM p536]",
            "How is Reiter's syndrome separated?|Skin, ocular and urethral lesions with arthritis [TOM p536]",
            "Name topical anesthetics for the burning.|Lidocaine, dyclonine hydrochloride or diphenhydramine [TOM p537]",
            "Which supplement may help?|Zinc [TOM p537]"
        )
    },
    {
        "id": "om_m19_hairy_tongue",
        "title": "Hairy Tongue",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "6 min read",
        "key_points": [
            "Overgrowth of the filiform papillae with keratin accumulation (TOM p537).",
            "Synonyms: lingua villosa, lingua nigra, black hairy tongue (TOM p537).",
            "Papillae may reach 2 cm; color comes from chromogenic bacteria, food and tobacco (TOM p537).",
            "Earthy or encrusted tongue is the extreme coat of dehydrated or dying patients (TOM p537).",
            "Brush twice daily for 2 minutes; podophyllum for resistant cases (TOM p537-538)."
        ],
        "clinical_pearl": "Lift the hairs with an instrument: elongated papillae can be raised, a stain cannot (TOM p537; the contrast with a stain is extra).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definition",
                "content": _BOOK + """
* **Long Essay (15 Marks):** Describe the etiology, clinical features, diagnosis and management of hairy tongue.
* **Short Notes (5 Marks each):** (a) TB: Hairy tongue; (b) Earthy or encrusted tongue; (c) Causes of coated tongue.
* **Brief Answers (2 Marks each):** (1) Synonyms; (2) Drugs that cause it; (3) Length of papillae; (4) Source of the color; (5) Keratolytic used.

### Formal Verbatim Definition
> **Hairy tongue (TOM p537):** "It designates an overgrowth of the filiform papillae on the dorsum of the tongue, giving the tongue a superficial resemblance as that of hairiness."

**Mechanism** *(TOM p537)*: marked keratin accumulation from delayed shedding of the horny layer or an increased rate of keratin formation."""
            },
            {
                "title": "2. Etiology",
                "content": """### Causes *(TOM p537)*
| Cause | Detail |
| :--- | :--- |
| **Organisms** | Overgrowth of Candida albicans and certain bacteria |
| **Drugs** | Sodium perborate, sodium peroxide, antibiotics such as penicillin and aureomycin |
| **Radiation** | Extensive, for head and neck tumors |
| **Poor oral hygiene** | Keratin accumulates |
| **After surgery** | Intermaxillary fixation; disturbed function after oral surgery |
| **Lowered pH** | Blocks normal desquamation over the filiform papillae |
| **Debilitating disease** | Limits tongue movement |
| **Foods** | Coffee and tea add diffuse color |"""
            },
            {
                "title": "3. Clinical Features",
                "content": """### Features *(TOM p537)*
* **Site:** dorsum, particularly the middle and posterior one-third.
* **Symptoms:** long papillae brush the palate: gagging or bad taste.
* **Signs:** hypertrophied filiform papillae up to **2 cm**, which can be lifted with a dental instrument.
* **Color:** green, brown, black or yellow, from **chromogenic bacteria**, food, tobacco, smoke, candy and medicines.
* **Earthy or encrusted tongue:** very thick, leathery, matted coat full of bacteria and fungi, in dehydrated, debilitated and terminally ill patients."""
            },
            {
                "title": "4. Diagnosis and Management",
                "content": """### Diagnosis *(TOM p537)*
* **Clinical:** hyperplastic papillae, green to brown.
* **Laboratory:** elongated papillae with mild hyperkeratosis and inflammatory cells.

### Management *(TOM p537-538)*
1. **Brush the tongue twice daily for 2 minutes**, gently, over the area towards the tip.
2. **Remove predisposing factors.**
3. **Topical keratolytic:** podophyllum in acetone and alcohol suspension; desquamates the hyperkeratotic papillae."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Keratin grows, bacteria paint** *(TOM p537)*.
* **Dry, dying, encrusted** *(TOM p537)*.

**Must-draw:** Normal filiform papilla beside an elongated, stained one holding bacteria and debris, and the hairy dorsum. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Hairy Tongue versus Geographic Tongue (TOM p536-537)", "Feature|Hairy tongue|Geographic tongue",
                 "Filiform papillae|Overgrown|Lost",
                 "Site|Middle and posterior dorsum|Dorsum and lateral border",
                 "Color|Green, brown, black, yellow|Red with a white-yellow rim",
                 "Treatment|Brushing, keratolytic|Reassurance, topical anesthetic"),
        ],
        "must_draw": "Section of a normal filiform papilla next to an elongated keratin-loaded papilla with bacteria and debris between; dorsal view with a dark hairy patch on the middle and posterior third.",
        "viva_questions": _vq(
            "Give synonyms of hairy tongue.|Lingua villosa, lingua nigra, black hairy tongue [TOM p537]",
            "Which papillae overgrow?|Filiform [TOM p537]",
            "What are the two keratin mechanisms?|Delayed shedding of the horny layer or increased keratin formation [TOM p537]",
            "Which antibiotics are named?|Penicillin and aureomycin [TOM p537]",
            "Which oxidizing agents are named?|Sodium perborate and sodium peroxide [TOM p537]",
            "How does lowered pH act?|It blocks normal desquamation over the filiform papillae [TOM p537]",
            "Where on the tongue does it occur?|Middle and posterior one-third of the dorsum [TOM p537]",
            "How long can the papillae become?|2 cm [TOM p537]",
            "Why does the patient gag?|Long papillae brush the palate [TOM p537]",
            "What gives the color?|Chromogenic bacteria, food, tobacco and medicines [TOM p537]",
            "What is earthy tongue?|A thick leathery coat in dehydrated, debilitated or terminally ill patients [TOM p537]",
            "How is the tongue brushed?|Twice daily for 2 minutes, gently towards the tip [TOM p537]",
            "Which keratolytic is used?|Podophyllum in acetone and alcohol suspension [TOM p538]"
        )
    },
    {
        "id": "om_m19_crenated_foliate",
        "title": "Crenated Tongue, Foliate Papillitis and Leukokeratosis Nicotina Glossi",
        "badge": "Short Notes Model",
        "category": _CAT,
        "reading_time": "6 min read",
        "key_points": [
            "Crenated tongue: indentations of the teeth on the lateral margins; harmless (TOM p538).",
            "Foliate papillitis: lymphoid hypertrophy followed by trauma (TOM p538).",
            "Each foliate papilla has 4 to 8 leaves (TOM p538).",
            "Foliate papillitis is commoner in women in the second half of life (TOM p538).",
            "Smoker's tongue has a golf ball appearance with loss of papillae (TOM p538)."
        ],
        "clinical_pearl": "A sore red swelling at the back edge of the tongue is a cancer site too. Compare both sides, since foliate papillitis may be bilateral, and remove sharp edges (TOM p538, p543).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": _PRED + """
* **Long Essay (15 Marks):** Enumerate the local tongue disorders and describe any three of them.
* **Short Notes (5 Marks each):** (a) Crenated tongue; (b) Foliate papillitis; (c) Smoker's tongue.
* **Brief Answers (2 Marks each):** (1) Golf ball appearance; (2) Structure of the foliate papilla; (3) Causes of crenation; (4) Management of foliate papillitis."""
            },
            {
                "title": "2. Crenated Tongue",
                "content": """### Features *(TOM p538)*
* Indentations of teeth on the **lateral margins**.
* **Causes:** abnormal tongue pressure habit, tongue thrusting, any enlargement of the tongue.
* Usually **asymptomatic and harmless**."""
            },
            {
                "title": "3. Foliate Papillitis",
                "content": """### Structure *(TOM p538)*
One foliate papilla on each side in the newborn, with **4 to 8 leaves**, at the junction of the anterior two-thirds and the base. Folds are separated by grooves of different depth, perpendicular to the long axis. Barely noticeable in adults, but may swell.

### Cause *(TOM p538)*
Hypertrophy of lymphoid tissue followed by secondary traumatization.

### Clinical Features *(TOM p538)*
* **Age and sex:** women, usually second half of life.
* **Symptoms:** soreness, tenderness, pain, occasionally sour or metallic taste; partly from upper respiratory infection, partly from irritation.
* **Location and duration:** may be bilateral; few weeks to many years.
* **Signs:** papillae inflamed and enlarged.

**Management:** remove irritating factors such as sharp edges of teeth and dentures."""
            },
            {
                "title": "4. Leukokeratosis Nicotina Glossi",
                "content": """### Smoker's Tongue *(TOM p538)*
* **Homogenous**, like leukoplakia, with evenly distributed **pinpoint hemispherical depressions**: golf ball appearance.
* Heavy smoking causes loss of papillae.
* No other clinical features."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Piecrust edge:** crenated tongue is a print of the teeth *(TOM p538; "piecrust" is extra)*.
* **Dimples of a golf ball:** smoker's tongue *(TOM p538)*.

**Must-draw:** Scalloped border against the teeth, inflamed foliate folds, and the golf ball surface. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Three Local Disorders Compared (TOM p538)", "Feature|Crenated tongue|Foliate papillitis|Smoker's tongue",
                 "Site|Lateral margins|Posterior lateral border|Dorsum (site not stated)",
                 "Cause|Pressure, enlargement|Lymphoid hypertrophy and trauma|Heavy smoking",
                 "Symptoms|None|Soreness, pain, odd taste|None"),
        ],
        "must_draw": "Lateral border scalloped by the teeth; posterior lateral border with red swollen vertical folds; white dorsum with even pinpoint dimples.",
        "viva_questions": _vq(
            "What is a crenated tongue?|Indentations of the teeth on the lateral margins [TOM p538]",
            "Name its causes.|Tongue pressure habit, tongue thrusting and enlargement [TOM p538]",
            "Is it harmful?|No, usually asymptomatic and harmless [TOM p538]",
            "How many leaves has a foliate papilla?|4 to 8 [TOM p538]",
            "Where are foliate papillae?|At the junction of the anterior two-thirds and the base, on each side [TOM p538]",
            "What causes foliate papillitis?|Lymphoid hypertrophy followed by trauma [TOM p538]",
            "Who gets foliate papillitis?|Women, usually in the second half of life [TOM p538]",
            "Which taste may be reported?|Sour or metallic [TOM p538]",
            "Which infection contributes?|Upper respiratory tract infection [TOM p538]",
            "Management of foliate papillitis?|Remove sharp edges of teeth and dentures [TOM p538]",
            "Synonym of leukokeratosis nicotina glossi?|Smoker's tongue [TOM p538]",
            "What appearance does it show?|Golf ball appearance [TOM p538]"
        )
    },
    {
        "id": "om_m19_depapillation_local",
        "title": "Depapillation of the Tongue: Local Causes",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "7 min read",
        "key_points": [
            "Local causes: eosinophilic granuloma, trauma, automutilation, allergy, hemiatrophy, cranial arteritis, chronic candidiasis (TOM p538-539).",
            "Eosinophilic granuloma of the tongue is not related to that of bone (TOM p538).",
            "It is not indurated and heals by itself in weeks (TOM p538).",
            "Cranial arteritis: corticosteroid 40 to 60 mg daily, early (TOM p539).",
            "Blindness is the most severe complication of cranial arteritis (TOM p539)."
        ],
        "clinical_pearl": "An ulcer beside a jagged tooth should be soft. If it is indurated, or still there after the edge is smoothed, treat it as carcinoma until biopsy (TOM p538-539, p543; the waiting rule is extra).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": _BOOK + """
* **Long Essay (15 Marks):** Enumerate the causes of depapillation of the tongue. Describe the local causes.
* **Short Notes (5 Marks each):** (a) TB: Causes of depapillation of the tongue; (b) Traumatic granuloma; (c) Cranial arteritis; (d) Allergic stomatitis of the tongue.
* **Brief Answers (2 Marks each):** (1) Ulcerated granuloma eosinophilicum diutinum; (2) Automutilation; (3) Facial hemiatrophy; (4) Cotton roll ulcer; (5) Diagnosis of chronic candidiasis."""
            },
            {
                "title": "2. Eosinophilic Granuloma",
                "content": """### Traumatic Granuloma *(TOM p538)*
* **Synonyms:** ulcerated granuloma eosinophilicum diutinum, traumatic granuloma, reparative lesion.
* **Not related** to eosinophilic granuloma of bone. Cause unknown.
* **Nature:** well-demarcated proliferative ulcer covered by thick fibrin and detritus.
* **Age and sex:** any age, no sex predilection.
* **Site:** dorsum, margin or inferior surface; also labial mucosa, floor of the mouth, alveolar ridge and gingiva.
* **Appearance:** ulcerative, **not indurated**, rather well circumscribed; **putrid odor**.
* **Why it ulcerates:** moist environment and frequent trauma. May be confused with squamous cell carcinoma.
* **Management:** spontaneous healing in a matter of weeks."""
            },
            {
                "title": "3. Trauma, Automutilation and Allergy",
                "content": """### Traumatic Injuries *(TOM p538-539)*
* **Causes:** jagged teeth, rough restorations, contact with phenol or eugenol.
* **Look:** localized depapillation with regenerating papillae; a sharp edge gives a yellowish, well-circumscribed, non-indurated ulcer at the border.
* **Epileptic seizures:** severe damage.
* **Prolonged oral intubation:** large permanent cleft.
* **Cotton roll ulcers:** rare, on the borders; not indurated, extremely painful.

### Automutilation *(TOM p539)*
Self-inflicted bites, usually in mentally handicapped persons.

### Allergic Stomatitis *(TOM p539)*
* **Nature:** edema of part or all of the oral and lingual mucosa from hypersensitivity, with depapillation.
* **Drugs:** antibiotics, cancer chemotherapeutic agents, anticholinergics.
* **Allergens:** denture monomer, mouthwash, chewing gum, lipstick."""
            },
            {
                "title": "4. Hemiatrophy, Cranial Arteritis and Candidiasis",
                "content": """### Facial Hemiatrophy *(TOM p539)*
Unilateral atrophy of skin, subcutaneous tissue and muscle of the face, with atrophy of **half the tongue**.

### Cranial Arteritis *(TOM p539)*
* Rheumatic polymyalgia and temporal arteritis: inflammation of large and medium arteries in the elderly; no sex predilection.
* **Symptoms:** headache, fever, sweating, malaise, fatigue, anorexia, weight loss.
* **Tongue:** painful ulceration, gangrene, lingual pain, intermittent blanching.
* **Worst complication:** blindness.
* **Treatment:** early corticosteroid, **40 to 60 mg daily**, in every suspected case.

### Chronic Atrophic Candidiasis *(TOM p539)*
On the dorsum; difficult to tell from median rhomboid glossitis. Diagnosed by scraping and cytology."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Same name, different disease:** tongue granuloma and bone granuloma *(TOM p538)*.
* **Blanching tongue, headache, old age:** give steroid at once to save sight *(TOM p539)*.

**Must-draw:** Tongue map placing each local cause, with a soft traumatic ulcer opposite a jagged tooth. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Traumatic Ulcer versus Carcinoma of the Tongue (TOM p538, p543)", "Feature|Traumatic ulcer or granuloma|Carcinoma",
                 "Base|Not indurated|Indurated",
                 "Edge|Well circumscribed|Irregular, raised, everted",
                 "Pain|May be extremely painful|Painless at first",
                 "Course|Heals in weeks|Progresses"),
        ],
        "must_draw": "Dorsal and lateral tongue with labelled areas: traumatic ulcer against a jagged molar, eosinophilic granuloma with fibrin cover, half-atrophied tongue, central candidal atrophy, blanched arteritic area.",
        "viva_questions": _vq(
            "Name the local causes of depapillation.|Eosinophilic granuloma, trauma, automutilation, allergy, facial hemiatrophy, cranial arteritis, chronic candidiasis [TOM p538-539]",
            "Synonyms of eosinophilic granuloma of the tongue?|Ulcerated granuloma eosinophilicum diutinum, traumatic granuloma, reparative lesion [TOM p538]",
            "Is it related to eosinophilic granuloma of bone?|No [TOM p538]",
            "Is it indurated?|No [TOM p538]",
            "Which odor is noted?|Putrid odor [TOM p538]",
            "Management of the granuloma?|Spontaneous healing is expected in weeks [TOM p538]",
            "Which dental medicaments injure the tongue?|Phenol and eugenol [TOM p538]",
            "What may prolonged intubation cause?|A large permanent cleft of the tongue [TOM p539]",
            "What is automutilation?|Self-inflicted biting, usually in mentally handicapped persons [TOM p539]",
            "Name allergens for the tongue.|Denture monomer, mouthwash, chewing gum and lipstick [TOM p539]",
            "What happens to the tongue in facial hemiatrophy?|Half of it atrophies [TOM p539]",
            "Steroid dose in cranial arteritis?|40 to 60 mg daily [TOM p539]",
            "Most severe complication of cranial arteritis?|Blindness [TOM p539]",
            "How is chronic candidiasis diagnosed?|Scraping and cytological examination [TOM p539]"
        )
    },
    {
        "id": "om_m19_depapillation_systemic",
        "title": "Depapillation of the Tongue: Systemic Causes",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "9 min read",
        "key_points": [
            "Iron deficiency starts at the tip and lateral borders with loss of filiform papillae (TOM p539).",
            "Pernicious anemia: flabby, smooth, fiery red tongue with lost filiform and fungiform papillae (TOM p539).",
            "Pellagra: filiform papillae go first; fungiform may enlarge (TOM p539).",
            "Scleroderma leaves a stiff, small tongue in the floor of the mouth (TOM p539-540).",
            "Tuberculous ulcer: dorsum, irregular, undermined borders (TOM p540)."
        ],
        "clinical_pearl": "A bald tongue is a blood test waiting to be ordered: think iron, B12, folate, niacin and glucose before calling it local (TOM p539-540).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": _BOOK + """
* **Long Essay (15 Marks):** Describe the tongue changes in systemic disease.
* **Short Notes (5 Marks each):** (a) TB: Causes of depapillation of the tongue; (b) Tongue in anemia; (c) Tongue in vitamin deficiency; (d) Tongue in syphilis.
* **Brief Answers (2 Marks each):** (1) Plummer-Vinson syndrome; (2) Pellagra; (3) Tongue in scleroderma; (4) Tongue in diabetes; (5) Tuberculous ulcer."""
            },
            {
                "title": "2. Anemias",
                "content": """### Tongue in Anemia *(TOM p539)*
| Disease | Tongue | Other features |
| :--- | :--- | :--- |
| **Iron deficiency anemia** | Atrophy begins at the tip and lateral borders with loss of filiform papillae; extreme cases: whole dorsum smooth and glazed; very painful; **pale or fiery red** | Due to inhibited epithelial reproduction, secondary candidiasis and chronic xerostomia |
| **Plummer-Vinson syndrome** (sideropenic anemia) | Red or pale, painful, fissured; atrophic glossitis | Angular cheilitis, atrophic mucosa, ulceration, candidiasis, dysphagia, dystrophy of nails |
| **Pernicious anemia** | Atrophy of filiform and fungiform papillae; advanced: completely atrophic, smooth, fiery red; **flabby** from reduced muscle tone | Weakness, burning or itching, disturbed taste, occasional dryness, paresthesia |"""
            },
            {
                "title": "3. Vitamin Deficiencies",
                "content": """### Deficiencies *(TOM p539)*
* **Niacin (pellagra):** fiery red, without papillae. Filiform papillae are the most sensitive and go first; fungiform may enlarge. Advanced: all lost, intense redness, swelling with tooth indentations on the borders.
* **Folic acid:** marked glossitis; fiery red; atrophy of filiform and fungiform papillae; often swollen; small cracks on the dorsum."""
            },
            {
                "title": "4. Connective Tissue, Metabolic and Infective Causes",
                "content": """### Connective Tissue Disease *(TOM p539-540)*
* **Scleroderma:** submucosal fibrosis after autoimmune obliteration of small vessels. Tongue scarred, shrunken, loses mobility and papillae; vivid color from circulatory disturbance; end stage: a stiff, reduced body in the floor of the mouth.
* **Lupus erythematosus:** isolated irregular areas of atrophy and ulceration from arteritis.
* **Dermatomyositis:** polymyositis with skin lesions. Mucosa dark red or bluish; tongue markedly swollen early, then harder, atrophic late.

### Diabetes *(TOM p540)*
Vascular change in the sub-papillary capillary plexus lowers nutrition of the papillae: atrophic glossitis. **Central papillary atrophy**, with low flat papillae just anterior to the circumvallate row, is associated.

### Infections *(TOM p540)*
| Infection | Tongue |
| :--- | :--- |
| **Secondary syphilis** | Mucus patches, single or multiple |
| **Tertiary syphilis** | Gumma; chronic interstitial glossitis: diffuse, non-ulcerating irregular induration, asymmetrical grooves, smooth atrophic dorsum; filiform and fungiform lost |
| **Zoster** | Numerous vesicles on the **ventral** surface |
| **Tuberculosis** | **Dorsum**; irregular ulcer, undermined borders, yellowish gray fibrinous cover; usually painful |

Peripheral vascular disease is listed in Table 19.3 but not described in the text *(TOM p530)*."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Filiform first, fungiform next** *(TOM p539)*.
* **Swollen early, stone late:** dermatomyositis; **small and stiff:** scleroderma *(TOM p539-540)*.

**Must-draw:** Four tongues: iron deficiency, pernicious anemia, pellagra and tertiary syphilis. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Iron Deficiency versus Pernicious Anemia (TOM p539)", "Feature|Iron deficiency|Pernicious anemia",
                 "First change|Tip and lateral borders|Filiform and fungiform atrophy",
                 "Color|Pale or fiery red|Fiery red",
                 "Tone|Not described|Flabby, reduced tone",
                 "Nerve symptoms|Not described|Paresthesia, disturbed taste"),
            _cmp("Secondary versus Tertiary Syphilis of the Tongue (TOM p540)", "Feature|Secondary|Tertiary",
                 "Lesion|Mucus patch|Gumma, interstitial glossitis",
                 "Surface|Single or multiple patches|Induration, grooves, smooth atrophic field"),
        ],
        "must_draw": "Four dorsal tongues: iron deficiency (bald tip and margins), pernicious anemia (smooth, flabby, all red), pellagra (red, swollen, tooth marks), tertiary syphilis (asymmetric grooves on a smooth indurated dorsum).",
        "viva_questions": _vq(
            "Where does atrophy begin in iron deficiency?|Tip and lateral borders [TOM p539]",
            "Name the features of Plummer-Vinson syndrome.|Atrophic glossitis, angular cheilitis, ulceration, dysphagia and nail dystrophy [TOM p539]",
            "Why is the tongue flabby in pernicious anemia?|Muscle tone is reduced [TOM p539]",
            "Which disease is niacin deficiency?|Pellagra [TOM p539]",
            "Which papillae are most sensitive in pellagra?|Filiform; they disappear first [TOM p539]",
            "Tongue in folic acid deficiency?|Fiery red, swollen, with small cracks on the dorsum [TOM p539]",
            "Tongue in end-stage scleroderma?|Stiff, reduced body in the floor of the mouth [TOM p540]",
            "What causes lingual ulcers in lupus?|Arteritis [TOM p540]",
            "How does the tongue change in dermatomyositis?|Swollen, then harder, then atrophic [TOM p540]",
            "Why is there glossitis in diabetes?|Vascular change in the sub-papillary capillary plexus lowers nutrition [TOM p540]",
            "Tongue lesion of secondary syphilis?|Mucus patch [TOM p540]",
            "In which disease does the gumma develop?|Tertiary syphilis, often in chronic interstitial glossitis [TOM p540]",
            "Which tongue surface shows zoster vesicles?|Ventral [TOM p540]",
            "Describe the tuberculous ulcer.|Dorsum, irregular, undermined borders, yellowish gray cover, painful [TOM p540]"
        )
    },
    {
        "id": "om_m19_glossodynia",
        "title": "Glossodynia",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "7 min read",
        "key_points": [
            "Glossalgia: painful tongue; glossopyrosis: burning tongue (TOM p540).",
            "Stomatodynia: the whole oral cavity is involved (TOM p540).",
            "Causes are local, systemic, neurological or idiopathic (TOM p540).",
            "The tongue may look changed or quite normal (TOM p540).",
            "Best treatment is removal of the local cause (TOM p540)."
        ],
        "clinical_pearl": "Only call it idiopathic after local, systemic and neurological causes are excluded; then think of depression, cancerophobia and neurosis (TOM p540).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Terms",
                "content": _PRED + """
* **Long Essay (15 Marks):** Discuss the etiology, clinical features and management of glossodynia.
* **Short Notes (5 Marks each):** (a) Glossodynia; (b) Causes of burning tongue; (c) Topical treatment of painful tongue.
* **Brief Answers (2 Marks each):** (1) Glossopyrosis; (2) Stomatodynia; (3) Electrogalvanic discharge; (4) Idiopathic glossodynia; (5) Lingual paresthesia.

### Terms *(TOM p540)*
| Term | Meaning |
| :--- | :--- |
| **Glossalgia** | Painful tongue |
| **Glossopyrosis** | Burning sensation in the tongue |
| **Lingual paresthesia or dysesthesia** | Just discomfort |
| **Stomatodynia, stomatopyrosis, oral dysesthesia** | Entire oral cavity involved |"""
            },
            {
                "title": "2. Local Causes",
                "content": """### Local Factors *(TOM p540)*
* **Habits:** excessive tobacco or drinking, uncontrolled tongue movements, bruxism.
* **Dental:** dentures, irritating clasps, recently fixed bridge.
* **Referred pain:** infected teeth or tonsils, Moeller's glossitis, periodontal disease.
* **Sensitizers:** peppermint oil in sweets (a volatile oil); primary and secondary sensitizers.
* **Tongue disorders:** geographic tongue, plicated tongue, lichen planus, median rhomboidal glossitis.
* **Electrogalvanic discharge:** dissimilar metallic restorations.
* **Atherosclerosis** of the lingual arteries.
* **Allergy:** denture base, metallic restoration, food, medication, mouthwash, dentifrice."""
            },
            {
                "title": "3. Systemic, Neurological and Idiopathic Causes",
                "content": """### Systemic *(TOM p540)*
Multiple myeloma, amyloidosis, muscular tension, hypoestrogenism, pernicious anemia, pellagra, diabetes, vitamin B deficiency, hyperacidity or hypoacidity, angioneurotic edema, mercurialism, prolonged antibiotic therapy, psychological problems, xerostomia, hypothyroidism.

### Neurological *(TOM p540)*
Trigeminal neuralgia, lingual nerve damage after surgery, glossopharyngeal neuralgia; possibly cerebrosclerosis and subclinical cerebrovascular accidents.

### Idiopathic (Essential) *(TOM p540)*
No cause found. Depression, cancerophobia and neurosis are the possible causes."""
            },
            {
                "title": "4. Clinical Features and Management",
                "content": """### Clinical Features *(TOM p540)*
* Described as pain, burning, tingling or numbness.
* Isolated, or one of a group of oral symptoms.
* With or without observable changes in the tongue.

### Management *(TOM p540)*
1. **Remove the local cause:** the best treatment.
2. **Muscular problems:** correct malocclusion or give a muscle relaxant such as diazepam (dose not given).
3. **Treat the systemic cause.**
4. **Surgical exploration** in glossodynia with neuropathy.
5. **Topical:** **0.5 percent diphenhydramine** alone, or mixed with **0.5 percent dyclonine** or lidocaine.

Burning mouth syndrome is covered with orofacial pain (TOM Chapter 15)."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **-algia pain, -pyrosis fire** *(TOM p540)*.
* **Two metals in one mouth:** think of galvanic pain *(TOM p540)*.

**Must-draw:** Flow chart: painful tongue, look, local cause, systemic tests, nerve test, idiopathic. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Terms for a Painful Tongue (TOM p540)", "Term|Area|Sensation",
                 "Glossalgia|Tongue|Pain",
                 "Glossopyrosis|Tongue|Burning",
                 "Lingual dysesthesia|Tongue|Discomfort",
                 "Stomatodynia|Whole oral cavity|Pain or burning"),
        ],
        "must_draw": "Flow chart from painful or burning tongue through local causes, systemic tests, neurological examination to idiopathic, with the treatment beside each step.",
        "viva_questions": _vq(
            "Define glossalgia.|Painful tongue [TOM p540]",
            "Define glossopyrosis.|Burning sensation in the tongue [TOM p540]",
            "What is stomatodynia?|The same symptom involving the entire oral cavity [TOM p540]",
            "Which sweet ingredient sensitizes the tongue?|Peppermint oil [TOM p540]",
            "What is electrogalvanic discharge due to?|Dissimilar metallic restorations [TOM p540]",
            "Which glossitis may refer pain?|Moeller's glossitis [TOM p540]",
            "Name endocrine causes.|Diabetes, hypothyroidism and hypoestrogenism [TOM p540]",
            "Name neurological causes.|Trigeminal and glossopharyngeal neuralgia, lingual nerve damage [TOM p540]",
            "When is it called idiopathic?|When no local, systemic or neurological cause is found [TOM p540]",
            "Which mental states are linked with it?|Depression, cancerophobia and neurosis [TOM p540]",
            "Best treatment?|Removal of the local cause [TOM p540]",
            "Which muscle relaxant is named?|Diazepam [TOM p540]",
            "Give the topical mixture.|0.5 percent diphenhydramine alone or with 0.5 percent dyclonine or lidocaine [TOM p540]"
        )
    },
    {
        "id": "om_m19_dyskinesia",
        "title": "Dyskinesia of the Tongue",
        "badge": "Short Notes Model",
        "category": _CAT,
        "reading_time": "7 min read",
        "key_points": [
            "Dyskinesia is impairment of voluntary motion with incomplete or partial movements (TOM p540).",
            "Generalized disease: Huntington's chorea, Tourette's syndrome, chorea minor (TOM p540).",
            "Amyotrophic lateral sclerosis passes through early, middle and late stages in the tongue (TOM p541).",
            "Buccolingual masticatory syndrome: repetitive non-rhythmic movements at normal speed (TOM p541).",
            "Bon-bon sign with lip smacking and tremor is the rabbit syndrome (TOM p541)."
        ],
        "clinical_pearl": "Ask about drugs when a patient's tongue darts in and out: tardive dyskinesia is a drug effect (extra; the signs themselves are TOM p541).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definition",
                "content": _PRED + """
* **Long Essay (15 Marks):** Classify the neurological disorders of the tongue and describe dyskinesia.
* **Short Notes (5 Marks each):** (a) Buccolingual masticatory syndrome; (b) Tongue in amyotrophic lateral sclerosis; (c) Tongue in chorea.
* **Brief Answers (2 Marks each):** (1) Dyskinesia; (2) Fly-catcher's tongue; (3) Rabbit syndrome; (4) Vermicular movements; (5) Tourette's syndrome.

### Formal Verbatim Definition
> **Dyskinesia (TOM p540):** "It is defined as an impairment of voluntary motion, causing movements that are incomplete or only partial.\""""
            },
            {
                "title": "2. Generalized Neurological Disease",
                "content": """### Three Diseases *(TOM p540-541)*
| Disease | Nature | Tongue |
| :--- | :--- | :--- |
| **Huntington's chorea** | Hereditary; progressive degeneration of nerve elements; choreiform hyperkinesia with grimacing | Involuntary movements; speech affected early |
| **Gilles de la Tourette's syndrome** | Motor incoordination, tics, **echolalia and coprolalia** | Bizarre facial tics, tongue protrusion, lip licking |
| **Chorea minor** | Childhood; rapid, irregular, aimless involuntary movements of extremities, face and trunk | Protruded quickly and rapidly withdrawn, to avoid being bitten |"""
            },
            {
                "title": "3. Amyotrophic Lateral Sclerosis",
                "content": """### Mechanism *(TOM p541)*
Chronic, progressive, cause unknown. **Demyelination of the corticobulbar tracts** and degeneration of cranial nerve motor nuclei: atrophy and fasciculation of wasted muscle. Palate, pharynx and tongue are commonly affected.

**Symptoms:** slurred speech; choking on solids and drinks.

### Stages in the Tongue *(TOM p541)*
1. **Early:** hypoglossal involvement: flaccidity, symmetric weakness, slow movement, atrophy.
2. **Middle:** gradual generalized weakening with **spasticity**; reduced rate, range and force of articulation.
3. **Late:** virtually unintelligible articulation."""
            },
            {
                "title": "4. Buccolingual Masticatory Syndrome",
                "content": """### Features *(TOM p541)*
Repetitive, **non-rhythmic** abnormal movements at the speed of normal voluntary movement.

* **Spontaneous dyskinesia:** movement of the mandible and protrusion of tongue or lips.
* **Tardive dyskinesia:**
  * **Vermicular movements:** fine tremors and fasciculations.
  * **Fly-catcher's tongue or bon-bon sign:** rapid darting movements.
  * **Rabbit syndrome:** bon-bon sign with smacking and constant lip tremor.

No treatment is given in the source."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Worm, fly-catcher, rabbit:** the three animals of tardive dyskinesia *(TOM p541)*.
* **In and out fast:** chorea minor *(TOM p541)*.

**Must-draw:** Table-diagram of the named tongue movements. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Chorea Minor versus Huntington's Chorea (TOM p540-541)", "Feature|Chorea minor|Huntington's chorea",
                 "Age|Childhood|Not stated; hereditary",
                 "Course|Not stated|Progressive degeneration",
                 "Tongue|Quick protrusion and withdrawal|Involuntary movement, early speech change"),
        ],
        "must_draw": "Four labelled mouths: worm-like fasciculation, darting fly-catcher's tongue, rabbit syndrome with lip tremor, chorea minor with quick withdrawal.",
        "viva_questions": _vq(
            "Define dyskinesia.|Impairment of voluntary motion causing incomplete or partial movements [TOM p540]",
            "Name three generalized diseases with lingual dyskinesia.|Huntington's chorea, Tourette's syndrome and chorea minor [TOM p540]",
            "What are echolalia and coprolalia part of?|Gilles de la Tourette's syndrome [TOM p540]",
            "Why is the tongue quickly withdrawn in chorea minor?|To prevent biting by involuntary jaw movements [TOM p541]",
            "What is demyelinated in amyotrophic lateral sclerosis?|Corticobulbar tracts [TOM p541]",
            "Which muscles are commonly affected in it?|Palate, pharynx and tongue [TOM p541]",
            "What marks the middle stage?|Weakness with spasticity [TOM p541]",
            "What marks the late stage?|Virtually unintelligible articulation [TOM p541]",
            "What is the speed of buccolingual masticatory movements?|That of normal voluntary movements [TOM p541]",
            "What are vermicular movements?|Fine tremors and fasciculations of the tongue [TOM p541]",
            "What is the bon-bon sign?|Rapid darting movements, or fly-catcher's tongue [TOM p541]",
            "What is rabbit syndrome?|Bon-bon sign with lip smacking and constant lip tremor [TOM p541]"
        )
    },
    {
        "id": "om_m19_paralysis_taste",
        "title": "Paralysis of the Tongue, Oropharyngeal Dysphagia and Taste Disorders",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "8 min read",
        "key_points": [
            "Glossoplegia usually follows unilateral injury of the hypoglossal nucleus or nerve (TOM p541).",
            "On protrusion the tongue deviates to the paralyzed side (TOM p541).",
            "At rest in the floor of the mouth it may curl slightly to the healthy side (TOM p541).",
            "Dysphagia film: contrast retained in the valleculae, dilated pyriform sinuses (TOM p541).",
            "Dysgeusia: persistent abnormal taste; hypogeusia: diminished taste (TOM p542)."
        ],
        "clinical_pearl": "The tongue points to the side of the lesion when it is put out, and away from it when it lies in the mouth (TOM p541).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": _PRED + """
* **Long Essay (15 Marks):** Describe the causes, clinical features and associated syndromes of paralysis of the tongue.
* **Short Notes (5 Marks each):** (a) Glossoplegia; (b) Oropharyngeal dysphagia; (c) Dysgeusia; (d) Syndromes with tongue paralysis.
* **Brief Answers (2 Marks each):** (1) Deviation of the tongue; (2) Phantom taste; (3) Hypogeusia; (4) Drugs that alter taste; (5) Jackson-MacKenzie syndrome.

### Formal Verbatim Definition
> **Dysgeusia and hypogeusia (TOM p542):** "Dysgeusia is persistent abnormal taste and hypogeusia is diminished taste sensation.\""""
            },
            {
                "title": "2. Paralysis (Glossoplegia)",
                "content": """### Causes *(TOM p541)*
Unilateral injury of the nucleus in the medulla or the peripheral hypoglossal nerve: acute anterior poliomyelitis, infectious polyneuritis, neurofibromatosis, syringobulbia, irradiation of head and neck, compression by a tortuous internal carotid artery.

### Clinical Features *(TOM p541)*
| Situation | What is seen |
| :--- | :--- |
| **Protruded** | Deviates to the **paralyzed** side; movement to the normal side weak or absent |
| **At rest in the floor** | May curl slightly to the **healthy** side; backward movement on the healthy side impaired |
| **No atrophy** | Paralyzed side bulges, is higher and more voluminous |
| **With atrophy** | Paralyzed side smaller; curved to it with sickle-shaped deformity |
| **Bilateral** | Impaired lateral mobility; atrophy of both sides |

**Syndromes:** Dejerine (anterior bulbar), Jackson-MacKenzie (vagoaccessory-hypoglossal), Collet-Sicard, Duchenne, Mobius and Tapia."""
            },
            {
                "title": "3. Oropharyngeal Dysphagia",
                "content": """### Features *(TOM p541)*
* **Cause:** weakness of the tongue.
* **Symptoms:** aspiration while swallowing, nasal regurgitation, pharyngeal pain, inability to move the bolus into the pharynx.
* **Radiograph:** dilatation or atony of the pyriform sinuses and pharynx with **retention of contrast in the valleculae**."""
            },
            {
                "title": "4. Dysgeusia and Hypogeusia",
                "content": """### Causes *(TOM p542)*
| Group | Examples |
| :--- | :--- |
| **Local** | Candidiasis, oral galvanism, periodontitis, oral lichen planus, xerostomia |
| **Systemic** | Vitamin and nutritional deficiency, food allergy, Sjogren syndrome, liver dysfunction, Crohn's disease, depression, alcoholism, temporal arteritis, migraine, upper respiratory infection, chronic gastritis, head and neck radiation |
| **Drugs** | Anticoagulant, antihistamine, antihypertensive, antimicrobial, antipsychotic |

### Clinical Features *(TOM p542)*
* **Onset** sudden; promptly noticed by the patient.
* **Taste** metallic, foul or rancid.
* **Phantom taste:** altered taste that needs no stimulus.

**Management:** taste returns to normal when the cause is removed.

**Answers:** the pain may come without a stimulus, and food can set it off; hypogeusia is **diminished** taste. The text says no stimulus is required, then lists certain foods and liquids as stimulus; hypogeusia is "diminished" in the text but "absence" in the points to remember."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **It licks its wound:** the protruded tongue points to the lesion *(TOM p541; the phrase is extra)*.
* **Metallic, foul, rancid** *(TOM p542)*.

**Must-draw:** Paralyzed tongue at rest and on protrusion, without and with atrophy. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Paralyzed Tongue at Rest versus Protruded (TOM p541)", "Position|Direction",
                 "Protruded|Toward the paralyzed side",
                 "Resting in the floor of the mouth|Slightly toward the healthy side"),
            _cmp("Dysgeusia versus Hypogeusia (TOM p542)", "Feature|Dysgeusia|Hypogeusia",
                 "Meaning|Persistent abnormal taste|Diminished taste",
                 "Patient says|Metallic, foul, rancid|Food has less taste (extra)"),
        ],
        "must_draw": "Front views of the tongue: protruded and deviated to the paralyzed side; at rest curled to the healthy side; late sickle-shaped atrophic half.",
        "viva_questions": _vq(
            "What is glossoplegia?|Paralysis of the tongue [TOM p541]",
            "Which nerve is injured?|Hypoglossal, or its nucleus in the medulla [TOM p541]",
            "To which side does the protruded tongue deviate?|The paralyzed side [TOM p541]",
            "How does it lie at rest?|It may curl slightly to the healthy side [TOM p541]",
            "What deformity follows atrophy?|Sickle-shaped deformity toward the paralyzed side [TOM p541]",
            "How can an artery paralyze the tongue?|A tortuous internal carotid compresses the nerve [TOM p541]",
            "What is Jackson-MacKenzie syndrome?|Vagoaccessory-hypoglossal syndrome [TOM p541]",
            "What is Dejerine syndrome?|Anterior bulbar syndrome [TOM p541]",
            "Radiographic sign of oropharyngeal dysphagia?|Contrast retained in the valleculae [TOM p541]",
            "Define dysgeusia.|Persistent abnormal taste [TOM p542]",
            "What is phantom taste?|Altered taste without any stimulus [TOM p542]",
            "Name drug groups that alter taste.|Anticoagulants, antihistamines, antihypertensives, antimicrobials, antipsychotics [TOM p542]",
            "How do patients describe the taste?|Metallic, foul or rancid [TOM p542]",
            "What is the outcome after the cause is removed?|Taste returns to normal [TOM p542]"
        )
    },
    {
        "id": "om_m19_leukoplakia_tongue",
        "title": "Leukoplakia of the Tongue (Chronic Superficial Glossitis)",
        "badge": "Short Notes Model",
        "category": _CAT,
        "reading_time": "5 min read",
        "key_points": [
            "Leukoplakia of the tongue is called chronic superficial glossitis (TOM p542).",
            "Six S: smoking, syphilis, sharp tooth, sepsis, spirits, spices (TOM p542).",
            "Confined to the anterior two-thirds; spreads over the dorsum (TOM p542).",
            "Four stages: film, opaque white, warty nodules, carcinoma (TOM p542).",
            "Suspect carcinoma with local thickening, bleeding or pain (TOM p542)."
        ],
        "clinical_pearl": "Cancer usually starts in the fissure. Feel the depth of every crack in a white tongue (TOM p542).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": _PRED + """
* **Long Essay (15 Marks):** Describe the etiology, clinical features and staging of leukoplakia of the tongue.
* **Short Notes (5 Marks each):** (a) Chronic superficial glossitis; (b) Staging of leukoplakia of the tongue; (c) Six S.
* **Brief Answers (2 Marks each):** (1) Six S; (2) Stage I; (3) Stage III; (4) Signs of malignant change; (5) Site."""
            },
            {
                "title": "2. Etiology and Clinical Features",
                "content": """### Etiology: the Six S *(TOM p542)*
**S**moking, **S**yphilis, **S**harp tooth, **S**epsis, **S**pirits and **S**pices.

### Clinical Features *(TOM p542)*
* The tongue is one of the commonest sites of leukoplakia.
* **Site:** anterior two-thirds; gradually spreads on the dorsum.
* **Appearance:** milky-white patches; fissured and cracked as scarred tissue contracts under chronic inflammation.
* **In time:** atrophy follows hypertrophy; thickened papillae disappear, the white membrane wears off and the surface turns **smooth and red**."""
            },
            {
                "title": "3. Clinical Staging",
                "content": """### Four Stages *(TOM p542)*
| Stage | What is seen |
| :--- | :--- |
| **I** | Thin gray transparent film; the milky film may be widespread |
| **II** | Film turns opaque and white; soft at first, later cracks and fissures |
| **III** | Hyperplasia: small nodules and warty outgrowths; desquamation leaves smooth red shiny areas |
| **IV** | Clinically detectable **carcinoma**, usually in a fissure; suspect with local thickening, bleeding and pain |"""
            },
            {
                "title": "4. Diagnosis and Management",
                "content": """The book sends the reader to **Chapter 9 (oral premalignant lesions)** and **Chapter 8 (keratotic lesions)** for the rest, including treatment *(TOM p542)*. Use the leukoplakia topics of this portal for investigation and management."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Film, white, wart, cancer** *(TOM p542)*.
* **White going red is not healing** *(TOM p542)*.

**Must-draw:** Four tongues showing stages I to IV. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Stage II versus Stage III (TOM p542)", "Feature|Stage II|Stage III",
                 "Surface|Opaque white, later cracked|Nodules and warty outgrowth",
                 "Red areas|None described|Smooth red shiny after desquamation"),
        ],
        "must_draw": "Four dorsal tongues: gray transparent film; opaque white with cracks; warty nodules with red shiny areas; indurated ulcer in a fissure.",
        "viva_questions": _vq(
            "What is leukoplakia of the tongue called?|Chronic superficial glossitis [TOM p542]",
            "Name the six S.|Smoking, syphilis, sharp tooth, sepsis, spirits and spices [TOM p542]",
            "Which part of the tongue is affected?|Anterior two-thirds [TOM p542]",
            "How does the patch look?|Milky white with cracks and fissures [TOM p542]",
            "Why does the surface crack?|Contraction of scarred tissue from chronic inflammation [TOM p542]",
            "What happens in course of time?|Atrophy; the surface becomes smooth and red [TOM p542]",
            "What is stage I?|Thin gray transparent film [TOM p542]",
            "What is stage II?|Opaque white film, later cracked [TOM p542]",
            "What is stage III?|Small nodules and warty outgrowths with desquamation [TOM p542]",
            "What is stage IV?|Clinically detectable carcinoma [TOM p542]",
            "Where does the carcinoma usually begin?|In the fissure [TOM p542]",
            "When do you suspect carcinoma?|Local thickening, bleeding and pain [TOM p542]"
        )
    },
    {
        "id": "om_m19_carcinoma_pigmentation",
        "title": "Squamous Cell Carcinoma and Pigmentation of the Tongue",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "10 min read",
        "key_points": [
            "Most common oral carcinoma; 60 percent arise from the anterior two-thirds (TOM p542).",
            "Commonest site: lateral border and undersurface of the anterior two-thirds (TOM p543).",
            "First sign: painless mass or ulcer (TOM p543).",
            "Four varieties: ulcerative, warty, indurated plaque or mass, fissure (TOM p543).",
            "Growth within 2 cm of the jaw: hemimandibulectomy may be needed; 5-year survival not over 25 percent (TOM p544)."
        ],
        "clinical_pearl": "Palpate, do not only look: the tumor may infiltrate and fix the tongue with little change on the surface (TOM p543).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": _PRED + """
* **Long Essay (15 Marks):** Describe the etiology, clinical features, spread and management of carcinoma of the tongue.
* **Short Notes (5 Marks each):** (a) Clinical varieties of carcinoma of the tongue; (b) Spread of carcinoma of the tongue; (c) Pigmentation of the tongue; (d) Treatment by size and site.
* **Brief Answers (2 Marks each):** (1) Commonest site; (2) Cause of fetor oris; (3) Causes of death; (4) Doxorubicin and the tongue; (5) Lymph nodes of the posterior third."""
            },
            {
                "title": "2. Etiology and Clinical Features",
                "content": """### Causes *(TOM p542)*
Physical trauma, alcohol, tobacco smoke, candidiasis, syphilis, sepsis, chronic dental trauma, chronic superficial glossitis. It is the most common oral carcinoma: **60 percent** from the anterior two-thirds, the rest from the base.

### Clinical Features *(TOM p543)*
* **Age and sex:** middle and later decades, mean about **60 years**; males.
* **Site:** lateral border of the anterior two-thirds and undersurface. Posterior lesions are of **higher grade**, metastasize earlier and have a poor prognosis; anterior ones are found earlier.

| Symptom | Reason |
| :--- | :--- |
| **Painless mass or ulcer** | Commonest presentation; painful later when infected |
| **Salivation** | Increases with growth; blood stained late |
| **Fetor oris** | Saliva cannot be swallowed; bacterial stomatitis |
| **Sore throat** | Posterior lesions |
| **Immobility** | Infiltration of lingual muscle; worse when the floor is involved; speech suffers |
| **Hoarseness, dysphagia** | Posterior third with pharynx and larynx |"""
            },
            {
                "title": "3. Varieties and Progress",
                "content": """### Four Varieties *(TOM p543)*
1. **Ulcerative:** near the edge; irregular, raised everted edges, yellowish gray slough, indurated base.
2. **Warty growth:** broad indurated base, from excess proliferation of filiform papillae; rarely cauliflower-like.
3. **Indurated plaque or mass:** submucous plaque felt on palpation.
4. **Fissure:** chronic fissure that does not heal.

### Progress *(TOM p543)*
Begins as a superficially indurated ulcer with a slightly raised border; becomes a fungating exophytic mass (printed "fumigating") or infiltrates deeply with fixation and little surface change. Early cancer may look like a leukoplakic patch or a nodule.

### Causes of Death *(TOM p543-544)*
Cancerous cachexia, starvation, inhalation bronchopneumonia, asphyxia, hemorrhage from involved cervical nodes."""
            },
            {
                "title": "4. Spread",
                "content": """### Routes *(TOM p544)*
| Route | Anterior two-thirds | Posterior one-third |
| :--- | :--- | :--- |
| **Local** | Lateral margin to the floor of the mouth early; does not cross the midline | Tonsils, epiglottis, soft palate |
| **Lymphatic** | Submandibular nodes | Jugulodigastric group of the upper deep cervical nodes, both sides |

* **Tip:** submental; may also go to the jugulo-omohyoid nodes.
* **Blood:** rare and very late, only from the extreme posterior part."""
            },
            {
                "title": "5. Management",
                "content": """### Treatment by Size and Site *(TOM p544)*
| Situation | Treatment |
| :--- | :--- |
| **Under 1 cm** | Excision with a mucosal margin of **not less than 1 cm** |
| **Localized to the anterior two-thirds** | Partial or subtotal glossectomy |
| **Within 2 cm of the jaw** | Hemimandibulectomy may be required with the growth |
| **Over 1 cm, anterior two-thirds** | Preliminary **interstitial radiotherapy** |

**Prognosis:** 5-year survival not more than **25 percent**.

Other malignant tumors of the tongue are rare; see TOM Chapter 13."""
            },
            {
                "title": "6. Pigmentation of the Tongue",
                "content": """### Types *(TOM p545)*
* **Racial melanin:** various patterns.
* **Endogenous:** rarely seen on the dorsum because the epithelium is thick; jaundice may show through the thin ventral mucosa.
* **Exogenous:** very common on filiform papillae of normal, coated or hairy tongue: microbial growth, metabolic products, food debris, dyes of candy, beverages and rinses.
* **Doxorubicin hydrochloride:** pigments the tongue, urine, nail beds and skin folds.
* **Blood:** red cells around lingual varicosities give patchy bluish-red color.
* **Ranula:** thin covering looks greenish blue."""
            },
            {
                "title": "7. Viva Pearls & Must-Draw",
                "content": """* **One, one and two centimeters:** size, margin and distance from the jaw *(TOM p544)*.
* **Look under the tongue for jaundice** *(TOM p545)*.

**Must-draw:** Four varieties on the lateral border, with a node map for tip, body and base. """ + _VIEW
            }
        ],
        "comparisons": [
            _cmp("Carcinoma of Anterior versus Posterior Tongue (TOM p542-544)", "Feature|Anterior two-thirds|Posterior one-third",
                 "Share|60 percent|Remainder",
                 "Detection|Early|Late",
                 "Grade|Lower|Higher; early metastasis",
                 "Spread|Floor of the mouth; submandibular nodes|Tonsil, epiglottis, palate; jugulodigastric nodes, both sides",
                 "Symptoms|Painless ulcer, immobility|Sore throat, hoarseness, dysphagia"),
        ],
        "must_draw": "Four lateral borders: everted ulcer, warty growth, submucous plaque, non-healing fissure; neck map with submental, submandibular and jugulodigastric nodes joined to tip, body and base.",
        "viva_questions": _vq(
            "Which is the most common oral carcinoma?|Squamous cell carcinoma of the tongue [TOM p542]",
            "What share arises from the anterior two-thirds?|60 percent [TOM p542]",
            "Mean age at presentation?|About 60 years [TOM p543]",
            "Commonest site?|Lateral border of the anterior two-thirds and undersurface [TOM p543]",
            "Commonest presenting sign?|Painless mass or ulcer [TOM p543]",
            "Name the four varieties.|Ulcerative, warty, indurated plaque or mass, and fissure [TOM p543]",
            "Why is there fetor oris?|Unswallowed saliva and bacterial stomatitis [TOM p543]",
            "Describe the ulcer edge.|Raised and everted [TOM p543]",
            "How do patients die?|Cachexia, starvation, bronchopneumonia, asphyxia and hemorrhage [TOM p543-544]",
            "Does anterior carcinoma cross the midline?|No, according to the book [TOM p544]",
            "Which nodes drain a posterior third cancer?|Jugulodigastric, on both sides [TOM p544]",
            "Margin for a growth under 1 cm?|Not less than 1 cm of mucosa [TOM p544]",
            "When is hemimandibulectomy considered?|Growth within 2 cm of the jaw [TOM p544]",
            "Five-year survival?|Not more than 25 percent [TOM p544]",
            "Which drug pigments tongue, urine and nail beds?|Doxorubicin hydrochloride [TOM p545]",
            "Why is endogenous pigment rarely seen on the dorsum?|The epithelium is thick [TOM p545]"
        )
    },
]
