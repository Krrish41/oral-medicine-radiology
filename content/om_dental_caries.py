# -*- coding: utf-8 -*-
"""
Oral Medicine and Radiology Pro - Part A: Oral Medicine
TOM Reference Chapter 18: Dental Caries (PDF pages 504-524)
with DMR Reference Chapter 21: Dental Caries (PDF pages 422-434)

Essay topics:
1. Definition, Etiology and Pathogenesis
2. Theories of Cariogenesis
3. Secondary Factors and Classification
4. Clinical Diagnosis, Transillumination and DIFOTI
5. Other Non-radiographic and Newer Aids
6. Radiographic Methods and Their Limitations
7. Interproximal Caries
8. Occlusal, Buccal, Lingual and Cervical Caries
9. Root Caries and Recurrent Caries
10. Nursing Bottle, Radiation and Rampant Caries
11. Arrested, Pre-eruptive, Linear Enamel, Acute and Chronic Caries
12. Radiographic Differential Diagnosis and Cervical Burnout
13. Control of Dental Caries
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


_CAT = "Oral Medicine: Teeth and Periodontium"

CHAPTERS = [
    {
        "id": "om_m18_definition_pathogenesis",
        "title": "Dental Caries: Definition, Etiology and Pathogenesis",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "9 min read",
        "key_points": [
            "Caries is a microbial disease of calcified tissues: demineralization of the inorganic and destruction of the organic part (TOM p505; DMR p422).",
            "Cariogenic plaque holds 2 x 10^8 bacteria per milligram; the critical pH is 5.5 (TOM p505).",
            "Remineralization begins about 30 minutes later through bicarbonate and ammonia, faster with fluoride (TOM p505).",
            "Streptococcus mutans makes sticky insoluble extracellular polysaccharide that holds acid against the tooth (TOM p505).",
            "Caries results only when repeated attacks give a net mineral loss; the loss is subsurface at first (TOM p505)."
        ],
        "clinical_pearl": "The surface over an early lesion is still intact because demineralization is mainly subsurface. That is why a sharp explorer can create the cavity it was looking for (TOM p505, p508).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Define dental caries. Discuss its etiology and pathogenesis.
* **Short Notes (5 Marks each):** (a) Demineralization and remineralization; (b) Critical pH; (c) Role of Streptococcus mutans; (d) White spot lesion.
* **Brief Answers (2 Marks each):** (1) Black's definition; (2) Critical pH; (3) Dietary factors; (4) Meaning of the word caries; (5) Acids formed in plaque.

### Formal Verbatim Definitions
> **Black, 1914 (TOM p504):** "Caries in its simplest expression consists in a chemical dissolution of the calcium salts of the tooth by lactic acid, followed by the decomposition of the organic matrix, or gelatinous body, which, in the dentine, is left after the solution of the calcium salts. In caries of the enamel, the whole substance of the tissue is removed by dissolving out the calcium salts, there being so little organic matrix in the enamel that it will not hang together, consequently a cavity is formed by the simple solution of the calcium salts of which it is composed. This solution always begins upon the surface, never in the interior. Decay of the teeth is, therefore, caused by an agent acting from without the tooth, never from within the tooth. It is something extraneous to the tooth, acting upon the surface in the beginning and penetrating little by little into its subsurface."

> **TOM p505:** "A microbial disease of the calcified tissues of the teeth, characterized by demineralization of the inorganic portion and destruction of the organic substance of the tooth."

> **DMR p422:** "Dental Caries is an infectious microbial disease of the calcified tissues of the teeth characterized by demineralization of the inorganic portion and destruction of the organic substance of the tooth."

**Caries** is a Latin word meaning **rot**. It affects nearly **95 percent** of the population *(DMR p422)*. It is the key factor in dental pain and tooth loss throughout the world *(TOM p504)*."""
            },
            {
                "title": "2. Etiology",
                "content": """### Etiologic Factors *(TOM p505)*
| Factor | Details |
| :--- | :--- |
| **Dietary** | Monosaccharides, disaccharides or polysaccharides; the amount consumed; whether taken between meals; the form (sticky food increases caries) |
| **Microorganisms** | Acidogenic *Streptococcus mutans* and *Actinomyces viscosus* (printed Actinomycosis) |
| **Systemic** | Hereditary, pregnancy and lactation factors have been suggested |
| **Host** | Poor oral hygiene and improper brushing technique |
| **Immunological** | Circulating antibodies protect against decay in non-human primates |"""
            },
            {
                "title": "3. Pathogenesis",
                "content": """### The Mineral *(TOM p505)*
Hydroxyapatite, Ca10(PO4)6(OH)2. In a neutral environment it is in equilibrium with saliva, which is saturated with calcium and phosphate.

### Steps *(TOM p505)*
1. **Fermentation:** oral organisms ferment carbohydrate to **lactic, acetic and formic acid**; the pH of the oral fluids falls.
2. **Demineralization:** at or below **pH 5.5** hydrogen ions react with hydroxyapatite; calcium and phosphate leach out. Surface crystals of the enamel rods dissolve, then the prism sheaths. The central core of the rods may remain, but altered light transmission makes the **white spot** visible.
3. **Remineralization:** after **30 minutes**, salivary **bicarbonate** and **ammonia** from salivary proteins raise the pH. Calcium and phosphate precipitate into the tooth. Small amounts of **fluoride** in plaque fluid or saliva hasten this.
4. **Further demineralization:** *S. mutans* forms insoluble, sticky **extracellular polysaccharides**, which help colonization and increase acid contact, ending in **cavitation**.
5. **Caries:** repeated attacks give a **net loss** of mineral. The surface layer remains intact while the loss is primarily **subsurface**; the process then extends to dentin and pulp."""
            },
            {
                "title": "4. Why a Lesion Looks Dark on the Film",
                "content": """### Radiographic Basis
* The initial lesion is an opaque white or brown spot beneath the plaque layer *(TOM p505)*.
* A carious area attenuates less radiation than intact tooth, so the film beneath receives more exposure and appears **darker** *(TOM p505)*.
* **Mineral loss needed before it shows:**

| Source | Figure |
| :--- | :--- |
| **TOM p510, p512** | At least 20 to 30 percent |
| **DMR p422** | Approximately 40 percent |
| **DMR p423** | Approximately 30 to 40 percent for lesions confined to enamel |

Both books are kept: quote the figure with its source."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Dynamic process:** demineralization alternates with remineralization *(TOM p505)*.
* **Frequency beats quantity:** every snack restarts the acid attack (extra: an explanation, not stated in these words by the source).

**Must-draw:** Curve of plaque pH against time with the critical line at 5.5, beside the subsurface white spot lesion. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            _cmp("Demineralization versus Remineralization (TOM p505)", "Feature|Demineralization|Remineralization",
                 "pH|At or below 5.5|Rising above 5.5",
                 "Driver|Lactic, acetic, formic acid|Bicarbonate, ammonia",
                 "Ions|Calcium and phosphate leave|Calcium and phosphate precipitate",
                 "Helped by|Sticky polysaccharide|Fluoride"),
        ],
        "must_draw": "pH curve after a sugar rinse falling below 5.5 and recovering after 30 minutes, next to an enamel section with an intact surface layer and a subsurface lesion under plaque.",
        "viva_questions": _vq(
            "Define dental caries.|A microbial disease of the calcified tissues with demineralization of the inorganic portion and destruction of the organic substance [TOM p505]",
            "What does the word caries mean?|Rot, in Latin [DMR p422]",
            "What is the critical pH?|5.5 [TOM p505]",
            "How many bacteria does cariogenic plaque contain?|2 x 10^8 per milligram [TOM p505]",
            "Name the acids formed.|Lactic, acetic and formic acid [TOM p505]",
            "Which organism is of primary concern?|Streptococcus mutans [TOM p505]",
            "What does S. mutans make that helps caries?|Insoluble, sticky extracellular polysaccharides [TOM p505]",
            "When does remineralization begin?|After about 30 minutes [TOM p505]",
            "Which buffers raise the pH?|Bicarbonate ions and ammonia from salivary proteins [TOM p505]",
            "Where is the first mineral loss?|Primarily subsurface, with an intact surface layer [TOM p505]",
            "Which form of food is most cariogenic?|Sticky food [TOM p505]",
            "What proportion of people is affected?|Nearly 95 percent [DMR p422]",
            "Where does caries begin according to Black?|Always upon the surface, never in the interior [TOM p504]"
        )
    },
    {
        "id": "om_m18_theories",
        "title": "Theories of Cariogenesis",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "11 min read",
        "key_points": [
            "Miller's chemoparasitic theory: decalcification by acid, then dissolution of the softened residue (TOM p506).",
            "Proteolytic theory of Gottlieb: organic pathways are invaded first; yellow pigmentation is characteristic (TOM p506).",
            "Proteolysis-chelation theory of Schatz: mineral lost at neutral or alkaline pH by chelates (TOM p506).",
            "Sucrose-chelation theory, Eggers-Lura 1967; autoimmune theory, Burch and Jackson 1966 (TOM p506-507).",
            "The acidogenic theory is generally agreed (TOM p506)."
        ],
        "clinical_pearl": "Ask of every theory: what is attacked first, and at what pH? Acid theories need a low pH; chelation works at a neutral or alkaline pH (TOM p506).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Theories of Cariogenesis is a Textbook Short Question, p524; Others Predicted)
* **Long Essay (15 Marks):** Describe the various theories of dental caries and discuss the most accepted one.
* **Short Notes (5 Marks each):** (a) Theories of cariogenesis; (b) Miller's chemoparasitic theory; (c) Proteolysis-chelation theory; (d) Proteolytic theory.
* **Brief Answers (2 Marks each):** (1) Worm theory; (2) Chelate; (3) Autoimmune theory; (4) Sulfatase theory; (5) Objection to the sucrose-chelation theory."""
            },
            {
                "title": "2. Early Theories",
                "content": """### Early Theories *(TOM p505-506)*
| Theory | Author, time | Idea |
| :--- | :--- | :--- |
| **Worms** | Sumerian clay tablets, about 5000 BC; Leeuwenhoek 1700 | A worm drank the blood of the teeth and fed on the roots; Leeuwenhoek described little worms from a corrupt tooth |
| **Humors** | Ancient Greeks | Imbalance of blood, phlegm, black bile and yellow bile (sanguine, phlegmatic, melancholic, choleric). **Hippocrates** drew attention to stagnation of food, with local and systemic factors |
| **Vital** | 18th century | Caries starts within the tooth, like bone gangrene; explains deep penetration with a barely detectable catch in the fissure |
| **Chemical** | Parmly 1819; supported by Robertson 1835 and Regnart (printed 1938) | An unidentified chemical agent from putrefied food acts on the enamel surface |
| **Parasitic or septic** | Erdl 1843; Ficinus | Filamentous parasites on the surface membrane; Ficinus called them **denticolae**, decomposing enamel, then dentin |"""
            },
            {
                "title": "3. Chemoparasitic and Acidogenic Theories",
                "content": """### Chemoparasitic Theory: W.D. Miller, from 1889 *(TOM p506)*
> "Dental decay is a chemo-parasitic process consisting of two stages, the decalcification of the enamel, which results in its total destruction and decalcification of dentin, as a preliminary stage, followed by dissolution of softened residue. The acid which affects this primary decalcification is derived from the fermentation of starches and sugar lodged in the retaining centers of the teeth."

**Miller's experiments showed:**
1. Acid is present in the deeper carious lesion (litmus paper).
2. Bread and sugar, but not meat, mixed with saliva at **37 degrees C** can decalcify the entire crown.
3. Several mouth bacteria (at least **30 species** isolated) make enough acid.
4. **Lactic acid** is identifiable in carbohydrate-saliva mixtures.
5. Different organisms (filamentous, long and short bacilli, micrococci) invade carious dentin.

**Williams, 1897** supported it: plaque localizes the acids against the tooth and partly prevents dilution and neutralization by saliva.

### Acidogenic Theory *(TOM p506)*
* Generally agreed: acid from the action of microorganisms on carbohydrate decalcifies the inorganic portion, with disintegration of the organic substance.
* **Cariogenicity varies** with frequency of ingestion, physical form, chemical composition, route of administration and other food constituents. Sticky solids are worse than liquids.
* **Organisms:** *Lactobacillus acidophilus* and *Streptococcus mutans*. **Acids:** chiefly lactic and butyric."""
            },
            {
                "title": "4. Proteolytic and Chelation Theories",
                "content": """### Proteolytic Theory *(TOM p506)*
* **Gottlieb 1944; Gottlieb, Diamond and Applebaum 1946.** The organic elements are the initial pathway of invasion.
* Human enamel has only **1.5 to 2 percent organic material**, of which 0.3 to 0.4 percent is protein. Hydrolytic enzymes attack it before the inorganic phase is lost.
* Acid accompanies proteolysis: less in lamellar involvement, more in rod sheath involvement.
* **Yellow pigmentation**, from proteolytic organisms, is characteristic of caries.

### Proteolysis-chelation Theory: Schatz *(TOM p506)*
* **Chelate:** an inorganic metal ion combined with at least two electron-rich functional groups in a single organic molecule (Greek *chele*, claw), forming a heterocyclic ring.
* **Keratinolytic** organisms break down the protein, chiefly **keratin**. The products form **soluble chelates** with the mineral and decalcify enamel at **neutral or even alkaline pH**.
* Organic and inorganic constituents are demolished simultaneously.

### Sucrose-chelation Theory: Eggers-Lura, 1967 *(TOM p506-507)*
* Sucrose itself, not its acid, dissolves enamel by forming **unionized calcium saccharates**; phosphorylating enzymes remove inorganic phosphate from enamel.
* **Objection:** saliva is an abundant source of phosphate, so withdrawal from enamel is highly improbable."""
            },
            {
                "title": "5. Autoimmune and Sulfatase Theories; Must-Draw",
                "content": """### Autoimmune Theory: Burch and Jackson, 1966 *(TOM p507)*
* Odontoblasts at specific sites in the pulp of specific teeth are damaged by an autoimmune process, so the defense of the overlying dentin and enamel is compromised. Caries is regarded as a **degenerative** process.
* A somatic gene mutation in central growth control stem cells gives mutant cells that synthesize **autoantibody**; this decides the sites of susceptibility.

### Sulfatase Theory: Pincus *(TOM p507)*
* Bacterial **sulfatase** hydrolyzes mucoitin sulfate of enamel and chondroitin sulfate of dentin to **sulfuric acid**, which decalcifies.
* **Highly unlikely:** sulfated polysaccharides in enamel are few and not readily accessible.

**Must-draw:** Three-lane chart of the acid, proteolytic and chelation routes into enamel. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            _cmp("Acid, Proteolytic and Chelation Theories (TOM p506)", "Feature|Chemoparasitic|Proteolytic|Proteolysis-chelation",
                 "Author|W.D. Miller, 1889|Gottlieb, 1944|Schatz",
                 "First attack|Inorganic mineral|Organic pathways|Organic matter, chiefly keratin",
                 "Agent|Acid from carbohydrate|Hydrolytic enzymes|Chelating breakdown products",
                 "pH|Acid|Acid accompanies it|Neutral or alkaline",
                 "Loss|Mineral, then organic residue|Organic, then mineral|Both together"),
        ],
        "must_draw": "Three lanes leading into enamel: carbohydrate to acid to mineral loss; enzymes to lamellae and rod sheaths; keratin breakdown to chelates holding calcium in a claw at neutral pH.",
        "viva_questions": _vq(
            "Who proposed the chemoparasitic theory?|W.D. Miller, from 1889 [TOM p506]",
            "What are its two stages?|Decalcification, then dissolution of the softened residue [TOM p506]",
            "At what temperature did Miller incubate food with saliva?|37 degrees C [TOM p506]",
            "Which food did not decalcify the tooth?|Meat [TOM p506]",
            "What did Williams add in 1897?|Dental plaque as a medium localizing the acids [TOM p506]",
            "Who proposed the proteolytic theory?|Gottlieb, 1944 [TOM p506]",
            "How much organic material is in enamel?|About 1.5 to 2 percent [TOM p506]",
            "What does chele mean?|Claw [TOM p506]",
            "At what pH does chelation act?|Neutral or even alkaline [TOM p506]",
            "Who proposed the sucrose-chelation theory?|Eggers-Lura, 1967 [TOM p506]",
            "Who proposed the autoimmune theory?|Burch and Jackson, 1966 [TOM p507]",
            "Why is the sulfatase theory unlikely?|Sulfated polysaccharides in enamel are few and not accessible [TOM p507]",
            "What did Ficinus call the organisms?|Denticolae [TOM p506]",
            "Which theory is generally agreed?|The acidogenic theory [TOM p506]"
        )
    },
    {
        "id": "om_m18_classification",
        "title": "Secondary Factors in Dental Caries and Classification",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "8 min read",
        "key_points": [
            "Teeth are most susceptible in the first 2 years after eruption, until calcification is completed (TOM p507).",
            "Both thick ropy and thin watery saliva are linked with rampant caries (TOM p507).",
            "First classification: location, tissue, virginity and progression (TOM p507-508).",
            "Mount, 1997: sites 1 to 3 and sizes 1 to 4 (TOM p508).",
            "Radiographic severity: incipient, moderate, advanced and severe (DMR p423)."
        ],
        "clinical_pearl": "In Mount's scheme the site tells you where, the size tells you what to do: size 1 is just beyond remineralization, size 4 has lost most of the crown (TOM p508).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Long Essay is the Textbook's Own Question, p524; Others Predicted)
* **Long Essay (15 Marks):** Classify dental caries. Write in detail about different diagnostic methods for dental caries.
* **Short Notes (5 Marks each):** (a) Types of caries; (b) Mount's classification; (c) Secondary factors in dental caries; (d) Saliva and caries.
* **Brief Answers (2 Marks each):** (1) Primary and secondary caries; (2) Site 3; (3) Size 3; (4) Rapidly progressive caries; (5) Vulnerable pits."""
            },
            {
                "title": "2. Secondary Factors",
                "content": """### Anatomic Characteristics *(TOM p507)*
* **First 2 years after eruption:** susceptible, because a further 2 years are needed to complete calcification.
* **First permanent molars:** incompletely coalesced pits and fissures hold plaque against exposed dentin.
* **Vulnerable pits:** lingual pits of maxillary first permanent molars, buccal pits of mandibular first permanent molars, lingual pits of maxillary incisors.
* **Enamel hypoplasia** predisposes to caries.

### Other Factors *(TOM p507)*
* **Arrangement:** crowded, irregular teeth are not cleaned during mastication.
* **Appliances:** partial dentures, space maintainers and orthodontic appliances retain food and plaque.
* **Saliva:** thick ropy and thin watery saliva are both responsible for rampant caries; xerostomia also raises susceptibility."""
            },
            {
                "title": "3. First Classification",
                "content": """### First Classification *(TOM p507-508)*
| Basis | Types |
| :--- | :--- |
| **Location** | Pit and fissure (occlusal; buccal or lingual pit); smooth surface (proximal; buccal or lingual surface); root caries |
| **Tissue involved** | Enamel; dentinal; cemental |
| **Virginity of the lesion** | Primary; secondary |
| **Progression** | Progressive: rapidly (nursing caries, radiation caries) or slowly; arrested |"""
            },
            {
                "title": "4. Mount's and the Radiographic Classifications",
                "content": """### Second Classification: Mount, 1997 *(TOM p508)*
| Site | Lesions |
| :--- | :--- |
| **Site 1** | Pits and fissures of posterior teeth and other surfaces: buccal grooves of mandibular molars, palatal grooves of maxillary molars, erosion of incisal edges |
| **Site 2** | Contact areas of posterior and anterior teeth |
| **Site 3** | Gingival third of all teeth |

| Size | Meaning |
| :--- | :--- |
| **1 (mild)** | Just beyond remineralization |
| **2 (moderate)** | Larger, with adequate tooth to support the restoration |
| **3 (enlarged)** | Tooth structure and restoration susceptible to fracture |
| **4 (severe)** | Major portion of the tooth destroyed |

### Radiographic Appearance of Caries *(DMR p423)*
| Basis | Types |
| :--- | :--- |
| **Severity and extent** | Incipient, moderate, advanced, severe |
| **Location** | Pit and fissure (occlusal, buccal or lingual pit); smooth surface (proximal, buccal or lingual, root surface); recurrent |
| **Etiology** | Recurrent, rampant, radiation |"""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Secondary means recurrent:** at the margin of a restoration *(TOM p507; DMR p426)*.
* **Three sites, four sizes** *(TOM p508)*.

**Must-draw:** Tooth outline with every location of caries labelled, and Mount's site and size grid. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            _cmp("Pit and Fissure versus Smooth Surface Caries (TOM p507-514)", "Feature|Pit and fissure|Smooth surface",
                 "Site|Occlusal, buccal and lingual pits|Proximal, buccal, lingual",
                 "Opening|Tiny, undermined enamel|White spot, then cavity",
                 "Best film|Seen once dentin is reached|Bitewing for proximal lesions"),
            _cmp("Primary versus Secondary Caries (TOM p507, p516)", "Feature|Primary|Secondary",
                 "Site|Unrestored surface|Margin of a restoration",
                 "Cause|Plaque and diet|Also poor margin, leakage, incomplete excavation"),
        ],
        "must_draw": "Two-tooth diagram labelled occlusal, proximal, cervical, root and recurrent caries, with a grid of Mount's three sites against four sizes.",
        "viva_questions": _vq(
            "Why are newly erupted teeth susceptible?|Calcification needs a further 2 years to be completed [TOM p507]",
            "Which molars often have uncoalesced fissures?|First permanent molars [TOM p507]",
            "Which pits are vulnerable?|Lingual of maxillary first molars, buccal of mandibular first molars, lingual of maxillary incisors [TOM p507]",
            "Which kind of saliva favors rampant caries?|Both thick ropy and thin watery saliva [TOM p507]",
            "Classify caries by tissue.|Enamel, dentinal and cemental [TOM p507]",
            "What is virginity of the lesion?|Whether it is primary or secondary [TOM p507]",
            "Name two rapidly progressive caries.|Nursing caries and radiation caries [TOM p508]",
            "Who gave the site and size classification?|Mount, 1997 [TOM p508]",
            "What is site 2?|Contact areas of posterior and anterior teeth [TOM p508]",
            "What is site 3?|Gingival third of all teeth [TOM p508]",
            "What is size 1?|A lesion just beyond remineralization [TOM p508]",
            "What is size 3?|Tooth and restoration susceptible to fracture [TOM p508]",
            "Name the four radiographic grades.|Incipient, moderate, advanced and severe [DMR p423]"
        )
    },
    {
        "id": "om_m18_clinical_diagnosis",
        "title": "Clinical Diagnosis of Caries: Visual, Tactile, Tooth Separation, FOTI and DIFOTI",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "9 min read",
        "key_points": [
            "Visual inspection: very low sensitivity, high specificity; teeth clean, dry and well lit (TOM p508).",
            "Drying shows a white spot because air (1.0) is further from enamel (1.62) than water (1.33) (TOM p508).",
            "Use an explorer lightly or not at all on occlusal surfaces (TOM p508).",
            "FOTI: demineralized areas look dark; detects 70 to 90 percent of dentinal lesions (TOM p509).",
            "DIFOTI adds a CCD camera to FOTI but does not measure depth (TOM p509)."
        ],
        "clinical_pearl": "A sticking probe may only mean a deep fissure. It does not improve accuracy, and it may break the intact surface or carry organisms into a sterile fissure (TOM p508).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted; the Textbook Long Essay on p524 Asks for All Diagnostic Methods)
* **Long Essay (15 Marks):** Enumerate the methods of diagnosing dental caries. Describe the clinical methods and fiberoptic transillumination.
* **Short Notes (5 Marks each):** (a) FOTI; (b) DIFOTI; (c) Explorer in caries diagnosis; (d) Tooth separation.
* **Brief Answers (2 Marks each):** (1) Ideal caries test; (2) Refractive indices; (3) Limitation of DIFOTI; (4) Sensitivity of visual inspection; (5) Who introduced probing.

### The Ideal Test *(TOM p508)*
Accurate, sensitive, specific, reproducible and reliable, and should not transfer *S. mutans* or other bacteria from affected to unaffected areas.

### Outline of Methods *(DMR p422)*
* **Careful clinical examination:** direct vision of clean, dry teeth; gentle probing; transillumination.
* **Radiographic examination:** bitewings in adults and children; periapical paralleling technique in adults."""
            },
            {
                "title": "2. Visual Inspection",
                "content": """### Features *(TOM p508)*
* Very **low sensitivity**, **high specificity**; limited sensitivity for occlusal caries.
* Teeth must be clean, dry and well illuminated.
* Black or brown discoloration and fissure morphology are **not reliable**. Unstained **opacities** are more useful.

### Why Drying Helps: Black's Explanation *(TOM p508)*
| Medium | Refractive index |
| :--- | :--- |
| **Air** | 1.0 |
| **Water** | 1.33 |
| **Enamel** | 1.62 |

When a small white spot is dried, air replaces water in the porous tissue. The larger difference from enamel makes the lesion easier to see."""
            },
            {
                "title": "3. Tactile Method and Tooth Separation",
                "content": """### Explorer *(TOM p508)*
* **Black et al, 1924:** pass the explorer into pits and note softening and whether it catches.
* **Low sensitivity** for occlusal dentinal lesions. A sticking probe may only reflect local anatomy.
* **Risks:** damage or cavitation of a superficial lesion; inoculation of a sterile fissure after an infected one.
* **Contrary evidence:** an **11 year** study with repeated vigorous probing (up to six times) showed no increase in caries.
* In **Scandinavian** countries pressure with a sharp explorer is not approved.
* **Conclusion:** use it lightly or not at all on occlusal surfaces. When enamel is cavitated, dentin is usually involved.

### Tooth Separation *(TOM p508-509)*
Orthodontic separators for a few days around the contact improve visibility and admit a **blunt probe**. Believed to detect very small enamel lesions missed by radiographs."""
            },
            {
                "title": "4. FOTI and DIFOTI",
                "content": """### Fiberoptic Transilluminator (FOTI) *(TOM p509)*
* Used since the **1970s**; a **qualitative** method.
* White light from a cold source passes through a fiber to a probe on the buccal or lingual side; the tooth is viewed from the **occlusal**. Demineralized areas are **darker**.
* Superior to clinical examination; some report detection of **70 to 90 percent** of dentinal lesions.
* No advantage over radiographs for interproximal caries; depth and cavitation are difficult to estimate in close contacts.
* DMR adds that it helps to quantify mineral loss on proximal surfaces but **cannot detect small lesions** *(DMR p422)*. TOM calls it qualitative; both are kept.

### Digital Imaging FOTI (DIFOTI) *(TOM p509)*
* FOTI plus a digital **CCD camera**; the image goes to a computer for analysis.
* **Visible light**, no ionizing radiation; for smooth and occlusal surfaces. Carious tissue scatters light and looks dark.
* **Uses:** early lesions, monitoring progress, fractures, decalcification, integrity of amalgam, composites, sealants and orthodontic bands.
* **Limitations:** does not measure depth; learning curve to separate deep fissures, stains and dentin lesions; **white spots can be mistaken for cavitation**."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Look, dry, light; do not dig** *(TOM p508)*.
* **FOTI is light through the tooth; DIFOTI is the same light with a camera** *(TOM p509)*.

**Must-draw:** FOTI set-up: cold light probe on the buccal side, eye above, dark shadow at the lesion. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            _cmp("FOTI versus DIFOTI (TOM p509)", "Feature|FOTI|DIFOTI",
                 "Light|Cold white light by fiber|Same, visible light",
                 "Receiver|Examiner's eye|CCD camera and computer",
                 "Record|None|Image stored for monitoring",
                 "Weakness|Depth and cavitation hard to judge|No depth; white spots mistaken for cavities"),
            _cmp("Visual versus Tactile Examination (TOM p508)", "Feature|Visual|Tactile",
                 "Sensitivity|Very low|Low for occlusal dentinal lesions",
                 "Needs|Clean, dry, lit tooth|Light touch only",
                 "Danger|Stain misread as caries|Damage and transfer of organisms"),
        ],
        "must_draw": "Molar in cross section with a fiberoptic probe on the buccal side, light crossing to the observer above, and a dark proximal lesion; add a CCD camera and computer for DIFOTI.",
        "viva_questions": _vq(
            "What are the qualities of an ideal caries test?|Accurate, sensitive, specific, reproducible, reliable and not transferring bacteria [TOM p508]",
            "Sensitivity and specificity of visual inspection?|Very low sensitivity and high specificity [TOM p508]",
            "Why is a white spot clearer when dried?|Air replaces water, and its refractive index is further from enamel [TOM p508]",
            "Refractive index of enamel?|1.62 [TOM p508]",
            "Who described probing of pits?|Black et al, 1924 [TOM p508]",
            "Why avoid a sharp explorer?|It may cavitate a superficial lesion or inoculate a sterile fissure [TOM p508]",
            "What is tooth separation?|Orthodontic separators placed for a few days to expose the contact area [TOM p508-509]",
            "Expand FOTI.|Fiberoptic transilluminator [TOM p509]",
            "How does caries look with FOTI?|Darker than the surrounding sound tissue [TOM p509]",
            "What percentage of dentinal lesions can FOTI detect?|70 to 90 percent [TOM p509]",
            "What does DIFOTI add?|A digital CCD camera and computer analysis [TOM p509]",
            "What can DIFOTI not do?|Measure lesion depth [TOM p509]",
            "Can FOTI show small lesions?|No, according to DMR [DMR p422]"
        )
    },
    {
        "id": "om_m18_other_aids",
        "title": "Other Diagnostic Aids for Caries: Electrical, Fluorescence, Dyes, Ultrasound and Newer Methods",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "10 min read",
        "key_points": [
            "Caries meter lights: green none, yellow enamel, orange dentin, red pulp (TOM p509; DMR p423).",
            "Enamel dyes: procion, calcein. Dentin dyes: 0.5 percent basic fuchsin in propylene glycol, acid red 52 (TOM p509).",
            "Ultrasound at 13.5 MHz: sound enamel gives no echo, caries gives high amplitude echoes (TOM p510).",
            "D-Carie mini: pen-sized, LED fiberoptic, green turns to red with a sound (TOM p511).",
            "QLF measures smooth surfaces; Diagnodent laser measures occlusal surfaces (DMR p422)."
        ],
        "clinical_pearl": "Match the aid to the surface: QLF for smooth surfaces, laser and electrical conductance for occlusal, transillumination for proximal (DMR p422-423).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Discuss recent advances in the detection of dental caries.
* **Short Notes (5 Marks each):** (a) Electrical conductance measurement; (b) Caries detector dyes; (c) Ultrasonic imaging; (d) Dermatoglyphics; (e) Bluetooth technology for pH detection.
* **Brief Answers (2 Marks each):** (1) Colors of the caries meter; (2) Basic fuchsin; (3) Videoscope; (4) QLF; (5) DNA chip technology."""
            },
            {
                "title": "2. Electrical, Luminescence and Fluorescence Methods",
                "content": """### Electrical Conductance Measurement *(TOM p509; DMR p423)*
Sound surfaces have limited or no conductivity; it rises with increasing demineralization. Helps quantify mineral loss on **occlusal** surfaces.

| Light | Meaning |
| :--- | :--- |
| **Green** | No caries |
| **Yellow** | Enamel caries |
| **Orange** | Dentin caries |
| **Red** | Pulpal involvement |

### Visible Luminescent Spectroscopy *(TOM p509)*
Quasi-monochromatic light from a **tungsten** source, dispersed with a grating monochromator, is focused on the teeth. Decayed and non-decayed regions give different emission spectra.

### Fluorescence *(TOM p509; DMR p422)*
* Acid dissolution causes a **local decrease in fluorescence**.
* **Quantitative light fluorescence (QLF):** mineral loss on **smooth** surfaces.
* **Diagnodent laser light:** mineral loss on **occlusal** surfaces."""
            },
            {
                "title": "3. Dyes, Ultrasound and Videoscope",
                "content": """### Caries Detector Dyes *(TOM p509)*
* **Silver nitrate, methyl red and alizarin stain** show carious sites by change of color; removal from altered enamel is difficult.
* Altered enamel has more reactive calcium, which reacts with carboxylic and sulfonic acid groups of the dye.

| Tissue | Dyes |
| :--- | :--- |
| **Carious enamel** | Procion, calcein, fluorescent dye, brilliant blue |
| **Carious dentin** | Basic fuchsin 0.5 percent with propylene glycol, acid red 52 (acid rhodamine B), methylene blue |

### Ultrasonic Imaging *(TOM p510)*
* A pulsed **13.5 MHz** beam; reflected echoes become a black, white and gray picture on a screen.
* **Sound enamel:** absorbs the beam, **no echoes**. **Carious enamel:** **high amplitude echoes**.
* **Advantages:** no X-ray exposure; alternative for approximal surfaces; more sensitive than visual and tactile methods.
* **Disadvantages:** poor resolution, wave diffraction in air, mainly in-vitro, not quantitative.

### Videoscope *(TOM p510)*
A miniature color video camera with an endoscope, on a metal mirror holder. Gives a magnified enamel image on the screen that can be stored."""
            },
            {
                "title": "4. Newer Methods",
                "content": """### Mini D Caries *(TOM p511)*
Pen-sized, cordless, fiberoptic device with LEDs. No calibration; works in a humid mouth after normal cleaning. Detects early occlusal and interproximal caries; an audible signal and a green light turning **red** mark caries.

### Bluetooth Technology for pH *(TOM p511)*
* A miniature node on the tooth, like a tooth jewel: (a) digital micro pH meter, (b) power supply, (c) wireless communicating device.
* Below **pH 5.5** it sends a caution to a mobile phone; the subject then brushes and flosses, or uses medicated gum or mouthwash.

### Palmistry (Dermatoglyphics) *(TOM p511)*
* Study of the dermal ridges of palms and soles; term coined by **Harold Cummins and Midlo, 1926**.
* Epidermal ridges, lip, alveolus, teeth and palate form from **ectoderm** in the same period (**6 to 9 weeks**), so patterns may show the genetic predisposition of children to caries. Children and their parents show a similar pattern of caries.

### DNA Chip Technology (DNACT) *(TOM p511)*
Identifies and ranks genes associated with caries and periodontitis, as diagnostic markers, drug targets and a basis for customized treatment and prevention in children, adults and elders."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Traffic light logic:** green, yellow, orange, red follow the lesion from none to pulp *(TOM p509)*.
* **Echo means caries** *(TOM p510)*.

**Must-draw:** Four-light caries meter and the ultrasound echo picture of sound and carious enamel. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            _cmp("Which Aid for Which Surface (DMR p422-423)", "Aid|Surface|Principle",
                 "QLF|Smooth surfaces|Loss of fluorescence",
                 "Diagnodent|Occlusal surfaces|Laser light",
                 "FOTI|Proximal surfaces|Transmitted light",
                 "Electrical conductance|Occlusal surfaces|Conductivity rises with porosity"),
            _cmp("Sound versus Carious Enamel in the Tests (TOM p509-510)", "Test|Sound|Carious",
                 "Ultrasound|No echoes|High amplitude echoes",
                 "Electrical conductance|Little or none|Raised",
                 "Fluorescence|Normal|Decreased"),
        ],
        "must_draw": "Row of four lights labelled green, yellow, orange and red over a tooth cut to show enamel, dentin and pulp, with an ultrasound strip: flat trace for sound enamel, tall echo for caries.",
        "viva_questions": _vq(
            "Give the four lights of the caries meter.|Green no caries, yellow enamel, orange dentin, red pulp [TOM p509]",
            "Why does conductance rise in caries?|Demineralized, porous enamel conducts, sound enamel does not [TOM p509]",
            "What happens to fluorescence in caries?|It decreases locally [TOM p509]",
            "Name dyes for carious enamel.|Procion, calcein, fluorescent dye and brilliant blue [TOM p509]",
            "Name dyes for carious dentin.|Basic fuchsin 0.5 percent in propylene glycol, acid red 52 and methylene blue [TOM p509]",
            "Ultrasound frequency used?|13.5 MHz [TOM p510]",
            "Which enamel gives echoes?|Carious enamel [TOM p510]",
            "Name two disadvantages of ultrasound.|Poor resolution and not quantitative [TOM p510]",
            "What is a videoscope?|A camera integrated with an endoscope that records a magnified image [TOM p510]",
            "How does the D-Carie mini signal caries?|A sound and a green light turning red [TOM p511]",
            "At which pH does the Bluetooth node warn?|Below 5.5 [TOM p511]",
            "Who coined dermatoglyphics?|Harold Cummins and Midlo in 1926 [TOM p511]",
            "Which aid suits smooth surfaces?|Quantitative light fluorescence [DMR p422]",
            "Which aid suits occlusal surfaces?|Diagnodent laser light and electrical conductance [DMR p422-423]"
        )
    },
    {
        "id": "om_m18_radiographic_methods",
        "title": "Radiographic Diagnosis of Caries: Projections, Xeroradiography and Limitations",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "11 min read",
        "key_points": [
            "Bitewing for interproximal, periapical for gross and root caries, OPG for multiple or rampant caries (DMR p422).",
            "A lesion is larger clinically than on the film; very early lesions are not seen at all (TOM p510; DMR p430).",
            "Changing the horizontal angulation can push an enamel lesion into dentin on the film (TOM p510; DMR p431).",
            "Xeroradiography uses a selenium-coated aluminium plate and gives edge enhancement (TOM p510).",
            "Pulp exposure cannot be determined from a radiograph alone (DMR p424)."
        ],
        "clinical_pearl": "The film shows a three dimensional tooth in two dimensions. A shallow buccal lesion and a deep one, or a proximal lesion lying over the pulp and one entering it, can look the same (DMR p433).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted; Part of the Textbook Long Essay on p524)
* **Long Essay (15 Marks):** Discuss the role of radiographs in the diagnosis of dental caries and their limitations.
* **Short Notes (5 Marks each):** (a) Bitewing radiograph; (b) Xeroradiography; (c) Limitations of radiographic diagnosis of caries; (d) Digital receptors in caries diagnosis.
* **Brief Answers (2 Marks each):** (1) Mineral loss needed; (2) Selenium plate; (3) Effect of horizontal angulation; (4) OPG and occlusal caries; (5) Edge enhancement."""
            },
            {
                "title": "2. Projections and What They Show",
                "content": """### Radiographs for Caries *(DMR p422)*
| Radiograph | Use |
| :--- | :--- |
| **Bitewing** | Interproximal areas, distal ends of premolars and molars, caries at the CE junction |
| **Periapical** | Gross lesions, root caries, apical and interradicular bone changes |
| **OPG** | Multiple carious teeth or rampant caries |

* **Bitewing:** caries is most frequent just below the contact point, mesially or distally *(TOM p510)*.
* **Panoramic tomographs** are not recommended for caries. They may show **occlusal caries in molars** better than bitewings, because the lesion is in the middle of the focused slice and the buccal and lingual surfaces are blurred out *(DMR p422)*.

### Digital Receptors *(DMR p422)*
Solid state sensors with a cord, phosphor plates, and cordless sensors. **Disadvantages:** smaller than size 2 film, so fewer interproximal surfaces per bitewing; stiffness and thickness cause projection errors and retakes.

### Other Imaging Methods Listed *(TOM p510-511)*
Panoramic radiograph; digital imaging; digital subtraction radiography; tuned aperture computed tomography (TACT); cone beam computed tomography (CBCT); magnetic resonance microimaging (MRM); lasers; Diagnodent; optical coherence tomography (OCT); polarization sensitive OCT; Raman spectroscopy; terahertz imaging."""
            },
            {
                "title": "3. Xeroradiography",
                "content": """### Principle *(TOM p510)*
Also called **edge enhancement radiography**: areas of different density are differentiated at their margins. It simulates a xerox machine.

1. Image is recorded on an **aluminium plate coated with selenium**.
2. Selenium particles get a uniform electrostatic charge and are stored in the **conditioner**.
3. X-rays selectively discharge the particles, forming a **latent image**.
4. The **processor** converts it to a positive image (development).
5. Both positive and negative prints are possible: positive current attracts negative particles, and the reverse.

**Sensitivity:** twice D speed film, comparable to E speed film. Number 1 and 2 films; the unit is the **110 xeroradiographic unit**.

### Limitations *(TOM p510)*
* Electric charge causes discomfort in the humid mouth.
* Exposure time varies, as the exact plate thickness is not decided.
* Processing must be completed in **15 minutes**."""
            },
            {
                "title": "4. Limitations of Radiographic Diagnosis",
                "content": """### Combined List *(TOM p510; DMR p430-432)*
* **Mineral loss threshold:** at least 20 to 30 percent (TOM p510); about 40 percent (DMR p422); 30 to 40 percent for enamel lesions (DMR p423).
* **Size:** lesions are usually **larger clinically** than on the film; very early lesions are not evident.
* **Technique:** a change of **horizontal angulation** makes an enamel lesion appear to have progressed into dentin; tube head position may **hide recurrent caries**.
* **Exposure factors** alter contrast and so the apparent size of the lesion.
* **Two dimensional image:** these cannot always be determined:

| Feature | Reason |
| :--- | :--- |
| **Exact site, buccal or lingual** | Both project the same shadow |
| **Buccolingual extent** | Shallow and deep lesions look alike |
| **Distance from the pulp horns** | The two shadows may not be in the same plane |
| **Presence of an enamel lesion** | Dense overlying enamel obscures decalcification |
| **Recurrent caries** | Restoration may overlie it, a lesion at the base of an interproximal box may be missed, and only part of a restoration can be assessed |

* **Cervical burnout** is more obvious next to a dense white restoration."""
            },
            {
                "title": "5. Treatment Decision & Must-Draw",
                "content": """### Treatment Considerations *(DMR p430)*
* Caries is a daily, dynamic process, **reversible in the earlier stages**.
* **Lesion limited to enamel:** good prospect of arrest or reversal with preventive and remineralization methods; no change on later films means that they were effective.
* **Surface no longer intact and lesion into dentin:** restoration.

**Must-draw:** The same enamel lesion projected with a correct and an altered horizontal angulation. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            _cmp("Bitewing, Periapical and OPG in Caries (DMR p422)", "Feature|Bitewing|Periapical|OPG",
                 "Best for|Interproximal and CE junction caries|Gross and root caries|Multiple or rampant caries",
                 "Extra information|Upper and lower crowns together|Apical and interradicular bone|Occlusal caries of molars in focus",
                 "Limit|No apices (extra)|Fewer teeth (extra)|Not recommended for routine caries diagnosis"),
            _cmp("Xeroradiography versus Conventional Film (TOM p510)", "Feature|Xeroradiography|Film",
                 "Receptor|Selenium on aluminium|Silver halide emulsion (extra)",
                 "Special quality|Edge enhancement|No edge enhancement",
                 "Speed|Twice D, equal to E|D or E",
                 "Processing|Within 15 minutes|Wet chemistry (extra)"),
        ],
        "must_draw": "Two tooth plans with X-ray beams: correct angulation shows the lesion inside the enamel, altered angulation throws its shadow over the dentin. Add shallow and deep buccal lesions giving the same shadow.",
        "viva_questions": _vq(
            "Which film is best for proximal caries?|Bitewing [TOM p510; DMR p422]",
            "Where does proximal caries start in relation to the contact?|Just below the contact point [TOM p510]",
            "How much mineral loss is needed to see caries?|20 to 30 percent in TOM, about 40 percent in DMR [TOM p510; DMR p422]",
            "Is the lesion larger on the film or in the tooth?|In the tooth [TOM p510; DMR p430]",
            "What does wrong horizontal angulation do?|Makes an enamel lesion appear to be in dentin [TOM p510; DMR p431]",
            "Why may an OPG show occlusal caries well?|The lesion is in the focused slice and the buccal and lingual surfaces are blurred [DMR p422]",
            "Another name for xeroradiography?|Edge enhancement radiography [TOM p510]",
            "What coats the xeroradiographic plate?|Selenium on aluminium [TOM p510]",
            "How fast must it be processed?|Within 15 minutes [TOM p510]",
            "How sensitive is it?|Twice D speed film, comparable to E speed [TOM p510]",
            "Can pulp exposure be read from a film?|No, not from the radiograph alone [DMR p424]",
            "Disadvantage of a digital sensor?|Smaller, stiffer and thicker, so fewer surfaces and more retakes [DMR p422]",
            "When is a lesion restored?|When the surface is not intact and it has progressed into dentin [DMR p430]",
            "Expand TACT.|Tuned aperture computed tomography [TOM p511]"
        )
    },
    {
        "id": "om_m18_interproximal",
        "title": "Interproximal Caries: Clinical and Radiographic Stages",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "9 min read",
        "key_points": [
            "Lies between the contact point and the free gingival margin; it never starts below the margin (TOM p512; DMR p423).",
            "White spot takes 3 to 4 years to appear (TOM p511).",
            "Enamel lesion: triangle with the base at the tooth surface (TOM p512; DMR p423).",
            "Moderate lesions: triangular 67, diffuse 16, combined 17 percent (TOM p512; DMR p423).",
            "Advanced: second triangle in dentin, base at the DEJ, apex to the pulp (TOM p513; DMR p423)."
        ],
        "clinical_pearl": "Two triangles, both pointing to the pulp: the enamel triangle has its base at the surface, the dentin triangle has its base at the dentinoenamel junction (TOM p512-513; DMR p423).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definition",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe the clinical features and radiographic stages of interproximal caries.
* **Short Notes (5 Marks each):** (a) Incipient proximal caries; (b) Advanced proximal caries; (c) White spot lesion; (d) Spread of caries at the dentinoenamel junction.
* **Brief Answers (2 Marks each):** (1) Site; (2) Percentages of the three appearances; (3) Size of the susceptible zone; (4) Severe caries; (5) Use of a magnifying glass.

### Formal Verbatim Description *(TOM p511)*
> "It is the type of smooth surface caries which is seen in interproximal area between the teeth." """
            },
            {
                "title": "2. Clinical Features",
                "content": """### Clinical Features *(TOM p511-512)*
* **Opaque chalky region (white spot):** takes **3 to 4 years** to show; sometimes yellow or brown, usually well demarcated.
* **Location:** outer enamel between the **contact point and the height of the free gingival margin**. Caries does not initiate below the free gingival margin.
* **Progress:** the chalky spot roughens; as enamel is penetrated the surrounding enamel turns **bluish white**, from lateral spread at the dentinoenamel junction. It commonly extends buccally and lingually.
* **Pain:** sensitivity or pain as soon as dentin is entered."""
            },
            {
                "title": "3. Why It Is Hard to See",
                "content": """### Detection *(TOM p512; DMR p423)*
* Proximal surfaces of posterior teeth are broad, so the loss of small amounts of mineral, and the advancing front of an active lesion, are difficult to detect.
* Demineralization needed: **20 to 30 percent** (TOM p512); **30 to 40 percent** (DMR p423).
* The enamel lesion decreases in volume towards the DEJ and is covered by more and more sound enamel, which hides it in proportion to its depth *(TOM p512)*.
* Because it does not start below the gingival margin, its position helps to separate it from **cervical burnout** *(DMR p423)*.
* A severely carious tooth may **fracture** *(TOM p512)*."""
            },
            {
                "title": "4. Radiographic Stages",
                "content": """### Four Stages *(TOM p512-513; DMR p423)*
| Stage | Extent | Appearance |
| :--- | :--- | :--- |
| **Incipient** | Not more than half the thickness of enamel (DMR p423) | Radiolucent notch on the outer surface; also a triangle with broad base at the surface, dot, band or thin line. Susceptible zone **1.0 to 1.5 mm** vertically (TOM p512). Use a magnifying glass |
| **Moderate** | More than the outer half of enamel, not into the DEJ | Triangle, base at the surface: **67 percent**; diffuse: **16 percent**; combination: **17 percent**. Once dentin is involved the margins taper off gradually (TOM p512) |
| **Advanced** | Has invaded the DEJ | Spread along the DEJ undermines enamel; second triangle in dentin, **base at the DEJ, apex towards the pulp**. Usually not beyond half the dentin (DMR p423) |
| **Severe** | More than half of the dentin, approaching the pulp | Narrow path through enamel, expanded radiolucency at the DEJ. May or may not involve the pulp; undermined enamel collapses under mastication |

The pulp exposure itself **cannot be determined from the film**: superimposition may hide or exaggerate the process *(DMR p424)*."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **67, 16, 17:** triangle, diffuse, both *(TOM p512; DMR p423)*.
* **Halves decide the stage:** half of enamel, the DEJ, half of dentin *(TOM p512-513)*.

**Must-draw:** Four crowns showing incipient, moderate, advanced and severe proximal caries. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            _cmp("Four Stages of Proximal Caries (TOM p512-513; DMR p423)", "Stage|Depth|Shape|Outlook",
                 "Incipient|Under half of enamel|Notch or small triangle|Can be arrested",
                 "Moderate|Over half of enamel|Triangle, diffuse or both|Can be arrested",
                 "Advanced|Past the DEJ|Two triangles|Restore",
                 "Severe|Over half of dentin|Narrow path, wide dentin lesion|Pulp at risk"),
        ],
        "must_draw": "Four crowns in a row: notch in the outer enamel; triangle through most of the enamel; enamel triangle plus dentin triangle with base at the DEJ; wide dentin lesion close to the pulp with thin undermined enamel.",
        "viva_questions": _vq(
            "Where does interproximal caries start?|Between the contact point and the free gingival margin [TOM p512; DMR p423]",
            "Can it start below the free gingival margin?|No [TOM p512; DMR p423]",
            "How long does a white spot take to appear?|3 to 4 years [TOM p511]",
            "Why does the enamel look bluish white?|It is undermined by lateral spread at the dentinoenamel junction [TOM p512]",
            "Shape of an enamel lesion?|Triangle with its broad base at the surface [TOM p512; DMR p423]",
            "Vertical size of the susceptible zone?|1.0 to 1.5 mm [TOM p512]",
            "Define a moderate lesion.|Involves more than the outer half of enamel but not the DEJ [TOM p512; DMR p423]",
            "Percentages of its three appearances?|Triangle 67, diffuse 16, combined 17 [TOM p512; DMR p423]",
            "Define an advanced lesion.|One that has invaded the DEJ [TOM p513; DMR p423]",
            "Where is the base of the dentin triangle?|At the DEJ, with the apex towards the pulp [TOM p513; DMR p423]",
            "Define a severe lesion.|Penetrates more than half of the dentin [TOM p513; DMR p423]",
            "When does pain begin?|When the process enters the dentin [TOM p512]",
            "What helps in reading incipient lesions?|A magnifying glass [TOM p512; DMR p423]"
        )
    },
    {
        "id": "om_m18_occlusal_cervical",
        "title": "Pit and Fissure Caries and Buccal, Lingual and Cervical Caries",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "10 min read",
        "key_points": [
            "Occlusal caries may be large under a tiny opening because it spreads along the DEJ (TOM p514).",
            "It is not seen on the film until dentin is reached; first sign is a fine gray shadow under the DEJ (TOM p515; DMR p424).",
            "Mach band: an optical illusion at a sharp contrast boundary that mimics this shadow (DMR p424).",
            "Three interpretation errors: missed under cuspal enamel, missed thin line, confused with buccal caries (TOM p514-515; DMR p425).",
            "Cervical caries is crescent-shaped; buccal pits are round, then elliptical or semilunar (TOM p514; DMR p425)."
        ],
        "clinical_pearl": "A buccal lesion is sharply bordered with an even ring of sound enamel around it; an occlusal lesion is more extensive and less well defined (DMR p425).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe the clinical and radiographic features of pit and fissure caries.
* **Short Notes (5 Marks each):** (a) Occlusal caries; (b) Mach band effect; (c) Cervical caries; (d) Errors in the interpretation of occlusal caries.
* **Brief Answers (2 Marks each):** (1) Shape of cervical caries; (2) First radiographic sign of occlusal caries; (3) Band of increased opacity; (4) Buccal pit caries; (5) Why the opening is tiny."""
            },
            {
                "title": "2. Pit and Fissure Caries: Clinical Features",
                "content": """### Clinical Features *(TOM p514)*
* Also called **occlusal caries**; a primary type, on the occlusal surface of molars and premolars.
* Deep narrow pits and fissures retain food and organisms; fermentation produces acid.
* **Location:** pits and fissures with high steep walls and narrow bases.
* **Appearance:** brown or black, slightly soft, catches a fine explorer point. Bordering enamel is opaque bluish white as it is undermined. DMR adds chalky white, yellow, brown or black discoloration *(DMR p424)*.
* **Spread:** lateral at the DEJ and along the dentinal tubules, without fracture of the overhanging enamel; a large lesion may have only a tiny opening."""
            },
            {
                "title": "3. Pit and Fissure Caries: Radiographic Features",
                "content": """### Stages *(TOM p515-516; DMR p424)*
| Stage | Appearance |
| :--- | :--- |
| **Incipient** | Not detected until it reaches dentin; the only change is a **fine gray shadow just under the DEJ**. Starts at the side of the fissure wall, not the base; penetrates nearly perpendicular to the DEJ |
| **Moderate** | Broad based thin radiolucent zone in dentin with little or no enamel change. A **band of increased opacity** between the lesion and the pulp chamber: calcification within the primary dentin |
| **Severe** | Large hole or cavity in the crown; enamel collapses under masticatory stress. Pulp exposure cannot be read from the film |

### Three Common Errors *(TOM p514-515; DMR p425)*
1. Not recognizing that enamel occlusal caries is hidden by heavy **cuspal enamel**.
2. Not observing the long **thin radiolucency** that first appears at the DEJ (DMR prints CE junction).
3. Confusing **occlusal and buccal** caries, as buccal grooves of molars are superimposed on the occlusal area.

### Mach Band Effect *(DMR p424)*
A line at the junction of enamel and dentin in **unaffected** teeth: an **optical illusion** at boundaries of sharp contrast, stronger when the contrast is greater. Also occurs between a metallic restoration and sound enamel, where it may be read as **recurrent caries**."""
            },
            {
                "title": "4. Cervical, Buccal, Lingual or Palatal Caries",
                "content": """### Clinical Features *(TOM p514)*
* **Location:** from opposite the gingival crest occlusally to the convexity of the tooth; laterally towards the proximal surfaces, on occasion **beneath the free gingival margin**.
* **Cervical lesion:** **crescent-shaped** cavity, starting as a slightly roughened chalky area.
* **Buccal pit:** common, on the buccal surface.

### Radiographic Features *(TOM p514; DMR p425)*
* Buccal and lingual caries are difficult to tell apart on a film; clinical observation is more definitive.
* Small **round** radiolucencies that become **elliptical or semilunar**, with sharp, well-defined borders.
* A uniform, non-carious enamel ring surrounds the lesion.
* More than one radiograph may be needed to rule out superimposition on the DEJ.
* A lesion reaching the distal line angle may project as a **proximal lesion**."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Interproximal caries never starts below the gingival margin; cervical caries may extend beneath it** *(TOM p512, p514)*.
* **Real shadow or Mach band:** examine the unaffected neighbor *(DMR p424)*.

**Must-draw:** Occlusal caries in three stages, and a buccal lesion with its enamel ring. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            _cmp("Occlusal versus Buccal or Lingual Caries on the Film (DMR p424-425; TOM p514)", "Feature|Occlusal|Buccal or lingual",
                 "Shape|Broad based zone under the DEJ|Round, then elliptical or semilunar",
                 "Border|Less well defined|Sharp, well defined",
                 "Extent|More extensive|Smaller",
                 "Surrounding enamel|Little or no change|Even ring of sound enamel"),
            _cmp("Incipient Occlusal Caries versus Mach Band (DMR p424)", "Feature|Occlusal caries|Mach band",
                 "Nature|True demineralization|Optical illusion",
                 "Site|Under the fissure|All contrast boundaries, also in sound teeth",
                 "Width|Broader|Usually less broad"),
        ],
        "must_draw": "Three molar crowns: gray line under the DEJ, broad thin dentin lesion with an opaque band before the pulp, and an open cavity; plus a round buccal lesion within a ring of enamel.",
        "viva_questions": _vq(
            "Another name for pit and fissure caries?|Occlusal caries [TOM p514]",
            "Why can a large lesion have a tiny opening?|It spreads laterally at the DEJ without fracture of the enamel [TOM p514]",
            "First radiographic sign of occlusal caries?|Fine gray shadow just under the DEJ [TOM p515; DMR p424]",
            "Where in the fissure does the lesion start?|At the side wall rather than the base [TOM p515]",
            "What does the opaque band in moderate lesions represent?|Calcification within the primary dentin [DMR p424]",
            "What is the Mach band effect?|An optical illusion at boundaries of sharp contrast [DMR p424]",
            "Where else can a Mach band mislead?|Between a metallic restoration and sound enamel, as recurrent caries [DMR p424]",
            "Name the three errors in reading occlusal caries.|Cuspal superimposition, missed thin line, confusion with buccal caries [TOM p514-515; DMR p425]",
            "Shape of a cervical lesion?|Crescent [TOM p514]",
            "Radiographic shape of buccal pit caries?|Round, becoming elliptical or semilunar [DMR p425]",
            "Can the film separate buccal from lingual caries?|It is difficult; clinical examination decides [TOM p514; DMR p425]",
            "Which caries may extend beneath the free gingival margin?|Cervical caries [TOM p514]",
            "What surrounds a buccal lesion on the film?|A uniform non-carious enamel region [DMR p425]"
        )
    },
    {
        "id": "om_m18_root_recurrent",
        "title": "Root Caries, Recurrent Caries and the Radiopaque Zone Beneath Amalgam",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "9 min read",
        "key_points": [
            "Root caries involves cementum and dentin; surfaces in order: buccal, lingual, proximal (TOM p516; DMR p425).",
            "Radiograph: ill-defined saucer-like crater, or a notch if small (TOM p516; DMR p425).",
            "16 percent of restored teeth have recurrent caries (TOM p516).",
            "Mesiogingival and distogingival recurrent lesions are detected most often (TOM p517; DMR p426).",
            "Tin and zinc ions from amalgam make an S-shaped opaque zone in dentin (TOM p517; DMR p429-430)."
        ],
        "clinical_pearl": "The dark area beside an opaque zone under amalgam may be perfectly normal dentin that looks dark only by contrast (TOM p517; DMR p430).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe root caries and recurrent caries with their radiographic features.
* **Short Notes (5 Marks each):** (a) Root caries; (b) Recurrent caries; (c) Radiopaque zone beneath amalgam; (d) Difficulties in the diagnosis of recurrent caries.
* **Brief Answers (2 Marks each):** (1) Surfaces in root caries; (2) Saucer-like crater; (3) Incidence of recurrent caries; (4) Tin and zinc ions; (5) Definition of amalgam.

### Formal Verbatim Definitions
> **Recurrent caries:** "Dental caries that occurs immediately adjacent to the restoration is referred to as recurrent caries" *(TOM p516)*

> **Recurrent or secondary caries:** "Recurrent Caries or Secondary Caries usually develops at the margins of an existing restoration" *(DMR p426)*

> **Amalgam:** "An amalgam is defined as an alloy of mercury with another metal or metals." *(DMR p429)*"""
            },
            {
                "title": "2. Root Caries",
                "content": """### Occurrence and Cause
* Also called **cemental caries**; involves cementum and dentin *(TOM p516; DMR p425)*.
* Prevalence is rising: longer life, teeth retained later, more gingival recession. Freshly exposed root is vulnerable to acid from its **higher porosity and smaller crystals** *(TOM p516)*.
* Exposed cementum is degraded by attrition, abrasion and erosion *(DMR p425)*.

### Clinical Features
* Slowly progressing chronic lesion; **mandibular molar and premolar** region *(TOM p516; DMR p425)*.
* Surfaces in decreasing order: **buccal, lingual, interproximal**.
* **Gingival recession** is associated *(TOM p516)*.

### Radiographic Features
* **Scooping out:** ill-defined **saucer-like crater**; **notched** if the peripheral surface area is small *(TOM p516; DMR p425)*.
* Generally does not involve enamel, except by extension into dentin immediately under it along the DEJ *(DMR p425)*."""
            },
            {
                "title": "3. Recurrent Caries",
                "content": """### Cause and Incidence
* Inadequate extension of the restoration, incomplete excavation *(TOM p516)*; poor marginal adaptation, faulty shaping *(DMR p426)*.
* Poor margins permit **leakage** and entry of bacteria and substrate. **16 percent** of restored teeth are affected *(TOM p516)*.

### Radiographic Features
* Radiolucency along the margins of the restoration *(TOM p516)*.
* Found more often at the **mesiogingival, distogingival and occlusal** margins than at buccal, facial and lingual margins *(TOM p516-517)*; DMR names mesiogingival and distogingival *(DMR p426)*.
* A lesion next to a restoration may be hidden by its opaque image. Materials vary with thickness, density, atomic number and X-ray energy; some may be confused with caries *(DMR p426)*."""
            },
            {
                "title": "4. Radiopaque Zone Beneath Amalgam",
                "content": """### Mechanism *(TOM p517; DMR p429-430)*
1. Dental amalgam is mercury mixed with an alloy powder of silver and tin, with zinc; DMR adds copper.
2. With time, **tin and zinc ions** are released into the underlying demineralized dentin, which is not necessarily infected *(DMR p429)*.
3. A radiopaque zone forms and follows the **S-shaped curve** of the dentinal tubules.
4. Normal dentin on either side looks more radiolucent **by contrast**, simulating recurrent caries.
5. The pulp may also lay down **reparative secondary dentin**, which reduces the pulp chamber *(DMR p430)*."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Buccal, lingual, proximal** is the order in root caries *(TOM p516)*.
* **S for stannum:** tin makes the S-shaped shadow *(TOM p517; DMR p430)* (memory aid is extra).

**Must-draw:** Molar with amalgam, S-shaped opaque zone, reparative dentin and a saucer-shaped root lesion. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            _cmp("Root Caries versus Recurrent Caries (TOM p516-517; DMR p425-426)", "Feature|Root caries|Recurrent caries",
                 "Site|Exposed root, below the enamel|Margin of a restoration",
                 "Cause|Recession, exposed cementum|Leakage, poor extension, residual caries",
                 "Shape|Saucer-like crater or notch|Radiolucent line or area along the margin",
                 "Mimic|Cervical burnout|Contrast beside the amalgam zone, Mach band"),
        ],
        "must_draw": "Mandibular molar with an amalgam filling, an S-shaped white zone in the dentin beneath it, reparative dentin over the pulp, a dark area at the distogingival margin and a saucer-like root lesion.",
        "viva_questions": _vq(
            "Which tissues are involved in root caries?|Cementum and dentin [TOM p516; DMR p425]",
            "Why is it increasing?|People live longer, keep teeth and have gingival recession [TOM p516]",
            "Why is exposed root vulnerable?|Higher porosity and smaller crystals [TOM p516]",
            "Commonest site?|Mandibular molar and premolar region [TOM p516; DMR p425]",
            "Order of surfaces?|Buccal, lingual, then interproximal [TOM p516; DMR p425]",
            "Radiographic appearance?|Ill-defined saucer-like crater [TOM p516; DMR p425]",
            "Define recurrent caries.|Caries that occurs immediately adjacent to the restoration [TOM p516]",
            "What percentage of restored teeth have it?|16 percent [TOM p516]",
            "Which margins show it best?|Mesiogingival and distogingival [TOM p517; DMR p426]",
            "What causes the opaque zone under amalgam?|Tin and zinc ions entering demineralized dentin [TOM p517; DMR p429]",
            "What shape has the zone?|S-shaped, following the tubules [TOM p517; DMR p429-430]",
            "Why does it cause a wrong diagnosis?|Adjacent normal dentin looks dark by contrast [TOM p517; DMR p430]",
            "Define amalgam.|An alloy of mercury with another metal or metals [DMR p429]"
        )
    },
    {
        "id": "om_m18_nursing_radiation_rampant",
        "title": "Nursing Bottle Caries, Radiation Caries and Rampant Caries",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "9 min read",
        "key_points": [
            "Nursing bottle caries: maxillary anteriors, first permanent molars, mandibular canines (TOM p519; DMR p427).",
            "Less saliva in sleep lets milk or sweet liquid pool around the upper front teeth (TOM p518).",
            "Stop bottle feeding at 12 to 15 months (TOM p519).",
            "Radiation caries: three clinical types; begins at the cervical region; cause is xerostomia (TOM p519; DMR p427).",
            "Rampant caries: sudden, widespread, early pulp involvement; some require 10 or more new lesions per year (TOM p519)."
        ],
        "clinical_pearl": "Rampant caries hits teeth that are normally immune, above all the mandibular anteriors. When those are decayed, look for a systemic, salivary or dietary cause (TOM p519-520).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Define rampant caries. Describe its etiology and features, and compare it with nursing bottle caries and radiation caries.
* **Short Notes (5 Marks each):** (a) Nursing bottle caries; (b) Radiation caries; (c) Rampant caries; (d) Prevention of nursing caries.
* **Brief Answers (2 Marks each):** (1) Teeth involved in nursing caries; (2) Types of radiation caries; (3) Ten lesions a year; (4) Role of tranquilizers; (5) Age to stop the bottle.

### Formal Verbatim Definitions *(TOM p519)*
> **Rampant caries:** "It is defined as a suddenly appearing, widespread, rapidly burrowing type of caries, resulting in early involvement of the pulp and affecting those teeth usually regarded as immune to ordinary decay."

> **Radiation caries:** "It is a rampant form of dental decay that may occur in individuals who receive a course of radiotherapy that includes exposure of the salivary glands." """
            },
            {
                "title": "2. Nursing Bottle Caries",
                "content": """### Pathogenesis *(TOM p518)*
* Bottle in bed with milk, milk formula, fruit juice or sweetened water; also a sugar or honey-sweetened pacifier.
* The child falls asleep and the liquid **pools around the maxillary anterior teeth**: a culture medium for acidogenic organisms.
* Salivary flow falls in sleep, so clearance is slow.
* **Lactose** of human and bovine milk can be cariogenic if it stagnates.

### Clinical Features *(TOM p519; DMR p427)*
* **Site:** maxillary anterior teeth, maxillary and mandibular first permanent molars, mandibular canines.
* So severe that sometimes only **root stumps** remain.

### Prevention *(TOM p519)*
1. Hold the infant while feeding.
2. Remove the bottle when the child falls asleep; burp and place in bed.
3. Brush the teeth as soon as they erupt.
4. Discontinue the bottle when the child can drink from a cup, about **12 to 15 months**."""
            },
            {
                "title": "3. Radiation Caries",
                "content": """### Cause and Clinical Features
* Therapeutic radiation of the head and neck causes loss of salivary gland function; **xerostomia** is the causative factor *(DMR p427)*.
* Begins at the **cervical region**; may encircle the tooth, with loss of the crown and only a root fragment left *(TOM p519)*.

### Three Clinical Types *(TOM p519)*
| Type | Features |
| :--- | :--- |
| **Widespread superficial** | Buccal, occlusal, incisal and palatal surfaces |
| **Circumferential** | Cementum and dentin of the cervical region; may cause loss of the crown |
| **Pigmentation of the crown** | Usually dark |

### Radiographic Features
* Dark radiolucent shadows at the **necks of teeth**, most obvious mesially and distally *(TOM p519; DMR p427)*.
* Depth varies, but is generally uniform within a region of the mouth *(DMR p427)*."""
            },
            {
                "title": "4. Rampant Caries",
                "content": """### Etiology *(TOM p519)*
* Children with poor dietary habits; DMR adds poor oral hygiene, and that it is declining with water fluoridation, nutrition and hygiene awareness *(DMR p426)*.
* **Systemic:** nutritional deficiency, malnutrition.
* **Emotional disturbance.**
* **Stress and medication:** tranquilizers and sedatives reduce salivary flow and impair remineralization.

### Features
* Some apply the term to **10 or more new lesions per year** *(TOM p519)*.
* Extensive interproximal and smooth surface caries, sometimes sudden in teeth immune for years *(TOM p519)*.
* **Radiograph:** severe advanced lesions, especially of the **mandibular anterior teeth** *(TOM p520)*; extensive interproximal caries involving almost the whole of the primary dentin *(DMR p426)*."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Nursing caries spares the lower incisors** by omission from both lists; rampant caries takes them *(TOM p519-520; DMR p427)*.
* **Radiation caries is a saliva problem** *(DMR p427)*.

**Must-draw:** Three dental arches with the teeth involved in nursing, radiation and rampant caries. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            _cmp("Nursing Bottle, Radiation and Rampant Caries (TOM p518-520; DMR p426-427)", "Feature|Nursing bottle|Radiation|Rampant",
                 "Patient|Infant with a bottle in bed|After head and neck radiotherapy|Child with poor diet; stress, drugs",
                 "Cause|Pooled sweet liquid|Xerostomia|Diet, hygiene, reduced saliva",
                 "Teeth|Upper anteriors, first molars, lower canines|Necks of all exposed teeth|Any, even lower anteriors",
                 "Result|Root stumps|Crown lost at the neck|Early pulp involvement"),
        ],
        "must_draw": "Three panels: child's upper incisors decayed with the lower incisors spared; tooth ringed by decay at the neck after radiotherapy; full arch of advanced lesions including lower anteriors.",
        "viva_questions": _vq(
            "Which teeth are affected in nursing bottle caries?|Maxillary anteriors, first permanent molars and mandibular canines [TOM p519; DMR p427]",
            "Why is sleep important in its cause?|Salivary flow and clearance decrease [TOM p518]",
            "Can human milk be cariogenic?|Yes, its lactose can be, if it stagnates [TOM p518]",
            "When should the bottle be stopped?|At about 12 to 15 months [TOM p519]",
            "When does brushing start?|As soon as teeth erupt [TOM p519]",
            "Causative factor in radiation caries?|Xerostomia from loss of salivary gland function [DMR p427]",
            "Where does radiation caries begin?|At the cervical region [TOM p519]",
            "Name its three clinical types.|Widespread superficial, circumferential and pigmentation of the crown [TOM p519]",
            "Define rampant caries.|Suddenly appearing, widespread, rapidly burrowing caries with early pulp involvement [TOM p519]",
            "How many lesions a year define it for some?|10 or more new lesions [TOM p519]",
            "Which drugs contribute?|Tranquilizers and sedatives [TOM p519]",
            "Which teeth show it on the radiograph?|Especially the mandibular anteriors [TOM p520]",
            "Why is rampant caries declining?|Water fluoridation, better nutrition and oral hygiene [DMR p426]"
        )
    },
    {
        "id": "om_m18_arrested_other",
        "title": "Arrested, Pre-eruptive, Linear Enamel, Acute and Chronic Caries",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "7 min read",
        "key_points": [
            "Arrested caries: large open cavity, hard brown polished dentin, eburnation (TOM p520).",
            "Occurs exclusively in caries of occlusal surfaces, in both dentitions (TOM p520).",
            "Pre-eruptive caries: a defect in a developing crown without infection of the primary tooth (TOM p520; DMR p427).",
            "Linear enamel caries: maxillary anterior deciduous teeth at the neonatal line (TOM p520).",
            "Acute caries: small opening, painful, young adults. Chronic: large opening, brown, late pulp involvement (TOM p520)."
        ],
        "clinical_pearl": "The size of the opening explains the speed. A small opening keeps saliva out, so acid is not buffered; a large opening lets saliva in and food out (TOM p520).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definition",
                "content": """### Likely Questions (Types of Caries is a Textbook Short Question, p524; Others Predicted)
* **Long Essay (15 Marks):** Classify dental caries and describe acute, chronic and arrested caries.
* **Short Notes (5 Marks each):** (a) Arrested caries; (b) Acute and chronic caries; (c) Pre-eruptive caries; (d) Linear enamel caries.
* **Brief Answers (2 Marks each):** (1) Eburnation of dentin; (2) Neonatal line; (3) Sclerotic line; (4) Why acute caries is rapid; (5) Treatment of pre-eruptive caries.

### Formal Verbatim Definition *(TOM p520)*
> **Arrested caries:** "It has been described as caries which becomes static or stationary and does not show any tendency for further progression." """
            },
            {
                "title": "2. Arrested Caries",
                "content": """### Clinical Features *(TOM p520)*
* Deciduous and permanent dentitions; exclusively in caries of **occlusal surfaces**.
* **Large open cavity** without food retention. Softened, decalcified dentin is gradually burnished to a **brown-stained, polished, hard** surface: **eburnation of dentin**.
* Sometimes a brown-stained area at or just below the contact of the tooth.

### Radiological Features *(TOM p520)*
* Small radiolucent areas; large occlusal lesions may also arrest.
* Crown absent, with a radiolucent area in this region.
* A **sclerotic line** under the radiolucency: the pulp's defense to limit the lesion."""
            },
            {
                "title": "3. Pre-eruptive and Linear Enamel Caries",
                "content": """### Pre-eruptive Caries *(TOM p520; DMR p427)*
* Defects on the crowns of **developing permanent teeth**, evident radiographically, without infection of the primary tooth or the surrounding area.
* Clinically resembles caries and progresses if not restored.
* **Treatment:** as soon as it is reasonably accessible, uncover the tooth by removing the overlying primary tooth or by surgical exposure.

### Linear Enamel Caries *(TOM p520)*
* Deciduous **maxillary anterior** teeth, in the region of the **neonatal line**.
* Caused by metabolic disturbances or trauma."""
            },
            {
                "title": "4. Acute and Chronic Caries",
                "content": """### Comparison *(TOM p520)*
| Feature | Acute | Chronic |
| :--- | :--- | :--- |
| **Course** | Rapid | Slow |
| **Pulp** | Involved early | Involved late |
| **Patient** | Young adults | Not stated |
| **Opening** | Small; less saliva contact, less buffering | Large; less food retention |
| **Dentin** | Not described | Stained brown, little undermined enamel |
| **Pain** | Constant feature | Not common |"""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Eburnation** means ivory-like: hard, brown, polished *(TOM p520)* (the word meaning is extra).
* **Neonatal line** marks linear enamel caries *(TOM p520)*.

**Must-draw:** Acute, chronic and arrested lesions side by side, showing the opening and the dentin. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            _cmp("Acute, Chronic and Arrested Caries (TOM p520)", "Feature|Acute|Chronic|Arrested",
                 "Speed|Rapid|Slow|Stopped",
                 "Opening|Small|Large|Large and open",
                 "Dentin|Not described|Brown|Brown, hard, polished",
                 "Pain|Constant|Not common|Not described",
                 "Pulp|Early|Late|Sclerotic line protects it"),
        ],
        "must_draw": "Three molars in section: acute lesion with a pinhole opening and wide soft dentin reaching the pulp; chronic lesion with a wide opening and brown dentin; arrested lesion as a polished saucer over a sclerotic line.",
        "viva_questions": _vq(
            "Define arrested caries.|Caries that becomes static or stationary with no tendency for further progression [TOM p520]",
            "What is eburnation of dentin?|Burnishing of softened dentin to a hard, brown, polished surface [TOM p520]",
            "On which surfaces does arrested caries occur?|Exclusively occlusal surfaces [TOM p520]",
            "What is the sclerotic line?|The pulp's defensive measure under the radiolucent area [TOM p520]",
            "What is pre-eruptive caries?|A defect on the crown of a developing permanent tooth without infection of the primary tooth [TOM p520; DMR p427]",
            "How is it managed?|Uncover and restore as soon as the lesion is accessible [TOM p520]",
            "Site of linear enamel caries?|Neonatal line region of maxillary anterior deciduous teeth [TOM p520]",
            "Its cause?|Metabolic disturbances or trauma [TOM p520]",
            "Why is acute caries rapid?|The small opening limits saliva, so acid is not buffered [TOM p520]",
            "Who gets acute caries?|Young adults most commonly [TOM p520]",
            "Which type has constant pain?|Acute caries [TOM p520]",
            "Which type has brown stained dentin and a large opening?|Chronic caries [TOM p520]"
        )
    },
    {
        "id": "om_m18_radiographic_dd_burnout",
        "title": "Radiographic Differential Diagnosis of Caries and Cervical Burnout",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "9 min read",
        "key_points": [
            "Mimics: erosion, non-opaque filling, burnout, internal and external resorption, hypoplasia (TOM p520-521; DMR p427-428).",
            "Burnout happens because the neck has only dentin in the beam path (DMR p428).",
            "Burnout is triangular, bounded by enamel cap and alveolar bone, on all teeth (TOM p521; DMR p427-428).",
            "Cervical caries is saucer-shaped, localized, ragged, with no upper or lower limit (TOM p521; DMR p429).",
            "Burnout is more obvious with increased exposure and beside metal restorations (DMR p429)."
        ],
        "clinical_pearl": "Count the teeth. A dark neck on nearly every tooth of the film, worst on the premolars, is burnout; a dark neck on one tooth is caries until proved otherwise (TOM p521; DMR p428-429).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definition",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Discuss the radiographic differential diagnosis of dental caries. Add a note on cervical burnout.
* **Short Notes (5 Marks each):** (a) Cervical burnout; (b) Internal versus external resorption; (c) Differences between cervical burnout and cervical caries; (d) Conditions that mimic caries.
* **Brief Answers (2 Marks each):** (1) Cause of burnout; (2) Pink tooth; (3) Non-opaque filling; (4) Hypoplasia on the film; (5) Effect of exposure on burnout.

### Formal Verbatim Description *(DMR p428)*
> **Cervical burnout:** "It is an artefactual phenomenon created by the anatomy of the teeth and the variable penetration of the X-ray beam." """
            },
            {
                "title": "2. Lesions That Mimic Caries",
                "content": """### Differential Diagnosis *(TOM p520-521; DMR p427-428)*
| Condition | Point of difference |
| :--- | :--- |
| **Erosion cavity** | Saucer-shaped with sloping margins; clinical examination rules it out |
| **Non-opaque filling** | Sharp, uniform, surgically prepared margin |
| **Cervical burnout** | See below |
| **Internal resorption** | Sharply defined margin; normal outline of the pulp chamber is **effaced**; sometimes a **pink tinge** where vascular pulp lies beneath thin tooth tissue. Caries has a fading margin |
| **External resorption** | Confused only at the cervical portion; sharp demarcation without decalcification beyond the site |
| **Hypoplasia of enamel** | Not single; several small dark spots cross the tooth; visual inspection settles it |

Two additional shadows complicate the reading: **cervical burnout** and the **radiopaque zone beneath amalgam** *(DMR p428)*."""
            },
            {
                "title": "3. Why Burnout Occurs",
                "content": """### What the Beam Crosses *(DMR p428)*
| Level | Tissue |
| :--- | :--- |
| **Crown** | Dense enamel cap and dentin |
| **Neck** | **Only dentin** |
| **Root** | Dentin with the buccal and lingual plates of alveolar bone |

At the edges of the teeth in the cervical region there is less tissue, so less attenuation, and virtually no opaque shadow is cast *(DMR p428)*.

### When It Is More Obvious *(DMR p429)*
* **Increased exposure factors**, as ideally needed for proximal caries.
* A **metallic restoration**, which makes the zone above completely radiopaque (a perceptual contrast effect). This is also the main site of recurrent caries."""
            },
            {
                "title": "4. Burnout versus Cervical Caries",
                "content": """### Differences *(TOM p521; DMR p427-429)*
| Feature | Cervical burnout | Cervical caries |
| :--- | :--- | :--- |
| **Limits** | Enamel cap or restoration above, alveolar bone level below | No apparent upper and lower borders |
| **Shape** | Triangular, less apparent towards the center of the tooth | Saucer-shaped, more apparent towards the center |
| **Axial border** | Fades or follows the anatomic contour | Sharp delineation, ragged contour |
| **Peripheral outline** | Intact | Cavitated |
| **Teeth affected** | Usually all, especially the smaller premolars | Localized |

**Root caries versus burnout** *(DMR p426)*: in the true lesion the image of the root edge is **absent**, with a diffuse rounded inner border where tooth substance is lost. If in doubt, confirm clinically *(DMR p429)*."""
            },
            {
                "title": "5. Viva Pearls & Must-Draw",
                "content": """* **Follow the edge:** if the root outline is intact, it is burnout *(TOM p521; DMR p426-428)*.
* **Pulp outline lost: internal resorption. Pulp outline kept: think external resorption or caries** *(TOM p521; DMR p428)* (the second half is an inference, labelled extra).

**Must-draw:** Premolar with a triangular burnout beside one with saucer-shaped caries, and the beam path at crown, neck and root. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            _cmp("Internal versus External Resorption (TOM p521; DMR p428)", "Feature|Internal|External",
                 "Starts|From the pulp side (extra)|From the outer surface (extra)",
                 "Margin|Sharply defined|Sharp line of demarcation",
                 "Pulp chamber outline|Effaced|Not described as effaced",
                 "Clinical sign|Pink tinge|None described"),
            _cmp("Burnout versus Caries in One Line Each (TOM p521; DMR p429)", "Feature|Burnout|Caries",
                 "Shape|Triangle|Saucer",
                 "Number|All teeth|One or a few",
                 "Edge|Intact|Cavitated"),
        ],
        "must_draw": "Two premolars side by side: triangular dark neck between enamel cap and bone crest with an intact edge, and a ragged saucer-shaped lesion. Below, the beam crossing enamel plus dentin, dentin only, and dentin plus bone.",
        "viva_questions": _vq(
            "Define cervical burnout.|An artefactual radiolucency created by tooth anatomy and variable penetration of the beam [DMR p428]",
            "Why is the neck dark?|The beam crosses only dentin there [DMR p428]",
            "What bounds burnout above and below?|Enamel cap or restoration above, alveolar bone level below [TOM p521; DMR p428]",
            "Shape of burnout and of cervical caries?|Triangular and saucer-shaped [TOM p521; DMR p429]",
            "Which teeth show burnout most?|The smaller premolars [TOM p521; DMR p428]",
            "What makes burnout more obvious?|Increased exposure and metallic restorations [DMR p429]",
            "How is root caries separated from burnout?|The image of the root edge is absent in caries [DMR p426]",
            "How is a non-opaque filling recognized?|By its sharp, prepared margins [TOM p520; DMR p427]",
            "What is the pink tinge?|Vascular pulp beneath thin tooth tissue in internal resorption [TOM p521]",
            "What happens to the pulp outline in internal resorption?|It is effaced [TOM p521; DMR p428]",
            "How does hypoplasia appear?|Several small dark spots across the tooth [TOM p521; DMR p428]",
            "How is erosion ruled out?|By clinical examination [TOM p520]",
            "What if doubt remains?|Confirm clinically [DMR p429]"
        )
    },
    {
        "id": "om_m18_control",
        "title": "Control of Dental Caries: Nutritional, Mechanical and Chemical Measures",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "12 min read",
        "key_points": [
            "First control all active lesions: gross excavation, then restoration to normal contour (TOM p522).",
            "Diet high in fat, low in carbohydrate, free of sugar goes with low caries activity (TOM p522).",
            "Water fluoridation is the most effective measure for the general population (TOM p523).",
            "Fluoride mouth rinse needs caution under 4 years because of the swallowing reflex (TOM p523).",
            "Chlorhexidine: bitter taste, brown discoloration, painful desquamation (TOM p523)."
        ],
        "clinical_pearl": "Fluoride works in three places: inside the unerupted tooth, in the enamel of a newly erupted tooth, and in plaque, where it lowers acid production and helps remineralization (TOM p523).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Discuss the control of dental caries by nutritional, mechanical and chemical measures.
* **Short Notes (5 Marks each):** (a) Fluoride in caries control; (b) Pit and fissure sealants; (c) Chlorhexidine; (d) Mechanical measures of caries control.
* **Brief Answers (2 Marks each):** (1) First therapeutic dentifrice; (2) Urea and ammonia; (3) Sarcosinate; (4) Vitamin K; (5) Fibrous food."""
            },
            {
                "title": "2. Active Lesions and Nutritional Measures",
                "content": """### Active Lesions *(TOM p522)*
Initial treatment of all active lesions: **gross excavation**, then restoration of the tooth to normal contour.

### Nutritional Measures *(TOM p522)*
* Patients whose diet is high in fat, low in carbohydrate and practically free from sugar have **low caries activity**.
* Refined sugar given as a **mealtime supplement** caused little or no caries activity in one study.
* **Phosphate** in the diet significantly reduces the incidence of caries."""
            },
            {
                "title": "3. Mechanical Measures",
                "content": """### Mechanical Measures *(TOM p522-523)*
| Measure | Action |
| :--- | :--- |
| **Toothbrushing** | Reduces organisms, especially after each meal; removes gross debris and plaque |
| **Mouth rinsing** | Loosens food debris |
| **Dental floss** | Removes plaque gingival to the contact areas, where a brush cannot reach |
| **Detergent (fibrous) food** | Prevents lodging of food in pits and fissures and cleans; soft, sticky, refined food adheres |
| **Oral irrigators** | More useful for gingival infection |
| **Chewing gum** | Mechanical cleansing |
| **Pit and fissure sealants** | Used with acid pretreatment for retention: cyanoacrylate, polyurethane, or the adduct of bisphenol A and glycidyl methacrylate |"""
            },
            {
                "title": "4. Chemical Measures: Fluoride and Chlorhexidine",
                "content": """### Fluoride: Mechanism *(TOM p523)*
1. Ingested fluoride enters the dentin and enamel of **unerupted teeth**, which resist acid better after eruption.
2. Secreted in saliva, it **accumulates in plaque**, decreases acid production and enhances remineralization.
3. Salivary fluoride enters the enamel of **newly erupted teeth** and enhances calcification.

### Fluoride: Forms *(TOM p523)*
* **Communal water fluoridation:** most effective for the general population.
* **Dentifrice:** stannous fluoride with calcium pyrophosphate was the first accepted therapeutic dentifrice.
* **Mouth rinse:** cautiously under **4 years**.
* **Dietary supplement:** from shortly after birth until eruption of the second permanent molars.

### Bisbiguanides: Chlorhexidine and Alexidine *(TOM p523)*
Antiplaque agents. Chlorhexidine is adsorbed on the tooth and salivary mucins and released slowly in active form. **Disadvantages:** bitter taste, brownish discoloration of hard and soft tissues, painful desquamation of mucosa."""
            },
            {
                "title": "5. Other Chemical Agents & Must-Draw",
                "content": """### Other Agents *(TOM p523)*
| Agent | Action or finding |
| :--- | :--- |
| **Silver nitrate** | Silver plugs organic invasion pathways (enamel lamellae) or combines with the inorganic part to form a less soluble compound |
| **Zinc chloride and potassium ferrocyanide** | Impregnate enamel and seal invasion pathways; of little value in studies |
| **Vitamin K** (2-methyl-1,4-naphthoquinone) | Prevents acid in glucose-saliva mixtures; fewer caries with gum containing it |
| **Sarcoside** (sodium N-lauroyl sarcosinate) | Penetrates plaque; prevents pH falling below 5.5 after a carbohydrate rinse |
| **Urea and ammonium** | Quinine urea mouthwash raises salivary pH over 8 for about an hour; urease releases ammonia, which neutralizes acid and inhibits bacteria. Ammoniated dentifrice not justified for widespread use |
| **Chlorophyll** (sodium copper chlorophyllin) | Reduces the pH fall in vitro |
| **Nitrofurans** (such as furadroxyl) | Bacteriostatic and bactericidal; inhibit acid |
| **Penicillin** | Inhibits lactobacilli; given in dentifrices |

**Must-draw:** Tooth with the three sites of fluoride action and a ring of mechanical and chemical measures. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            _cmp("Fluoride versus Chlorhexidine in Caries Control (TOM p523)", "Feature|Fluoride|Chlorhexidine",
                 "Main target|Enamel and plaque acid|Plaque",
                 "Mode|Systemic and topical|Topical, slow release",
                 "Main caution|Swallowing under 4 years|Taste, stain, desquamation"),
            _cmp("Brush versus Floss (TOM p522)", "Feature|Toothbrush|Dental floss",
                 "Reach|Exposed surfaces|Proximal, gingival to the contact",
                 "Removes|Debris, plaque, organisms|Plaque"),
        ],
        "must_draw": "Tooth erupting through gingiva with three arrows for fluoride (unerupted crown, newly erupted enamel, plaque), surrounded by boxes for diet, brush, floss, sealant, chlorhexidine and water fluoridation.",
        "viva_questions": _vq(
            "What is the first step in caries control?|Treat all active lesions by excavation and restoration [TOM p522]",
            "Which diet gives low caries activity?|High fat, low carbohydrate, practically sugar free [TOM p522]",
            "Which dietary salt reduces caries?|Phosphate [TOM p522]",
            "What does floss reach that a brush cannot?|Plaque gingival to the contact areas on proximal surfaces [TOM p522]",
            "What are sealants made of?|Cyanoacrylate, polyurethane or the bisphenol A and glycidyl methacrylate adduct [TOM p523]",
            "Why is acid pretreatment used?|To enhance retention of the sealant [TOM p523]",
            "Most effective public measure?|Communal water fluoridation [TOM p523]",
            "What was the first therapeutic dentifrice?|Stannous fluoride with calcium pyrophosphate [TOM p523]",
            "Who needs caution with fluoride rinse?|Children under 4 years [TOM p523]",
            "How long are fluoride supplements given?|From shortly after birth to eruption of the second permanent molars [TOM p523]",
            "Name two bisbiguanides.|Chlorhexidine and alexidine [TOM p523]",
            "Disadvantages of chlorhexidine?|Bitter taste, brown stain, painful desquamation [TOM p523]",
            "How does urea act?|Urease releases ammonia, which neutralizes acid [TOM p523]",
            "What does sarcosinate do?|Penetrates plaque and keeps pH above 5.5 [TOM p523]",
            "Which organism does penicillin inhibit here?|Lactobacilli [TOM p523]"
        )
    },
]
