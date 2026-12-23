# -*- coding: utf-8 -*-
"""
TOM Reference Chapter 26 (Soft Tissue Calcifications, PDF p703-714) merged with
DMR Reference Chapter 32 (Soft Tissue Calcifications and Ossifications, PDF p790-804).
Every fact carries its book and PDF page. Where the books differ, both versions are kept.
TOM sends sialoliths to its Chapter 23 (salivary gland module); the sialolith topic here is DMR p795-797.

Topics
 1. Soft Tissue Calcification: Definition, Classification and General Features
 2. General Dystrophic Calcification of the Oral Region
 3. Calcified Lymph Nodes
 4. Tonsillolithiasis (Tonsillar Calculi)
 5. Cysticercosis
 6. Arterial Calcification: Carotid Artery, Monckeberg's Calcinosis and Plaque
 7. Sialoliths as Soft Tissue Calcifications
 8. Phleboliths
 9. Laryngeal Cartilage Calcification
10. Rhinoliths and Antroliths
11. Ossification of the Stylohyoid Ligament, Eagle's and Stylohyoid Syndromes
12. Osteoma Cutis
13. Localized (Traumatic) Myositis Ossificans
14. Progressive (Generalized) Myositis Ossificans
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


_CAT = "Oral Medicine: Trauma and Calcifications"
_PRED = "### Likely Questions (Predicted - No Past University Papers in Workspace)"
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p712, Marked TB; Others Predicted)"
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
        "id": "om_m26_" + tid, "title": title, "badge": badge, "category": _CAT,
        "reading_time": f"{max(5, round(words / 90))} min read",
        "key_points": points, "clinical_pearl": pearl, "sections": sections,
        "comparisons": comparisons, "must_draw": must_draw, "viva_questions": _vq(*viva),
    }


_LONG, _SHORT = "15-Mark Essay Model", "Short Essay Model"

CHAPTERS = [
    _topic("classification", "Soft Tissue Calcification: Definition, Classification and General Features", _LONG, [
        "Heterotopic calcification: calcium salts laid down in soft tissue in an unorganized way (TOM p703).",
        "Dystrophic: dead or damaged tissue, normal serum calcium and phosphate (DMR p790).",
        "Idiopathic: normal tissue, normal serum levels (TOM p706, DMR p795).",
        "Metastatic: normal tissue, raised serum calcium or phosphate; often bilateral and symmetrical (DMR p800).",
        "Soft tissue opacities are seen in 4 percent of panoramic films; add a view at right angles (DMR p790)."
    ], "Ask two questions: is the tissue healthy, and is the blood calcium normal? The two answers separate all three groups (TOM p703-708, DMR p790-800).", [
        _lq([("L", "Define and classify soft tissue calcifications. Write in detail about causes, clinical features, radiological features, differential diagnosis and management of calcified lymph nodes (TB)."),
             ("S", "(a) Dystrophic calcification; (b) Idiopathic calcification; (c) Metastatic calcification; (d) How to interpret a soft tissue opacity on a panoramic film."),
             ("B", "(1) Heterotopic calcification; (2) Heterotopic bone; (3) Two examples of idiopathic calcification; (4) Two causes of metastatic calcification.")],
            [("Heterotopic calcification", "The deposition of calcium salts, primarily calcium phosphate usually occurs in the skeleton. When it occurs in an unorganized fashion in soft tissue, it is referred to as Heterotopic calcification.", "TOM p703"),
             ("Dystrophic calcification", "Dystrophic calcification refers to calcification that forms in degenerating, diseased and dead tissue despite normal serum calcium and phosphate levels.", "DMR p790"),
             ("Idiopathic calcification", "The deposition of calcium in normal tissue despite normal serum calcium and phosphate level is referred to as idiopathic calcification.", "TOM p706"),
             ("Metastatic calcification", "Metastatic calcification results when minerals precipitate into normal tissue as a result of higher than normal serum calcium", "DMR p800"),
             ("Heterotopic", "The term heterotropic indicates that the bone has formed in an abnormal (extraskeletal) location.", "DMR p790")], _BOOK),
        _sec("2. Classification", """### Three Groups *(TOM p703, DMR p790)*

| Group | Members |
| :--- | :--- |
| **Dystrophic** | General dystrophic calcification of the oral regions; calcified lymph nodes; calcification in the tonsil; cysticercosis; arterial calcification |
| **Idiopathic** | Sialoliths; phleboliths; laryngeal cartilage calcification (DMR); rhinolith and antrolith |
| **Metastatic** | Ossification of the stylohyoid (styloid) ligament; osteoma cutis; myositis ossificans |

* **Arterial calcification:** TOM lists the **calcified carotid artery**. DMR divides it into **Monckeberg's medial calcinosis** and **calcified atherosclerotic plaque**.
* **Rhinolith:** in TOM it is in the chapter outline and text under idiopathic calcification, but not in the printed classification list."""),
        _sec("3. How the Three Groups Differ", """### Mechanism *(TOM p703, p706, p708; DMR p790, p795, p800)*

| Feature | Dystrophic | Idiopathic | Metastatic |
| :--- | :--- | :--- | :--- |
| **Tissue** | Degenerating, diseased or dead | Normal | Normal, previously undamaged |
| **Serum calcium and phosphate** | Normal | Normal | Raised |
| **Spread** | Localized to the site of injury | Not stated | Usually bilateral and symmetrical |
| **Examples of cause** | Blunt trauma, inflammation, injections, parasites | Chondrocalcinosis, phleboliths | See below |

### Causes of Metastatic Calcification
* **TOM p708:** excess blood calcium, particularly in "hyperthyroidism", which depletes the bone calcium. (Hyperparathyroidism fits this description; DMR prints that word.)
* **DMR p800:** raised calcium in **hyperparathyroidism** and **hypercalcemia of malignancy**; raised phosphate in **chronic renal failure**.
* **Deposits** occur in the **kidney, lungs, gastric mucosa and media of blood vessels** *(TOM p708, DMR p800)*."""),
        _sec("4. General Features", """### Heterotopic Bone *(DMR p790)*
* It may be compact bone, or show trabeculae and fatty marrow.
* **Size:** 1 mm to several centimeters. One or more may be present.
* **Causes:** post-traumatic ossification, bone produced by tumors, and diseases such as progressive myositis ossificans and ankylosing spondylitis.

### Clinical *(DMR p790)*
Often no significant signs or symptoms. Most are an **incidental finding** on a radiograph."""),
        _sec("5. Reading a Soft Tissue Opacity", """### Steps *(DMR p790)*
1. Soft tissue opacities are seen in **4 percent** of panoramic radiographs.
2. Next to bone, it may be hard to say whether the opacity is inside bone or in soft tissue. Take **another view at right angles**.
3. Know the anatomy: **lymph nodes, stylohyoid ligaments, blood vessels, laryngeal cartilages and the major salivary ducts**.
4. Judge the **location, number, distribution and shape**."""),
    ], [
        _cmp("Dystrophic, Idiopathic and Metastatic Calcification (TOM p703-708, DMR p790-800)", "Feature|Dystrophic|Idiopathic|Metastatic", "Tissue|Damaged or dead|Normal|Normal", "Serum calcium|Normal|Normal|Raised", "Typical example|Calcified lymph node|Phlebolith|Deposits in kidney and lung"),
        _cmp("TOM versus DMR on the Classification (TOM p703, DMR p790)", "Point|TOM|DMR", "Arteries|Calcified carotid artery|Monckeberg's calcinosis and atherosclerotic plaque", "Laryngeal cartilage|Not listed|Idiopathic group", "Cause of metastatic type|Prints hyperthyroidism|Hyperparathyroidism, malignancy, renal failure"),
    ], "Three columns for dystrophic, idiopathic and metastatic calcification, each showing the state of the tissue, the serum calcium and the members.", [
        "Define heterotopic calcification.|Deposition of calcium salts in soft tissue in an unorganized fashion [TOM p703]",
        "Which calcium salt is mainly deposited?|Calcium phosphate [TOM p703]",
        "Name the three groups of soft tissue calcification.|Dystrophic, idiopathic and metastatic [TOM p703]",
        "Serum calcium in dystrophic calcification?|Normal [DMR p790]",
        "Define idiopathic calcification.|Calcium in normal tissue despite normal serum calcium and phosphate [TOM p706]",
        "Define metastatic calcification.|Minerals precipitate in normal tissue because serum calcium or phosphate is raised [DMR p800]",
        "Three causes of metastatic calcification in DMR?|Hyperparathyroidism, hypercalcemia of malignancy and chronic renal failure [DMR p800]",
        "Which organs show metastatic deposits?|Kidney, lungs, gastric mucosa and the media of blood vessels [TOM p708, DMR p800]",
        "How are metastatic calcifications distributed?|Usually bilaterally and symmetrically [DMR p800]",
        "How often are soft tissue opacities seen on panoramic films?|In 4 percent [DMR p790]",
        "How do you tell a soft tissue opacity from one in bone?|Take another view at right angles [DMR p790]",
        "In which group is a phlebolith?|Idiopathic [TOM p703, DMR p790]",
        "In which group is myositis ossificans placed?|Metastatic [TOM p703, DMR p790]",
        "In which group is cysticercosis placed?|Dystrophic [TOM p703, DMR p790]",
        "Causes of tissue damage behind dystrophic calcification?|Blunt trauma, inflammation, injections, parasites and disease [DMR p790]",
        "Size range of heterotopic bone deposits?|1 mm to several centimeters [DMR p790]"]),

    _topic("general_dystrophic", "General Dystrophic Calcification of the Oral Region", _SHORT, [
        "Calcium salts precipitate in chronically inflamed, dead or dying tissue (TOM p703).",
        "Needs high local phosphatase, local alkalinity and anoxia (TOM p703, DMR p791).",
        "Most frequent form of pathologic calcification (TOM p703).",
        "Oral sites: gingiva, tongue, cheek and lymph nodes (TOM p703, DMR p791).",
        "Film: fine grains, rarely above 0.5 cm, often in a long-standing inflamed cyst (TOM p703, DMR p791)."
    ], "Fine white grains inside an old, infected cyst are a common picture of dystrophic calcification (TOM p703, DMR p791).", [
        _lq([("S", "(a) General dystrophic calcification of the oral region; (b) Mechanism of dystrophic calcification."),
             ("B", "(1) Role of phosphatase; (2) Oral sites of dystrophic calcification; (3) Radiographic appearance.")],
            [("Dystrophic calcification", "When calcium salt precipitates into the primary site of chronic inflammatory dead and dying tissue, it is called dystrophic calcification.", "TOM p703")]),
        _sec("2. Mechanism", """### Local Conditions *(TOM p703, DMR p791)*
* **High local concentration of phosphatase**, as in normal bone calcification.
* **Increase in local alkalinity** *(DMR p791)*.
* **Anoxic conditions** within the inactive or devitalized tissue."""),
        _sec("3. Clinical Features", """### Sites *(TOM p703, DMR p791)*
* **General:** areas of tuberculosis, necrosis, blood vessels in arteriosclerosis, scars and areas of fatty degeneration.
* **Oral:** gingiva, tongue, cheek; DMR adds lymph nodes.

### Signs and Symptoms *(TOM p703, DMR p791)*
* It is usually **asymptomatic**.
* The overlying tissue may be **enlarged and ulcerated** (occasionally, per DMR).
* A **solid mass** of calcium salts may be palpable."""),
        _sec("4. Radiographic Features", """### On the Film *(TOM p703, DMR p791)*
* **Site:** long-standing, chronically inflamed **cysts**.
* **Appearance:** barely perceptible **fine grains**, sparse and diffuse, up to larger irregular particles.
* **Size and number:** single or multiple; rarely exceed **0.5 cm** in diameter.
* **Internal structure:** homogeneous, or with punctate areas *(DMR p791)*.
* **Margins:** irregular or indistinct.

Neither book gives a separate treatment for this form."""),
    ], [
        _cmp("Dystrophic Calcification versus Calcified Lymph Node on Film (TOM p703-704)", "Feature|General dystrophic|Calcified lymph node", "Size|Rarely above 0.5 cm|Not stated; round or oblong mass", "Look|Fine grains|Mass of coral or cauliflower", "Outline|Irregular or indistinct|Well-defined, irregular or lobulated"),
    ], "Section through chronically inflamed tissue with the three local conditions, beside a film of a cyst that contains fine radiopaque grains.", [
        "Which form of pathologic calcification is the most frequent?|Dystrophic calcification [TOM p703]",
        "Which enzyme is high at the site?|Phosphatase [TOM p703, DMR p791]",
        "What is the oxygen state of the tissue?|Anoxic [TOM p703, DMR p791]",
        "What change in local pH does DMR add?|An increase in local alkalinity [DMR p791]",
        "Oral sites in TOM?|Gingiva, tongue and cheek [TOM p703]",
        "Which oral site does DMR add?|Lymph nodes [DMR p791]",
        "General sites of dystrophic calcification?|Tuberculosis, necrosis, arteriosclerotic vessels, scars and fatty degeneration [TOM p703, DMR p791]",
        "Symptoms?|It is asymptomatic [TOM p703]",
        "What may be felt on palpation?|A solid mass of calcium salts [TOM p703, DMR p791]",
        "What may happen to the overlying tissue?|Enlargement and ulceration [TOM p703, DMR p791]",
        "Commonest radiographic site?|Long-standing, chronically inflamed cysts [TOM p703, DMR p791]",
        "Radiographic appearance?|Fine, sparse and diffuse grains of radiopacity [TOM p703]",
        "Maximum usual size?|0.5 cm in diameter [TOM p703, DMR p791]",
        "Margins on film?|Irregular or indistinct [TOM p703, DMR p791]"]),

    _topic("lymph_nodes", "Calcified Lymph Nodes", _LONG, [
        "Dystrophic calcification after chronic, usually granulomatous, infection; tuberculosis is the classic cause (TOM p703-704, DMR p791).",
        "Submandibular and cervical nodes; symptomless, hard, round or oblong and mobile (TOM p704, DMR p791).",
        "Film: at or below the inferior border near the angle; mass of coral, cauliflower outline (TOM p704, DMR p791-792).",
        "Sialolith is painful and smooth; phlebolith is small with rings (TOM p704, DMR p792).",
        "TOM removes large nodes. DMR usually gives no treatment but looks for the cause (TOM p704, DMR p792)."
    ], "An irregular, cauliflower outline points to a node. A smooth outline with pain points to a sialolith (TOM p704, DMR p792).", [
        _lq([("L", "Write in detail about the causes, clinical features, radiological features, differential diagnosis and management of calcified lymph nodes (TB)."),
             ("S", "(a) Radiographic features of calcified lymph nodes; (b) Calcified node versus sialolith."),
             ("B", "(1) Causes of calcified nodes; (2) Mass of coral appearance; (3) Lymph node chaining; (4) Scrofula.")],
            [("Calcified lymph nodes", "These are the types of dystrophic calcification that occurs in lymph nodes following chronic infections.", "TOM p703"),
             ("Calcified lymph nodes (DMR)", "This occurs in lymph nodes that have been chronically inflamed because of various diseases (usually granulomatous disorders).", "DMR p791")], _BOOK),
        _sec("2. Causes and Pathology", """### Causes *(TOM p704, DMR p791)*

| Source | Diseases |
| :--- | :--- |
| **TOM** | Tuberculous lymphadenitis, actinomycosis, histoplasmosis, cat-scratch fever, other chronic inflammatory diseases |
| **DMR** | Tuberculosis (scrofula or cervical tuberculous adenitis), BCG vaccination, sarcoidosis, cat-scratch disease, lymphoma treated with radiation, fungal infections, metastases from distant calcifying neoplasms |

### Pathology *(DMR p791)*
Lymphoid tissue is replaced by **hydroxyapatite-like calcium salts** that nearly efface the nodal architecture."""),
        _sec("3. Clinical Features", """### Examination *(TOM p704, DMR p791)*
* **Site:** submandibular and cervical nodes (superficial and deep). Less often **preauricular and submental** *(DMR)*.
* **Symptoms:** usually none; an incidental finding on a panoramic film.
* **Number:** single, multiple or a **chain** of nodes.
* **Feel:** **hard, round or oblong** masses with a well-contoured, well-defined outline.
* **Fixity:** **mobile** on palpation."""),
        _sec("4. Radiographic Features", """### Site *(TOM p704, DMR p791)*
* Most commonly **behind or below the angle of the mandible** *(TOM)*.
* At or below the inferior border near the angle, or **between the posterior border of the ramus and the cervical spine** *(DMR)*.
* It may overlap the inferior part of the ramus. Cervical nodes are seen lower down. Rarely the node lies posterior to the ramus *(TOM)*.
* A series of nodes is called **lymph node chaining** *(DMR)*.

### Appearance *(TOM p704, DMR p792)*
* **Density:** opaque and well-defined; it may vary, with opaque and radiolucent parts.
* **Pattern:** patchy, with a **reticular arrangement of radiolucent lines or gaps**; sometimes **laminated**.
* **Mass of coral:** irregular heterogeneous opaque masses.
* **Margin:** well-defined, usually irregular, sometimes lobulated like a **cauliflower**.
* On a panoramic film a node may also cast a **ghost shadow** on the other side *(DMR p792, figure)*."""),
        _sec("5. Diagnosis, Differential Diagnosis and Management", """### Diagnosis *(TOM p704)*
A clinical diagnosis is **not possible**. The film gives the diagnosis: mass of coral, sometimes laminated.

### Differential Diagnosis *(TOM p704, DMR p792)*

| Lesion | How it differs |
| :--- | :--- |
| **Sialolith** | Painful, **smooth** outline, symptoms from the submandibular gland; **sialography** helps |
| **Phlebolith** | Smaller, **concentric** opaque and lucent rings; may look like a piece of a blood vessel |

### Management
* **TOM p704:** large calcified nodes should be **surgically removed**.
* **DMR p792:** usually **no treatment**; find the underlying cause, as it may need treatment (for example lymphoma)."""),
    ], [
        _cmp("Calcified Node, Sialolith and Phlebolith (TOM p704-706, DMR p792-799)", "Feature|Calcified node|Sialolith|Phlebolith", "Pain|No|Yes, at meals|No; throbbing possible", "Outline|Irregular, cauliflower|Smooth|Smooth, round or oval", "Inside|Patchy, coral-like|Homogeneous or layered|Rings with a lucent center", "Number|One, many or a chain|Usually one|Usually many"),
        _cmp("Treatment: TOM versus DMR (TOM p704, DMR p792)", "Book|Advice", "TOM|Surgical removal of large calcified nodes", "DMR|Usually none; determine the underlying cause"),
    ], "Side view of the mandible with a chain of cauliflower-shaped nodes below and behind the angle, compared with a smooth sialolith and a ringed phlebolith.", [
        "Which type of calcification occurs in lymph nodes?|Dystrophic [TOM p703]",
        "Commonest disease with calcified nodes?|Tuberculous lymphadenitis [TOM p704]",
        "Which vaccination can lead to calcified nodes?|BCG [DMR p791]",
        "Which treated tumor can leave calcified nodes?|Lymphoma treated with radiation therapy [DMR p791]",
        "Which nodes are usually involved?|Submandibular and cervical [TOM p704, DMR p791]",
        "Which nodes are less commonly involved?|Preauricular and submental [DMR p791]",
        "Are the nodes fixed or mobile?|Mobile [TOM p704, DMR p791]",
        "Commonest radiographic site?|Behind or below the angle of the mandible [TOM p704]",
        "Which name is given to a series of calcified nodes?|Lymph node chaining [DMR p791]",
        "Which two similes describe a calcified node on film?|Mass of coral and cauliflower [TOM p704, DMR p792]",
        "Can you diagnose it clinically?|No, it is not possible [TOM p704]",
        "How does a sialolith differ?|It is painful and has a smooth outline [TOM p704, DMR p792]",
        "How does a phlebolith differ?|It is smaller, with concentric opaque and lucent rings [TOM p704, DMR p792]",
        "Which investigation separates it from a sialolith?|Sialography [DMR p792]",
        "Treatment in TOM?|Surgical removal of large calcified nodes [TOM p704]",
        "Treatment in DMR?|Usually none, but find the underlying cause [DMR p792]"]),

    _topic("tonsilloliths", "Tonsillolithiasis (Tonsillar Calculi)", _SHORT, [
        "Dystrophic calcification in the tonsil after recurrent inflammation (TOM p704, DMR p792).",
        "Also called tonsillar calculi, tonsil concretions and tonsilloliths (TOM p704).",
        "Small stones are silent; large ones give pain, swelling, fetor and dysphagia (TOM p705, DMR p792).",
        "Panoramic film: speckled small opacities over the middle of the ramus (TOM p705, DMR p793).",
        "Large stones with symptoms are removed surgically (TOM p705, DMR p793)."
    ], "Small dots over the mid-ramus where the tongue shadow crosses it are in the tonsil until a right-angled view proves otherwise (TOM p705, DMR p793).", [
        _lq([("S", "(a) Tonsillolithiasis (TB); (b) Radiopacities over the mandibular ramus on a panoramic film."),
             ("B", "(1) Names for tonsillar calculi; (2) Speckled appearance; (3) Size range of tonsilloliths; (4) Giant tonsillolith.")],
            [("Tonsillar calculi", "Tonsillar calculi are formed when repeated bouts of inflammation enlarge the tonsillar crypts.", "DMR p792")], _BOOK),
        _sec("2. Pathogenesis", """### How It Forms *(TOM p704, DMR p792)*
1. Repeated inflammation of the tonsil **enlarges the crypts**.
2. **Dead bacteria and pus** are not fully cleared and act as a **nidus**.
3. **Dystrophic calcification** follows. TOM says the mechanism is similar to that of calcified lymph nodes."""),
        _sec("3. Clinical Features", """### Patient *(TOM p705, DMR p792)*
* **Age:** 20 to 68 years, more in the older group. **Women** are more commonly affected *(TOM)*.
* **Side:** unilateral or bilateral *(TOM)*.
* **History:** recurrent tonsillitis is a common feature *(TOM)*.

### Signs and Symptoms *(TOM p705, DMR p792)*
* **Small** calculi: no symptoms.
* **Large** calculi: pain, swelling and dysphagia. DMR adds **fetor oris** and a **foreign body feeling** on swallowing.
* **Palpation:** hard, yellow **submucosal** mass of the tonsil *(TOM)*; hard, round, white or yellow objects **projecting from the crypts** *(DMR)*.
* **Giant tonsilloliths** are rare. They stretch the lymphoid tissue and lead to **ulceration and extrusion** *(DMR)*."""),
        _sec("4. Radiographic Features", """### Panoramic Film *(TOM p705, DMR p793)*
* **Site:** middle of the mandibular ramus, where the image of the **dorsal surface of the tongue crosses the ramus** in the palatoglossal air space.
* **Appearance:** **speckled**; clusters of multiple small ill-defined opacities. DMR adds that it may be single.
* **Size:** **0.5 to 14.5 cm** in both books.
* **Density:** more radiopaque than cancellous bone and the same as **cortical** bone."""),
        _sec("5. Differential Diagnosis and Management", """### Differential Diagnosis
* **Radiopaque lesion in the ramus**, such as a **dense bone island**. A right-angled view (PA skull or **open Towne's**) shows that the calcification lies **medial** to the ramus *(TOM p705, DMR p793)*.
* DMR also lists **calcified granulomatous disease, syphilis, mycosis and lymphoma** *(DMR p793)*.

### Management *(TOM p705, DMR p793)*
Larger calcifications with symptoms are removed **surgically** (TOM heads this *enucleation*)."""),
    ], [
        _cmp("Tonsillolith versus Dense Bone Island (TOM p705, DMR p793; bone island details partly extra)", "Feature|Tonsillolith|Dense bone island", "Lies in|Tonsil, medial to the ramus|Ramus itself", "Number|Usually many small dots|Usually one (extra)", "Right-angled view|Outside the bone|Inside the bone"),
    ], "Side view of the ramus with a cluster of small opacities where the tongue shadow crosses it, beside a front view that shows the stones medial to the ramus.", [
        "Give three other names for tonsillolithiasis.|Tonsillar calculi, tonsil concretions and tonsilloliths [TOM p704, DMR p792]",
        "Which type of calcification is it?|Dystrophic [TOM p704]",
        "What acts as the nidus?|Dead bacteria and pus that were not fully resolved [DMR p792]",
        "Age range?|20 to 68 years [TOM p705, DMR p792]",
        "Which sex is more often affected?|Women [TOM p705]",
        "Which history is common?|Recurrent tonsillitis [TOM p705]",
        "Symptoms of a large tonsillolith?|Pain, swelling, dysphagia, fetor oris and foreign body feeling [TOM p705, DMR p792]",
        "What is felt on palpation?|A hard, yellow submucosal mass of the tonsil [TOM p705]",
        "Where is it seen on a panoramic film?|Middle of the ramus where the dorsum of the tongue crosses it [TOM p705, DMR p793]",
        "Which word describes the appearance?|Speckled [TOM p705]",
        "Size range printed in the books?|0.5 to 14.5 cm [TOM p705, DMR p793]",
        "Its density compared with bone?|Same as cortical bone and more than cancellous bone [TOM p705, DMR p793]",
        "Which view separates it from a lesion in the ramus?|PA skull or open Towne's view [TOM p705, DMR p793]",
        "Four other differentials in DMR?|Calcified granulomatous disease, syphilis, mycosis and lymphoma [DMR p793]",
        "Treatment?|Surgical removal of larger calcifications with symptoms [TOM p705, DMR p793]"]),

    _topic("cysticercosis", "Cysticercosis", _SHORT, [
        "Larvae of Taenia solium, the pork tapeworm, settle in the tissues (TOM p705, DMR p793).",
        "Dead larvae scar and calcify in about 3 months (DMR p793).",
        "Small nodules in masseter, suprahyoid muscles, buccal mucosa and lip (TOM p705, DMR p794).",
        "Film: many well-defined elliptical opacities like grains of rice (DMR p794).",
        "Anthelmintic early; calcified larvae in oral tissue are harmless (DMR p794)."
    ], "Many rice-grain opacities spread through the muscles are cysticerci. A single one near Wharton's duct can pass for a sialolith (DMR p793-794).", [
        _lq([("S", "(a) Cysticercosis (TB); (b) Radiographic features of cysticercosis."),
             ("B", "(1) Causative parasite; (2) Cysticercus cellulosae; (3) Grains of rice appearance; (4) Cysticercosis versus sialolith.")],
            [("Cysticerci (origin)", "When eggs or gravid proglottids from Taenia solium (pork tapeworm) are ingested by humans, their covering is digested in stomach and larval form (Cysticercuscellulosae) of the parasite is hatched.", "TOM p705")], _BOOK),
        _sec("2. Life Cycle in the Patient", """### Steps *(TOM p705, DMR p793)*
1. Eggs or **gravid proglottids** of *Taenia solium* are swallowed.
2. The covering is digested in the **stomach** and the larva (*Cysticercus cellulosae*) hatches.
3. Larvae penetrate the mucosa and enter **blood vessels and lymphatics**.
4. They spread over the body. DMR: they prefer the **brain, muscle, skin and heart**; in the mouth, the **muscles of mastication**.
5. The larva dies. The space is replaced by **fibrous tissue**, which may calcify *(TOM)*. The dead larva is treated as a foreign body: **granuloma, scarring and calcification in about 3 months** *(DMR)*."""),
        _sec("3. Clinical Features", """### By Severity *(TOM p705, DMR p794)*

| Form | Features |
| :--- | :--- |
| **Mild** | Completely asymptomatic |
| **Severe (TOM), moderate (DMR)** | Mild to severe gastrointestinal upset, epigastric pain, severe nausea and vomiting |
| **Nervous system** | Convulsions or seizures, irritability, loss of consciousness; DMR adds headache, visual disturbance and **acute obstructive hydrocephalus** |

### Oral and Perioral *(TOM p705, DMR p794)*
* **Multiple small nodules** in the masseter and suprahyoid muscles, buccal mucosa and lip.
* Palpable **firm** mass up to **1 cm** *(TOM)*.
* Well circumscribed, **soft fluctuant** swellings that resemble a **mucocele** *(DMR)*."""),
        _sec("4. Radiographic Features", """### On the Film *(TOM p705, DMR p794)*
* A **living larva is not visible** *(DMR)*.
* **Site:** muscles of mastication and facial expression, suprahyoid muscles and postcervical musculature.
* **Shape:** elongated, elliptical or ovoid; resembles **grains of rice** *(DMR)*.
* **Margin and inside:** well-defined, homogeneous and radiopaque. Multiple."""),
        _sec("5. Differential Diagnosis and Management", """### Differential Diagnosis
**Sialolith:** not multiple *(TOM p705)*; not as small, and without wide spread to brain and muscles *(DMR p794)*.

### Management
* **TOM p705:** medical management by the physician.
* **DMR p794:** an **anthelmintic** in the initial stage. Once the larvae have settled and calcified in the oral tissues they are **harmless**."""),
    ], [
        _cmp("Cysticercosis versus Sialolith (TOM p705, DMR p793-794)", "Feature|Cysticercosis|Sialolith", "Number|Multiple, widespread|Usually one", "Shape|Rice grain, elliptical|Cylindrical, oval or round", "Site|Muscles|Duct or gland", "Other signs|Gastrointestinal upset, seizures|Swelling at meals"),
        _cmp("Nodule in the Mouth: TOM versus DMR (TOM p705, DMR p794)", "Book|Description", "TOM|Firm mass up to 1 cm", "DMR|Soft fluctuant swelling like a mucocele"),
    ], "Flow from swallowed egg to calcified larva, with a side view of the jaw that shows rice-grain opacities in the muscles.", [
        "Causative parasite?|Taenia solium, the pork tapeworm [TOM p705, DMR p793]",
        "Name the larval form.|Cysticercus cellulosae [TOM p705, DMR p793]",
        "Where does the larva hatch?|In the stomach [TOM p705, DMR p793]",
        "How does the larva spread?|Through blood vessels and lymphatics [TOM p705, DMR p793]",
        "Preferred sites in the body?|Brain, muscle, skin and heart [DMR p793]",
        "How long does calcification take after the larva dies?|About 3 months [DMR p793]",
        "Can a living larva be seen on a radiograph?|No [DMR p794]",
        "Which oral sites show nodules?|Masseter, suprahyoid muscles, buccal mucosa and lip [TOM p705, DMR p794]",
        "Size of the palpable mass?|Up to 1 cm in diameter [TOM p705]",
        "Which lesion can the soft swelling resemble?|A mucocele [DMR p794]",
        "Nervous system features?|Convulsions, irritability and loss of consciousness [TOM p705]",
        "Which simile describes the film?|Grains of rice [DMR p794]",
        "How does it differ from a salivary stone?|Cysticerci are multiple [TOM p705]",
        "Drug group used early?|Anthelmintic [DMR p794]",
        "Are calcified larvae in oral tissue harmful?|No [DMR p794]"]),

    _topic("arterial", "Arterial Calcification: Carotid Artery, Monckeberg's Calcinosis and Plaque", _LONG, [
        "TOM describes the calcified carotid artery (atheroma); DMR separates Monckeberg's calcinosis from plaque (TOM p705, DMR p794-795).",
        "Monckeberg's: medial coat; parallel lines, pipe stem or tram track; ring in cross section (DMR p794).",
        "Plaque: intima, at the carotid bifurcation, beside the hyoid and C3-C4 (DMR p795).",
        "Triticeous cartilage is the main mimic: single, small and uniform (DMR p795, p799).",
        "A diabetic patient with carotid calcification can suffer a stroke; refer (TOM p706, DMR p795)."
    ], "You may be the first to see a stroke risk. An irregular vertical opacity beside C3-C4 on a panoramic film means referral to a physician (DMR p795).", [
        _lq([("L", "Describe arterial calcifications seen on dental radiographs. Add their differential diagnosis and importance."),
             ("S", "(a) Calcified carotid artery; (b) Monckeberg's medial calcinosis; (c) Calcified atherosclerotic plaque."),
             ("B", "(1) Pipe stem appearance; (2) Atheroma; (3) Sturge-Weber syndrome and arteries; (4) Triticeous cartilage versus plaque.")],
            [("Monckeberg's medial calcinosis", "This is characterized by the fragmentation, degeneration and eventual loss of elastic fibers followed by the deposition of calcium within the medial coat of the vessel.", "DMR p794"),
             ("Calcified atherosclerotic plaque", "This is found in the extracranial carotid vasculature and is a major contributing source of cerebrovascular embolic and occlusive disease.", "DMR p795"),
             ("Arterial calcification", "Arterial wall may calcify in all forms of arteriosclerosis with deposition of calcium salts within the medial coat of the vessels.", "TOM p705")]),
        _sec("2. Calcified Carotid Artery (TOM)", """### Causes *(TOM p705)*
* Also called **atheroma**.
* It follows an **inflammatory process** in the vessel wall.
* Also found in **Sturge-Weber syndrome** and **diabetes mellitus**.

### Features *(TOM p705-706)*
* **Clinical:** usually no sign or symptom. Clinical diagnosis is not possible.
* **Site:** soft tissue **below the angle of the mandible**, between the **hyoid** and the **cervical spine**.
* **Appearance:** a **pair of thin opaque lines**, straight or tortuous; or amorphous or punctate calcification.
* **Cross section:** the calcified wall appears as a radiopaque **circle**.
* **Stroke:** a diabetic patient with calcification in the carotid region that leads to macrovascular atherosclerosis can suffer a stroke.

### Management *(TOM p706)*
No treatment is required. Take **special care for stroke**."""),
        _sec("3. Monckeberg's Medial Calcinosis (DMR)", """### Pathology *(DMR p794)*
Elastic fibers fragment, degenerate and are lost. Calcium is then deposited in the **medial coat**. DMR calls it arteriosclerosis.

### Clinical *(DMR p794)*
* At first most patients are asymptomatic.
* Later: **cutaneous gangrene, peripheral vascular disease and myositis** from vascular insufficiency.
* **Sturge-Weber syndrome:** intracranial arterial calcification.

### Radiographic *(DMR p794)*
* The **facial or carotid artery** may be seen on a panoramic film.
* **Side view:** parallel pair of thin lines, straight or tortuous: **pipe stem or tram track**.
* **Cross section:** circular **ring**.

### Management *(DMR p794)*
* Evaluate for **occlusive arterial disease**.
* Consider **hyperparathyroidism**, as medial calcinosis often develops as a metastatic calcification in it."""),
        _sec("4. Calcified Atherosclerotic Plaque (DMR)", """### Site and Pathology *(DMR p795)*
* Dystrophic calcification within the **intima** as the plaque evolves.
* It first develops at the **arterial bifurcation**, where endothelial damage is greater.

### Radiographic *(DMR p795)*
* Neck soft tissue next to the **greater cornu of the hyoid** and **C3, C4** or the space between them.
* **Heterogeneous, multiple, irregular** opacities, sharply defined, in a **vertical linear** distribution.

### Management *(DMR p795)*
Refer to the physician for **cerebrovascular and cardiovascular workup**."""),
        _sec("5. Differential Diagnosis", """### What Else Could It Be
* **Other calcific deposits:** the **linear** nature of arterial calcification is distinctive *(TOM p706, DMR p794)*.
* **Calcified triticeous cartilage:** uniform size, shape and location *(DMR p795)*. It is **solitary** *(DMR p799)*.
* On DMR p795 the heading of this paragraph prints "Atheromatous Plaque" as the differential of the plaque itself. The text describes the triticeous cartilage."""),
    ], [
        _cmp("Monckeberg's Calcinosis versus Atherosclerotic Plaque (DMR p794-795)", "Feature|Monckeberg's|Plaque", "Coat|Media|Intima", "Vessel|Facial or carotid|Carotid bifurcation", "Film|Pipe stem, tram track, ring|Irregular, multiple, vertical", "Risk|Peripheral vascular disease|Cerebral embolism and occlusion", "Action|Check occlusive disease, hyperparathyroidism|Cerebrovascular and cardiovascular workup"),
        _cmp("Plaque versus Triticeous Cartilage (DMR p795, p799)", "Feature|Plaque|Triticeous cartilage", "Number|Multiple|Solitary", "Shape|Irregular|Uniform, smooth", "Size|Variable (extra)|7 to 9 mm by 2 to 4 mm", "Action|Refer|None"),
        _cmp("TOM versus DMR on Treatment (TOM p706, DMR p794-795)", "Book|Advice", "TOM|No treatment, only special care for stroke", "DMR|Vascular evaluation and referral"),
    ], "Two artery sections, one with calcium in the media and one with plaque in the intima, beside a panoramic view of the neck with the hyoid and C3-C4.", [
        "Another name for calcified carotid artery in TOM?|Atheroma [TOM p705]",
        "In which coat does TOM place the calcium?|The medial coat [TOM p705]",
        "Which syndrome is linked with arterial calcification?|Sturge-Weber syndrome [TOM p705, DMR p794]",
        "Which endocrine disease is linked with it?|Diabetes mellitus [TOM p705]",
        "Where does the calcified carotid lie on a panoramic film?|Below the angle, between the hyoid bone and the cervical spine [TOM p705-706]",
        "Name the two patterns of arterial calcification.|Monckeberg's medial calcinosis and calcified atherosclerotic plaque [DMR p794]",
        "What happens to the elastic fibers in Monckeberg's?|They fragment, degenerate and are lost [DMR p794]",
        "Two names for the parallel line picture?|Pipe stem and tram track [DMR p794]",
        "How does the artery look in cross section?|A radiopaque ring or circle [TOM p706, DMR p794]",
        "Late effects of medial calcinosis?|Cutaneous gangrene, peripheral vascular disease and myositis [DMR p794]",
        "Which endocrine disease should be considered in medial calcinosis?|Hyperparathyroidism [DMR p794]",
        "In which coat does plaque calcify?|The intima [DMR p795]",
        "Where does plaque first develop?|At the arterial bifurcation [DMR p795]",
        "Vertebral level of a carotid plaque?|C3, C4 or the space between them [DMR p795]",
        "Which cartilage mimics a plaque?|Calcified triticeous cartilage [DMR p795, p799]",
        "What do you do when you see a plaque?|Refer for cerebrovascular and cardiovascular workup [DMR p795]",
        "What can happen to a diabetic patient with carotid calcification?|A stroke [TOM p706]"]),

    _topic("sialoliths", "Sialoliths as Soft Tissue Calcifications", _LONG, [
        "TOM sends sialoliths to its Chapter 23; this topic is DMR p795-797 (TOM p706).",
        "Submandibular 83, parotid 10 and sublingual 7 percent (DMR p796).",
        "Under 20 percent of submandibular and 40 percent of parotid stones are radiolucent (DMR p796).",
        "Occlusal view at half exposure is best for the distal part of Wharton's duct (DMR p796).",
        "No sialography if a plain film shows the stone in the distal duct (DMR p797)."
    ], "Halve the exposure when you look for a stone: a normal exposure can burn it out of the film (DMR p796; the reason is partly extra).", [
        _lq([("L", "Describe the etiology, clinical features, imaging and differential diagnosis of sialoliths."),
             ("S", "(a) Why stones favor the submandibular gland; (b) Radiographic views for sialoliths; (c) Differential diagnosis of a sialolith; (d) Other causes of duct obstruction."),
             ("B", "(1) Radiolucent sialolith; (2) When sialography is avoided; (3) Mucous plug; (4) Lithotripsy.")],
            [("Sialolithiasis", "Sialolithiasis is the formation of calcified obstruction within the salivary duct, resulting in chronic retrograde infection because of a decreased salivary flow.", "DMR p795")]),
        _sec("2. Formation", """### Why a Stone Forms *(DMR p795)*
* **Slow flow** and the physicochemical nature of saliva lead to a **nidus**, then calcium and phosphate salts precipitate.
* Types: **glandular** or **ductal**, in major or minor glands. Usually only one gland is involved.

### Why the Submandibular Gland *(DMR p795)*
* The gland and duct lie in a **dependent** position.
* Wharton's duct is **long, irregular and tortuous**, with **uphill** flow in its proximal part.
* The **orifice is much smaller** than the lumen.
* The saliva is **more viscous** with a **higher mineral** content.

### Structure *(DMR p795)*
* Laminated organic layers covered by **concentric calcified shells** of hydroxyapatite with octacalcium phosphate.
* Mainly calcium phosphate and carbon, with traces of magnesium, potassium, chloride and ammonium."""),
        _sec("3. Clinical Features", """### Who and Where *(DMR p796)*
* Middle age, slight predilection for **men**.
* **Submandibular 83 percent, parotid 10 percent, sublingual 7 percent**.
* Submandibular stones: about **half** in the distal duct, **20 percent** in the proximal duct, **30 percent** in the gland.
* **9 percent** have recurrent stones and **10 percent** have nephrolithiasis.

### Symptoms *(DMR p796)*
* None, or **pain and swelling** in the floor of the mouth and the gland, worse **at meals**.
* Partial blockage: pain and swelling subside gradually.
* Stones inside the gland cause **less severe** symptoms than those outside it or in the duct.
* **Pus** at the orifice, inflamed tender tissue, ulcerated mucosa. A peripheral stone may be **palpated**.
* **Minor glands:** rare; buccal mucosa near the commissure or the mandibular mucobuccal fold."""),
        _sec("4. Radiographic Features and Views", """### On the Film *(DMR p796)*
* **Duct stones** are usually **cylindrical**; also cigar-shaped, oval or round.
* **Hilus stones** are larger and more irregular.
* Homogeneously radiopaque, with evidence of **multiple layers**.
* **Radiolucent:** less than 20 percent of submandibular and 40 percent of parotid stones, because of low mineral content.

### Which View *(DMR p796-797)*

| View | Use |
| :--- | :--- |
| **Periapical** | The stone may be superimposed on premolar and molar apices |
| **Mandibular occlusal, half exposure** | **Best** for the distal part of Wharton's duct |
| **Lateral oblique or panoramic** | Posterior stones |
| **Periapical film in the buccal vestibule** | Parotid duct; reduced exposure, ray through the cheek |
| **AP skull with blown-out cheek, or open-mouth lateral skull** | Parotid duct |
| **Sialography** | Non-calcified stones: ductal **filling defect**, duct dilated proximal to the obstruction |
| **CT** | Minimally calcified stones not seen on plain films |
| **USG** | Limited; a stone of **2 mm** shows echo-dense spots with an acoustic shadow |

**Do not do sialography** if the plain film shows the stone in the **distal** duct. It may push the stone proximally and complicate removal *(DMR p797)*."""),
        _sec("5. Differential Diagnosis, Other Obstructions and Management", """### Differential Diagnosis *(DMR p797)*

| Lesion | How it differs |
| :--- | :--- |
| **Gas bubble** | Easily removed, more circular |
| **Hyoid bone** | Bilateral on the panoramic film |
| **Myositis ossificans** | Restricted mandibular movement |
| **Phlebolith** | No sialadenitis; round, laminated or with a dark center |
| **Calcified node** | Painless, cauliflower shape |
| **Chondrodystrophia calcificans congenita** | Neck calcifications that resemble submaxillary calculi |
| **Palatine tonsil calcification** (printed "tonsillitis") | Over the ramus like a parotid stone, but multiple and punctate |

### Other Causes of Obstruction *(DMR p797)*
* **Mucous plugs:** incompletely mineralized stones.
* **Strictures and stenosis:** chronic irritation, acute trauma, intraductal growth.
* **Foreign bodies:** food, toothbrush bristles, toothpicks.
* **Outside the duct:** muscle pressure, tumors, nodes, denture flanges.
* **Parotid fistula:** after trauma, ruptured abscess or superficial parotidectomy; opens into the mouth or on the face.

### Management *(DMR p797)*
Encourage spontaneous discharge with **sialogogues**, or use **piezoelectric extracorporeal shock wave lithotripsy**, or remove surgically. TOM's own account is in the topics on **Sialolithiasis** *(TOM Ch 23)*."""),
    ], [
        _cmp("Submandibular versus Parotid Stones (DMR p795-796)", "Feature|Submandibular|Parotid", "Share|83 percent|10 percent", "Radiolucent|Less than 20 percent|40 percent", "Best plain view|Mandibular occlusal|Film in the buccal vestibule; blown-out cheek"),
        _cmp("Duct Stone versus Hilus Stone (DMR p796)", "Feature|Duct|Hilus", "Shape|Cylindrical, cigar, oval|Irregular", "Size|Smaller|Larger"),
    ], "Submandibular gland and Wharton's duct with stones in the distal duct, proximal duct and hilus, marked with their percentages.", [
        "Define sialolithiasis.|Calcified obstruction within the salivary duct with chronic retrograde infection from decreased flow [DMR p795]",
        "Share of stones in the submandibular gland?|83 percent [DMR p796]",
        "Share in the parotid and sublingual glands?|10 and 7 percent [DMR p796]",
        "Give two duct reasons for submandibular stones.|A long tortuous uphill duct and an orifice smaller than the lumen [DMR p795]",
        "Where in Wharton's duct are half of the stones?|The distal portion [DMR p796]",
        "How many patients also have kidney stones?|10 percent [DMR p796]",
        "When does the pain increase?|At meal times [DMR p796]",
        "Which gland has more radiolucent stones?|Parotid, 40 percent [DMR p796]",
        "Best view for a stone in the distal Wharton's duct?|Mandibular occlusal at half the usual exposure [DMR p796]",
        "Why is exposure halved?|To help detect the stone [DMR p796]",
        "How does a radiolucent stone look on a sialogram?|A ductal filling defect [DMR p797]",
        "When is sialography avoided?|When a plain film shows the stone in the distal duct [DMR p797]",
        "Which stone size can ultrasound detect?|2 mm [DMR p797]",
        "What is a mucous plug?|An incompletely mineralized sialolith [DMR p797]",
        "Name a non-surgical way to break a stone.|Piezoelectric extracorporeal shock wave lithotripsy [DMR p797]",
        "Usual site of a minor gland stone?|Buccal mucosa near the commissure or mucobuccal fold [DMR p796]"]),

    _topic("phleboliths", "Phleboliths", _SHORT, [
        "Calcified thrombi in veins, venules or the sinusoids of hemangiomas (TOM p706, DMR p798).",
        "In the head and neck they always indicate a hemangioma (DMR p798).",
        "Pressure blanches the lesion; a bruit suggests the cavernous type (TOM p706, DMR p798).",
        "Round or oval, up to 6 mm, with a bull's eye or target look (DMR p798-799).",
        "Multiple and clustered at random; sialoliths are single or in a line (TOM p706, DMR p799)."
    ], "Rings in the cheek on a film mean a vascular lesion. Do not take a biopsy before you exclude a hemangioma (DMR p798; the biopsy advice is extra).", [
        _lq([("S", "(a) Phleboliths (TB); (b) Phlebolith versus sialolith."),
             ("B", "(1) Target appearance; (2) Pressure test; (3) Bruit in hemangioma; (4) Radiolucent center of a phlebolith.")],
            [("Phleboliths", "Phleboliths are calcified thrombi found in veins, venulae, or the sinusoidal vessels of hemangiomas (especially the cavernous type).", "DMR p798"),
             ("Phleboliths (TOM)", "These are thought to be formed in older thrombi in veins or hemangiomas with slow blood flow.", "TOM p706")], _BOOK),
        _sec("2. Pathogenesis", """### From Clot to Stone *(TOM p706, DMR p797)*
1. **Venous stagnation** or slow flow produces a **thrombus**.
2. The thrombus organizes into **granulation tissue**.
3. Mineral starts at the **core**: apatite crystals with **calcium phosphate and calcium carbonate**."""),
        _sec("3. Clinical Features", """### Signs *(TOM p706, DMR p798)*
* In the head and neck, phleboliths **always** indicate a **hemangioma** *(DMR)*.
* In an adult they may be the **sole residue of a childhood hemangioma** that has regressed *(DMR)*.
* The tissue may be **swollen, throbbing or discolored**.
* The size changes with **body position** or a **Valsalva maneuver** *(DMR)*.
* **Pressure** causes **blanching** or a change in color if the lesion is vascular.
* **Auscultation:** bruit in **cavernous** hemangioma, but not in the capillary type *(DMR)*."""),
        _sec("4. Radiographic Features", """### On the Film *(TOM p706, DMR p798-799)*
* **Site:** most commonly in hemangiomas.
* **Shape:** round or oval with a **smooth** periphery; up to **6 mm** in diameter *(DMR)*.
* **Side view:** straight or slightly curved **sausage**.
* **Inside:** may be homogeneous, but more commonly **laminated**: **bull's eye or target** *(DMR)*.
* **Radiolucent center:** may be the part of the vessel that is still patent."""),
        _sec("5. Differential Diagnosis and Management", """### Phlebolith versus Sialolith *(TOM p706, DMR p799)*
* Sialoliths usually occur **singly**. If multiple, they lie in a **single line**.
* Phleboliths are usually **multiple**, in a **random cluster**, with a vascular lesion.

### Management *(TOM p706)*
Treat the underlying cause."""),
    ], [
        _cmp("Phlebolith versus Sialolith (TOM p706, DMR p796-799)", "Feature|Phlebolith|Sialolith", "Number|Usually multiple|Usually single", "Arrangement|Random cluster|Single line if several", "Inside|Target, lucent center|Homogeneous or layered", "Linked with|Hemangioma|Gland swelling at meals"),
    ], "Vein with a thrombus that mineralizes from its core, then a film with several target-shaped rings in the cheek.", [
        "What is a phlebolith?|A calcified thrombus in a vein, venule or hemangioma [DMR p798]",
        "Which flow state produces it?|Slow flow or venous stagnation [TOM p706, DMR p797]",
        "Where does mineralization begin?|At the core of the thrombus [DMR p797]",
        "Which salts are deposited?|Calcium phosphate and calcium carbonate [TOM p706, DMR p797]",
        "What does a phlebolith in the head and neck always indicate?|A hemangioma [DMR p798]",
        "Which type of hemangioma is especially involved?|Cavernous [DMR p798]",
        "What does pressure do to the lesion?|It causes blanching or a change in color [TOM p706, DMR p798]",
        "In which hemangioma is a bruit heard?|Cavernous, not capillary [DMR p798]",
        "Which maneuver changes the size of the swelling?|Valsalva maneuver [DMR p798]",
        "Maximum diameter in DMR?|6 mm [DMR p798]",
        "Appearance from the side?|A straight or slightly curved sausage [TOM p706, DMR p798]",
        "Which two similes describe the rings?|Bull's eye and target [DMR p799]",
        "What may the radiolucent center represent?|The remaining patent part of the vessel [TOM p706, DMR p799]",
        "How are multiple phleboliths arranged?|In a random cluster [DMR p799]",
        "Treatment?|Treat the underlying cause [TOM p706]"]),

    _topic("laryngeal", "Laryngeal Cartilage Calcification", _SHORT, [
        "Thyroid and triticeous cartilages are hyaline and calcify with age (DMR p799).",
        "Triticeous means grain of wheat; it lies in the lateral thyrohyoid ligament (DMR p799).",
        "No clinical features; an incidental finding (DMR p799).",
        "Triticeous: 7 to 9 mm by 2 to 4 mm, below the greater cornu, beside upper C4 (DMR p799).",
        "Its job in the exam: do not call it a carotid plaque (DMR p799)."
    ], "One smooth grain of wheat is cartilage. Several ragged pieces in a vertical line are plaque (DMR p795, p799).", [
        _lq([("S", "(a) Laryngeal cartilage calcification; (b) Triticeous cartilage versus carotid plaque."),
             ("B", "(1) Meaning of triticeous; (2) Size of the triticeous cartilage; (3) Position of the superior cornu of the thyroid cartilage.")],
            [("Triticeous cartilage", "Both the thyroid and the triticeous (means grain of wheat) cartilages (found within the lateral thyrohyoid ligaments) consist of hyaline cartilage, which has a tendency to calcify or ossify with advancing age.", "DMR p799")]),
        _sec("2. Radiographic Anatomy", """### Landmarks *(DMR p799)*

| Structure | Position | Look |
| :--- | :--- | :--- |
| **Triticeous cartilage** | In the pharyngeal air space, **below the greater cornu of the hyoid**, next to the **superior border of C4** | 7 to 9 mm long, 2 to 4 mm wide; smooth and well-defined |
| **Superior cornu of the thyroid cartilage** | **Medial to C4**, over the prevertebral soft tissue | Only the top **2 to 3 mm** is visible at the lower edge of a panoramic film |
| **Tracheal cartilages** (as printed) | Not stated | Homogeneous opacity, sometimes with an outer cortex |

The position is described on a **lateral** view."""),
        _sec("3. Clinical Features, Differential Diagnosis and Management", """### Clinical *(DMR p799)*
No clinical features. Usually an **incidental** radiographic finding.

### Differential Diagnosis *(DMR p799)*
**Calcified atheromatous plaque** at the carotid bifurcation. The triticeous cartilage is **solitary**, with an extremely **uniform** shape and size.

### Management *(DMR p799)*
No treatment is required. TOM does not describe this condition in its text."""),
    ], [
        _cmp("Triticeous Cartilage versus Carotid Plaque (DMR p795, p799)", "Feature|Triticeous cartilage|Plaque", "Number|One|Several", "Outline|Smooth, uniform|Irregular", "Level|Superior border of C4|C3, C4 or between them", "Action|None|Refer to the physician"),
    ], "Lateral neck with the hyoid, C3 and C4, the triticeous cartilage below the greater cornu, the top of the thyroid cartilage, and a carotid plaque for comparison.", [
        "What does triticeous mean?|Grain of wheat [DMR p799]",
        "In which ligament does the triticeous cartilage lie?|The lateral thyrohyoid ligament [DMR p799]",
        "Which type of cartilage is it?|Hyaline [DMR p799]",
        "Why does it calcify?|It tends to calcify or ossify with advancing age [DMR p799]",
        "Clinical features?|None [DMR p799]",
        "Its relation to the hyoid?|Below the greater cornu [DMR p799]",
        "Its vertebral level?|Beside the superior border of C4 [DMR p799]",
        "Length of the triticeous cartilage?|7 to 9 mm [DMR p799]",
        "Width of the triticeous cartilage?|2 to 4 mm [DMR p799]",
        "Where does the superior cornu of the thyroid cartilage appear?|Medial to C4 over the prevertebral soft tissue [DMR p799]",
        "How much of the thyroid cartilage is seen on a panoramic film?|The top 2 to 3 mm [DMR p799]",
        "Main differential diagnosis?|Calcified carotid plaque [DMR p799]",
        "Two features that favor cartilage?|Solitary, with a uniform shape and size [DMR p799]",
        "Treatment?|None [DMR p799]"]),

    _topic("rhinolith", "Rhinoliths and Antroliths", _LONG, [
        "Mineral salts build up around a nidus in the nose (rhinolith) or antrum (antrolith) (DMR p799).",
        "False rhinolith: exogenous nidus. True rhinolith: endogenous nidus (TOM p707).",
        "Unilateral obstruction, epistaxis, foul discharge, anosmia (TOM p707, DMR p800).",
        "Film: opaque or mixed mass; PA skull locates a rhinolith; CT is hyperdense (TOM p707, DMR p800).",
        "Surgical removal; refer to an otorhinolaryngologist (TOM p708, DMR p800)."
    ], "Unilateral block with a foul discharge: look for a foreign body or a stone in the nose (TOM p707, DMR p800; the link is partly extra).", [
        _lq([("L", "Describe the pathogenesis, types, clinical features, radiology and complications of rhinoliths."),
             ("S", "(a) True and false rhinoliths; (b) Complications of a rhinolith; (c) Antrolith versus root fragment."),
             ("B", "(1) Nasal calculi; (2) Nidus of an antrolith; (3) Rhinoscopy; (4) Site of a rhinolith.")],
            [("Rhinolith and antrolith", "Hard calcified bodies or stones that occur in the nose (rhinoliths) or the antrum (antroliths) arise from the deposition of mineral salts such as calcium phosphate, calcium carbonate, and magnesium around a nidus.", "DMR p799"),
             ("False rhinoliths", "Rhinoliths are caused due to exogenous agents like beads, pebbles, food, cherry pits, stones, sand, etc", "TOM p707"),
             ("True rhinoliths", "Rhinoliths occur due to endogenous agents like bacteria, leukocytes, Sequestra, blood clots, mucus, etc.", "TOM p707")]),
        _sec("2. Pathogenesis and Types", """### Sequence *(TOM p707)*
A foreign body acts as a **nidus**, causes a **chronic inflammatory reaction**, mineral salts are deposited, and the rhinolith forms. It is also called **nasal calculus** and is uncommon *(TOM p706)*.

### Types by Nidus *(TOM p707, DMR p799)*

| Stone | Nidus | Source |
| :--- | :--- | :--- |
| **False rhinolith** | Exogenous: beads, pebbles, food, cherry pits, stones, sand | TOM p707 |
| **True rhinolith** | Endogenous: bacteria, leukocytes, sequestra, blood clots, mucus | TOM p707 |
| **Rhinolith in general** | Usually exogenous: coin, beads | DMR p799 |
| **Antrolith** | Usually endogenous: root tip, bone fragment, stagnated mucus | DMR p799 |"""),
        _sec("3. Clinical Features", """### Rhinolith *(TOM p707)*
* **Females** more than males. **Inferior meatus**, and between the inferior turbinate and the septum.
* Usually **single and unilateral**; spherical, **greyish brown or greenish black**; a few millimeters to a centimeter.
* Asymptomatic at first, then locally aggressive.
* **Typical:** pain, unilateral nasal obstruction, epistaxis.
* **Others:** crusting, swelling of the nose, anosmia, epiphora, ozena, headache.

### Rhinolith or Antrolith *(DMR p800)*
* Asymptomatic at first. As it grows it presses on the mucosa: pain, congestion and **ulceration**.
* **Unilateral purulent rhinorrhea**, sinusitis, headache, epistaxis, nasal obstruction, anosmia, fetor, fever, facial pain.

### Complications *(TOM p707)*
Ipsilateral otitis media, bacterial and fungal sinusitis, **septal perforation**, **palatal perforation**, recurrent dacryocystitis."""),
        _sec("4. Radiographic Features", """### On the Film *(TOM p707, DMR p800)*
* **Density:** radiopaque or mixed *(TOM)*; homogeneous or heterogeneous according to the nidus, sometimes laminated, sometimes denser than bone *(DMR)*.
* **Margin:** well-defined; smooth or irregular *(DMR)*.
* **Other signs:** **coral-like mass**; displacement, perforation, thinning and expansion of the nasal wall *(TOM)*.
* **CT:** hyperdense mass *(TOM)*.
* **Rhinolith:** in the nasal fossa; a **PA skull** view locates it *(DMR)*.
* **Antrolith:** in the sinus **above the floor of the antrum**; periapical, occlusal and panoramic films *(DMR)*."""),
        _sec("5. Diagnosis and Management", """### Diagnosis *(TOM p707)*
**Rhinoscopy** can show the mass in the nasal cavity.

### Differential Diagnosis *(DMR p800)*
* Osteoma, healing odontogenic cyst, mycolith.
* **Root fragment:** has root anatomy and a **root canal**. A displaced fragment **moves** when the head position changes, unless it is lodged between bone and the sinus lining.

### Management
**Surgical removal** of the mass *(TOM p708)*. Refer to an **otorhinolaryngologist** *(DMR p800)*. More on antroliths is in the maxillary sinus topic **Antroliths** *(TOM Ch 24)*."""),
    ], [
        _cmp("True versus False Rhinolith (TOM p707)", "Feature|True|False", "Nidus|Endogenous|Exogenous", "Examples|Bacteria, leukocytes, sequestra, clots, mucus|Beads, pebbles, food, cherry pits, sand"),
        _cmp("Rhinolith versus Antrolith (TOM p707, DMR p799-800)", "Feature|Rhinolith|Antrolith", "Site|Nasal fossa|Maxillary sinus above the floor", "Usual nidus|Foreign body|Root tip, bone, mucus", "View|PA skull, PNS view, CT|Periapical, occlusal, panoramic"),
    ], "Front view of the nose and sinuses with a rhinolith below the inferior turbinate and an antrolith above the sinus floor, plus a layered stone cut open to show its nidus.", [
        "Another name for a rhinolith?|Nasal calculus [TOM p706]",
        "What is a false rhinolith?|One formed around an exogenous agent such as a bead [TOM p707]",
        "What is a true rhinolith?|One formed around an endogenous agent such as a blood clot [TOM p707]",
        "Usual nidus of an antrolith?|Endogenous: root tip, bone fragment or stagnated mucus [DMR p799]",
        "Which minerals are deposited?|Calcium phosphate, calcium carbonate and magnesium [DMR p799]",
        "Commonest site of a rhinolith?|Inferior meatus, and between the inferior turbinate and septum [TOM p707]",
        "Which sex is more often affected?|Female [TOM p707]",
        "Color of a rhinolith?|Greyish brown or greenish black [TOM p707]",
        "Three typical symptoms?|Pain, unilateral nasal obstruction and epistaxis [TOM p707]",
        "Two perforations it may cause?|Septal and palatal [TOM p707]",
        "Which ear complication may follow?|Ipsilateral otitis media [TOM p707]",
        "CT appearance?|A hyperdense mass [TOM p707]",
        "Which plain view locates a rhinolith?|PA skull view [DMR p800]",
        "Which clinical examination shows the mass?|Rhinoscopy [TOM p707]",
        "How do you tell a root fragment from an antrolith?|Root anatomy and a root canal; it moves with head position [DMR p800]",
        "Treatment?|Surgical removal by an otorhinolaryngologist [TOM p708, DMR p800]"]),

    _topic("stylohyoid", "Ossification of the Stylohyoid Ligament, Eagle's and Stylohyoid Syndromes", _LONG, [
        "Ossification runs down from the skull base, commonly on both sides (TOM p708, DMR p800).",
        "Eagle's syndrome in DMR needs a history of neck trauma such as tonsillectomy (DMR p801).",
        "Stylohyoid (carotid artery) syndrome: same findings without neck trauma (TOM p708, DMR p801).",
        "Film: long, tapering, thin process, thick at the base, 0.5 to 2.5 cm (TOM p708, DMR p801).",
        "Management: amputation of the stylohyoid process (TOM p709, DMR p801)."
    ], "Throat pain on swallowing, yawning or turning the head: run a finger over the tonsil and feel for a hard point (TOM p708, DMR p800-801).", [
        _lq([("L", "Describe ossification of the stylohyoid ligament with its clinical features, syndromes, radiology and management."),
             ("S", "(a) Ossification of the stylohyoid ligament (TB); (b) Eagle's syndrome; (c) Stylohyoid syndrome."),
             ("B", "(1) Nerve involved in Eagle's syndrome; (2) Carotidynia; (3) Pseudoarticulation; (4) Styloid chain.")],
            [("Eagle's syndrome (TOM)", "Ossification of stylohyoid is common, and when it is associated with discomfort, it is called ‘Eagle’s syndrome’.", "TOM p708"),
             ("Eagle's syndrome (DMR)", "If the patient gives an associated history of neck trauma (e.g. tonsillectomy), the condition is called Eagle's Syndrome.", "DMR p801"),
             ("Stylohyoid syndrome", "Clinical finding without the history of neck trauma constitutes ‘Stylohyoid syndrome’.", "TOM p708")], _BOOK),
        _sec("2. Pattern of Ossification", """### Direction *(TOM p708, DMR p800)*
* Usually extends **downward from the base of the skull** and is commonly **bilateral**.
* Bone forms within the **segments** of the ligament *(TOM)*.
* Rarely it starts at the **lesser horn of the hyoid** or in the **center** of the ligament *(DMR)*.
* If it reaches the lesser horn it looks like a **styloid chain** with non-ossified sections or small joints *(DMR p800, figure)*.
* Associated conditions: **Eagle's syndrome, styloid syndrome and styloid chain ossification** *(DMR)*."""),
        _sec("3. Clinical Features and the Two Syndromes", """### General *(TOM p708, DMR p800-801)*
* Usually over **40** years and symptomless *(DMR)*.
* **Hard pointed structure** palpable over the tonsil.
* **Pain** in the pharynx, vague and nagging to intense, on **swallowing, turning the head or opening the mouth**, especially on **yawning** *(DMR)*.
* Earache, headache, dizziness or **transient syncope** *(TOM)*.
* There may be a visible swelling at the **angle of the mandible** *(TOM)*.

### Eagle's versus Stylohyoid Syndrome *(TOM p708, DMR p801)*

| Feature | Eagle's syndrome | Stylohyoid (carotid artery) syndrome |
| :--- | :--- | :--- |
| **Neck trauma** | Yes, for example **tonsillectomy** *(DMR p801)* | **No** *(TOM p708, DMR p801)* |
| **Mechanism** | Styloid and scar press on the **glossopharyngeal nerve** *(DMR p801)* | Irritation of **sympathetic** tissue in the arterial wall: **carotidynia** *(DMR p801)* |
| **Symptoms** | Pharyngeal pain | Also otalgia, tinnitus, temporal headache, vertigo, transient syncope *(DMR p801)* |
| **Frequency** | Less | **More prevalent** *(DMR p801)* |

TOM uses the name Eagle's syndrome for any ossification with **discomfort** *(TOM p708)*."""),
        _sec("4. Radiographic Features", """### On the Film *(TOM p708, DMR p801)*
* **Site:** between the **ramus and the mastoid process**, roughly parallel to the posterior border of the ramus *(TOM)*. From the mastoid region it crosses the **postero-inferior ramus** toward the hyoid *(DMR)*.
* **Shape:** long, tapering, thin; **thicker at the base**; runs downward and forward.
* **Length:** **0.5 to 2.5 cm**.
* **Outline:** more or less straight, sometimes irregular *(DMR)*.
* **Joint-like gaps:** the closer it comes to the hyoid, the more likely are radiolucent **pseudoarticulations** *(DMR)*.
* **Inside:** small ones are homogeneous. Larger ones show an **outer cortex** as a radiopaque band.
* It is quite common at **any age** as an incidental finding *(DMR)*."""),
        _sec("5. Differential Diagnosis and Management", """### Differential Diagnosis *(DMR p801)*
**Temporomandibular joint dysfunction:** no radiographic evidence of ligament ossification.

### Management *(TOM p709, DMR p801)*
**Amputation** of the stylohyoid process. TOM's Chapter 15 also describes Eagle's syndrome: see the topic **Eagle's Syndrome and Other Causes of Symptomatic Neuralgia**."""),
    ], [
        _cmp("Eagle's versus Stylohyoid Syndrome (DMR p801)", "Feature|Eagle's|Stylohyoid", "Neck trauma|Present|Absent", "Structure irritated|Glossopharyngeal nerve|Sympathetic tissue of the carotid wall", "Frequency|Less|More"),
        _cmp("Meaning of Eagle's Syndrome (TOM p708, DMR p801)", "Book|Meaning", "TOM|Stylohyoid ossification with discomfort", "DMR|The same symptoms after neck trauma, such as tonsillectomy"),
    ], "Side view with the styloid process running from the skull base behind the ramus toward the hyoid, with joint-like gaps, the glossopharyngeal nerve and the carotid artery.", [
        "From where does the ossification usually start?|The base of the skull, extending downward [TOM p708, DMR p800]",
        "Is it usually unilateral or bilateral?|Bilateral [TOM p708, DMR p800]",
        "Where may it begin in rare cases?|The lesser horn of the hyoid or the center of the ligament [DMR p800]",
        "What is felt over the tonsil?|A hard pointed structure [TOM p708, DMR p800]",
        "Which movements bring on the pain?|Swallowing, turning the head and opening the mouth [TOM p708, DMR p801]",
        "Which nerve is impinged in Eagle's syndrome?|The glossopharyngeal nerve [TOM p708, DMR p801]",
        "Which history defines Eagle's syndrome in DMR?|Neck trauma such as tonsillectomy [DMR p801]",
        "What is stylohyoid syndrome?|The same clinical findings without a history of neck trauma [TOM p708, DMR p801]",
        "Another name for stylohyoid syndrome?|Carotid artery syndrome [DMR p801]",
        "What is regional carotidynia due to here?|Irritation of sympathetic nerve tissue in the arterial wall [DMR p801]",
        "Which syndrome is more prevalent?|Stylohyoid syndrome [DMR p801]",
        "Length of the ossification?|0.5 to 2.5 cm [TOM p708, DMR p801]",
        "Which end is thicker?|The base [TOM p708, DMR p801]",
        "What are the radiolucent junctions called?|Pseudoarticulations [DMR p801]",
        "How do you exclude TMJ dysfunction?|It has no radiographic ligament ossification [DMR p801]",
        "Treatment?|Amputation of the stylohyoid process [TOM p709, DMR p801]"]),

    _topic("osteoma_cutis", "Osteoma Cutis", _SHORT, [
        "Normal bone formed in the skin, an abnormal place (TOM p709, DMR p801).",
        "Follows long-standing acne, a scar or chronic inflammatory dermatosis (TOM p709, DMR p801).",
        "Face commonest; in the mouth, the tongue (osteoma mucosae) (TOM p709, DMR p801).",
        "A needle meets stone-like resistance; film shows a washer or doughnut (TOM p709, DMR p801-802).",
        "Removed only for cosmetic reasons (TOM p709, DMR p802)."
    ], "Old acne scars and tiny ring shadows over the tooth roots: blow out the cheek and repeat the film. The rings move away from the bone (DMR p801-802; the last line is extra).", [
        _lq([("S", "(a) Osteoma cutis (TB); (b) Multiple miliary osteoma cutis; (c) Osteoma cutis versus osteoma mucosae."),
             ("B", "(1) Washer-shaped image; (2) Osseous choristoma; (3) Blown-out cheek technique; (4) Snowflake radiopacity.")],
            [("Osteoma cutis", "These are sites of normal bone formation in abnormal locations.", "TOM p709")], _BOOK),
        _sec("2. Origin and Pathology", """### Origin *(TOM p709, DMR p801)*
* Secondary to **acne of long duration**, in a **scar** or a **chronic inflammatory dermatosis**.
* Rare *(DMR)*. Occasionally found in **diffuse scleroderma**, where it replaces altered collagen in the dermis and septa *(DMR)*.
* **Histology:** dense viable bone in the **dermis or subcutaneous** tissue."""),
        _sec("3. Clinical Features", """### Signs *(TOM p709, DMR p801)*
* **Site:** face most common, then lip *(TOM)*; cheek and lip region *(DMR)*.
* **Intraoral:** tongue. There it may be called **osteoma mucosae** or **osseous choristoma** *(DMR)*.
* **Size:** 0.1 mm to 5 cm. Single or multiple.
* **Color:** normal, or **yellowish white**.
* **Needle:** **stone-like resistance**.
* **Multiple miliary osteoma cutis:** dozens to hundreds, on the **face in females** and on the **scalp or chest in males** *(DMR)*."""),
        _sec("4. Radiographic Features", """### Appearance *(TOM p709, DMR p802)*
* Smooth, radiopaque, **washer-shaped** image. A lucent center is normal **fatty marrow**: **doughnut** *(DMR)*. It may be homogeneous *(TOM)*.
* It may be superimposed on a tooth root or the alveolar process and look like dense bone.
* **Trabeculae** develop in the marrow of larger osteomas *(DMR)*.
* **Calcified cystic acne:** **snowflake** opacity at the site of the scar *(DMR)*.
* TOM prints the size on film as 0.1 to 5 cm, but 0.1 mm to 5 cm in its clinical part.

### Views *(DMR p802)*
* **Intraoral film between cheek and alveolar bone:** accurate localization.
* **PA skull with the cheek blown out**, soft tissue technique, **60 kVp**."""),
        _sec("5. Differential Diagnosis and Management", """### Differential Diagnosis *(TOM p709, DMR p802)*

| Lesion | How it differs |
| :--- | :--- |
| **Myositis ossificans** | Larger; may deform the face *(DMR p802)*. Osteoma cutis is more superficial *(TOM p709)* |
| **Calcinosis cutis** | Osteoma cutis is more superficial *(TOM p709)* |
| **Osteoma mucosae** | With the cheek blown out, osteoma cutis lies more superficially *(DMR p802)* |

### Management
* Occasionally removed for **cosmetic** reasons *(TOM p709, DMR p802)*.
* Methods: **excision**, or resurfacing with **erbium:YAG laser** using **tretinoin cream**, especially in the multiple miliary type *(DMR p802)*."""),
    ], [
        _cmp("Osteoma Cutis, Osteoma Mucosae and Myositis Ossificans (TOM p709-710, DMR p801-803)", "Feature|Osteoma cutis|Osteoma mucosae|Myositis ossificans", "Tissue|Skin|Oral mucosa, tongue|Muscle", "Depth with cheek blown out|Most superficial|Deeper|Not stated", "Film|Washer, doughnut|Not stated|Streaks along the muscle"),
    ], "Skin section with a small ring of bone in the dermis under an acne scar, and a front view with the cheek blown out that shows washer-shaped images.", [
        "Define osteoma cutis.|Normal bone formation in an abnormal location, the skin [TOM p709, DMR p801]",
        "Which skin disease often precedes it?|Acne of long duration [TOM p709, DMR p801]",
        "Which connective tissue disease may show it?|Diffuse scleroderma [DMR p801]",
        "Commonest site?|The face [TOM p709]",
        "Commonest intraoral site?|The tongue [TOM p709, DMR p801]",
        "Two names for the intraoral lesion?|Osteoma mucosae and osseous choristoma [DMR p801]",
        "Clinical size range?|0.1 mm to 5 cm [TOM p709, DMR p801]",
        "What does a needle meet?|Stone-like resistance [TOM p709, DMR p801]",
        "Which color change may be seen?|Yellowish white [TOM p709, DMR p801]",
        "What is multiple miliary osteoma cutis?|Dozens to hundreds of lesions, usually on the face in females and scalp or chest in males [DMR p801]",
        "Radiographic simile?|Washer or doughnut [TOM p709, DMR p802]",
        "What is the radiolucent center?|Normal fatty marrow [TOM p709, DMR p802]",
        "Which kVp is used with the blown-out cheek?|60 kVp [DMR p802]",
        "How does calcified cystic acne look?|A snowflake radiopacity [DMR p802]",
        "Which laser is used?|Erbium:YAG [DMR p802]",
        "Why is it removed?|For cosmetic reasons [TOM p709, DMR p802]"]),

    _topic("myositis_localized", "Localized (Traumatic) Myositis Ossificans", _LONG, [
        "Fibrous tissue and heterotopic bone form in the interstitial tissue of muscle, tendons and ligaments (TOM p710, DMR p802).",
        "Follows trauma or heavy strain; masseter and sternocleidomastoid are the usual muscles (TOM p710, DMR p803).",
        "Mass at 2 to 3 weeks; site stays swollen and tender longer than expected (TOM p710, DMR p803).",
        "Film: lucent band from bone, opaque rim, pseudotrabeculae along the fibers (TOM p710, DMR p803).",
        "Rest; excise only after the process is stationary (TOM p710)."
    ], "A dark band between the new bone and the jaw, with a rim whiter than the center, favors myositis ossificans. Osteogenic sarcoma is joined to the bone and destroys it (DMR p803-804).", [
        _lq([("L", "Classify myositis ossificans. Describe the etiology, clinical features, radiology and management of the localized form."),
             ("S", "(a) Myositis ossificans (TB); (b) Pseudotrabeculae; (c) Myositis ossificans versus osteogenic sarcoma."),
             ("B", "(1) Muscles commonly involved; (2) Radiolucent band; (3) Why the word myositis is misleading; (4) Solitary myositis.")],
            [("Myositis ossificans", "It is a condition in which fibrous tissue and heterotopic bone forms within the interstitial tissue or muscle, as well as in associated tendons and ligaments.", "TOM p710"),
             ("Localized myositis ossificans", "This results due to acute or chronic trauma, heavy muscular strain, muscle injury which may lead to considerable hemorrhage into the muscle or associated tendons or fascia.", "DMR p802")], _BOOK),
        _sec("2. Types, Etiology and Pathogenesis", """### Types *(TOM p710, DMR p802)*
1. **Localized** (traumatic, post-traumatic, solitary myositis).
2. **Progressive** (generalized).

In both, fibrous tissue and bone interdigitate and separate the muscle fibers, and the muscle is destroyed and atrophies.

### Etiology *(TOM p710)*
* **Trauma:** acute, chronic, or heavy strain from an occupation or sport. **Osteoblasts** displaced from the injured periosteum enter the muscle.
* **Periosteal implants** already in the muscle are activated by trauma or hemorrhage.
* **Metaplasia** of pluripotential intermuscular connective tissue into bone; metaplasia of fibrocartilage.

### Pathogenesis *(TOM p710)*
Injury, **hemorrhage** into muscle, tendon or fascia, organization and **scarring**, **cartilage**, **calcification** of the cartilage, then **ossification**.

DMR p802: heterotopic bone forms during healing, and cartilage in only some cases. There is **no actual inflammation**, so the term myositis is misleading, and the muscle fibers themselves do not ossify *(DMR p802-803)*."""),
        _sec("3. Clinical Features", """### General *(TOM p710, DMR p803)*
* **Any age**, either sex; more often in the **young**, in **men who are vigorously active** *(DMR)*.
* **Muscles:** **masseter, sternocleidomastoid**, sometimes **lateral pterygoid**. TOM also names the **temporal** muscle after a single injury.
* The site stays **swollen, tender and painful much longer than expected**. The skin may be red and inflamed.
* Sometimes only mild discomfort with **progressive limitation of motion** *(TOM)*.
* **2 to 3 weeks:** firm intramuscular mass, fixed or freely movable. It enlarges slowly and then stops *(DMR)*.
* **Mouth:** difficulty in opening.
* Ossification of muscle attachments at the **mental spines** (genioglossus, geniohyoid) may be a form of it and trouble **denture wearers** *(DMR p803, figure)*."""),
        _sec("4. Radiographic Features", """### Pattern *(TOM p710, DMR p803)*
* **Radiolucent band** between the ossification and the adjacent bone.
* Heterotopic bone lies along the **long axis of the muscle**.
* **Margin is more radiopaque** than the inside, sometimes with a cortical rim *(TOM)*.
* **Shape:** irregular oval to linear streaks in the direction of the fibers: **pseudotrabeculae**, which strongly imply the diagnosis *(TOM)*.

### With Time *(DMR p803)*

| Time | Picture |
| :--- | :--- |
| **3rd to 4th week** | Faintly homogeneous opacity |
| **2nd month** | Delicate **lacy or feathery** structure; bone has formed, without a normal trabecular pattern |
| **5 to 6 months** | Dense, well-defined and fully mature |
| **Later** | May shrink *(DMR)*; the new bone is resorbed *(TOM p710)* |"""),
        _sec("5. Diagnosis, Differential Diagnosis and Management", """### Laboratory *(TOM p710)*
Biopsy: degeneration of muscle, connective tissue hyperplasia, chondrification and ossification. The trabecular pattern is often **bizarre**, with cartilage and myxomatous tissue, and may resemble **callus**.

### Differential Diagnosis
* **Stylohyoid ossification, dystrophic calcification in necrosis, pathological calcification.** TOM adds "phlebitis"; DMR prints phleboliths. Form, location and pseudotrabeculae separate them *(TOM p710, DMR p803)*.
* **Bone-forming tumors** such as **osteogenic sarcoma** can form a linear pattern, but the tumor is **contiguous with the bone** and shows bone destruction *(DMR p803-804)*.

### Management
* **Rest** and limitation of use *(TOM p710, DMR p804)*.
* **Excision** after the process becomes **stationary** *(TOM p710)*; excision if necessary *(DMR p804)*."""),
    ], [
        _cmp("Localized Myositis Ossificans versus Osteogenic Sarcoma (DMR p803-804)", "Feature|Myositis ossificans|Osteogenic sarcoma", "Relation to bone|Radiolucent band between them|Contiguous with the bone", "Host bone|Intact (extra)|Destroyed", "Pattern|Pseudotrabeculae along the fibers|May be linear"),
        _cmp("Localized versus Progressive Myositis Ossificans (TOM p710-711, DMR p802-804)", "Feature|Localized|Progressive", "Cause|Trauma or strain|Unknown; hereditary or mutation", "Age|Any, more in the young|Before 6 years", "Spread|One muscle|Neck and back, then limbs", "Outcome|Stops growing|Death in the 3rd or 4th decade"),
    ], "Masseter on the side of the jaw with bony streaks along its fibers, an opaque rim and a radiolucent band next to the ramus, followed by a time strip from 3 weeks to 6 months.", [
        "Two types of myositis ossificans?|Localized and progressive [TOM p710, DMR p802]",
        "Other names for the localized type?|Traumatic, post-traumatic and solitary myositis [TOM p710]",
        "Main cause of the localized type?|Acute or chronic trauma or heavy muscular strain [TOM p710, DMR p802]",
        "Give the sequence from injury to bone.|Hemorrhage, organization, scarring, cartilage, calcification and ossification [TOM p710]",
        "Which muscles are most commonly involved?|Masseter and sternocleidomastoid [TOM p710]",
        "When is a mass palpable?|At 2 to 3 weeks [TOM p710, DMR p803]",
        "Effect on the jaw?|Difficulty in opening [TOM p710, DMR p803]",
        "Which structure separates the new bone from the jaw on film?|A radiolucent band [TOM p710, DMR p803]",
        "Which part is more radiopaque, the margin or the center?|The margin [TOM p710, DMR p803]",
        "What are pseudotrabeculae?|Linear streaks that run in the direction of the muscle fibers [TOM p710, DMR p803]",
        "Appearance in the second month?|Delicate lacy or feathery opacity [DMR p803]",
        "When is the lesion fully mature?|In about 5 to 6 months [DMR p803]",
        "Why is the term myositis misleading?|There is no actual inflammation [DMR p802-803]",
        "How does osteogenic sarcoma differ?|It is contiguous with bone and destroys it [DMR p803-804]",
        "What can the biopsy resemble?|Callus formation [TOM p710]",
        "When is it excised?|After the process becomes stationary [TOM p710]"]),

    _topic("myositis_progressive", "Progressive (Generalized) Myositis Ossificans", _LONG, [
        "Bone forms in tendons, fascia and muscle; hereditary or a spontaneous mutation (TOM p710-711, DMR p804).",
        "Children before 6 years, males more (TOM p711, DMR p804).",
        "Starts in the neck and upper back and moves to the limbs; masseter involvement fixes the jaw (TOM p711, DMR p804).",
        "End stage is the petrified man; death in the 3rd or 4th decade (TOM p711, DMR p804).",
        "No effective treatment; excise ulcerated nodules (TOM p711, DMR p804)."
    ], "A small first metatarsal in a child with painful lumps in the neck and back points to the diagnosis (TOM p711; the combination is extra).", [
        _lq([("L", "Describe progressive myositis ossificans with its clinical features, radiology, differential diagnosis and prognosis."),
             ("S", "(a) Myositis ossificans (TB); (b) Petrified man; (c) Progressive myositis ossificans versus calcinosis."),
             ("B", "(1) Associated bone anomalies; (2) Cause of death; (3) Linear striae of increased density.")],
            [("Progressive myositis ossificans", "It is characterized by formation of bone in tendons and fascia with subsequent replacement of adjacent muscle by expanded bony mass.", "TOM p710-711"),
             ("Progressive myositis ossificans (DMR)", "Progressive formation of heterotopic bone occurs within the interstitial tissue of muscles, tendons, ligaments and fascia, and the involved muscle atrophies.", "DMR p804"),
             ("Petrified man", "The patient becomes rigid and is called ‘Petrified man’", "TOM p711")], _BOOK),
        _sec("2. Cause and Onset", """### Origin *(TOM p710-711, DMR p804)*
* Rare; cause unknown. Hereditary and familial in some cases, or a **spontaneous mutation** that affects the mesenchyme *(DMR)*.
* **Age:** before **6 years**, occasionally in infancy *(DMR)*. **Males** more than females.
* **Course:** rapid, or long quiet periods with bursts of activity *(TOM)*."""),
        _sec("3. Clinical Features", """### Progress *(TOM p711, DMR p804)*
1. **Start:** muscles of the **neck and upper back**, then the extremities. DMR adds that striated muscle including the **heart and diaphragm** may be affected.
2. **Swelling:** soft, tender and painful, with redness and heat. A **firm mass** remains when this settles *(DMR)*.
3. **Stiffness:** gradual limitation of the neck, chest, back and limbs, **especially the shoulders** *(DMR)*.
4. **Petrified man:** whole muscle groups turn into bone and the patient becomes rigid.

### Associated Signs *(TOM p711)*
* Congenitally **small first metatarsal and metacarpal** bones; the text adds "small little bone".
* **Interphalangeal joint** may be fused.
* **Masseter** often involved, so the **jaw becomes fixed**.

### Prognosis
* Death in the **3rd or 4th decade** *(both)*, usually from **respiratory embarrassment**.
* DMR adds **inanition** from involvement of the muscles of mastication. The process may **arrest** in the third decade *(DMR p804)*."""),
        _sec("4. Radiographic Features", """### On the Film *(TOM p711, DMR p804)*
* **Dense osseous replacement** of the greater part or whole of the muscle.
* **Structureless** mass of variable density; no normal bone structure.
* **Coarse linear striae** along the long axis of the muscle: new bone.
* **Early:** granular and fragmentary deposits *(TOM)*.
* **Margins:** smooth or irregular, close to the bone *(TOM)*.
* **Late:** masses coalesce *(TOM)*. The skeleton becomes **osteoporotic** from disuse and joints are **ankylosed**.
* **Malformation** at muscle attachments such as the **mandibular condyles** *(DMR)*."""),
        _sec("5. Diagnosis, Differential Diagnosis and Management", """### Diagnosis *(TOM p711)*
* **Clinical:** petrified man, with gradual limitation of movement.
* **Laboratory:** muscle is replaced by connective tissue, which forms **osteoid** and then ossifies. Cartilage may be seen.

### Differential Diagnosis *(TOM p711, DMR p804)*
* **Rheumatoid arthritis:** difficult at first; the specific anomalies settle it later.
* **Calcinosis:** amorphous calcium salts frequently **resorb**. In progressive myositis ossificans the bone **never disappears**.

### Management *(TOM p711, DMR p804)*
No effective treatment. **Symptomatic and supportive** care *(DMR)*. Excise nodules that are traumatized and then ulcerate."""),
    ], [
        _cmp("Progressive Myositis Ossificans versus Calcinosis (TOM p711, DMR p804)", "Feature|Progressive myositis ossificans|Calcinosis", "Deposit|Bone|Amorphous calcium salts", "Fate|Never disappears|Frequently resorbs"),
        _cmp("Cause of Death: TOM versus DMR (TOM p711, DMR p804)", "Book|Cause", "TOM|Respiratory embarrassment", "DMR|Respiratory embarrassment, or inanition from involvement of the muscles of mastication"),
    ], "Back view of a child with bone replacing muscle from the neck and upper back to the limbs, a strip of the stages, and a fixed jaw.", [
        "Usual age of onset?|Before 6 years [TOM p711, DMR p804]",
        "Which sex is more affected?|Male [TOM p711, DMR p804]",
        "Which tissues form bone?|Muscles, tendons, ligaments and fascia [DMR p804]",
        "Where does it start?|Muscles of the neck and upper back [TOM p711, DMR p804]",
        "Which vital muscles may be involved?|Heart and diaphragm [DMR p804]",
        "Which hand and foot bones are small?|First metacarpal and first metatarsal [TOM p711]",
        "Which joint may be fused?|The interphalangeal joint [TOM p711]",
        "Which muscle fixes the jaw?|The masseter [TOM p711]",
        "What is the final appearance called?|Petrified man [TOM p711, DMR p804]",
        "When do patients usually die?|In the 3rd or 4th decade [TOM p711, DMR p804]",
        "Usual cause of death?|Respiratory embarrassment [TOM p711, DMR p804]",
        "What do coarse linear striae represent?|New bone formation [TOM p711, DMR p804]",
        "Why does the skeleton become osteoporotic?|Loss of function as muscles atrophy and joints ankylose [TOM p711, DMR p804]",
        "How does calcinosis differ?|Its deposits frequently resorb, but this bone never disappears [TOM p711, DMR p804]",
        "Treatment?|No effective treatment; excise ulcerated nodules [TOM p711, DMR p804]"]),
]
