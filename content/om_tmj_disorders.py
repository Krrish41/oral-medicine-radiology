# -*- coding: utf-8 -*-
"""
Oral Medicine and Radiology Pro - Part A: Oral Medicine
TOM Reference Chapter 22: Temporomandibular Joint Disorders (PDF pages 590-623)
merged with DMR Reference Chapter 30: Temporomandibular Joint Disorders (PDF pages 716-766)

Essay topics from TOM (DMR additions are tagged):
1. Anatomy of the Joint Proper: Fossa, Condyle and Disc
2. Ligaments, Synovial Fluid, Supply and Movements
3. Diagnostic Studies and Classification of TMJ Disorders
4. Condylar Hypoplasia and Agenesis
5. Condylar Hyperplasia
6. Bifid Condyle and Coronoid Hyperplasia
7. Osteoarthritis
8. Rheumatoid and Juvenile Rheumatoid Arthritis
9. Psoriatic Arthritis and Ankylosing Spondylitis
10. Infective Arthritis
11. Condylar Fracture
12. Ankylosis
13. Dislocation
14. Subluxation
15. Internal Derangement and Adhesions
16. Gout and Steroid-induced Disorder
17. Tumors of the TMJ
18. Synovial Chondromatosis
19. MPDS: Etiology, Pathogenesis, Features and Laskin's Criteria
20. MPDS: Management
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


_CAT = "Oral Medicine: Tongue, Lip and TMJ"
_PRED = "### Likely Questions (Predicted - No Past University Papers in Workspace)"
_BOOK = "### Likely Questions (The Textbook's Own Questions, TOM p623, Marked TB; Others Predicted)"
_VIEW = "View the vector diagram in the **Diagrams & Spotters** tab."

CHAPTERS = [
    {
        "id": "om_m22_joint_anatomy",
        "title": "Anatomy of the TMJ: Glenoid Fossa, Condyle and Articular Disc",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "10 min read",
        "key_points": [
            "Ginglymodiarthrodial synovial joint: hinge plus sliding movement (TOM p590).",
            "Special points: fibrocartilage, rigid end point of closure, bilateral articulation, interposed disc (TOM p590).",
            "Roof of the fossa is thin and not stress bearing (TOM p591).",
            "Condyle 15 to 20 mm long, 8 to 10 mm thick; medial pole more prominent (TOM p591).",
            "Disc: thin intermediate zone, thick anterior and thicker posterior border, bilaminar zone behind (TOM p591)."
        ],
        "clinical_pearl": "The thin translucent roof of the fossa proves that load is not carried there. The load falls between the condyle and the posterior slope of the eminence through the thin center of the disc (TOM p591; the load path is extra).",
        "sections": [
            _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Long Essay (15 Marks):** Describe the anatomy of the temporomandibular joint with a labelled diagram.
* **Short Notes (5 Marks each):** (a) Articular disc; (b) Glenoid fossa; (c) Mandibular condyle; (d) Bilaminar zone; (e) How the TMJ differs from other joints.
* **Brief Answers (2 Marks each):** (1) Ginglymodiarthrodial joint; (2) Post-glenoid process; (3) Poles of the condyle; (4) Intermediate zone; (5) Radius of the articular eminence.

### Say It Word for Word
* **TMJ:** "Temporomandibular joint (TMJ) is a unique joint in which translatory as well as rotational movements are possible and where both the ends of bone articulate, in the same plane, with that of other bone." *(TOM p590)*
* **Ginglymodiarthrodial:** "meaning that it has a relatively sliding type of movement between bony surfaces, in addition to hinge movement, common to diarthrodial joint." *(TOM p590)*
* **Glenoid fossa:** "The mandibular condyle articulates at the base of the cranium with the squamous portion of the temporal bone. This is called as the glenoid fossa." *(TOM p590)*"""),
            _sec("2. What Makes the TMJ Different", """### Distinguishing Points *(TOM p590)*
1. **Fibrocartilage:** the articulating surfaces are covered by avascular fibrous connective tissue that may contain a variable number of cartilage cells.
2. **Point of closure:** both articulating bones carry teeth, whose shape and position influence joint movement. It is the **only joint with a rigid end point of closure**.
3. **Articulation:** bilateral articulation with the cranium, so both joints must function together. It is a **complex joint** because a disc lies between condyle and temporal bone.

**Location:** between the mandibular (glenoid) fossa on the inferior surface of the temporal bone and the condylar process of the mandible. It is a **synovial** joint."""),
            _sec("3. Glenoid Fossa", """### Landmarks and Significance *(TOM p590-591)*
| Landmark | What it is | Why it matters |
| :--- | :--- | :--- |
| **Three regions of the surface** | Posterior slope up to the height of convexity of the articular eminence; flattened **preglenoid plane** continuing in front of it; **entaglenoid process**, continuous with the narrow glenoid plane | One continuous articular surface |
| **Squamous tympanic fissure** | Runs mediolaterally behind the fossa | Posterior limit |
| **Posterior articular ridge** | Raised posterior part of the fossa; increases in height laterally | Forms the post-glenoid process |
| **Post-glenoid process** | Thickened cone-shaped prominence immediately in front of the external acoustic meatus | Separates the joint from the ear canal |
| **Lateral border** | Raised narrow crest joining the articular tubercle in front with the post-glenoid process behind | Outer edge of the fossa |
| **Entaglenoid process** | Bony wall that bounds the narrowed fossa medially | Faces the medial articular surface of the condyle |
| **Roof** | Always thin, even translucent in many skulls | Not a stress bearing functional part |
| **Articular eminence** | Strongly convex anteroposteriorly, somewhat concave transversely; radius of curvature **5 to 15 mm** | Guides the condyle; dislocation passes in front of it |"""),
            _sec("4. Mandibular Condyle", """### Features *(TOM p591)*
* **Size:** about **15 to 20 mm long** and **8 to 10 mm thick**; long axis at right angles to the plane of the ramus.
* **Shape:** quite convex anteroposteriorly, only slightly convex mediolaterally. The mediolateral convexity is often irregular, with medial and lateral slopes divided by a more or less prominent anteroposterior ridge.
* **Lateral pole:** roughened, often bluntly pointed.
* **Medial pole:** usually rounded and **more prominent** than the lateral pole.
* **Lateral view:** tilted forward at the neck, articular surface on the anterosuperior aspect, facing the posterior slope of the eminence when the teeth are in complete occlusion.
* **Articular surface:** continues medially down and around the medial pole, facing the entaglenoid process in occlusion."""),
            _sec("5. Articular Disc", """### Structure *(TOM p591)*
Dense fibrous connective tissue **without blood vessels or nerve fibers**.

| Part | Description |
| :--- | :--- |
| **Intermediate zone** | Central and thinnest |
| **Anterior border** | Considerably thicker |
| **Posterior border** | Generally slightly thicker than the anterior |
| **From the front** | Thicker medially than laterally |
| **Retrodiscal tissue** | Loose connective tissue behind the disc, highly vascular and innervated |
| **Superior retrodiscal lamina** | Upper border of the retrodiscal tissue with many elastic fibers; lets the disc move forward |

* Because this posterior region has two areas it is called the **bilaminar zone**.
* The shape of the disc is determined by the condyle and the fossa; it is somewhat flexible and adapts during movement.
* **Attachment:** to the capsular ligament in front, behind, medially and laterally. This divides the joint into an **upper cavity** (fossa and superior surface of disc) and a **lower cavity** (condyle and inferior surface of disc).
* **Synovial lining:** specialized endothelial cells inside the cavities, plus a synovial lining at the anterior border of the retrodiscal tissue, produce synovial fluid for both cavities."""),
            _sec("6. Viva Pearls & Must-Draw", """* **Thin center, thick ends, thickest behind** *(TOM p591)*.
* **Medial pole wins** over the lateral pole *(TOM p591)*.

**Must-draw:** Sagittal section: fossa, eminence, post-glenoid process, disc with three zones, bilaminar zone, two joint cavities, condyle and lateral pterygoid. """ + _VIEW),
        ],
        "comparisons": [
            _cmp("Upper versus Lower Joint Cavity (TOM p591-592)", "Feature|Upper cavity|Lower cavity",
                 "Above|Mandibular fossa|Inferior surface of the disc",
                 "Below|Superior surface of the disc|Mandibular condyle",
                 "Passive volume|1.2 mL|0.8 mL"),
            _cmp("Lateral versus Medial Pole (TOM p591)", "Feature|Lateral pole|Medial pole",
                 "Surface|Roughened, bluntly pointed|Rounded",
                 "Prominence|Less|More"),
        ],
        "must_draw": "Sagittal section of the TMJ with fossa, eminence, disc zones, bilaminar zone, joint cavities and condyle.",
        "viva_questions": _vq(
            "What type of joint is the TMJ?|Ginglymodiarthrodial synovial joint [TOM p590]",
            "Which bones form it?|Glenoid fossa of the temporal bone and the condylar process of the mandible [TOM p590]",
            "What covers the articular surfaces?|Avascular fibrous connective tissue with a variable number of cartilage cells, called fibrocartilage [TOM p590]",
            "What is unique about closure of this joint?|It is the only joint with a rigid end point of closure [TOM p590]",
            "Why is it called a complex joint?|An articular disc is interposed between condyle and temporal bone [TOM p590]",
            "Name the three regions of the fossa surface.|Posterior slope of the eminence, preglenoid plane and entaglenoid process [TOM p591]",
            "What lies behind the glenoid fossa?|The squamous tympanic fissure [TOM p591]",
            "Where is the post-glenoid process?|Immediately anterior to the external acoustic meatus [TOM p591]",
            "What bounds the fossa medially?|The entaglenoid process [TOM p591]",
            "What does the thin roof of the fossa show?|That it is not a stress bearing functional part of the joint [TOM p591]",
            "Radius of curvature of the articular eminence?|5 to 15 mm [TOM p591]",
            "Dimensions of the condyle?|15 to 20 mm long and 8 to 10 mm thick [TOM p591]",
            "Which pole of the condyle is more prominent?|The medial pole [TOM p591]",
            "What is the disc made of?|Dense fibrous connective tissue without vessels or nerves [TOM p591]",
            "Which part of the disc is thinnest?|The intermediate zone [TOM p591]",
            "What is the bilaminar zone?|The posterior region of retrodiscal tissue and lamina, named for its two areas [TOM p591]",
            "Which lamina is elastic?|The superior retrodiscal lamina [TOM p591]"
        )
    },
    {
        "id": "om_m22_ligaments_movements",
        "title": "TMJ Ligaments, Synovial Fluid, Supply and Functional Movements",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "9 min read",
        "key_points": [
            "Functional ligaments: collateral, capsular and temporomandibular; accessory: sphenomandibular, stylomandibular and mandibular malleolar (TOM p592).",
            "Outer oblique part of the temporomandibular ligament limits mouth opening (TOM p592).",
            "Passive volume: upper cavity 1.2 mL, lower 0.8 mL (TOM p592).",
            "Nerves: auriculotemporal, masseteric and posterior deep temporal (TOM p593).",
            "Inferior head of the lateral pterygoid is the main depressor; posterior temporalis retrudes (TOM p593)."
        ],
        "clinical_pearl": "Discal ligaments are collagen and do not stretch back. Once elongated they stay long, which is why a displaced disc rarely goes home by itself (TOM p592, p613).",
        "sections": [
            _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Long Essay (15 Marks):** Describe the ligaments of the TMJ and the functional movements of the mandible.
* **Short Notes (5 Marks each):** (a) Collateral ligaments; (b) Temporomandibular ligament; (c) Synovial fluid; (d) Muscles acting on the TMJ; (e) Accessory ligaments.
* **Brief Answers (2 Marks each):** (1) Gelation; (2) Nerve supply of the TMJ; (3) Volume of the joint cavities; (4) Stylomandibular ligament; (5) Lateral excursion.

### Say It Word for Word
* **Synovial fluid:** "A small amount of a clear, straw colored viscous fluid is found in the articular spaces, which is known as synovial fluid". *(TOM p592)*
* **Gelation:** "When the TMJ movements are reduced or restricted due to some reasons, the synovial fluid becomes viscid; its lubricating qualities are seriously impaired, a condition clinically referred to as gelation". *(TOM p593)*"""),
            _sec("2. Functional Ligaments", """### Attachments and Function *(TOM p592)*
| Ligament | Attachment | Function |
| :--- | :--- | :--- |
| **Collateral (discal)**, two | Medial edge of disc to medial pole; lateral edge of disc to lateral pole | Restrict movement of the disc away from the condyle; divide the joint mediolaterally into superior and inferior cavities; inextensible collagen; vascular and innervated, so they inform about joint position and movement |
| **Capsular** | Above: temporal bone along the border of the articular surface of fossa and eminence. Below: neck of the condyle | Resists medial, lateral or inferior forces that separate the surfaces; retains synovial fluid; proprioceptive feedback |
| **Temporomandibular (lateral)**: outer oblique part | Outer surface of articular tubercle and zygomatic process, posteroinferiorly to the outer surface of the condylar neck | Resists excessive dropping of the condyle, so **limits mouth opening** |
| **Temporomandibular (lateral)**: inner horizontal part | Same origin, backwards and horizontally to the lateral pole and posterior part of the disc | Function not stated separately in the book |"""),
            _sec("3. Accessory Ligaments", """### Attachments and Function *(TOM p592)*
| Ligament | Attachment | Function |
| :--- | :--- | :--- |
| **Sphenomandibular** | Spine of the sphenoid, down and laterally to the **lingula** on the medial surface of the ramus | No significant effect on movement |
| **Stylomandibular** | Styloid process, down and forward to the angle and posterior border of the ramus | Taut in protrusion, most relaxed when the mouth is open; **limits excessive protrusion** |
| **Mandibular malleolar** | Neck and anterior process of the malleus to the medioposterior and superior part of the capsule, disc and sphenomandibular ligament | Fibroelastic tissue with some ligamentous qualities |"""),
            _sec("4. Synovial Fluid", """### Facts *(TOM p592-593)*
* **Passive volume:** upper **1.2 mL**, lower **0.8 mL**.
* **Source:** synovial membrane lining the disc and capsule, and the retrodiscal tissue lining.
* **Properties:** viscosity, elasticity and plasticity. Contains monocytes, lymphocytes, free synovial cells and occasionally polymorphs. Chemically it is a **dialysate of plasma** with some added protein and mucin.

### Functions
1. **Lubricant:** reduces friction between condyle and disc, and fossa and disc.
2. **Nutritional fluid:** for the tissues covering the condyle and articular tubercle and for the disc; formed by diffusion from the capillary network of the synovial membrane, with mucin from the synovial cells.
3. **Liquid environment** for the joint surfaces.
4. **Cleaning:** removes extraneous material shed into the joint; the intimate cells are markedly phagocytic."""),
            _sec("5. Vessels, Nerves and Movements", """### Supply *(TOM p593)*
* **Arteries:** superficial temporal, deep auricular, anterior tympanic and ascending pharyngeal.
* **Nerves:** auriculotemporal, masseteric and posterior deep temporal, all from the mandibular division of the trigeminal nerve.

### Movements *(TOM p593)*
| Movement | Muscles |
| :--- | :--- |
| **Elevation (closing)** | Masseter, temporalis and medial pterygoid of both sides. Temporalis keeps the physiological rest position; its posterior fibers retract the head while closing |
| **Depression (opening)** | Lateral pterygoid (**inferior head is the main depressor**) and suprahyoids, which initiate and assist. Superior head pulls the disc forward. The lateral pterygoid matters most in wide opening or against resistance, with digastric, geniohyoid and mylohyoid. Infrahyoids fix the hyoid |
| **Protrusion** | Medial and lateral pterygoids of both sides |
| **Retrusion** | Posterior fibers of temporalis and digastric |
| **Lateral excursion** | Pterygoids act alternately. To the **right**: right medial pterygoid with **left** lateral pterygoid (as printed) |"""),
            _sec("6. Viva Pearls & Must-Draw", """* **Collateral holds the disc, capsule holds the fluid, temporomandibular holds the condyle** *(TOM p592)*.
* **1.2 above, 0.8 below** *(TOM p592)*.

**Must-draw:** Lateral view of the capsule with the two parts of the temporomandibular ligament, and a medial view with the accessory ligaments. """ + _VIEW),
        ],
        "comparisons": [
            _cmp("Functional versus Accessory Ligaments (TOM p592)", "Feature|Functional|Accessory",
                 "Members|Collateral, capsular, temporomandibular|Sphenomandibular, stylomandibular, mandibular malleolar",
                 "Role|Hold disc, fluid and condyle|Mostly little effect; stylomandibular limits protrusion"),
        ],
        "must_draw": "Temporomandibular ligament with outer oblique and inner horizontal parts; frontal view with collateral ligaments at both poles.",
        "viva_questions": _vq(
            "Name the functional ligaments of the TMJ.|Collateral, capsular and temporomandibular [TOM p592]",
            "Name the accessory ligaments.|Sphenomandibular, stylomandibular and mandibular malleolar [TOM p592]",
            "What is the other name of the collateral ligaments?|Discal ligaments [TOM p592]",
            "Function of the collateral ligaments?|They restrict movement of the disc away from the condyle [TOM p592]",
            "Two functions of the capsular ligament?|It resists forces that separate the joint and retains synovial fluid [TOM p592]",
            "Which ligament limits mouth opening?|The outer oblique part of the temporomandibular ligament [TOM p592]",
            "Where does the sphenomandibular ligament attach below?|At the lingula [TOM p592]",
            "When is the stylomandibular ligament taut?|When the mandible is protruded [TOM p592]",
            "Volumes of the upper and lower joint cavities?|1.2 and 0.8 mL [TOM p592]",
            "What is synovial fluid chemically?|A dialysate of plasma with some added protein and mucin [TOM p593]",
            "What is gelation?|Viscid synovial fluid with impaired lubrication when movement is restricted [TOM p593]",
            "Name four functions of synovial fluid.|Lubrication, nutrition, liquid environment and cleaning of the joint [TOM p593]",
            "Nerve supply of the TMJ?|Auriculotemporal, masseteric and posterior deep temporal nerves [TOM p593]",
            "Which muscle keeps the rest position?|Temporalis [TOM p593]",
            "Main muscle that depresses the mandible?|Inferior head of the lateral pterygoid [TOM p593]",
            "What does the superior head of the lateral pterygoid do?|It pulls the articular disc forward [TOM p593]",
            "Which muscles retrude the mandible?|Posterior fibers of temporalis and digastric [TOM p593]"
        )
    },
    {
        "id": "om_m22_classification",
        "title": "Classification of TMJ Disorders and Diagnostic Studies",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "8 min read",
        "key_points": [
            "Weldon Bell: muscle disorders, derangement, extrinsic trauma, degenerative, inflammatory, chronic hypomobility, growth disorders (TOM p594).",
            "Second classification: intracapsular versus extracapsular (TOM p594).",
            "Plain films show only bone, so disease is found late (TOM p593).",
            "Arthrography shows disc position and attachment (TOM p593).",
            "Electromyography helps in MPDS; arthroscopy shows synovitis and gross damage (TOM p593)."
        ],
        "clinical_pearl": "Ask first: is the trouble inside the capsule or outside it? The commonest extracapsular cause is muscle pain (MPD), and it has no radiographic change (TOM p594, p619).",
        "sections": [
            _sec("1. Likely Exam Questions", _BOOK + """
* **Long Essay (15 Marks):** TB (first part, asked twice): Classify TMJ disorders. Add the diagnostic studies used.
* **Short Notes (5 Marks each):** (a) Weldon Bell classification; (b) Intracapsular disorders; (c) Extracapsular disorders; (d) Arthrography; (e) Arthroscopy.
* **Brief Answers (2 Marks each):** (1) Limitation of conventional radiographs; (2) Electromyography; (3) Closed lock; (4) Chronic mandibular hypomobility; (5) Growth disorders of the joint."""),
            _sec("2. Weldon Bell Classification", """### Table 22.1 *(TOM p594)*
1. **Masticatory muscle disorders:** protective muscle splitting (as printed; splinting is meant), masticatory muscle spasm (MPD), masticatory muscle inflammation (myositis).
2. **Derangement of TMJ:** incoordination; anterior disc displacement with reduction (clicking); anterior disc displacement without reduction (mechanical restriction, closed lock).
3. **Extrinsic trauma:** traumatic arthritis, dislocation fracture, internal disc derangement, myositis, myospasm, tendonitis.
4. **Degenerative joint disease:** non-inflammatory phase (arthrosis), inflammatory phase (osteoarthritis).
5. **Inflammatory joint disorders:** rheumatoid arthritis, infective arthritis, metabolic arthritis.
6. **Chronic mandibular hypomobility:** ankylosis (fibrous and osseous), fibrosis of articular capsule, contracture of elevator muscles (myostatic, myofibrotic), internal disc derangement (closed lock).
7. **Growth disorders of the joint:** developmental, acquired and neoplastic disorders."""),
            _sec("3. Second Classification", """### Table 22.2 *(TOM p594)*
**Intracapsular**
* **Degenerative joint diseases:** osteoarthritis.
* **Inflammatory:** rheumatoid arthritis (and other collagen disorders), psoriatic arthritis.
* **Infection:** gonorrhea, spread from contiguous sites, tuberculosis, syphilis.
* **Developmental:** condylar hyperplasia, condylar hypoplasia, agenesis.
* **Traumatic:** condylar fracture, ankylosis, dislocation, disc displacement.
* **Metabolic:** gout.
* **Neoplasia:** benign, malignant.
* **Drug-induced:** steroid.

**Extracapsular**
* Psycho-physiologic (MPD), iatrogenic, traumatic, referred from local dental origin, infection, otologic, neoplastic."""),
            _sec("4. Diagnostic Studies", """### What Each Test Shows *(TOM p593)*
| Study | Use | Limit or note |
| :--- | :--- | :--- |
| **Conventional radiography** | Transcranial, transorbital and transpharyngeal views; the most important diagnostic aid | Shows only the osseous component, so disease is diagnosed much later |
| **Tomography and CT** | Series of films shows a greater part of the joint and small changes in the central part; fewer false negatives | The book heads this "computed tomography" but describes tomograms |
| **Arthrography** | Contrast medium injected into the joint space, then a film; shows defects in position or structure of disc and attachment | For soft tissue derangement |
| **Electromyography** | Objective record of muscle activity | Diagnosis of MPDS and checking treatment |
| **Arthroscopy** | Chronic inflammatory changes in the synovium, acute inflammatory disease, gross damage to condyle and disc, steroid-induced changes | Direct vision |"""),
            _sec("5. Viva Pearls & Must-Draw", """* **Inside or outside the capsule** is the first split *(TOM p594)*.
* **Films see bone, dye sees the disc, EMG hears the muscle** *(TOM p593)*.

**Must-draw:** Flow chart of the intracapsular and extracapsular classification. """ + _VIEW),
        ],
        "comparisons": [
            _cmp("Intracapsular versus Extracapsular Disorders (TOM p594)", "Feature|Intracapsular|Extracapsular",
                 "Commonly named example|Osteoarthritis, disc displacement|MPD",
                 "Infection|Gonorrhea, tuberculosis, syphilis, spread|Listed without detail",
                 "Neoplasia|Benign and malignant|Listed without detail"),
        ],
        "must_draw": "Classification tree: intracapsular (eight groups) and extracapsular (seven causes).",
        "viva_questions": _vq(
            "Who gave the first classification in the book?|Weldon Bell [TOM p594]",
            "What are the two main groups of the second classification?|Intracapsular and extracapsular [TOM p594]",
            "Where does MPD belong?|Masticatory muscle disorders in Bell's scheme; extracapsular in the second [TOM p594]",
            "What is the non-inflammatory phase of degenerative disease called?|Arthrosis [TOM p594]",
            "What is anterior disc displacement without reduction also called?|Closed lock or mechanical restriction [TOM p594]",
            "Name two types of contracture of elevator muscles.|Myostatic and myofibrotic [TOM p594]",
            "Name three infections that can involve the joint.|Gonorrhea, tuberculosis and syphilis [TOM p594]",
            "Which drug group is listed as a cause?|Steroids [TOM p594]",
            "Name three conventional views of the TMJ.|Transcranial, transorbital and transpharyngeal [TOM p593]",
            "Main limitation of conventional films?|Only the osseous component is seen, so diagnosis is late [TOM p593]",
            "How is arthrography done?|Contrast medium is injected into the joint space and a radiograph is taken [TOM p593]",
            "What does arthrography show?|Defects in the position or structure of the disc and its attachment [TOM p593]",
            "Use of electromyography?|Diagnosis of MPDS and evaluating treatment [TOM p593]",
            "What can be seen on arthroscopy?|Inflammatory changes in the synovium and gross damage to condyle and disc [TOM p593]"
        )
    },
    {
        "id": "om_m22_condylar_hypoplasia",
        "title": "Hypoplasia and Agenesis of the Condyle",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "9 min read",
        "key_points": [
            "Trauma is the most common cause of condylar hypoplasia (TOM p594).",
            "Unilateral: short body on the affected side, shift to the affected side on opening (TOM p594).",
            "Bilateral: micrognathia, chin retruded, class II malocclusion (TOM p594).",
            "Film: short condyle, slender neck, large coronoid, antegonial notch (TOM p595).",
            "Agenesis: hemifacial microsomia group, Goldenhar and Hallermann-Streiff syndromes (TOM p595)."
        ],
        "clinical_pearl": "The normal side looks flat and long, the affected side looks full and short. Do not treat the flat side by mistake (TOM p594; the warning is extra).",
        "sections": [
            _sec("1. Likely Exam Questions & Definitions", _BOOK + """
* **Long Essay (15 Marks):** Describe the developmental disorders of the TMJ. Write in detail on hypoplasia of the condyle.
* **Short Notes (5 Marks each):** (a) TB: Agenesis of condyle; (b) Hypoplasia of condyle; (c) Causes of condylar hypoplasia; (d) Radiographic features of condylar hypoplasia.
* **Brief Answers (2 Marks each):** (1) Antegonial notch; (2) Syndromes with condylar agenesis; (3) Costochondral graft; (4) Osteoplasty; (5) Why eruption is delayed in condylar hypoplasia.

### Say It Word for Word
* **Hypoplasia:** "It is the underdevelopment of mandibular condyle which can be congenital or acquired." *(TOM p593)*"""),
            _sec("2. Hypoplasia: Causes", """### Causes *(TOM p594)*
**Prenatal**
* **Hereditary:** chromosomal anomalies, achondroplasia, mandibulofacial dysostosis, progeria, Larsen's syndrome, Goldenhar syndrome.
* **Non-hereditary:** Pierre-Robin syndrome, radiation to the fetus, Mobius syndrome.

**Postnatal**
* **Endocrine:** hypothyroidism and hypopituitarism (less growth hormone).
* **Trauma:** the most common cause; in infancy or childhood.
* **Nutrition:** deficiency of vitamin A and others in early infancy and childhood.
* **Infection:** rheumatoid arthritis can inhibit growth of a component of the joint.

**Irradiation** of the face during growth: change in size depends on the amount of radiation and the age."""),
            _sec("3. Hypoplasia: Clinical Features", """### Unilateral *(TOM p594)*
* **Unaffected side:** body of mandible elongated, face flat. **Affected side:** body short.
* Mandible **shifts to the affected side** on opening.
* Malocclusion, may be cross bite on the affected side.
* Delayed eruption; impacted and unerupted teeth.
* **Ear:** parts of the auditory apparatus deficient; external ear small, deformed, partly or completely absent.

### Bilateral *(TOM p594-595)*
* Symmetrical lack of growth of the mandible.
* **Micrognathia** with the chin retruded to the level of the hyoid bone.
* Delayed eruption on both sides.
* **Class II malocclusion:** the ramus does not gain enough height to open the space between the jaws into which teeth erupt with alveolar growth. Posterior growth of the ramus is also affected, so the body is short and the last molars are left within the ramus."""),
            _sec("4. Hypoplasia: Radiology and Management", """### Radiological Features *(TOM p595)*
* **Condyle:** short condylar process, more posterior in the fossa; slender neck.
* **Ramus and body:** proportionate shortening on the affected side, smaller bone; shallow sigmoid notch and antegonial notch.
* **Coronoid:** relatively large, heavier, directed posteriorly.
* **Teeth:** may be impacted.
* **Ear:** auditory canal and middle ear may be absent and the tympanic plate poorly developed, so the fossa looks enlarged.
* **Bilateral:** all of these with bilateral antegonial notching.

### Diagnosis *(TOM p595)*
Malocclusion and an elongated body on the unaffected side; condyle size is easily seen on the film.

### Management *(TOM p595)*
* **Surgical:** add bulk and length with bone, cartilage and soft tissue grafts; most commonly a **costochondral rib graft**.
* **Orthodontic** treatment for the malocclusion."""),
            _sec("5. Agenesis of the Condyle", """### Features *(TOM p595-596)*
* Rare. Seen in "hemifacialmacrostomia" (as printed), **Goldenhar syndrome** and **Hallermann-Streiff syndrome**. Unilateral or bilateral.
* **Symptoms:** free (eccentric) movement, anterior open bite, facial asymmetry, altered occlusion, difficult mastication.
* **Signs:** mandible shifts to the affected side on opening in the unilateral type; no shift in the bilateral type.
* **Associated:** defective or absent external ear, underdeveloped ramus, macrostomia.
* **Radiograph:** absence of the condyle is easily seen.

### Management *(TOM p596)*
* **Dental:** acceptable plane of occlusion, oral health, palliative treatment for discomfort.
* **Osteoplasty** if derangement is severe."""),
            _sec("6. Viva Pearls & Must-Draw", """* **Chin goes to the short side** in hypoplasia and agenesis *(TOM p594-595)*.
* **Small condyle, big coronoid, deep antegonial notch** *(TOM p595)*.

**Must-draw:** Normal, hypoplastic and absent condyle side by side in lateral view. """ + _VIEW),
        ],
        "comparisons": [
            _cmp("Unilateral versus Bilateral Hypoplasia (TOM p594-595)", "Feature|Unilateral|Bilateral",
                 "Face|Asymmetric|Symmetrical, micrognathia",
                 "Opening|Shift to the affected side|No shift stated",
                 "Bite|Cross bite on the affected side|Class II",
                 "Antegonial notch|Affected side|Both sides"),
            _cmp("Hypoplasia versus Agenesis (TOM p593-596)", "Feature|Hypoplasia|Agenesis",
                 "Condyle|Small, slender neck|Absent",
                 "Treatment|Costochondral graft, orthodontics|Dental care, osteoplasty if severe"),
        ],
        "must_draw": "Lateral outlines of three half mandibles: normal, hypoplastic condyle with large coronoid and antegonial notch, absent condyle.",
        "viva_questions": _vq(
            "Define hypoplasia of the condyle.|Underdevelopment of the mandibular condyle which can be congenital or acquired [TOM p593]",
            "Most common cause of condylar hypoplasia?|Trauma [TOM p594]",
            "Name three hereditary causes.|Achondroplasia, mandibulofacial dysostosis and progeria [TOM p594]",
            "Which vitamin deficiency can cause it?|Vitamin A [TOM p594]",
            "To which side does the mandible shift on opening?|To the affected side [TOM p594]",
            "How does the face look on the unaffected side?|Flat, with an elongated body of the mandible [TOM p594]",
            "To what level is the chin retruded in bilateral cases?|To the level of the hyoid bone [TOM p594]",
            "Which malocclusion goes with bilateral hypoplasia?|Class II [TOM p594]",
            "How does the coronoid look?|Relatively large, heavier and directed posteriorly [TOM p595]",
            "Which notch is seen at the lower border?|The antegonial notch [TOM p595]",
            "Commonest graft used?|Costochondral rib graft [TOM p595]",
            "Name two syndromes with agenesis of the condyle.|Goldenhar and Hallermann-Streiff [TOM p595]",
            "Is there a shift on opening in bilateral agenesis?|No [TOM p595]",
            "What is associated with agenesis?|Absent or defective external ear, small ramus and macrostomia [TOM p595]",
            "Treatment of severe derangement in agenesis?|Osteoplasty [TOM p596]"
        )
    },
    {
        "id": "om_m22_condylar_hyperplasia",
        "title": "Hyperplasia of the Condyle",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "7 min read",
        "key_points": [
            "Most common age 15 to 19 years, either sex, either side (TOM p596).",
            "Unilateral: chin shifts to the unaffected side (TOM p596).",
            "Bilateral: anterior cross bite, obtuse angle, relative microdontia (TOM p596).",
            "Bone activity is assessed with 99mTc scintigraphy (TOM p597).",
            "Treatment: unilateral condylectomy, maxillary osteotomy, orthodontics (TOM p597)."
        ],
        "clinical_pearl": "Hypoplasia pulls the chin toward the disease, hyperplasia pushes it away. If the soft tissues and teeth are also large, think of hemifacial hyperplasia (TOM p594, p596-597).",
        "sections": [
            _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Long Essay (15 Marks):** Describe the causes, features and management of condylar hyperplasia.
* **Short Notes (5 Marks each):** (a) Condylar hyperplasia; (b) Causes of condylar hyperplasia; (c) Radiographic features; (d) Unilateral versus bilateral hyperplasia.
* **Brief Answers (2 Marks each):** (1) Relative microdontia; (2) Scintigraphy in condylar hyperplasia; (3) Condylectomy; (4) Differential diagnosis of condylar hyperplasia; (5) Klinefelter syndrome and the condyle.

### Say It Word for Word
* **Hyperplasia:** "It is rare disorder which is characterized by excessive growth of condyles." *(TOM p596)*"""),
            _sec("2. Causes", """### Causes *(TOM p596)*
* **Developmental:** trauma during birth.
* **Neoplastic:** chondroma, osteochondroma or osteoma of the condyle.
* **Bone disease:** fibrous dysplasia, Paget's disease.
* **Hereditary:** also in syndromes such as **Klinefelter syndrome**.
* **Endocrine:** gigantism.
* **Hypertrophic arthritis:** rare.
* **Local circulatory disturbance** around the condyle may activate bone formation."""),
            _sec("3. Clinical Features", """### Features *(TOM p596)*
**Age and sex:** either sex, no side predilection, most common at **15 to 19 years**.

**Unilateral**
* Progressive enlargement of the mandible on the affected side, with facial asymmetry.
* Midline of the chin shifts to the **unaffected** side.
* Cross bite, open bite and asymmetric protrusion on the affected side.

**Bilateral**
* **Anterior cross bite:** the mandible is larger on both sides and placed in front of the maxilla.
* Obtuse mandibular angle; the sigmoid notch forms an arc of a larger circle.
* **Relative microdontia:** normal teeth look small in a large jaw."""),
            _sec("4. Radiology, Diagnosis and Management", """### Radiological Features *(TOM p596-597)*
* **Ramus:** increased in vertical depth and anteroposterior diameter, so posterior teeth cannot occlude.
* **Body:** larger on the affected side.
* **Condyle:** symmetrical enlargement, normal shape, or conical, spherical, pear-shaped, uneven and lobulated. The neck may be intact, enlarged or absorbed into the head.
* **Articular eminence:** shallower than the normal side, distal surface slightly evacuated (as printed).
* **Displacement:** the condyle may be displaced from the fossa.
* **Angle:** right angle in some, more obtuse in others.
* **Activity:** scintigraphy with **99mTc**.

### Differential Diagnosis *(TOM p597)*
**Hemifacial hyperplasia:** soft tissue and teeth are also enlarged.

### Management *(TOM p597)*
* **Unilateral condylectomy** for function and esthetics.
* **Maxillary osteotomy** if there is compensatory maxillary growth.
* **Orthodontics** for the cross bite."""),
            _sec("5. Viva Pearls & Must-Draw", """* **Hyper pushes away, hypo pulls near** *(TOM p594, p596)*.
* **Scan before you cut:** 99mTc shows if growth is still active *(TOM p597; the timing is extra)*.

**Must-draw:** Front face with the chin shifted to the normal side, and a large condyle in lateral view. """ + _VIEW),
        ],
        "comparisons": [
            _cmp("Hypoplasia versus Hyperplasia (TOM p594-597)", "Feature|Hypoplasia|Hyperplasia",
                 "Chin shift|To the affected side|To the unaffected side",
                 "Bilateral bite|Class II, retruded chin|Anterior cross bite",
                 "Coronoid or ramus|Large coronoid, short ramus|Tall, wide ramus",
                 "Surgery|Costochondral graft|Condylectomy"),
        ],
        "must_draw": "Face with chin deviated away from the enlarged condyle; lateral mandible with a pear-shaped large condyle and tall ramus.",
        "viva_questions": _vq(
            "What is condylar hyperplasia?|A rare disorder characterized by excessive growth of condyles [TOM p596]",
            "Most common age?|15 to 19 years [TOM p596]",
            "To which side does the chin shift?|The unaffected side [TOM p596]",
            "Name three tumors that enlarge the condyle.|Chondroma, osteochondroma and osteoma [TOM p596]",
            "Which hereditary syndrome is linked?|Klinefelter syndrome [TOM p596]",
            "Which endocrine disorder can cause it?|Gigantism [TOM p596]",
            "What is relative microdontia?|Normal teeth look small in an enlarged jaw [TOM p596]",
            "Bite in bilateral hyperplasia?|Anterior cross bite [TOM p596]",
            "What shapes may the condyle take?|Conical, spherical, pear-shaped or lobulated [TOM p596]",
            "How is bone activity assessed?|By scintigraphy with 99mTc [TOM p597]",
            "How does the articular eminence look?|Shallower than on the normal side [TOM p597]",
            "Main differential diagnosis?|Hemifacial hyperplasia, with enlarged soft tissue and teeth [TOM p597]",
            "Surgical treatment?|Unilateral condylectomy [TOM p597]",
            "When is maxillary osteotomy added?|When there is compensatory maxillary growth [TOM p597]"
        )
    },
    {
        "id": "om_m22_bifid_coronoid",
        "title": "Bifid Condyle and Coronoid Hyperplasia",
        "badge": "Short Notes Model",
        "category": _CAT,
        "reading_time": "6 min read",
        "key_points": [
            "Bifid condyle is divided by an anteroposterior groove (TOM p597).",
            "Females to males 3:2; usually unilateral (TOM p597).",
            "Radiograph: bilobed condyle, sometimes two glenoid fossae (TOM p597).",
            "Coronoid hyperplasia: second decade, males 5:1 (TOM p598).",
            "Coronoid hyperplasia limits opening; treated by coronoidectomy (TOM p598)."
        ],
        "clinical_pearl": "A teenage boy who slowly loses mouth opening without pain in the joint may have a long coronoid hitting the zygoma. Look at the coronoid, not only the condyle (TOM p598; painless is extra).",
        "sections": [
            _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Short Notes (5 Marks each):** (a) Bifid condyle; (b) Coronoid hyperplasia; (c) Causes of bifid condyle; (d) Radiographic features of both.
* **Brief Answers (2 Marks each):** (1) Coronoidectomy; (2) Bilobed appearance; (3) Sex ratio of coronoid hyperplasia; (4) Fibrous septa theory; (5) Unilateral coronoid enlargement.

### Say It Word for Word
* **Bifid condyle:** "In this, double headed mandibular condyle is seen. Condyle is divided by an anteroposterior groove." *(TOM p597)*
* **Coronoid hyperplasia:** "It is rare developmental disorder affecting the coronoid process of mandible." *(TOM p598)*"""),
            _sec("2. Double or Bifid Condyle", """### Causes *(TOM p597)*
* **Trauma:** childhood fracture.
* **Developmental:** persistence of well-vascularized fibrous tissue septa, normal in the condylar cartilage in embryonal and early postnatal life. Rupture of vessels in the septa might impair ossification and split the head.
* **Abnormal muscle attachment.**

### Features *(TOM p597)*
* Any age; females to males **3:2**; usually unilateral, may be bilateral.
* Limited opening, small lateral deviation, sometimes a click or pop on opening; limited lateral movement.

### Radiograph *(TOM p597)*
**Bilobed** condyle; there may be **two separate glenoid fossae**. Clinical diagnosis is not specific.

### Management *(TOM p597)*
None is needed as such; surgery only if it causes problems."""),
            _sec("3. Coronoid Hyperplasia", """### Causes *(TOM p598)*
* **Endocrine:** suggested, since most cases are males at puberty.
* **Hereditary:** cases in siblings.
* **Tumors:** osteoma and osteochondroma cause unilateral enlargement.

### Features *(TOM p598)*
* Second decade; males **5:1**.
* **Unilateral:** movement restricted because the coronoid impinges on the zygomatic surface; mandible deviates to the affected side.
* **Bilateral:** limitation that becomes more severe with age.

### Radiograph *(TOM p598)*
* **Unilateral:** irregular nodular growth of the tip.
* **Bilateral:** symmetrical enlargement on both sides.

### Management *(TOM p598)*
**Coronoidectomy.**"""),
            _sec("4. Viva Pearls & Must-Draw", """* **Two heads, 3:2 women; long horn, 5:1 boys** *(TOM p597-598)*.

**Must-draw:** Bilobed condyle from the front, and a long coronoid touching the zygoma in lateral view. """ + _VIEW),
        ],
        "comparisons": [
            _cmp("Bifid Condyle versus Coronoid Hyperplasia (TOM p597-598)", "Feature|Bifid condyle|Coronoid hyperplasia",
                 "Sex|Females 3:2|Males 5:1",
                 "Age|Any|Second decade",
                 "Radiograph|Bilobed head|Long or nodular coronoid",
                 "Treatment|Usually none|Coronoidectomy"),
        ],
        "must_draw": "Bilobed condylar head with an anteroposterior groove; elongated coronoid impinging on the zygoma.",
        "viva_questions": _vq(
            "What divides a bifid condyle?|An anteroposterior groove [TOM p597]",
            "Name three causes of bifid condyle.|Childhood fracture, persistent fibrous septa and abnormal muscle attachment [TOM p597]",
            "Sex ratio of bifid condyle?|Females to males 3 to 2 [TOM p597]",
            "Radiographic appearance of bifid condyle?|Bilobed, sometimes with two glenoid fossae [TOM p597]",
            "Treatment of bifid condyle?|None unless it causes problems, then surgery [TOM p597]",
            "Sex ratio of coronoid hyperplasia?|Males 5 to 1 [TOM p598]",
            "In which decade is coronoid hyperplasia seen?|The second [TOM p598]",
            "Why does a large coronoid limit opening?|It impinges on the zygomatic surface [TOM p598]",
            "To which side does the mandible deviate in unilateral coronoid hyperplasia?|The affected side [TOM p598]",
            "Which tumors enlarge the coronoid?|Osteoma and osteochondroma [TOM p598]",
            "Radiograph of unilateral coronoid hyperplasia?|Irregular nodular growth of the tip [TOM p598]",
            "Treatment of coronoid hyperplasia?|Coronoidectomy [TOM p598]"
        )
    },
    {
        "id": "om_m22_osteoarthritis",
        "title": "Osteoarthritis of the TMJ",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "12 min read",
        "key_points": [
            "Two routes: overload of a normal joint, or normal load on an aging joint (TOM p598).",
            "Females 6 times more; pain worse in the evening; crepitation (TOM p599).",
            "First erosion appears on average 6 months after TMJ pain begins (TOM p599).",
            "Signs: eburnation, lipping, osteophyte, beaking, joint mice, Ely's cyst (TOM p599).",
            "Runs 1 to 3 years, severe for about nine months, then burns out (TOM p599)."
        ],
        "clinical_pearl": "Evening pain points to osteoarthritis (wear during the day); stiffness of many joints on both sides points to rheumatoid arthritis (TOM p599-601).",
        "sections": [
            _sec("1. Likely Exam Questions & Definitions", _BOOK + """
* **Long Essay (15 Marks):** TB: Classify TMJ disorders. Write in detail about etiopathogenesis, clinical features, radiological features and management of osteoarthritis.
* **Short Notes (5 Marks each):** (a) Etiopathogenesis of osteoarthritis; (b) Radiographic features of osteoarthritis; (c) Osteophyte and beaking; (d) Ely's cyst; (e) Primary versus secondary osteoarthritis.
* **Brief Answers (2 Marks each):** (1) Eburnation; (2) Joint mice; (3) Lipping; (4) Crepitation; (5) Role of doxycycline.

### Say It Word for Word
* **Osteoarthritis:** "It is primarily a disorder of movable joints characterized by deterioration and abrasion of the articular cartilage with formation of new bone at the joint surface." *(TOM p598)*
* **Osteophyte:** "Little shreds of the tissue at the margins of the articular cartilage surface may undergo ossification, so that small bony outgrowths or spurs develop which are called as osteophyte". *(TOM p599)*
* **Joint mice:** "Osteophytes may break off and lie within the joint space, these fragments are called as 'joint mice'." *(TOM p599)*

**Synonyms:** osteoarthrosis, degenerative arthritis. There is breakdown of the connective tissue covering condyle, eminence and disc, then erosion with hypertrophic bone change. Recent evidence suggests some inflammatory components *(TOM p598)*."""),
            _sec("2. Etiopathogenesis", """### Theories *(TOM p598)*
1. **Overload:** repetitive overload raises the functional demand on healthy tissue, and the joint breaks down.
2. **Loss of functional capacity (aging) under normal load:**
   * Slower replacement of chondroblasts and chondrocytes.
   * Matrix turns over less rapidly; fibers work for longer and become prone to **fatigue**.
   * Matrix holds less water and marrow blood flow falls: poor nutrition, desiccated brittle joint.
3. **Remodeling theory:** bone growth does not stop fully after puberty. Disease develops when the remodeling rate of bone exceeds cartilage repair; the gross evidence is **marginal osteophytes**.

### Causes of Secondary Osteoarthritis *(TOM p598)*
* **Developmental:** Perthes disease, epiphysiolysis.
* **Metabolic:** alkaptonuria, hemochromatosis, Wilson's disease, chondrocalcinosis.
* **Traumatic:** intra-articular fracture, menisectomy, hypermobility, long leg arthropathy.
* **Endocrine:** acromegaly, gout.
* **Others:** hemophilia, aseptic necrosis, sickle cell disease, decompression sickness, tabes dorsalis."""),
            _sec("3. Types and Clinical Features", """### Types *(TOM p599)*
* **Primary:** wear and tear, more common with age, usually over 50 years.
* **Secondary:** response to a recognizable local or systemic factor; more in young persons.

### Clinical Features *(TOM p599)*
* **Age and sex:** older than 40 years; "85% of them are older than 70, with a mean age of 53 years" (as printed). Females **6 times** as often as males.
* **Joints:** common in many joints but not frequent in the TMJ.
* **Symptoms:** unilateral pain over the joint, tender to palpation, on movement or biting; usually **worse in the evening**; immediate preauricular region.
* **Signs:** deviation to the affected side; joint swollen, warm and stiff.
* **Crepitation:** degeneration of articulating surfaces or disc.
* **Movement:** limited, more so with function.
* **Muscle spasm:** stiffness and locking of the jaw; untreated, irreversible changes may follow.
* **Course:** 1 to 3 years; severe symptoms last about **nine months** and gradually burn out with little or no disability."""),
            _sec("4. Radiographic Features", """### Signs *(TOM p599)*
| Sign | What it is |
| :--- | :--- |
| **Location** | Lateral and anterolateral wall of the fossa |
| **Erosion** | First evidence on average **6 months** after onset of pain; fossa enlarges and becomes shallow |
| **Sclerosis** | Increased density; small crescent-like excavation at the superior condyle just behind the point of contact, then a **wooly** look as rarefaction spreads under the surface |
| **Saucer-shaped lesion** | Fully developed lesion on PA view: the **destructive phase** |
| **Flattening** | Eminence flat or almost gone; anterior half of the superior surface of the condyle becomes a flat plane |
| **Eburnation** | Subchondral sclerosis of the head, denser and more radiopaque |
| **Lipping** | Shell-like extension on the anterior borders |
| **Osteophyte** | Bony spur at the margin |
| **Beaking** | Extensive osteophytes, usually on the anterosuperior condyle and lateral temporal component; sometimes a sharp angle |
| **Joint mice, loose body** | Osteophyte broken off and lying in the joint |
| **Ely's cyst (subchondral cyst)** | Minute degenerated areas filled with fibrous tissue just below the condylar surface; small radiolucencies, less sharply defined, some with a dense border |
| **Joint space** | Narrowed; bony ankylosis may be seen |
| **Severe** | Fossa grossly enlarged by erosion of the posterior slope of the eminence; condyle small and altered in shape |"""),
            _sec("5. Diagnosis and Management", """### Diagnosis *(TOM p599-600)*
* **Clinical:** swollen joint in an elderly patient with limited movement.
* **Radiological:** Ely's cyst, osteophytes, joint mice, sclerosis, condylar erosion.
* **Biopsy:** cells clump together and are unevenly spread in the fibrous matrix; loss of articular surface.

### Management *(TOM p600)*
1. **Remove the cause:** occlusal adjustment, replacement of missing teeth and ill-fitting prostheses, grinding, treatment of caries and periodontal disease.
2. **Relieve pressure:** occlusal adjustment and splints.
3. **Drugs:** NSAIDs and analgesics.
4. **Physiotherapy:** heat, diathermy, ultrasonic.
5. **Myotherapy:** muscle exercises, local anesthetic injection in the TMJ.
6. **Arthroscopic lavage** in some patients.
7. **Low dose doxycycline:** collagenase inhibitor, anti-matrix metalloproteinase.
8. **Others:** glucosamine and chondroitin sulfate have shown some success."""),
            _sec("6. Viva Pearls & Must-Draw", """* **SCOPE of the film:** Sclerosis, Cyst (Ely), Osteophyte, joint sPace narrow, Erosion *(memory aid is extra)*.
* **Evening pain** is osteoarthritis *(TOM p599)*.

**Must-draw:** Condyle with flattening, eburnation, lipping, beak, Ely's cyst, joint mouse and narrow joint space. """ + _VIEW),
        ],
        "comparisons": [
            _cmp("Primary versus Secondary Osteoarthritis (TOM p598-599)", "Feature|Primary|Secondary",
                 "Cause|Wear and tear|Recognizable local or systemic factor",
                 "Age|Over 50|Young persons",
                 "Example|Aging joint|Fracture, gout, acromegaly"),
            _cmp("Osteoarthritis versus Rheumatoid Arthritis (TOM p598-602)", "Feature|Osteoarthritis|Rheumatoid arthritis",
                 "Side|Unilateral pain|Bilateral",
                 "Nature|Wear, new bone at the margin|Synovitis, pannus",
                 "Sex|Females 6 times|Women 20 to 50 years",
                 "Film|Osteophyte, eburnation, Ely's cyst|Sharpened pencil, erosion",
                 "Bite|No open bite stated|Anterior open bite"),
        ],
        "must_draw": "Osteoarthritic condyle labelled: flattening, eburnation, lipping, osteophyte (beak), Ely's cyst, joint mouse, narrow space.",
        "viva_questions": _vq(
            "Synonyms of osteoarthritis?|Osteoarthrosis and degenerative arthritis [TOM p598]",
            "What does the remodeling theory say?|Disease develops when bone remodeling exceeds cartilage repair [TOM p598]",
            "Why does the aging joint become brittle?|Matrix holds less water and marrow blood flow falls [TOM p598]",
            "Name two metabolic causes of secondary osteoarthritis.|Alkaptonuria and hemochromatosis [TOM p598]",
            "Female to male frequency?|6 to 1 [TOM p599]",
            "When is the pain worse?|In the evening [TOM p599]",
            "What does crepitation indicate?|Degeneration within the articulating surfaces or disc [TOM p599]",
            "When does erosion first show on the film?|On average 6 months after the onset of pain [TOM p599]",
            "What is eburnation?|Dense radiopaque subchondral sclerosis of the condylar head [TOM p599]",
            "What is lipping?|Shell-like extension on the anterior borders [TOM p599]",
            "What is beaking?|Extensive osteophyte formation [TOM p599]",
            "What are joint mice?|Osteophyte fragments broken off into the joint space [TOM p599]",
            "What is Ely's cyst?|A subchondral area of degeneration filled with fibrous tissue below the condylar surface [TOM p599]",
            "Which lesion marks the destructive phase?|The saucer-shaped lesion on PA view [TOM p599]",
            "How long do severe symptoms last?|About nine months [TOM p599]",
            "Why is low dose doxycycline used?|It inhibits collagenase and matrix metalloproteinase [TOM p600]",
            "Which supplements have shown some success?|Glucosamine and chondroitin sulfate [TOM p600]"
        )
    },
    {
        "id": "om_m22_rheumatoid_arthritis",
        "title": "Rheumatoid and Juvenile Rheumatoid Arthritis of the TMJ",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "12 min read",
        "key_points": [
            "Non-suppurative destruction that starts in the synovium and spreads to the condyle (TOM p600).",
            "Women 20 to 50 years; small joints of fingers and toes first (TOM p600-601).",
            "Pannus destroys cartilage; anterior open bite when both condyles are lost (TOM p600-601).",
            "Sharpened pencil or mouth piece of flute appearance (TOM p601).",
            "Rose Waller test positive in 70 percent; rice bodies on histology (TOM p602)."
        ],
        "clinical_pearl": "A bite that opens in front over months in a woman with swollen finger joints means that both condyles are melting. Check the hands before blaming the teeth (TOM p601; the advice is extra).",
        "sections": [
            _sec("1. Likely Exam Questions & Definitions", _BOOK + """
* **Long Essay (15 Marks):** Describe the etiopathogenesis, clinical and radiological features and management of rheumatoid arthritis of the TMJ.
* **Short Notes (5 Marks each):** (a) TB: Rheumatoid arthritis of TMJ; (b) Pannus; (c) Radiological staging of rheumatoid arthritis; (d) Juvenile rheumatoid arthritis; (e) Drug treatment of rheumatoid arthritis.
* **Brief Answers (2 Marks each):** (1) Sharpened pencil appearance; (2) Rice bodies; (3) Rose Waller test; (4) Medical synovectomy; (5) Still's disease.

### Say It Word for Word
* **Rheumatoid arthritis:** "It is a debilitating systemic disease of unknown origin, characterized by progressive involvement of the joint, particularly bilateral involvement of large joints." *(TOM p600)*
* **Pannus:** "there is proliferation of the synovial membrane due to inflammation, this is called as pannus formation." *(TOM p600)*
* **Juvenile rheumatoid arthritis:** "It is defined as a chronic synovitis with or without extra-articular manifestations, but it is accompanied by more systemic features than for adults." *(TOM p602)*"""),
            _sec("2. Etiopathogenesis", """### Phases *(TOM p600)*
1. **Phase one:** a systemic infection evokes inflammation within the joint.
2. **Phase two:** autoimmune reaction to antigen generated by that inflammation, or a deranged immune response to the exogenous antigen.
3. **Active phase:** TMJ may be involved bilaterally. Granulomatous synovium spreads to the articular surface of the condyle; joint space **enlarges** with effusion, fibrocartilage is attacked, bone erodes. Pain, stiffness, limitation.
4. **Chronic phase:** **pannus** encroaches on the joint space and destroys cartilage; lipping and marginal proliferation; joint space **narrows**. Crepitus, pain on biting, tenderness. Granulomatous tissue replaces the surface and small adhesions form with the disc.
5. **Healing phase:** symptoms subside and the surface remodels.

* **Psychosomatic:** emotional trauma, anxiety and environmental strain can precede onset.
* **Immunological:** rheumatoid factor in serum and synovial fluid; plasma cells and lymphocytes in tissue."""),
            _sec("3. Clinical Features", """### General *(TOM p600-601)*
* Temperate climate; women **20 to 50 years**.
* Small joints of fingers and toes first. Proximal but not distal interphalangeal joints swell: **spindle-like** fingers. Metatarsophalangeal swelling broadens the feet.
* Bilateral stiffness, crepitus, tenderness, swelling; fever, malaise, fatigue, weight loss.
* Polyarthritis later involves large and weight-bearing joints.
* **Rheumatoid nodules:** subcutaneous, on pressure points and sites of friction; vascular lesions, necrotizing and obliterative. Severe deformity from joint collapse, tendon rupture and muscle involvement.
* Joint red, swollen, warm; muscle atrophy around it. **Ulnar drift** of the hands; bursitis.

### TMJ Involvement *(TOM p601)*
* **Acute:** bilateral stiffness, deep-seated pain, tenderness, swelling, limited opening. Pain on biting refers to temporal region, ear and angle of the mandible.
* **Chronic:** **crepitus** is the most frequent finding; deviation on opening, no lateral excursions.
* **Anterior open bite** from bilateral destruction and anteroposterior positioning of the condyle.
* **Fibrous ankylosis** in the long term.
* **Complications:** subluxation, secondary arthritis, muscular atrophy, bird-like face."""),
            _sec("4. Radiological Features", """### Signs *(TOM p601)*
* **Joint space:** reduced slightly or substantially as pannus destroys the disc.
* **Condyle:** flattened head, erosion, hollowed-out cartilage; outline irregular and ragged; may be completely resorbed, with loss of vertical support and anterior open bite.
* **Articular eminence:** loss confined to the posterior surface or inferior convexity; mostly destroyed in severe long cases.
* **"Sharpened pencil" or "mouth piece of flute":** erosion of anterior and posterior condylar surfaces at the synovial attachment.
* Subchondral sclerosis, subchondral cyst, osteophytes.

### Radiological Staging *(TOM p601)*
| Stage | Change |
| :--- | :--- |
| **I** | Periarticular osteoporosis |
| **II** | Loss of articular cartilage |
| **III** | Erosion |
| **IV** | Subluxation and ankylosis |"""),
            _sec("5. Diagnosis and Management", """### Diagnosis *(TOM p601-602)*
* **Clinical:** subcutaneous nodules, bilateral involvement, many joints at once, pain on biting.
* **Biopsy:** proliferating synovial lining cells with lymphocytes, plasma cells and polymorphs; **rice bodies**.
* **Rose Waller test** positive in **70 percent**; raised rheumatoid factor; antinuclear antibodies by indirect immunofluorescence. Synovial fluid analysis is essential for immediate diagnosis of infection, inflammation or degeneration.

### Management *(TOM p602)*
| Step | Detail |
| :--- | :--- |
| **Supportive** | Rest to the joint, soft diet |
| **Intra-articular steroid** | Methylprednisone acetate (as printed) **20 to 80 mg** large joint, **4 to 10 mg** small joint; or triamcinolone hexa-acetomide **10 to 40 mg** large, **2 to 6 mg** small |
| **NSAIDs** | Salicylates for pain; phenylbutazone, indomethacin, ibuprofen, diclofenac, piroxicam |
| **Immunomodulator** | Azathioprine, effective in high and low doses |
| **Slow-acting drugs** | Hydroxychloroquine sulfate, sulfasalazine (**500 mg/day**), methotrexate; D-penicillamine and parenteral gold (printed in brackets after methotrexate) |
| **Local** | Heat, diathermy, jaw exercise or mouth stretcher, muscle strengthening, hydrotherapy |
| **Medical synovectomy** | Osmic acid or radiocolloids if pain persists after steroids: erbium acetate for small joints, yttrium silicate for large |
| **Surgical synovectomy** | Removes the membrane responsible for enzymatic destruction of cartilage |"""),
            _sec("6. Juvenile Rheumatoid Arthritis", """### Still's Disease, Juvenile Polyarthritis *(TOM p602)*
* Children, peak at **1 to 3 years**.
* Bilateral polyarthritis of small and large joints including the cervical spine; splenomegaly, lymphadenopathy, leukocytosis, pyrexia, rash.
* Neck pain, limited movement, restricted mouth opening; one or both TMJs.
* Interferes with condylar growth: **micrognathia** in at least **20 percent**. Persistence worsens jaw movement."""),
            _sec("7. Viva Pearls & Must-Draw", """* **Space opens with fluid, closes with pannus** *(TOM p600)*.
* **Porosis, cartilage, erosion, ankylosis:** stages I to IV *(TOM p601)*.

**Must-draw:** Four stages of condylar loss ending in a sharpened pencil, with pannus over the cartilage. """ + _VIEW),
        ],
        "comparisons": [
            _cmp("Adult versus Juvenile Rheumatoid Arthritis (TOM p600-602)", "Feature|Adult|Juvenile",
                 "Age|20 to 50 years, women|Peak 1 to 3 years",
                 "Systemic features|Fever, malaise, weight loss|More: spleen, nodes, rash, leukocytosis",
                 "Jaw effect|Anterior open bite|Micrognathia in at least 20 percent"),
        ],
        "must_draw": "Normal condyle, pannus stage, erosion, sharpened pencil; label stages I to IV.",
        "viva_questions": _vq(
            "Where does rheumatoid arthritis start in the joint?|In the synovial membrane [TOM p600]",
            "What is pannus?|Proliferated synovial membrane due to inflammation [TOM p600]",
            "Which age and sex is most affected?|Women from 20 to 50 years [TOM p600]",
            "Which joints are affected first?|Small joints of fingers and toes [TOM p601]",
            "Why are fingers spindle-like?|Proximal but not distal interphalangeal joints swell [TOM p601]",
            "Most frequent finding in chronic TMJ cases?|Crepitus [TOM p601]",
            "Why does anterior open bite occur?|Bilateral destruction of the condyles with loss of vertical support [TOM p601]",
            "What is the sharpened pencil appearance?|Erosion of anterior and posterior condylar surfaces at the synovial attachment [TOM p601]",
            "Radiological stage I?|Periarticular osteoporosis [TOM p601]",
            "Radiological stage IV?|Subluxation and ankylosis [TOM p601]",
            "How often is the Rose Waller test positive?|In 70 percent [TOM p602]",
            "Which bodies are seen on histology?|Rice bodies [TOM p602]",
            "Dose of triamcinolone hexacetonide for a small joint?|2 to 6 mg [TOM p602]",
            "Dose of methylprednisolone acetate for a small joint?|4 to 10 mg [TOM p602]",
            "Name a drug used as immunomodulator.|Azathioprine [TOM p602]",
            "Agent for medical synovectomy of small joints?|Erbium acetate [TOM p602]",
            "Other names of juvenile rheumatoid arthritis?|Still's disease and juvenile polyarthritis [TOM p602]",
            "Jaw effect of juvenile rheumatoid arthritis?|Micrognathia in at least 20 percent [TOM p602]"
        )
    },
    {
        "id": "om_m22_psoriatic_ankylosing",
        "title": "Psoriatic Arthritis and Ankylosing Spondylitis",
        "badge": "Short Notes Model",
        "category": _CAT,
        "reading_time": "7 min read",
        "key_points": [
            "Psoriasis: dull red papules or plaques with fine silvery scales (TOM p602).",
            "Auspitz's sign: small bleeding points when the scale is scraped (TOM p602).",
            "Psoriatic TMJ pain is usually unilateral and preauricular (TOM p602).",
            "Ankylosing spondylitis: Marie-Strumpell disease, young men, stooped posture (TOM p604).",
            "Spondylitis stiffness follows immobility and improves with heat and exercise (TOM p604)."
        ],
        "clinical_pearl": "For an unexplained unilateral TMJ arthritis, ask about scaly patches on the scalp and arms and about morning back stiffness (TOM p602, p604; the advice is extra).",
        "sections": [
            _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Short Notes (5 Marks each):** (a) Psoriatic arthritis; (b) Ankylosing spondylitis; (c) TMJ involvement in psoriasis; (d) Seronegative arthritis of the TMJ.
* **Brief Answers (2 Marks each):** (1) Auspitz's sign; (2) Marie-Strumpell disease; (3) Screw wedge appliance; (4) HLA and psoriasis; (5) Radiograph in ankylosing spondylitis.

### Say It Word for Word
* **Psoriatic arthritis:** "It is a chronic disease of unknown etiology characterized by skin lesions and sometimes joint involvement." *(TOM p602)*
* **Auspitz's sign:** "When scraped, they leave behind small bleeding points: this is called as Auspitz's sign." *(TOM p602)*
* **Ankylosing spondylitis:** "It is a chronic inflammatory connective tissue disease that affects the axial skeleton and central joints including the TMJ." *(TOM p604)*"""),
            _sec("2. Psoriatic Arthritis", """### Etiopathogenesis *(TOM p602)*
* **Hereditary:** simple dominant trait in some cases.
* **Precipitating factors:** infection, metabolic disturbance, endocrine dysfunction, neurogenic factors, trauma.
* **HLA:** the HLA antigen itself or a linked gene is involved.

### Clinical Features *(TOM p602)*
* **Skin:** trunk, arms, face, scalp. Broad irregular papules or plaques, dull red to brownish, covered by fine silvery scales. Auspitz's sign. **Exacerbated by ultraviolet light** (as printed).
* **TMJ:** preauricular pain, usually **unilateral**; difficulty in opening; tenderness, crepitus, deviation to the affected side; deformity in a few.

### Radiological Features *(TOM p602)*
Generalized irregularity of the condylar articular surface; generalized osteoporosis; proliferative changes with **diminished joint space**.

### Management *(TOM p602)*
Salicylates; **screw wedge appliance**; local steroids for the skin; shortwave diathermy and massage exercise."""),
            _sec("3. Ankylosing Spondylitis", """### Marie-Strumpell Disease, Rheumatoid Spondylitis *(TOM p604)*
* **Who:** young adults, men more than women.
* **Site:** primarily the spine, giving a **forward and stooped posture**.
* **Stiffness** from immobility (sleep), relieved by heat and exercise.

### Radiographic Features *(TOM p604)*
Flattened articular surface of the TMJ; osteophytes are common; erosion of the condylar head in some.

### Management *(TOM p604)*
NSAIDs for pain and inflammation."""),
            _sec("4. Viva Pearls & Must-Draw", """* **Silver scale, bleeding dots, one sore joint** *(TOM p602)*.
* **Bent back, better with a walk** *(TOM p604)*.

**Must-draw:** Silvery plaque with bleeding points, and a stooped spine with a flattened condyle. """ + _VIEW),
        ],
        "comparisons": [
            _cmp("Psoriatic Arthritis versus Ankylosing Spondylitis (TOM p602, p604)", "Feature|Psoriatic|Ankylosing spondylitis",
                 "Main site|Skin and joints|Spine",
                 "TMJ film|Irregular surface, less joint space|Flattening, osteophytes",
                 "Treatment|Salicylates, screw wedge appliance|NSAIDs"),
        ],
        "must_draw": "Psoriatic plaque with Auspitz points; forward stooped figure with a flattened condyle inset.",
        "viva_questions": _vq(
            "What is Auspitz's sign?|Small bleeding points left when the scales are scraped [TOM p602]",
            "Describe the psoriatic skin lesion.|Dull red to brownish papules or plaques with fine silvery scales [TOM p602]",
            "Common sites of skin lesions?|Trunk, arms, face and scalp [TOM p602]",
            "Is TMJ pain in psoriatic arthritis bilateral?|No, usually unilateral [TOM p602]",
            "Which antigen system is associated?|HLA, the major histocompatibility complex [TOM p602]",
            "Joint space in psoriatic arthritis?|Diminished with proliferative changes [TOM p602]",
            "Which appliance is advised?|Screw wedge appliance [TOM p602]",
            "Systemic drug for psoriatic arthritis in the book?|Salicylates [TOM p602]",
            "Other names of ankylosing spondylitis?|Marie-Strumpell disease and rheumatoid spondylitis [TOM p604]",
            "Who gets ankylosing spondylitis?|Young adults, men more than women [TOM p604]",
            "What relieves the stiffness?|Heat and exercise [TOM p604]",
            "TMJ film in ankylosing spondylitis?|Flattened surface, osteophytes and sometimes erosion [TOM p604]"
        )
    },
    {
        "id": "om_m22_infective_arthritis",
        "title": "Infective (Septic) Arthritis of the TMJ",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "7 min read",
        "key_points": [
            "Usually young children, no sex predilection, unilateral (TOM p603).",
            "Spread from mastoid, tympanic cavity, molars, parotid or blood (TOM p603).",
            "Tender cervical nodes separate it from other TMJ disorders (TOM p603).",
            "Early joint space is wide and hazy (TOM p603).",
            "Rest, liquid diet, antibiotics; drain if pus forms (TOM p604)."
        ],
        "clinical_pearl": "A child who suddenly cannot bring the teeth together on one side, with a hot swelling in front of the ear and tender neck nodes, has a septic joint until proved otherwise (TOM p603).",
        "sections": [
            _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Long Essay (15 Marks):** Discuss the inflammatory disorders of the TMJ. Write in detail on infective arthritis.
* **Short Notes (5 Marks each):** (a) Septic arthritis of the TMJ; (b) Radiographic features of acute infective arthritis; (c) Chronic infective arthritis; (d) Management of septic arthritis.
* **Brief Answers (2 Marks each):** (1) Organisms in septic arthritis; (2) Cup-shaped excavation; (3) Sequestrum; (4) Sign that separates it from other TMJ disorders; (5) Brucellosis."""),
            _sec("2. Etiology and Pathogenesis", """### Etiology *(TOM p603)*
* **Organisms:** staphylococci, streptococci, pneumococci and gonococci, from an infected mastoid process or tympanic cavity, or by blood.
* **Trauma** directly to the joint; infection from a **maxillary molar** or the **parotid**.
* **Osteomyelitis** and suppurative **middle ear** infection: acute.
* **Brucellosis:** usually chronic, but can be acute.

### Pathogenesis *(TOM p603)*
1. Dilatation of synovial vessels with serous exudate.
2. Suppuration, pus, ulceration of the synovial membrane.
3. Disc eroded and partly destroyed; cartilage of the condylar head and fossa similarly affected."""),
            _sec("3. Clinical Features", """### Features *(TOM p603)*
* Young children, no sex predilection.
* Always **unilateral**; some chronic cases are bilateral.
* Severe pain on movement; teeth cannot be placed in occlusion.
* Redness and swelling over the joint, may be **fluctuant** and extend beyond it.
* **Tender cervical nodes** on the side of infection: distinguishes it from other TMJ disorders.
* **Chronic:** may follow an acute infection; ankylosis, or facial asymmetry if growth centers are involved."""),
            _sec("4. Radiographic Features", """### Acute *(TOM p603)*
* Erosion on the anterior and superior aspect of the condyle.
* Joint space **increased** by inflammatory distension; hazy film.
* Articular cortex slightly radiolucent; discontinuities and subtle irregularities of the anterior cortex.
* Considerable osteoporosis of the adjacent condyle, may extend to the whole ascending ramus.
* Sequestrum in some cases, adding to bone destruction if it persists.

### Chronic *(TOM p603-604)*
* Peripheral **condensing osteitis**; joint surfaces approximate as cartilage is eroded.
* Frank bone destruction.
* Small **cup-shaped excavation** on the anterior face of the condyle, base smooth or irregular. Rarely the whole condyle is lost, with varying amount of the eminence."""),
            _sec("5. Diagnosis and Management", """### Diagnosis *(TOM p604)*
Severe pain with signs of inflammation over the joint; destructive change in the condyle.

### Management *(TOM p604)*
1. **Rest** to the joint, limited movement.
2. **Liquid diet.**
3. Appropriate **antibiotics and analgesics**.
4. **Incision and drainage** if there is suppuration."""),
            _sec("6. Viva Pearls & Must-Draw", """* **Wide and hazy early, narrow and dense late** *(TOM p603)*.
* **Nodes mean pus** *(TOM p603)*.

**Must-draw:** Routes of spread to the joint, and an anterior cup-shaped excavation. """ + _VIEW),
        ],
        "comparisons": [
            _cmp("Acute versus Chronic Infective Arthritis (TOM p603-604)", "Feature|Acute|Chronic",
                 "Joint space|Increased, hazy|Reduced, surfaces approximate",
                 "Bone|Osteoporosis, sequestrum|Condensing osteitis, frank destruction",
                 "Outcome|Swelling, fluctuant|Ankylosis, asymmetry"),
        ],
        "must_draw": "Condyle with arrows from middle ear, mastoid, parotid, molar and blood; second panel with a cup-shaped anterior excavation.",
        "viva_questions": _vq(
            "Another name for infective arthritis?|Septic arthritis [TOM p603]",
            "Name four organisms.|Staphylococci, streptococci, pneumococci and gonococci [TOM p603]",
            "Which tooth infection can spread to the joint?|Maxillary molar [TOM p603]",
            "Which age group is usually affected?|Young children [TOM p603]",
            "Is it unilateral or bilateral?|Always unilateral, though some chronic cases are bilateral [TOM p603]",
            "Which sign separates it from other TMJ disorders?|Tender cervical lymph nodes on the side of infection [TOM p603]",
            "Why can the teeth not be brought together?|Infection distends the joint and causes pain [TOM p603]",
            "Joint space in the early stage?|Increased, with a hazy look [TOM p603]",
            "Where is erosion usually seen?|Anterior and superior aspect of the condyle [TOM p603]",
            "What is seen at the periphery in chronic cases?|Condensing osteitis [TOM p603]",
            "Which excavation is typical of the chronic type?|A small cup-shaped one on the anterior face of the condyle [TOM p604]",
            "Diet advised?|Liquid diet [TOM p604]",
            "Treatment if there is pus?|Incision and drainage [TOM p604]"
        )
    },
]

CHAPTERS += [
    {
        "id": "om_m22_condylar_fracture",
        "title": "Condylar Fracture",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "13 min read",
        "key_points": [
            "18 percent of mandibular fractures; condyle pulled medially, inferiorly and anteriorly by the lateral pterygoid (TOM p604-605).",
            "Blow on the chin point: bilateral fracture, the parade ground fracture (TOM p604-605).",
            "Unilateral: deviation to the affected side, gagging of ipsilateral molars (TOM p605-606).",
            "Bilateral dislocation gives an anterior open bite (TOM p606).",
            "Fixation: 10 days for unilateral with dislocation, 4 weeks for bilateral (TOM p607)."
        ],
        "clinical_pearl": "Always examine both condyles after a cut on the chin. A lateral blow breaks the opposite condyle, and a central blow may break both (TOM p605; the examination advice is extra).",
        "sections": [
            _sec("1. Likely Exam Questions & Definitions", _BOOK + """
* **Long Essay (15 Marks):** Classify condylar fractures. Describe the etiology, clinical features, radiographic features and management. (TB asks: Enumerate various traumatic disorders of TMJ.)
* **Short Notes (5 Marks each):** (a) Classification of condylar fracture; (b) Parade ground fracture; (c) Importance of muscle pull; (d) Radiographic features of condylar fracture; (e) Management of condylar fracture.
* **Brief Answers (2 Marks each):** (1) Central dislocation; (2) Greenstick fracture; (3) Paresthesia of the lower lip in condylar fracture; (4) Gunning splint; (5) Ecchymosis below the ear.

**Traumatic disorders of the TMJ:** condylar fracture, ankylosis, dislocation, subluxation (hypermobility), internal derangement or disc displacement *(TOM p590)*."""),
            _sec("2. Anatomical Classification", """### Intracapsular *(TOM p604)*
* **Articular surface fracture.**
* **High condylar fracture:** above or through the anatomical neck.
* **Injury to capsule, ligament and meniscus** with the fracture.

### Extracapsular *(TOM p604-605)*
* **High condylar fracture:** from the lowest point of the sigmoid notch obliquely downwards and backwards, below the surgical neck, to the posterior aspect of the upper ramus.
* **Low or subcondylar fracture:** site and direction influenced by the insertion of part of the masseter and the TMJ ligament; follows the line of least resistance.
* **Combined:** the head splits in the anteroposterior or sagittal plane and the split runs through the neck: intra- and extracapsular."""),
            _sec("3. Etiology and Clinical Classification", """### Etiology *(TOM p605)*
* **Indirect violence, fight:** final position depends on direction and degree of violence, point of application, presence of teeth or denture and the extent of occlusion at impact.
* **Parade ground fracture:** a central blow on the chin may fracture both condyles, as when a soldier faints on parade. The thin neck breaks first and **protects the middle cranial fossa**.
* **Teeth in occlusion:** no displacement. Teeth apart: displacement is definite.
* **Lateral force:** fracture of the **opposite** condyle.

### Clinical Classification *(TOM p605)*
| Type | Meaning |
| :--- | :--- |
| **No displacement** | Crack without tearing of periosteum or ligament; normal relations kept |
| **Deviation** | Angulation between condylar neck and ramus |
| **Displacement** | Overlap; the surgical fragment lies lateral to the ramus (as printed) |
| **Comminuted** | With fracture of zygomatic arch and coronoid: road accidents, gunshot wounds |
| **Greenstick** | Children, mild blow; medial and anterior angulation that corrects itself with growth |
| **Dislocation** | Fracture dislocation of the head by muscle pull |"""),
            _sec("4. Importance of Muscle Pull", """### Three Effects *(TOM p605)*
1. **Detachment of disc:** the capsule is strong laterally (temporomandibular ligament) and weak medially. In fracture dislocation, pull of the external pterygoid may detach the disc, particularly if the force is parallel to the slope of the eminence and the head lies in front of it.
2. **Upward dislocation:** with the mouth closed, the external pterygoid is ineffective on the fractured side; masseter and internal pterygoid lift the ramus, so its fractured end moves back on the uninjured disc.
3. **Rotation on the unaffected side** about a vertical axis: the mandible **deviates to the injured side**, more on opening, because only the opposite external pterygoid works."""),
            _sec("5. Clinical Features", """### General *(TOM p605)*
**18 percent** of mandibular fractures. Unilateral more common than bilateral. Dislocation is more often seen when bilateral. Most are associated with a fracture of the opposite side of the mandibular body. **Complications:** arthrosis, arthritis, ankylosis, open bite.

### Unilateral *(TOM p605-606)*
* Pain on the affected side, worse on movement; teeth do not meet normally; jaw cannot be brought forward.
* **Lower lip paresthesia:** blood tracks along the skull base and presses on the mandibular nerve at the **foramen ovale**.
* Small localized swelling, tenderness, occasional crepitus, deviation to the affected side.
* **Bleeding from the ear:** laceration of the anterior wall of the external auditory meatus.
* **Ecchymosis** below the external auditory meatus.
* Painful limitation of lateral excursion to the normal side.
* **Gagging** of the ipsilateral molars.

### Bilateral *(TOM p606)*
All of the above; more gagging on the molars; more restricted movement; mandible displaced **forwards** (as printed).

### Fracture Dislocation *(TOM p606)*
* Condyle absent from the fossa.
* **Unilateral:** once edema subsides, a characteristic **hollow** over the condylar region.
* **Bilateral:** anterior open bite.
* **Central dislocation:** rare and severe; condyle forced through the floor of the fossa into the cranial cavity."""),
            _sec("6. Radiographic Features", """### Signs *(TOM p606-607)*
* **Views:** displaced fractures on AP and lateral projections; non-displaced on the **AP view**.
* **Apparent widening** of the condyle: the lateral pterygoid rotates the transverse axis, medial end moving anteriorly.
* **Complete fracture dislocation:** head inclined medially at about **45 degrees** to the vertical axis of the ramus.
* **Anterior displacement at 90 degrees:** only the articular surface is seen, as a **narrow radiopaque bar in the infratemporal fossa**.
* Condyle split, or rarely the whole articular part crushed and flattened.
* **Fracture line:** transverse but usually oblique, from the base of the mandibular notch downwards. On the lateral view there may be no line, but a **sudden step** in the posterior margin of the ramus; fragments may overlap the ramus.
* Articular surface usually rotated inwards in fracture dislocation.
* **CT:** relation of condyle to fossa and fine bony alterations."""),
            _sec("7. Management", """### Treatment by Type *(TOM p607)*
| Fracture | Treatment |
| :--- | :--- |
| **Crack, no displacement** | No fixation; observe; avoid heavy masticatory forces |
| **Slight displacement** | Reduction and immobilization for **4 weeks** |
| **Unilateral with dislocation** | Immobilize in normal occlusion for **10 days**, then release and encourage movement |
| **Bilateral with dislocation** | Arch bar, reduction by traction in the incisor area, immobilize for **4 weeks** |
| **Edentulous** | Gunning splints |

* **Early movement** prevents fibrous ankylosis. Other aims: relief of acute symptoms, proper anatomic relation, intermaxillary fixation for occlusion, early mobilization to reduce scarring."""),
            _sec("8. Viva Pearls & Must-Draw", """* **Center blow breaks both, side blow breaks the other** *(TOM p605)*.
* **Ten days for one, four weeks for two** *(TOM p607)*.

**Must-draw:** Lines of high and low condylar fracture, and medial tilt of the head by the lateral pterygoid. """ + _VIEW),
        ],
        "comparisons": [
            _cmp("Unilateral versus Bilateral Condylar Fracture (TOM p605-607)", "Feature|Unilateral|Bilateral",
                 "Cause|Lateral blow, opposite side|Central blow on the chin",
                 "Deviation|To the affected side|None stated; forward displacement as printed",
                 "Bite|Ipsilateral molar gagging|Gagging on both sides; open bite if dislocated",
                 "Fixation with dislocation|10 days|4 weeks"),
        ],
        "must_draw": "Lateral ramus with fracture lines (intracapsular, high, subcondylar) and AP view with the head tilted medially at 45 degrees.",
        "viva_questions": _vq(
            "Which muscle displaces the fractured condyle?|The lateral pterygoid, medially, inferiorly and anteriorly [TOM p604]",
            "Usual cause of bilateral condylar fracture?|A blow on the point of the chin [TOM p604]",
            "What is a parade ground fracture?|Bilateral condylar fracture from falling on the chin, as when a soldier faints on parade [TOM p605]",
            "Why does the thin condylar neck help the patient?|It fractures first and protects the middle cranial fossa [TOM p605]",
            "Where does a lateral blow break the condyle?|On the opposite side [TOM p605]",
            "Which fracture is seen in children?|Greenstick fracture [TOM p605]",
            "Where does the capsule tear more easily?|Medially, where it is weak [TOM p605]",
            "What share of mandibular fractures are condylar?|18 percent [TOM p605]",
            "Why may the lower lip be numb?|Blood tracks to the foramen ovale and presses on the mandibular nerve [TOM p605]",
            "Why does the ear bleed?|The anterior wall of the external auditory meatus is lacerated [TOM p605]",
            "To which side does the mandible deviate?|The affected side [TOM p605]",
            "What is seen over the joint when edema subsides after dislocation?|A characteristic hollow [TOM p606]",
            "What is central dislocation?|The condyle is forced into the cranial cavity through the floor of the fossa [TOM p606]",
            "Best view for a non-displaced fracture?|AP view [TOM p606]",
            "Why does the fractured condyle look wider?|The lateral pterygoid rotates its transverse axis [TOM p606]",
            "Angle of the head in complete fracture dislocation?|About 45 degrees to the vertical axis of the ramus [TOM p606]",
            "Immobilization for bilateral fracture with dislocation?|4 weeks [TOM p607]",
            "Which splint is used in edentulous patients?|Gunning splint [TOM p607]"
        )
    },
    {
        "id": "om_m22_ankylosis",
        "title": "Ankylosis of the TMJ",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "13 min read",
        "key_points": [
            "Types: true or false, bony or fibrous, partial or complete, unilateral or bilateral (TOM p607).",
            "Usually between 1 and 10 years; trauma and infection lead (TOM p607).",
            "Unilateral: face deviates to the affected side, which looks full; the normal side is flat (TOM p608).",
            "Bilateral: bird face, class II, protrusive incisors, open bite (TOM p608).",
            "Film: joint space obliterated, prominent antegonial notch (TOM p609)."
        ],
        "clinical_pearl": "Try gentle forced opening: pain suggests fibrous ankylosis, no pain suggests bony ankylosis (TOM p608).",
        "sections": [
            _sec("1. Likely Exam Questions & Definitions", _BOOK + """
* **Long Essay (15 Marks):** TB: Enumerate various traumatic disorders of TMJ. Write in detail about types, etiology, clinical features, radiological features and management of ankylosis of TMJ.
* **Short Notes (5 Marks each):** (a) True versus false ankylosis; (b) Bird face appearance; (c) Radiographic features of bony ankylosis; (d) Gap arthroplasty; (e) Etiology of ankylosis.
* **Brief Answers (2 Marks each):** (1) Brisement force; (2) Hysterical trismus; (3) Antegonial notch; (4) Fibrous ankylosis; (5) Congenital ankylosis.

### Say It Word for Word
* **Ankylosis:** "Ankylosis, a Greek word means fusion of body part. It is an abnormal immobility and consolidation of the joint." *(TOM p607)*
* **True (intra-articular):** "It is any condition that produces fibrous or bony adhesion between the articular surfaces of the TMJ." *(TOM p607)*
* **False (extra-articular):** "It is the one which results from pathologic conditions outside the joint, that result in limited mandibular mobility." *(TOM p607)*

**Synonym:** stiff joint."""),
            _sec("2. Types", """### Types *(TOM p607)*
| Basis | Types |
| :--- | :--- |
| **Site** | True (intra-articular); false (extra-articular) |
| **Tissue** | **Bony** (true): bone between the surfaces. **Fibrous** (false): the medium is fibrous |
| **Extent** | **Partial:** incomplete union. **Complete:** complete union |

The bracketed words "true" and "false" beside bony and fibrous are as printed; the definition of true ankylosis covers both fibrous and bony adhesion."""),
            _sec("3. Etiology", """### False Ankylosis *(TOM p607)*
* **Myogenic:** fibrosis from chronic infection of the elevator muscles; myositis ossificans.
* **Neurogenic:** epilepsy, brain tumor, bulbar paralysis, cerebrovascular accident.
* **Psychogenic:** hysterical trismus; no pain, produced by fright.
* **Bone impingement:** mostly coronoid exostosis or elongation hitting the posterior aspect of the zygoma.
* **Trauma:** fibrous adhesions or cicatricial bands after accident or burns.
* **Neoplastic:** osteochondroma.

### True Ankylosis *(TOM p607)*
* **Congenital:** abnormal intrauterine development, birth injury, congenital syphilis.
* **Trauma:** chin blow forcing the condyle against the fossa, particularly with bleeding in the joint; malunion of condylar fracture; fracture of the malar-zygomatic compound. Hemorrhage inside and outside the capsule during active bone formation, then immobility due to pain or treatment, leads to ankylosis.
* **Inflammatory:** primary inflammation; local spread (otitis media, osteomyelitis); bloodstream infection (septicemia, scarlet fever, gonorrhea); **rheumatoid arthritis, the most common cause of bilateral ankylosis**; gonococcal arthritis; radiation therapy.
* **Others:** loss of tissue with scarring, metastatic malignancy."""),
            _sec("4. Clinical Features", """### General *(TOM p607-608)*
Young age, **1 to 10 years**. Pain and trismus related to the duration; reduced mouth opening; poor hygiene, caries, periodontal problems, malocclusion.

### Unilateral *(TOM p608)*
* More common than bilateral.
* Opening is impossible, or a few millimeters between the incisors.
* Asymmetry: **fullness on the affected side**, flattening on the unaffected side.
* Face deviated to the affected side; chin retracted on that side and slightly past the midline; slight gliding to the affected side.
* **Cross bite.**

### Bilateral *(TOM p608)*
* Symmetrical face with micrognathia: **bird face appearance**.
* No gliding, protrusive or lateral movements.
* Forced opening: no pain in bony, pain in fibrous.
* Atrophy or fibrosis of the masticatory muscles.
* **Congenital:** difficulty in introducing the nipple into the newborn's mouth.
* **Class II**, protrusive incisors and anterior open bite, from years of forcing food through the front teeth; micrognathia."""),
            _sec("5. Radiographic Features", """### Fibrous *(TOM p608)*
* Transverse or oblique irregular **dark line** crossing dense bone; makes fibrous ankylosis more likely.
* Ramus vertical, angle reduced, body short.
* Condyle normal, or a shapeless mass attached to the skull base above and the neck below.

### Bony *(TOM p609-610)*
* **Joint space** completely or partially obliterated by dense sclerotic bone; a large mass may hide the condyle.
* **Prominent antegonial notch** on the affected side, with inferior arching of the body (isotonic contraction of the depressors).
* Bone around the neck continuous with the skull base; the condyle may be destroyed so that the sigmoid notch nears the skull base. Neck looks short. No translation on opening.
* **Dark linear shadow** in the middle of the new bone: cartilage and meniscus.
* **Coronoid** elongated, narrow and slender, with a deepened notch.
* **CT** shows the extent."""),
            _sec("6. Diagnosis and Management", """### Diagnosis *(TOM p610)*
Bird face or anterior open bite (bilateral); deviation and midline shift (unilateral). No joint space with a prominent antegonial notch. Laboratory: atrophic or destructive cartilage with **loss of meniscus**.

### Management *(TOM p610)*
1. **Brisement force:** forceful opening of the jaws under general anesthesia.
2. **Condylectomy:** excision of the condyle.
3. **Gap arthroplasty:** in the mandibular neck; two parallel lines cut from the depth of the sigmoid notch, downwards at **45 degrees**, to the posterior border of the ascending ramus."""),
            _sec("7. Viva Pearls & Must-Draw", """* **Full side is the sick side** *(TOM p608)*.
* **Fibrous hurts, bony does not** *(TOM p608)*.

**Must-draw:** Fused condyle with obliterated space, long coronoid and antegonial notch; the two cuts of gap arthroplasty. """ + _VIEW),
        ],
        "comparisons": [
            _cmp("Unilateral versus Bilateral Ankylosis (TOM p608)", "Feature|Unilateral|Bilateral",
                 "Face|Asymmetric, full on the affected side|Symmetrical, bird face",
                 "Chin|Shifted to the affected side|Retruded, micrognathia",
                 "Bite|Cross bite|Class II, anterior open bite",
                 "Gliding|Slight, to the affected side|None"),
            _cmp("Fibrous versus Bony Ankylosis (TOM p608-610)", "Feature|Fibrous|Bony",
                 "Forced opening|Painful|Painless",
                 "Film|Dark line across dense bone; space reduced|Space obliterated by sclerotic bone",
                 "Condyle|Normal or shapeless mass|Fused to the skull base"),
        ],
        "must_draw": "Lateral mandible with bony mass at the joint, elongated coronoid, prominent antegonial notch and 45 degree gap arthroplasty cuts.",
        "viva_questions": _vq(
            "What does ankylosis mean?|A Greek word for fusion of a body part [TOM p607]",
            "Define true ankylosis.|Any condition that produces fibrous or bony adhesion between the articular surfaces [TOM p607]",
            "Define false ankylosis.|Limited mobility from pathologic conditions outside the joint [TOM p607]",
            "What is hysterical trismus?|Psychogenic inability to open the jaw without pain, due to fright [TOM p607]",
            "Most common cause of bilateral ankylosis?|Rheumatoid arthritis [TOM p607]",
            "Which congenital infection can cause ankylosis?|Congenital syphilis [TOM p607]",
            "Usual age?|1 to 10 years [TOM p607]",
            "Which side of the face looks full in unilateral ankylosis?|The affected side [TOM p608]",
            "To which side is the chin deviated?|The affected side [TOM p608]",
            "What is the bird face appearance?|Symmetrical micrognathia of bilateral ankylosis [TOM p608]",
            "How does forced opening separate the types?|Painful in fibrous, painless in bony [TOM p608]",
            "What problem does a newborn with ankylosis have?|The nipple is difficult to introduce into the mouth [TOM p608]",
            "Which notch is prominent?|The antegonial notch on the affected side [TOM p609]",
            "What does the dark line in the new bone represent?|Cartilage and meniscus [TOM p610]",
            "How does the coronoid look?|Elongated, narrow and slender [TOM p610]",
            "What is brisement force?|Forceful opening of the jaws under general anesthesia [TOM p610]",
            "At what angle are the cuts of gap arthroplasty carried?|45 degrees downwards to the posterior border of the ramus [TOM p610]",
            "Which imaging shows the extent of ankylosis?|Computed tomography [TOM p610]"
        )
    },
    {
        "id": "om_m22_dislocation",
        "title": "Dislocation of the TMJ",
        "badge": "Short Essay Model",
        "category": _CAT,
        "reading_time": "9 min read",
        "key_points": [
            "Condyle leaves the fossa but stays within the capsule; almost always anterior (TOM p611).",
            "Causes: yawning, mouth gag under GA, epilepsy, phenothiazines (TOM p611).",
            "Unilateral: chin deviates to the normal side (TOM p611).",
            "Reduce by pressing down on the molars, lifting the chin, then back and up (TOM p611).",
            "Local anesthetic into one joint can reduce both sides in about a minute (TOM p611)."
        ],
        "clinical_pearl": "Fracture deviates the chin to the injured side, dislocation to the normal side (TOM p605, p611).",
        "sections": [
            _sec("1. Likely Exam Questions & Definitions", _BOOK + """
* **Long Essay (15 Marks):** Classify dislocation of the TMJ. Describe etiology, features and management.
* **Short Notes (5 Marks each):** (a) TB: Dislocation of TMJ; (b) Reduction of TMJ dislocation; (c) Central dislocation; (d) Posterior dislocation; (e) Causes of anterior dislocation.
* **Brief Answers (2 Marks each):** (1) Spontaneous dislocation; (2) Phenothiazine and the jaw; (3) Principle of reduction by local anesthesia; (4) Laterognathism; (5) Immobilization after reduction.

### Say It Word for Word
* **Dislocation:** "It results when condyle is forcefully displaced anteriorly (by failure of muscular co-ordination) out of the articular fossa but remains within the capsule of joint." *(TOM p611)*"""),
            _sec("2. Classification and Etiology", """### Classification *(TOM p611)*
* **Anterior:** more common than the others.
* **Posterior:** rare; severe injury at the point of the chin or inferior border of the body.
* **Central:** same cause as posterior.
* **Medial or lateral:** injury to the neck of the condyle with fracture; very rare.

### Etiology *(TOM p611)*
* **Extrinsic:** under GA after extraction or use of a mouth gag with muscle relaxant.
* **Intrinsic (spontaneous dislocation):** excessive opening while eating, yawning, occasionally singing.
* **Occlusal disharmony** with muscle spasm: recurrent dislocation.
* **Phenothiazines:** spontaneous dislocation or facial muscle spasm.
* **Others:** epileptic seizure, too large a bite of an apple, rarely sneezing."""),
            _sec("3. Clinical Features", """### By Type *(TOM p611)*
**Anterior** (unilateral or bilateral)
* Acute: history of injury, gagging of molars, anterior open bite.
* Great difficulty in swallowing; saliva drools over the chin. Pain in the temporal fossa; a **depression** where the condyle normally lies.
* Mandible postured forward, movement extremely limited; condyle locked in front of the eminence by muscle spasm.
* **Unilateral:** teeth gagged posteriorly on that side; chin deviates to the **normal** side.

**Central**
* Head forced through the floor of the fossa into the middle cranial fossa; articular surface damaged, neck may fracture.
* Cerebral contusion, facial nerve paralysis, deafness, bleeding from the ear.

**Posterior**
* Condyle penetrates the **tympanic plate** after an upward and backward thrust on the chin.
* Commoner in the elderly: larger gonial angle allows more posterior displacement.
* Tenderness, limited opening, anterior open bite, laterognathism."""),
            _sec("4. Radiographic Features", """### By Type *(TOM p611)*
* **Anterior:** difficult to detect, since normal anterior movement varies widely. Condyle is locked in front of the disc, high on the anterior surface of the eminence, well up in the infratemporal fossa, and **stays there when the mouth closes**.
* **Central:** neck of the condyle too high in relation to the fossa.
* **Posterior:** anterior part of the fossa empty; condyle too far back, partly covered by the radiolucent external auditory canal; neck may look short. Damage to the tympanic plate may be seen after reduction.

**Diagnosis:** anterior open bite with molar gagging; empty fossa."""),
            _sec("5. Management", """### Reduction *(TOM p611)*
1. **Manipulation without anesthesia (sedation given):** patient seated, operator in front. Gloved thumbs press **down** on the buccal shelf near the lower molars, fingers **elevate the chin**, and the whole mandible is pushed **posteriorly and then upwards**.
2. **Local anesthesia:** spasm is kept up by painful stimuli from the capsule. Inject lignocaine hydrochloride into the joint; spontaneous reduction in about **one minute**. One side is enough even in bilateral dislocation, because the neural reflex is eliminated on both sides.
3. **General anesthesia with muscle relaxant:** if the above fail or the patient is very apprehensive. Immobilize for **10 to 14 days** for inflammation and edema to subside."""),
            _sec("6. Viva Pearls & Must-Draw", """* **Down, back, up** *(TOM p611)*.
* **Chin points away from the dislocated side** *(TOM p611)*.

**Must-draw:** Condyle in front of the eminence with arrows for the reduction. """ + _VIEW),
        ],
        "comparisons": [
            _cmp("Three Dislocations (TOM p611)", "Feature|Anterior|Central|Posterior",
                 "Condyle|In front of the eminence|In the middle cranial fossa|In the tympanic plate",
                 "Cause|Wide opening|Severe chin blow|Upward and backward thrust",
                 "Clue|Drooling, open bite|Neurological signs|Limited opening, elderly",
                 "Film|High in the infratemporal fossa|Neck too high|Front of fossa empty"),
            _cmp("Dislocation versus Subluxation (TOM p611-612)", "Feature|Dislocation|Subluxation",
                 "Reduction|Needs help|Self-reducing",
                 "Mouth|Locked open|Closes with a jump"),
        ],
        "must_draw": "Lateral TMJ with the condyle locked in front of the eminence; thumbs on molars with arrows down, back and up.",
        "viva_questions": _vq(
            "Does the condyle leave the capsule in dislocation?|No, it remains within the capsule [TOM p611]",
            "Commonest direction of dislocation?|Anterior [TOM p611]",
            "What is spontaneous dislocation?|Dislocation from excessive opening while eating, yawning or singing [TOM p611]",
            "Which drug group can cause dislocation?|Phenothiazines [TOM p611]",
            "To which side does the chin deviate in unilateral dislocation?|The normal side [TOM p611]",
            "Why does saliva drool?|The patient has great difficulty in swallowing [TOM p611]",
            "What holds the condyle out of the fossa?|Muscular spasm [TOM p611]",
            "Neurological signs of central dislocation?|Cerebral contusion, facial paralysis, deafness and ear bleeding [TOM p611]",
            "Why is posterior dislocation commoner in the elderly?|Their gonial angle is increased [TOM p611]",
            "Which plate is penetrated in posterior dislocation?|The tympanic plate of the temporal bone [TOM p611]",
            "Where are the thumbs placed for reduction?|On the buccal shelf near the lower molars [TOM p611]",
            "Direction of push in reduction?|Down, then posteriorly and then upwards [TOM p611]",
            "How does local anesthesia reduce the joint?|It removes the painful stimuli from the capsule that maintain spasm [TOM p611]",
            "Is bilateral injection needed in bilateral dislocation?|No, unilateral injection is adequate [TOM p611]",
            "Immobilization after reduction under GA?|10 to 14 days [TOM p611]"
        )
    },
    {
        "id": "om_m22_subluxation",
        "title": "Subluxation (Hypermobility) of the TMJ",
        "badge": "Short Notes Model",
        "category": _CAT,
        "reading_time": "6 min read",
        "key_points": [
            "Self-reducing incomplete dislocation from a stretched capsule (TOM p612).",
            "Cracking noise, temporary locking, jumping motion on closing (TOM p612).",
            "Pain in the last few millimeters of opening (TOM p612).",
            "Sclerosing agent: 5 percent sodium psylliate or 5 percent intracaine in oil (TOM p612).",
            "Injection repeated every 2 to 3 weeks until fibrosis (TOM p612)."
        ],
        "clinical_pearl": "Long dental appointments with the mouth wide open can start this problem. Give a bite block and breaks (TOM p612 for the cause; the advice is extra).",
        "sections": [
            _sec("1. Likely Exam Questions & Definitions", _BOOK + """
* **Short Notes (5 Marks each):** (a) TB: Subluxation; (b) Sclerosing therapy for the TMJ; (c) Causes of hypermobility; (d) Subluxation versus dislocation.
* **Brief Answers (2 Marks each):** (1) Sodium psylliate; (2) Radiographic sign of subluxation; (3) Capsule tightening surgery; (4) Jumping motion.

### Say It Word for Word
* **Subluxation:** "It is the unilateral or bilateral positioning of the condyle anterior to the articular eminence, with repositioning to normal accomplished physiologic activity. It is self-reducing incomplete dislocation, which generally follows stretching of the capsule and ligaments." *(TOM p612)*"""),
            _sec("2. Etiology", """### Causes *(TOM p612)*
* Long continuous opening in the dental chair, singing, yawning, sleeping on one arm.
* Oral surgery: excessive movement stretches the ligament or ruptures the external pterygoid attachment to the meniscus.
* Chronic degenerative change of osteoarthritis.
* An underlying psychiatric problem shown up by minor trauma.
* **Phenothiazine derivatives:** hypersensitivity; returns to normal after antihistaminic therapy."""),
            _sec("3. Features and Radiograph", """### Clinical Features *(TOM p612)*
* **Symptoms:** cracking noise, temporary locking of the condyle, immobilization of the jaw, weakness of the joint while yawning, pain in the **last few millimeters** of opening.
* **Signs:** condyle locks on wide opening and returns with a **jumping motion** and a sound as it passes over the eminence. Click on opening and sliding of the condyle on palpation.

### Radiograph *(TOM p612)*
**Excessive excursion** of the condyle from rest to wide open."""),
            _sec("4. Management", """### Conservative *(TOM p612)*
* **Aim:** shrink the capsule by fibrosis with a **sclerosing agent**, limiting excursion without harm to motion or cartilage.
* **Solution:** **5 percent sodium psylliate** or **5 percent intracaine in oil base**. A mixture of equal parts of 0.5 percent eucupine in oil and 5 percent aqueous sodium psylliate has an additional effect.
* Repeat every **2 to 3 weeks** until fibrosis occurs.

### Surgical *(TOM p612)*
* Insertion of a bone graft (as printed).
* **Capsule tightening:** vertical incision on the outer side of the capsule; edges overlapped and sutured to tighten it anteroposteriorly. After **7 days** of intermaxillary fixation, clicking and subluxation are relieved.
* Shortening of the **temporalis tendon**."""),
            _sec("5. Viva Pearls & Must-Draw", """* **Goes out alone, comes back alone** *(TOM p612)*.

**Must-draw:** Condyle positions at rest, normal open and subluxated open, past the eminence. """ + _VIEW),
        ],
        "comparisons": [
            _cmp("Subluxation versus Dislocation (TOM p611-612)", "Feature|Subluxation|Dislocation",
                 "Return|By physiologic activity|By manipulation, LA or GA",
                 "Sound|Crack and click|Not stressed",
                 "Treatment|Sclerosing agent, capsule tightening|Reduction, 10 to 14 days immobilization after GA"),
        ],
        "must_draw": "Three condyle positions over the eminence with an arrow back to the fossa.",
        "viva_questions": _vq(
            "Define subluxation simply.|Self-reducing incomplete dislocation with the condyle anterior to the eminence [TOM p612]",
            "What is stretched in subluxation?|The capsule and ligaments [TOM p612]",
            "Name a dental cause.|Long continuous mouth opening in the dental chair [TOM p612]",
            "When is the pain felt?|In the last few millimeters of opening [TOM p612]",
            "How does the condyle return?|With a jumping motion and a sound [TOM p612]",
            "Radiographic sign?|Excessive excursion of the condyle on wide opening [TOM p612]",
            "Which sclerosing solutions are used?|5 percent sodium psylliate or 5 percent intracaine in oil [TOM p612]",
            "How do sclerosing agents work?|They cause fibrosis and shrinkage of the capsule [TOM p612]",
            "How often is the injection repeated?|Every 2 to 3 weeks until fibrosis occurs [TOM p612]",
            "How is the capsule tightened by surgery?|Vertical incision, overlap of the edges and suturing [TOM p612]",
            "Fixation after capsule surgery?|7 days of intermaxillary fixation [TOM p612]",
            "Which tendon can be shortened?|The temporalis tendon [TOM p612]"
        )
    },
    {
        "id": "om_m22_internal_derangement",
        "title": "Internal Derangement (Disc Displacement) and Adhesions",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "13 min read",
        "key_points": [
            "Disc is usually displaced anteromedially (TOM p612).",
            "Types: with reduction, without reduction, posterior, intermittent locking, perforation (TOM p612).",
            "Reciprocal click: one on opening, a second just before closing (TOM p613).",
            "Closed lock: disc stays in front, limited opening, no reduction (TOM p614).",
            "MRI shows the posterior band in front of the condyle (TOM p614)."
        ],
        "clinical_pearl": "A click that disappears while opening gets smaller is not a cure. The disc has stopped reducing: closed lock (TOM p613-614).",
        "sections": [
            _sec("1. Likely Exam Questions & Definitions", _BOOK + """
* **Long Essay (15 Marks):** Define and classify internal derangement of the TMJ. Describe pathogenesis, clinical features, imaging and management.
* **Short Notes (5 Marks each):** (a) TB: Internal derangement; (b) Reciprocal click; (c) Closed lock; (d) Posterior disc displacement; (e) Bite plane appliance; (f) Adhesions.
* **Brief Answers (2 Marks each):** (1) Retrodiscitis; (2) Functional displacement; (3) Menisectomy; (4) Disc dislocation; (5) MRI sign of anterior displacement.

### Say It Word for Word
* **Internal derangement:** "It can be defined as a malrelationship of the meniscus to the condylar head and articular eminence, where an alteration of its attachment allows the meniscus to assume an abnormal position." *(TOM p612)*
* **Reciprocal click:** "just prior to the closed positions, a second click is heard. This stage of derangement is called as the reciprocal click." *(TOM p613)*
* **Adhesion:** "This sticking of articular surfaces has been called as adhesion." *(TOM p615)*"""),
            _sec("2. Classification and Etiology", """### Classification *(TOM p612)*
1. **Anterior displacement with reduction:** condyle snaps under the posterior edge of the disc on opening (click) and may snap again on closing (second click).
2. **Anterior displacement without reduction.**
3. **Posterior displacement:** condyle slips over the anterior rim of the disc during opening.
4. **Displacement with intermittent locking.**
5. **Displacement with perforation.**

### Etiology *(TOM p612-613)*
* Mostly **microtrauma** from bruxism or clenching.
* Articular surface remodeling with disc deformation and displacement: jamming of the disc.
* **Very steep articular eminence.**
* Altered disc shape and elongated discal ligaments.
* Trauma from malocclusion with spasm of the lateral pterygoid."""),
            _sec("3. Pathogenesis", """### Step by Step *(TOM p613)*
1. **Early changes:** raised lateral pterygoid tone pulls the meniscus anteromedially; a click or pop on early opening as the head reseats in the thin center. Correctable by relieving spasm.
2. **Freely moving disc:** discal ligaments are not elastic; once elongated they stay long.
3. **Altered function:** posterior border thins, retrodiscal lamina and lateral discal ligament elongate; abnormal translation between disc and condyle.
4. **Functional displacement:** at rest the head sits on the posterior border of the disc; tightness, and arthralgia on biting.
5. **First click:** on opening the disc suddenly moves back and the condyle meets the intermediate zone.
6. **Reciprocal click:** retrodiscal lamina elongates; second click just before closing.
7. **Dislocation with reduction:** patient feels a lock, moves the jaw away from the painful side, and it frees with a pop; full opening follows.
8. **Dislocation without reduction:** bilaminar zone loses elasticity; meniscus is distorted, hypertrophied and blocks translation.
9. **Perforation:** head presses on retrodiscal tissue (**retrodiscitis**), which thins and perforates; bone-to-bone contact ends in osteoarthritis.

**Disc dislocation:** with a thin posterior border and long ligaments, the disc slips fully forward through the discal space, with loss of contact between the articular surfaces of condyle and disc."""),
            _sec("4. Clinical Features", """### By Type *(TOM p613-614)*
| Type | Symptoms | Signs |
| :--- | :--- | :--- |
| **Anterior with reduction** | Pain when the condyle rests on retrodiscal tissue | Tender joint, reciprocal click; jaw deviates to the side of the click until it occurs, then returns to the midline |
| **Anterior without reduction (closed lock)** | Joint pain, limited opening, previous clicking with intermittent locking, feeling of something in the joint | Tenderness; deviation to the affected side; terminal stretching increases pain; lateral movement limited |
| **With perforation** | Pain, clicking with intermittent locking and closed lock, limited opening | Crepitus, grinding noise, tenderness |
| **Posterior** | Sudden inability to bring teeth into maximal occlusion; pain on trying | Mandible displaced forward on the affected side; lateral movement to the affected side restricted; **no restriction of opening** |"""),
            _sec("5. Imaging and Management", """### Imaging *(TOM p614)*
* **Plain films:** not diagnostic, except in perforation (degenerative changes).
* **Arthrogram:** useful.
* **MRI:** closed mouth sagittal image shows the posterior band of the disc in front of the superior part of the condyle; bone marrow edema in some.

### Management *(TOM p614-615)*
1. **Bite plane appliance** (maxillary or mandibular): keeps the mouth slightly open and the mandible forward so the disc stays reduced. Adjust **monthly** until the condyle returns to the hinge position; stabilize for **two months** with splints.
2. **Occlusal adjustment, restorative treatment, orthodontics**, or all three.
3. **Surgery** for chronic cases that fail non-surgical care:
   * **Disc repositioning:** tissue removed from the posterior attachment; sometimes with high intracapsular condylar reduction or eminence recontouring.
   * **Menisectomy** with interposition material when the disc cannot be repaired.
4. **Physiotherapy** after surgery for full range; bite plane for a week, then occlusal adjustment."""),
            _sec("6. Adhesions", """### Features *(TOM p615)*
* Changes in surfaces and synovial fluid disturb the frictionless system. In the superior or inferior space, with or without disc derangement.
* Begins after **prolonged static loading**: patient wakes with limited movement; a **single click** frees it and range returns. The click cannot be repeated without another long static load.
* Best shown by **arthroscopy**."""),
            _sec("7. Viva Pearls & Must-Draw", """* **Click, click, lock, grind** is the natural story *(TOM p613)*.
* **Click that repeats is the disc; click only once on waking is an adhesion** *(TOM p613, p615)*.

**Must-draw:** Four positions of disc and condyle: normal, with reduction (closed and open), without reduction. """ + _VIEW),
        ],
        "comparisons": [
            _cmp("With versus Without Reduction (TOM p612-614)", "Feature|With reduction|Without reduction",
                 "Sound|Reciprocal click|Previous clicking, now lost",
                 "Opening|Full after the click|Limited, closed lock",
                 "Deviation|To the click, then midline|To the affected side",
                 "Disc on opening|Returns|Stays in front"),
            _cmp("Anterior versus Posterior Displacement (TOM p614)", "Feature|Anterior|Posterior",
                 "Main complaint|Click or locked opening|Teeth cannot meet",
                 "Mouth opening|Limited without reduction|Not restricted"),
        ],
        "must_draw": "Sagittal sketches: normal disc, anterior displacement with reduction (closed, click, open), without reduction (disc blocks condyle).",
        "viva_questions": _vq(
            "In which direction is the disc usually displaced?|Anteromedially [TOM p612]",
            "What microtrauma causes most displacement?|Bruxism or clenching [TOM p612]",
            "Which eminence shape raises the risk?|A very steep articular eminence [TOM p613]",
            "Which muscle pulls the disc forward?|The lateral pterygoid [TOM p613]",
            "Why does an elongated discal ligament not recover?|It is not elastic [TOM p613]",
            "What causes the first click?|The condyle suddenly meets the intermediate zone on opening [TOM p613]",
            "When is the second click of the reciprocal pair heard?|Just before the closed position [TOM p613]",
            "What is closed lock?|Anterior disc displacement without reduction [TOM p614]",
            "What is retrodiscitis?|Inflammation of the retrodiscal tissue from pressure of the condylar head [TOM p613]",
            "What does perforation lead to?|Bone-to-bone contact and osteoarthritis [TOM p613]",
            "Is opening limited in posterior displacement?|No [TOM p614]",
            "What is the complaint in posterior displacement?|Sudden inability to bring the teeth into maximal occlusion [TOM p614]",
            "Are plain films diagnostic?|No, except in perforation of the disc [TOM p614]",
            "MRI sign of anterior displacement?|Posterior band of the disc in front of the superior part of the condyle, mouth closed [TOM p614]",
            "How often is the bite plane adjusted?|Monthly [TOM p615]",
            "When is menisectomy done?|When the disc cannot be repaired [TOM p615]",
            "How is an adhesion click different?|It occurs once and cannot be repeated without prolonged static loading [TOM p615]",
            "Best test for adhesions?|Arthroscopy [TOM p615]"
        )
    },
    {
        "id": "om_m22_gout_steroid",
        "title": "Gout and Steroid-induced Disorder of the TMJ",
        "badge": "Short Notes Model",
        "category": _CAT,
        "reading_time": "6 min read",
        "key_points": [
            "Monosodium urate crystals with raised blood uric acid (TOM p615).",
            "Excruciating pain, may worsen at night; tophi in ear, nose or eyelid cartilage (TOM p615-616).",
            "Punched out radiolucency on the condyle; calcification in the joint space (TOM p616).",
            "Colchicine 0.5 mg every 2 hours, maximum 6 mg in 24 hours (TOM p616).",
            "Corticosteroids inhibit chondrocytes and induce osteoarthritis-like change (TOM p618)."
        ],
        "clinical_pearl": "Look at the ear: a chalky nodule in its cartilage explains a sudden night attack of joint pain (TOM p616; the linking is extra).",
        "sections": [
            _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Short Notes (5 Marks each):** (a) Gout of the TMJ; (b) Steroid-induced osteoarthritis; (c) Tophi; (d) Radiographic features of gout.
* **Brief Answers (2 Marks each):** (1) Colchicine dose; (2) Microtophi; (3) Predisposing factors for gout; (4) Diet in gout; (5) Triamcinolone and parathormone.

### Say It Word for Word
* **Gout:** "It is a chronic metabolic disorder characterized by acute exacerbations of joint pain and swelling associated with an elevated blood uric acid and deposition of crystals of monosodium urate." *(TOM p615)*"""),
            _sec("2. Gout: Features", """### Predisposing *(TOM p615)*
Thiazide diuretics, operations, trauma, alcohol, rapid weight loss.

### Clinical Features *(TOM p615-616)*
* Middle age, equal sex distribution (as printed), hereditary tendency.
* Metacarpophalangeal joints first (as printed); later foot, ankles, hand, wrist, elbow.
* Excruciating pain, may worsen at night; anorexia, fever, malaise.
* Joint returns to normal after a few days, with **desquamation** of the overlying skin.
* **Chronic:** pain and stiffness persist, irregular swelling; **tophi** in cartilage of ear, nose or eyelids; white streaks along the palmar creases in half the cases.
* **TMJ:** sudden excruciating pain, rapid swelling, tenderness, limited movement, deviation to the affected side on opening."""),
            _sec("3. Gout: Radiology, Laboratory and Management", """### Radiographic Features *(TOM p616)*
* **Punched out** areas in the carpal bones; punched out radiolucency on the condylar cartilage.
* Severe destruction of cartilage in some areas.
* **Calcification** in the joint space, subtle or massive.

### Laboratory *(TOM p616)*
White chalky deposits on cartilage, synovium and adjacent tissue; fragmented cartilage; uric acid crystals; later **microtophi** with a granulomatous foreign body reaction.

### Management *(TOM p616)*
* **Diet** low in uric acid and fat (sweetbread, meat extract, peas, beans are listed).
* **Uricosuric agents** (as printed) like **colchicine 0.5 mg every 2 hours, maximum 6 mg in 24 hours**."""),
            _sec("4. Drug-induced Disorder (Steroids)", """### Mechanism *(TOM p618)*
* Corticosteroids induce mandibular osteoarthritis; depends on dosage, potency and duration.
* Impaired connective tissue function: calcified cartilaginous matrix with osteoarthritis-like changes.
* Lesions begin in the midst of the condylar cartilage and spread to the articular cartilage.
* Steroids **inhibit chondrocytes**: less DNA and RNA synthesis, then less protein synthesis.
* **Triamcinolone** increased synthesis and secretion of parahormone in experimental animals, which could cause degeneration."""),
            _sec("5. Viva Pearls & Must-Draw", """* **Punched out bone, chalk in the ear** *(TOM p616)*.
* **0.5 every 2, stop at 6** *(TOM p616)*.

**Must-draw:** Condyle with punched out defect and calcified specks; ear with a tophus. """ + _VIEW),
        ],
        "comparisons": [
            _cmp("Gout versus Steroid-induced Change (TOM p615-618)", "Feature|Gout|Steroid",
                 "Cause|Urate crystals|Inhibited chondrocytes",
                 "Onset|Sudden, excruciating|Depends on dose and duration",
                 "Start|Joint tissue deposits|Middle of the condylar cartilage"),
        ],
        "must_draw": "Punched out condylar defect with joint calcification, and tophus on the ear.",
        "viva_questions": _vq(
            "Which crystals are deposited in gout?|Monosodium urate [TOM p615]",
            "Name three predisposing factors.|Thiazide diuretics, alcohol and rapid weight loss [TOM p615]",
            "When does the pain get worse?|At night [TOM p615]",
            "Where are tophi found?|Cartilage of the ear, nose or eyelids [TOM p616]",
            "What happens to the overlying skin?|It desquamates as the joint returns to normal [TOM p616]",
            "Radiographic sign in the condyle?|Punched out radiolucency [TOM p616]",
            "What is seen in the joint space?|Calcification, subtle or massive [TOM p616]",
            "What are microtophi?|Small urate accumulations with a granulomatous foreign body reaction [TOM p616]",
            "Dose of colchicine?|0.5 mg every 2 hours to a maximum of 6 mg in 24 hours [TOM p616]",
            "How do steroids harm the condyle?|They inhibit DNA, RNA and protein synthesis in chondrocytes [TOM p618]",
            "Where do steroid lesions begin?|In the midst of the condylar cartilage [TOM p618]",
            "What did triamcinolone increase in animals?|Synthesis and secretion of parahormone [TOM p618]"
        )
    },
    {
        "id": "om_m22_tumors",
        "title": "Benign and Malignant Tumors of the TMJ",
        "badge": "Short Notes Model",
        "category": _CAT,
        "reading_time": "6 min read",
        "key_points": [
            "Benign: osteoma and osteochondroma; stiff joint, facial asymmetry (TOM p616).",
            "Benign film: bony mass protruding from the condyle (TOM p616).",
            "Malignant intrinsic: chondrosarcoma, synovial sac sarcoma; extrinsic: parotid neoplasm (TOM p616).",
            "Malignant: pain on full opening and diminished hearing (TOM p616).",
            "Malignant film: irregular destruction of the condylar region (TOM p616)."
        ],
        "clinical_pearl": "TMJ pain with falling hearing and an irregular condyle is not a clicking joint. Image it at once (TOM p616; the advice is extra).",
        "sections": [
            _sec("1. Likely Exam Questions", _PRED + """
* **Short Notes (5 Marks each):** (a) Benign tumors of the TMJ; (b) Malignant tumors of the TMJ; (c) Benign versus malignant condylar tumors.
* **Brief Answers (2 Marks each):** (1) Intrinsic malignant tumors; (2) Extrinsic tumors; (3) Radiograph of condylar osteoma; (4) Deviation in condylar tumors."""),
            _sec("2. Benign Tumors", """### Osteoma and Osteochondroma *(TOM p616)*
* **Symptoms:** stiffness of the joint, facial asymmetry.
* **Signs:** deviation "on the affected side" (as printed), disordered occlusion, little movement of the condyle on palpation, restricted movements.
* **Radiograph:** bony mass protruding from the condyle.
* **Management:** surgical excision, then orthodontics to re-establish occlusion."""),
            _sec("3. Malignant Tumors", """### Types *(TOM p616)*
* **Intrinsic:** from bone of the condyle, fossa, capsule or disc: chondrosarcoma, synovial sac sarcoma.
* **Extrinsic:** from outside the joint, e.g. parotid neoplasm.

### Features *(TOM p616)*
* Age **17 months to 68 years**; male to female **1:1**.
* Pain on full opening, **diminished hearing**, swelling that may be huge with asymmetry.
* May be fixed to deep structures; mandible deviates to the **unaffected** side; malocclusion.
* **Radiograph:** irregular destruction of bone in the condylar region.
* **Management:** surgery, chemotherapy, radiotherapy or combination."""),
            _sec("4. Viva Pearls & Must-Draw", """* **Benign builds, malignant melts** *(TOM p616)*.

**Must-draw:** Condyle with a bony outgrowth beside a condyle with ragged destruction. """ + _VIEW),
        ],
        "comparisons": [
            _cmp("Benign versus Malignant TMJ Tumors (TOM p616)", "Feature|Benign|Malignant",
                 "Examples|Osteoma, osteochondroma|Chondrosarcoma, synovial sac sarcoma",
                 "Main complaint|Stiffness|Pain on full opening, hearing loss",
                 "Deviation|Affected side (as printed)|Unaffected side",
                 "Film|Bony mass|Irregular destruction",
                 "Treatment|Excision, orthodontics|Surgery, chemotherapy, radiotherapy"),
        ],
        "must_draw": "Two condyles: smooth bony mass (osteoma) and irregular moth-eaten destruction (chondrosarcoma).",
        "viva_questions": _vq(
            "Two benign tumors of the TMJ?|Osteoma and osteochondroma [TOM p616]",
            "Main symptom of benign tumors?|Stiffness of the joint with facial asymmetry [TOM p616]",
            "Radiograph of a benign condylar tumor?|Bony mass protruding from the condyle [TOM p616]",
            "Treatment of benign tumors?|Surgical excision and orthodontic treatment [TOM p616]",
            "Two intrinsic malignant tumors?|Chondrosarcoma and synovial sac sarcoma [TOM p616]",
            "Example of an extrinsic malignant tumor?|Neoplasm of the parotid gland [TOM p616]",
            "Age range of malignant tumors?|17 months to 68 years [TOM p616]",
            "Sex ratio?|1 to 1 [TOM p616]",
            "Which sense may be affected?|Hearing is diminished [TOM p616]",
            "To which side does the mandible deviate in malignant tumors?|The unaffected side [TOM p616]",
            "Radiograph of a malignant tumor?|Irregular destruction of the condylar region [TOM p616]",
            "Treatment of malignant tumors?|Surgery, chemotherapy, radiotherapy or combination [TOM p616]"
        )
    },
    {
        "id": "om_m22_synovial_chondromatosis",
        "title": "Synovial Chondromatosis",
        "badge": "Short Notes Model",
        "category": _CAT,
        "reading_time": "6 min read",
        "key_points": [
            "Benign chronic progressive metaplasia of the synovium (TOM p617).",
            "Females to males 3:1, 40 to 60 years (TOM p617).",
            "Cartilage foci detach, calcify and lie free in the joint (TOM p617).",
            "Film: radiopaque loose bodies, irregular widened joint space (TOM p617).",
            "Treatment: remove loose bodies with synovectomy (TOM p617)."
        ],
        "clinical_pearl": "Many loose bodies in a wide joint space suggest chondromatosis; one or two chips in a narrow space suggest osteoarthritis (TOM p599, p617; the counting is extra).",
        "sections": [
            _sec("1. Likely Exam Questions & Definitions", _BOOK + """
* **Short Notes (5 Marks each):** (a) TB: Synovial chondromatosis; (b) Pathogenesis of synovial chondromatosis; (c) Loose bodies in the TMJ.
* **Brief Answers (2 Marks each):** (1) Chondrometaplasia; (2) Synovectomy; (3) Histology of synovial chondromatosis; (4) Joint mice versus loose bodies of chondromatosis.

### Say It Word for Word
* **Synovial chondromatosis:** "It is a benign chronic progressive metaplasia that will not resolve spontaneously." "It denotes the condition whereby a cartilaginous focus develops within the synovial membrane of the joint." *(TOM p617)*

**Synonym:** chondrometaplasia. Non-neoplastic, but may resemble a malignant condition histologically."""),
            _sec("2. Pathogenesis", """### Steps *(TOM p617)*
1. **Predisposing:** trauma, malocclusion, occlusal habits, subluxation or tension sites.
2. **Metaplasia** of mesenchymal cell rests under the membrane.
3. **Metastatic foci** (as printed) form.
4. Foci **detach**, become cartilaginous and move freely in the joint cavity.
5. Many **calcify**; they acquire a perichondrium and grow by proliferation of chondrocytes."""),
            _sec("3. Features, Diagnosis and Management", """### Clinical Features *(TOM p617)*
* Females to males **3:1**; greatest at **40 to 60 years**.
* Large joints (knee, elbow, hip, shoulder); also the TMJ.
* Facial pain, limited motion, deviation to the affected side.
* Crepitus, preauricular swelling, enlarged joint with effusion, local tenderness.

### Radiographic Features *(TOM p617)*
* **Loose bodies:** rounded or irregular radiopaque structures.
* Joint space irregular and **widened**; condylar head irregular.

### Laboratory *(TOM p617)*
Hyperchromatic and binucleated chondrocytes.

### Management *(TOM p617)*
Removal of loose bodies; total synovectomy prevents recurrence. Removal of metaplastic foci with synovectomy is preferred."""),
            _sec("4. Viva Pearls & Must-Draw", """* **Pearls in a bag:** calcified balls inside the synovium *(TOM p617)*.

**Must-draw:** Widened joint space with many round radiopaque bodies around the condyle. """ + _VIEW),
        ],
        "comparisons": [
            _cmp("Synovial Chondromatosis versus Osteoarthritis (TOM p599, p617)", "Feature|Chondromatosis|Osteoarthritis",
                 "Origin of bodies|Metaplasia of the synovium|Broken osteophytes (joint mice)",
                 "Joint space|Widened, irregular|Narrowed",
                 "Swelling|Preauricular, effusion|Swollen, warm joint"),
        ],
        "must_draw": "Joint with widened space and multiple calcified loose bodies; arrow from synovium to loose body.",
        "viva_questions": _vq(
            "Another name for synovial chondromatosis?|Chondrometaplasia [TOM p617]",
            "Is it a neoplasm?|No, it is benign metaplasia [TOM p617]",
            "Does it resolve by itself?|No [TOM p617]",
            "Sex ratio?|Females to males 3 to 1 [TOM p617]",
            "Greatest incidence by age?|40 to 60 years [TOM p617]",
            "Which joints are usually affected?|Large joints like knee, elbow, hip and shoulder [TOM p617]",
            "Which cells undergo metaplasia?|Mesenchymal cell rests in the connective tissue of the membrane [TOM p617]",
            "How do detached bodies keep growing?|They acquire a perichondrium and chondrocytes proliferate [TOM p617]",
            "Main radiographic sign?|Radiopaque loose bodies in the joint [TOM p617]",
            "Is the joint space narrow or wide?|Widened and irregular [TOM p617]",
            "Histology?|Hyperchromatic and binucleated chondrocytes [TOM p617]",
            "Preferred treatment?|Removal of metaplastic foci with synovectomy [TOM p617]"
        )
    },
    {
        "id": "om_m22_mpds_features",
        "title": "Myofascial Pain Dysfunction Syndrome: Etiology, Pathogenesis, Features and Laskin's Criteria",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "13 min read",
        "key_points": [
            "Starts as spasm of one or more masticatory muscles (TOM p618).",
            "Spasm arises from overextension, overcontraction or fatigue (TOM p618).",
            "Trigger zones: lactic acid, low pH, histamine, bradykinin, serotonin (TOM p618).",
            "Laskin: unilateral pain, muscle tenderness, clicking, limited function; plus two negative signs (TOM p619).",
            "Biting on a separator relieves lateral pterygoid pain, not elevator pain (TOM p618)."
        ],
        "clinical_pearl": "Press on the joint through the ear canal. If it is not tender and the film is normal while the muscles hurt, Laskin's criteria point to MPDS (TOM p619).",
        "sections": [
            _sec("1. Likely Exam Questions & Definitions", _BOOK + """
* **Long Essay (15 Marks):** TB: Classify TMJ disorders. Write in detail about etiology, pathogenesis, classification, clinical features, Laskin's diagnostics criteria and management for MPDS.
* **Short Notes (5 Marks each):** (a) Laskin's criteria; (b) Psychophysiologic theory; (c) Trigger zones; (d) Referred pain of masticatory muscles; (e) Tooth muscle theory.
* **Brief Answers (2 Marks each):** (1) Four cardinal signs of MPDS; (2) Negative characteristics; (3) Separator test; (4) Tinnitus in MPDS; (5) Pain referral of the masseter.

### Say It Word for Word
* **MPDS:** "When muscle spasm develops, dysfunction as well as pain occurs and the condition usually is designated as MPDS. It is initiated as spasm of one or more masticatory muscle." *(TOM p618)*
* **Trigger zone:** "it is a hypersensitive area from which impulse bombards the CNS and gives rise to referred pain." *(TOM p618)*"""),
            _sec("2. Etiology", """### Causes and Theories *(TOM p618)*
* **Abnormal occlusion:** painful contacts change the path of closure; muscle strain and abnormal pressure on the TMJ.
* **Tooth muscle theory:** interferences alter proprioceptive feedback; incoordination and spasm.
* **Prosthetic:** interceptive contacts from faulty dentures, over closure, bilateral loss of molars, increased vertical dimension; altered myotactic stretch reflex.
* **Orthodontic:** malocclusion.
* **Emotional:** oral habits cause structural damage or persistent pain; autonomic dysfunction from anxiety eventually changes end organs.
* **Psychophysiologic theory:** masticatory muscle spasm is responsible for the signs and symptoms. Persistent spasm causes two organic changes: **degenerative arthritis** and **contracture**.

| Spasm is started by | Through |
| :--- | :--- |
| **Muscular overextension** | Restorations or prostheses that encroach on the intermaxillary space |
| **Muscular overcontraction** | Bilateral loss of posterior teeth; settling of partial or complete dentures |
| **Muscle fatigue** | Clenching or grinding |
| **Dental irritation** | Maloccluding restoration, overhanging margin |

* **Joint problems:** hypermobility from lax ligaments, steep articular eminence, degenerative change from parafunction or over-closure."""),
            _sec("3. Pathogenesis", """### Chain of Events *(TOM p618)*
1. Muscle contraction releases energy; **lactic acid** forms and accumulates.
2. Osmolality changes and **pH falls**.
3. Muscle receptors become prone to impulse excitation as their critical firing level is impaired.
4. **Histamine, bradykinin, serotonin** and other amines pour into the area.
5. Pathological muscular derangement: **trigger zones**.
6. Impulses bombard the CNS and give **referred pain**."""),
            _sec("4. Classification by Muscle", """### Separator Test *(TOM p618)*
| Feature | Lateral pterygoid spasm | Elevator spasm | Both |
| :--- | :--- | :--- | :--- |
| **Pain on** | Maximum intercuspation, extended translation | Biting, chewing, opening | All of these |
| **Biting on a separator** | Pain **reduces** | **Not** decreased | Not affected, except some decrease of pain with maximum intercuspation |
| **Malocclusion** | Acute; mandible displaced forward | Not stated | Acute |
| **Trismus** | Not stated | Present; excursions little or not restricted | Present; excursions little or not restricted |"""),
            _sec("5. Clinical Features", """### Features *(TOM p618-619)*
* Middle age, more in women. Episodes several times a day with symptom-free intervals; more with emotional tension.
* **Pain:** myalgia, arthralgia or both; preauricular, radiating to temporal, frontal and occipital regions. Difficulty in chewing.
* **Noises:** rubbing, grinding, clicking, popping, snapping.
* **Tinnitus, otalgia, toothache:** bilateral molar loss moves the condyle distally, with pressure on the Eustachian tube and the auriculotemporal nerve.
* **Hearing loss,** partial or total: irritation of the chorda tympani (as printed).
* Restricted opening and protrusion, deflected incisal path, sore muscles; trigger zones produce referred pain on pressure.
* Muscle splinting may lead to CNS-induced contraction; myositis in some.
* **Bruxism signs:** indented lateral borders of the tongue, ridged buccal mucosa, extensive attrition.

### Table 22.3 Muscles and Their Effects *(TOM p619)*
| Muscle | Pain refers to | Clinical effect |
| :--- | :--- | :--- |
| **Temporalis** | Temple, maxillary teeth, TMJ | Restricted opening, ipsilateral deviation, deviation of interocclusal space |
| **Masseter** | Mandible, maxillary molar, TMJ, ear | Same as above |
| **External pterygoid** | TMJ | Contralateral deviation, protrusion of condyle, acute malocclusion |
| **Internal pterygoid** | TMJ, retromandibular area, tongue | Restricted movements, contralateral deviation |"""),
            _sec("6. Laskin's Diagnostic Criteria", """### Four Cardinal Signs *(TOM p619)*
1. **Unilateral pain:** dull ache in the ear, preauricular area or angle of the mandible; worse on arising, or mild in the morning and worse as the day goes on.
2. **Muscle tenderness:** most often the neck of the mandible and the region distal and superior to the maxillary tuberosity.
3. **Clicking** or popping in the TMJ.
4. **Limitation of jaw function** or deviation on opening.

### Two Negative Characteristics *(TOM p619)*
1. **No radiographic** or biochemical evidence in the TMJ.
2. **No tenderness in the TMJ** on palpation via the external auditory meatus."""),
            _sec("7. Viva Pearls & Must-Draw", """* **Four yes, two no** is Laskin *(TOM p619)*.
* **Separator helps the pterygoid** *(TOM p618)*.

**Must-draw:** Side of the face with referral zones of the four muscles, and the pain-spasm-pain cycle. """ + _VIEW),
        ],
        "comparisons": [
            _cmp("MPDS versus Internal Derangement (TOM p613-619)", "Feature|MPDS|Internal derangement",
                 "Source|Muscle|Disc",
                 "Tenderness|Muscles, not the joint via the ear|Joint",
                 "Imaging|Normal|MRI shows the displaced disc",
                 "Click|May be present|Reciprocal"),
        ],
        "must_draw": "Lateral face with pain referral of temporalis, masseter and pterygoids; cycle of spasm, lactic acid, trigger zone, referred pain.",
        "viva_questions": _vq(
            "How does MPDS begin?|As spasm of one or more masticatory muscles [TOM p618]",
            "What does the tooth muscle theory say?|Occlusal interferences alter proprioceptive feedback and cause spasm [TOM p618]",
            "Two organic changes from persistent myospasm?|Degenerative arthritis and contracture [TOM p618]",
            "What causes muscular overextension?|Restorations or prostheses that encroach on the intermaxillary space [TOM p618]",
            "What causes muscle fatigue?|Clenching or grinding [TOM p618]",
            "Which acid accumulates in the muscle?|Lactic acid [TOM p618]",
            "What is a trigger zone?|A hypersensitive area that sends impulses to the CNS and causes referred pain [TOM p618]",
            "In which spasm does a separator reduce pain?|Spasm of the lateral pterygoid [TOM p618]",
            "Who is mostly affected?|Middle-aged women [TOM p618]",
            "Why does tinnitus occur?|Distal condylar movement presses on the Eustachian tube and auriculotemporal nerve [TOM p619]",
            "Four cardinal signs of Laskin?|Unilateral pain, muscle tenderness, clicking, and limited function or deviation [TOM p619]",
            "Two negative characteristics of Laskin?|No radiographic or biochemical evidence and no TMJ tenderness via the external auditory meatus [TOM p619]",
            "Where does temporalis pain refer?|Temple, maxillary teeth and TMJ [TOM p619]",
            "Where does masseter pain refer?|Mandible, maxillary molar, TMJ and ear [TOM p619]",
            "Which muscle refers pain to the tongue?|Internal pterygoid [TOM p619]",
            "Which muscle spasm deviates the mandible to the same side?|Temporalis or masseter [TOM p619]",
            "Oral signs of bruxism?|Tongue indentation, ridged buccal mucosa and attrition [TOM p619]"
        )
    },
    {
        "id": "om_m22_mpds_management",
        "title": "Management of Myofascial Pain Dysfunction Syndrome",
        "badge": "15-Mark Essay Model",
        "category": _CAT,
        "reading_time": "14 min read",
        "key_points": [
            "Start with education, reassurance and suggestion (TOM p619).",
            "Mouth opening exercise 10 times within the pain limit, then with resistance (TOM p619).",
            "Anterior bite plate for not more than one or two weeks (TOM p620).",
            "Moist heat for at least 10 minutes before exercise (TOM p620).",
            "Trigger injection without adrenaline; 0.5 mL of 0.5 percent xylocaine in the TMJ (TOM p620)."
        ],
        "clinical_pearl": "Reversible care comes first: words, heat, exercise, splint. Grinding teeth or surgery comes last (the order is extra; methods TOM p619-621).",
        "sections": [
            _sec("1. Likely Exam Questions & Definitions", _BOOK + """
* **Long Essay (15 Marks):** TB (last part): Management for MPDS.
* **Short Notes (5 Marks each):** (a) Occlusal splints in MPDS; (b) Muscle exercises; (c) Biofeedback; (d) TENS; (e) Trigger point injection; (f) Physical medicine in MPDS.
* **Brief Answers (2 Marks each):** (1) Lucia jig; (2) Vapocoolant spray; (3) Reciprocal inhibition; (4) Stress impasse stages; (5) Dental kinesiology.

### Say It Word for Word
* **Dental kinesiology:** "Dental kinesiology is the study of motion and function of the jaws, oral musculature, the accompanying neurological, vascular and other support system network and the impact these muscle functions and neurological dynamics have on dental and systemic health." *(TOM p620)*"""),
            _sec("2. Education and Exercises", """### Education *(TOM p619)*
* **Re-educate** about the mechanism and aggravating factors.
* **Reassure:** benign myospasm, no residual deformity after treatment.
* **Suggestion:** calm attitude; let it act in a quiet natural fashion.

### Muscle Exercises *(TOM p619)*
* **Tongue exercise:** tongue as far back as possible on the palate, mandible retruded; mainly rotatory movement.
* **Mouth opening:** slowly, rhythmically, within the pain limit, **10 times**; then repeated with voluntary resistance.
* **Voluntary resistance:** **reciprocal muscle inhibition**. Contracting the depressors inhibits the elevators; relaxed fibers get more circulation, noxious stimuli in the trigger zone are removed and movement becomes painless."""),
            _sec("3. Drugs and Biofeedback", """### Pharmacotherapy *(TOM p619)*
* **Analgesics:** salicylates, commonest aspirin.
* **Tranquilizers:** major and minor; phenothiazine derivatives calm anxiety.
* **Antidepressants:** monoamine oxidase inhibitor, lithium carbonate, caffeine (as printed).
* **Sedatives** reduce excitement; **hypnotics** produce sleep resembling natural sleep.

### Biofeedback *(TOM p619)*
* **EMG:** most common; senses cutaneous electrical output of contracting muscle, gauges amperage and voltage. Superficial muscles are easier to detect. Non-invasive and painless.
* **Temperature:** delicate thermometer on the skin, read in tenths of a degree centigrade; the higher the temperature, the higher the pitch. The patient learns to raise the temperature where circulation is poor."""),
            _sec("4. Bruxism Prostheses", """### Appliances *(TOM p619-620)*
| Appliance | Design | Note |
| :--- | :--- | :--- |
| **Soft mouth guard** | Soft resin, upper or lower | Even centric contact of all teeth |
| **Lucia jig** | Smooth acrylic rim on the lingual aspect of the upper incisors | Complete posterior disocclusion |
| **Anterior bite plate** | No posterior contact | Bruxism; not more than **one or two weeks**, as it may raise the bite |
| **Mandibular posterior coverage** | Acrylic or metal over lower posterior teeth | Bilateral single point contact on the most distal tooth |
| **Complete coverage** | All occlusal surfaces of one arch | True splint; prevents tooth movement, fewer posterior contacts; anterior guidance disoccludes the posterior teeth |"""),
            _sec("5. Psychotherapy and Physical Medicine", """### Stress Impasse Stages *(TOM p620)*
* **I:** conflict from personality fixation, usually adolescents; bruxism, clenching, grinding.
* **II:** acute symptoms: pain, clicking.
* **III:** severe symptoms with TMJ damage.

**Plan:** relaxation exercises, sleep preparation, containment strategies for worry, grief and guilt.

### Physical Medication *(TOM p620)*
* **Hot packs:** moist heat on trigger zones for not less than **10 minutes** before exercises; woolen cloth soaked in boiling water.
* **Massage:** relieves spasm, reduces local biogenic amines.
* **Diathermy and ultrasound:** better for deeper muscles.
* **TENS:** electrodes on the most painful areas; tetanizing current raised gradually to good contraction within tolerance, left for **120 minutes**; then sinusoidal current.
* **Oral myofunctional therapy:** re-educates muscles; breaks habits (lip biting, tongue thrusting), proper infant feeding. Appliances: activator, bionator, Frankel's appliance, oral screen.
* **Applied kinesiology:** muscles are tested to find the weak one, then its stress resistance is raised; for reduction and prevention of spasm."""),
            _sec("6. Anesthesia and Cold Spray", """### Injections and Spray *(TOM p620)*
* **Trigger points:** local anesthetic breaks the **pain-spasm-pain cycle**. Use **without vasoconstrictor**. Isolate the zone, probe for the most sensitive point, infiltrate slowly, then exercise.
* **TMJ, intra- and extracapsular:** xylocaine with hydrocortisone; **0.5 mL of 0.5 percent xylocaine**.
* **Refrigerated spray:** ethyl chloride or fluoromethane as counter irritant. Pain and temperature travel in the same spinal pathways. Slow sweeping motion; avoid frosting the skin."""),
            _sec("7. Other Therapies", """### Others *(TOM p620-621)*
* **Hypnotherapy:** needs cooperation and belief.
* **Acupuncture:** needles at meridian points near nerves, arteries, joints and fascial planes; soreness, distension, heaviness or numbness is felt; relieves pain but does not remove the cause.
* **Surgery:** eminectomy, zygomectomy, menisectomy, high condylectomy with interposed material, orthoplasty plus menisectomy.
* **Restoration:** remove faulty overfilled restorations; full mouth rehabilitation if needed for centric occlusion.
* **Prosthodontic:** replace lost posterior teeth on both sides, fixed or removable, for normal vertical dimension.
* **Orthodontic:** cross bite and traumatic bite; night guard in bruxism.
* **Orthognathic surgery** for skeletal discrepancy."""),
            _sec("8. Viva Pearls & Must-Draw", """* **Talk, heat, exercise, splint, spray, inject, and only then operate** (order is extra; methods *TOM p619-621*).
* **No adrenaline in a trigger point** *(TOM p620)*.

**Must-draw:** Splint types on the teeth, and a flow chart of treatment. """ + _VIEW),
        ],
        "comparisons": [
            _cmp("Anterior versus Full Coverage Appliance (TOM p620)", "Feature|Anterior bite plate|Complete coverage",
                 "Posterior contact|None|Few, controlled by anterior guidance",
                 "Duration|One or two weeks at most|No limit stated",
                 "Risk|Raises the bite|Prevents tooth movement"),
            _cmp("Heat versus Cold (TOM p620)", "Feature|Moist heat|Vapocoolant spray",
                 "Action|Vasodilatation|Counter irritation",
                 "Use|At least 10 minutes before exercise|Slow sweeps, no frosting"),
        ],
        "must_draw": "Lateral teeth sketches of Lucia jig, anterior bite plate and full coverage splint; flow chart from education to surgery.",
        "viva_questions": _vq(
            "First step in managing MPDS?|Education and reassurance of the patient [TOM p619]",
            "How many times is the mouth opening exercise done?|10 times in succession within the pain limit [TOM p619]",
            "Principle of voluntary resistance?|Reciprocal muscle inhibition [TOM p619]",
            "Most widely used analgesic?|Salicylates, commonly aspirin [TOM p619]",
            "Most common biofeedback device?|EMG biofeedback machine [TOM p619]",
            "What is a Lucia jig?|A smooth acrylic rim on the lingual of the upper incisors that disoccludes posterior teeth [TOM p620]",
            "How long may an anterior bite plate be used?|Not more than one or two weeks [TOM p620]",
            "Which appliance acts as a true splint?|Complete maxillary or mandibular coverage [TOM p620]",
            "What is stress impasse III?|Severe symptoms resulting in TMJ damage [TOM p620]",
            "How long is moist heat applied?|Not less than 10 minutes before exercises [TOM p620]",
            "How long is the tetanizing current left in TENS?|120 minutes [TOM p620]",
            "Which local anesthetic is avoided in trigger points?|One with a vasoconstrictor [TOM p620]",
            "Dose of xylocaine for the TMJ?|0.5 mL of 0.5 percent [TOM p620]",
            "Name two vapocoolant sprays.|Ethyl chloride and fluoromethane [TOM p620]",
            "What precaution is needed with the spray?|Avoid frosting the skin [TOM p620]",
            "Limit of acupuncture?|It relieves pain but does not remove the basic cause [TOM p620]",
            "Name three surgical procedures used.|Eminectomy, menisectomy and high condylectomy [TOM p620]"
        )
    },
]


# ---------------------------------------------------------------- DMR Reference Chapter 30 merged in
_BY_ID = {c["id"]: c for c in CHAPTERS}


def _dmr(cid, title, content, *viva):
    """Add a DMR section before the closing viva section of a topic, with its viva questions."""
    c = _BY_ID[cid]
    c["sections"].insert(len(c["sections"]) - 1, _sec("0. " + title, content))
    c["viva_questions"] += _vq(*viva)


def _new(after, topic):
    """Insert a new topic after an existing one."""
    CHAPTERS.insert(next(i for i, c in enumerate(CHAPTERS) if c["id"] == after) + 1, topic)
    _BY_ID[topic["id"]] = topic


_dmr("om_m22_joint_anatomy", "What DMR Adds: Osseous Parts", """### Temporal Component *(DMR p716-717)*
* Called **ginglymoarthroidal** in DMR (TOM: ginglymodiarthrodial).
* **Summit (apex) of the eminence:** its most inferior point. Roof of fossa, posterior slope and eminence form an **S shape** in the sagittal plane.
* **Articular tubercle:** protuberance at the most lateral part of the eminence; ligament attachment.
* **Posterior limit:** squamotympanic fissure and its medial extension, the **petrotympanic fissure**. **Medial limit:** spine of the sphenoid.
* Middle part of the roof is part of the floor of the **middle cranial fossa**; only a thin cortical layer separates the joint from the intracranial subdural space.
* Fossa and eminence develop in the **first 3 years** and mature by **4 years**; young infants lack a definite fossa. Development of the eminence depends on functional stimulus from the condyle.
* All temporal parts may be **pneumatized** by air cells from the mastoid.

### Condyle *(DMR p717)*
* Ellipsoidal bar of bone; about **20 mm** mediolaterally, **8 to 10 mm** anteroposteriorly (TOM: 15 to 20 mm long).
* Superior aspect flattened, rounded or markedly convex.
* Long axis rotated so that the medial pole points backwards: **15 to 33 degrees** with the sagittal plane (as printed). The two axes meet near the anterior border of the **foramen magnum** in the submentovertex projection.
* A mediolateral ridge on the anterior surface marks the anteroinferior limit of the articulating area and the upper limit of the **pterygoid fovea**, where the inferior head of the lateral pterygoid attaches. It **may be mistaken for an osteophyte**.
* Condyles of children may show little or no cortical border; the joint components calcify between **6 months and 20 years** of age.""",
     "What shape do the fossa roof, slope and eminence form in the sagittal plane?|An S shape [DMR p716]",
     "By what age are the fossa and eminence mature?|4 years [DMR p716]",
     "Which normal ridge may be mistaken for an osteophyte?|The ridge at the upper limit of the pterygoid fovea on the anterior condyle [DMR p717]",
     "Angle of the condylar long axis with the sagittal plane in DMR?|15 to 33 degrees [DMR p717]",
     "Where do the two condylar axes meet in the submentovertex view?|Near the anterior border of the foramen magnum [DMR p717]")

_dmr("om_m22_joint_anatomy", "What DMR Adds: Disc and Joint Space", """### Disc *(DMR p717)*
* Oval, **biconcave** fibrous disc; thinnest in the center, thicker medially than laterally; margins blend with the capsule and attach to the condylar poles.
* **Superior head of the lateral pterygoid** inserts into the disc in front; no muscle attaches behind.
* Junction of the posterior band with the posterior attachment lies within **10 degrees of vertical** above the condylar head.
* In a normal joint the condyle and disc never lose contact, whatever the degree of movement.
* **Joint space:** disc and cartilage are radiolucent, so the gap on the film is called the joint space; **cartilage space** would be more accurate, as no empty space exists.

### Posterior Attachment *(DMR p717)*
* **Superior lamina:** rich in elastin, inserts into the posterior wall of the fossa. **Inferior lamina:** attaches to the posterior surface of the condyle.
* As the condyle moves forward the tissues swell by **venous distension**; elastic tension recoils the disc on closing.""",
     "Why is joint space a misnomer?|It is filled by the radiolucent disc and cartilage, so cartilage space is more accurate [DMR p717]",
     "Where should the posterior band meet the posterior attachment?|Within 10 degrees of vertical above the condylar head [DMR p717]",
     "Which lamina is rich in elastin?|The superior lamina [DMR p717]")

_dmr("om_m22_ligaments_movements", "What DMR Adds: Ligaments and Muscles", """### Ligaments *(DMR p718)*
* **Capsular:** thin inelastic envelope with vertical fibers that **do not restrain joint movements** (TOM p592 says it resists medial, lateral and inferior forces; keep both).
* **Temporomandibular:** the main ligament, lateral to the capsule; fibers run obliquely from bone lateral to the articular tubercle to a narrower area below and behind the lateral pole.

### Muscles *(DMR p718-719)*
| Muscle | Points |
| :--- | :--- |
| **Masseter** | Deep and superficial parts; with the medial pterygoid forms a **sling** at the angle; also moves the condyle towards the anterior slope of the fossa |
| **Medial pterygoid** | Unilateral contraction moves the mandible to the **opposite** side |
| **Temporalis** | Anterior, middle and posterior parts; tendon on the coronoid and anterior ramus; posterior part retrudes |
| **Lateral pterygoid** | Main protrusive and opening muscle. Parallel fibers (more displacement and velocity), the others are multipennate (more force). **Inferior part:** lateral pterygoid plate and pyramidal process of the palatine bone. **Superior part:** greater wing of the sphenoid and pterygoid ridge. Insert on the anteromedial condylar neck, some fibers into the disc. Superior head thought active in **closing**, inferior in opening and protrusion |
| **Digastric** | Anterior belly from the lingual parasymphysis to the tendon at the hyoid; depresses and retrudes |
| **Mylohyoid, geniohyoid** | Depress when infrahyoids fix the hyoid; may help retrusion |
| **Buccinator** | Horizontal fibers; positions the cheek during chewing |""",
     "What sling cradles the angle of the mandible?|Masseter and medial pterygoid [DMR p718]",
     "Which muscle is the main opener and protruder?|The lateral pterygoid [DMR p719]",
     "When is the superior head of the lateral pterygoid thought to be active?|During closing [DMR p719]",
     "Why is the lateral pterygoid fast but less powerful?|Its fibers are parallel, not multipennate [DMR p719]")

_dmr("om_m22_ligaments_movements", "What DMR Adds: Supply, Reflexes and Condylar Movement", """### Supply *(DMR p719)*
* **Artery:** external carotid, dividing at the level of the condylar neck into **superficial temporal** and **internal maxillary**.
* **Nerve:** auriculotemporal is the sensory supply; deep temporal and masseteric supply the anterior part. Cranial nerves VII, IX, X, XI and cervical 2 and 3 also contribute to masticatory structures. The **spinal trigeminal nucleus** is the main site for pain impulses. Autonomic fibers come with the auriculotemporal nerve and along the superficial temporal artery.
* **Jaw jerk reflex:** fine control for foods of different consistency. **Jaw opening reflex:** inhibits closing muscles; prevents injury when biting hard objects.

### Condylar Movement *(DMR p719-720)*
* Occlusion to rest: pure **hinge in the lower compartment**. Opening from rest: **sliding in the upper compartment** with further hinge below. Closing reverses this.
* Axis of rotation of the mandible is in line with the **mandibular foramen**, so vessels and nerves are not under tension.
* **Maximal opening:** condyle reaches the summit of the eminence or slightly beyond. Range **2 to 5 mm posterior** to **5 to 8 mm anterior** to the crest.
* **Hypermobility** is suspected if the condyle passes more than **5 mm** in front of the eminence.""",
     "Which movement occurs in the lower compartment?|Hinge movement [DMR p720]",
     "Which movement occurs in the upper compartment?|Sliding movement [DMR p720]",
     "Where does the axis of rotation of the mandible pass?|In line with the mandibular foramen [DMR p720]",
     "Beyond what distance is hypermobility suspected?|More than 5 mm anterior to the eminence [DMR p720]",
     "What does the jaw opening reflex do?|It inhibits the closing muscles and prevents injury [DMR p719]")

_dmr("om_m22_classification", "DMR Version of the Second Classification", """### Table 30.2, Intracapsular *(DMR p725)*
* **A. Degenerative:** osteoarthritis, primary and secondary.
* **B. Inflammatory (diffuse collagen diseases):** juvenile rheumatoid arthritis (Still's disease), psoriatic arthritis, systemic lupus erythematosus, Sjogren's syndrome, systemic sclerosis, polymyalgia rheumatica, necrotizing vasculitis, ankylosing spondylitis, synovitis.
* **C. Infection:** pyogenic or septic arthritis (staphylococci, streptococci, pneumococci, gonococci; from skin, teeth, parotid, ear or blood), gonorrhea, syphilis, tuberculosis, actinomycosis, rheumatic fever, osteomyelitis, arthritis with bowel disease, secondary to hepatitis B.
* **D. Developmental:** condylar hyperplasia, hypoplasia, agenesis, exostosis, double condyle, juvenile arthrosis, coronoid hyperplasia.
* **E. Traumatic:** effusion; trauma to disc, developing condyle or growth center, ligaments, condyle (subluxation, dislocation, dislocation with displacement) and muscles; ankylosis (pseudo, fibrous, bony); foreign body in the joint space (synovial chondromatosis, chondrocalcinosis); internal derangement (condyle-disc derangement, displacement, dislocation with and without reduction, structural incompatibility, adhesions, altered form, perforation); fracture.
* **F. Metabolic, crystal induced:** gout, calcium pyrophosphate dihydrate chondrocalcinosis (**pseudogout**), oxalosis. **Biochemical:** amyloidosis, scurvy, specific enzyme deficiency (printed "Falry's and Faber's"), hyperlipoproteinemias, mucopolysaccharidoses, Wilson's disease, Gaucher's disease and other histocytoses, hyperparathyroidism, immunodeficiency, osteoporosis, Paget's disease.
* **G. Neoplasia, benign:** osteoma, chondroma, osteochondroma, osteochondromatosis, fibromyxoma, giant cell tumor, synovioma. **Malignant:** osteosarcoma, chondrosarcoma, synoviosarcoma, carcinoma, metastasis, lymphoma.
* **H. Neuropathic:** Charcot's joints, reflex sympathetic dystrophy.
* **I. Drug induced:** steroid.

### Extracapsular *(DMR p725)*
Psychophysiologic (MPDS), Costen's syndrome, myofascial pain, myositis, myositis ossificans, iatrogenic, traumatic, referred from local dental origin, infection, otologic, neoplastic.

**Bell's classification** in DMR p723 is the same as TOM, with "protective muscle **splinting**" and with dislocation and fracture as two items.""",
     "Which neuropathic disorders does DMR list?|Charcot's joints and reflex sympathetic dystrophy [DMR p725]",
     "What is pseudogout?|Calcium pyrophosphate dihydrate chondrocalcinosis [DMR p725]",
     "Which syndrome is listed as extracapsular in DMR?|Costen's syndrome [DMR p725]")

_dmr("om_m22_classification", "Diagnostic Classifications in DMR", """### Adapted from McNeill, Table 30.3 *(DMR p726)*
| Category | Diagnosis |
| :--- | :--- |
| **Cranial bones, including the mandible** | Aplasia, hypoplasia, hyperplasia, dysplasia (branchial arch anomalies, hemifacial microsomia, Pierre Robin, Treacher Collins, condylar hyperplasia, prognathism, fibrous dysplasia) |
| **TMJ disorders** | Deviation in form; disc displacement with or without reduction; dislocation; synovitis, capsulitis; arthritides (osteoarthrosis, polyarthritides); ankylosis (fibrous, bony); neoplasia |
| **Masticatory muscle disorders** | Myofascial pain, myositis, spasm, protective splinting, contracture |

### Adapted from Clark, Table 30.4 *(DMR p727)*
| Category | Diagnosis |
| :--- | :--- |
| **Muscle and facial disorders** | Myalgia, contracture, splinting, hypertrophy, spasm, dyskinesia, forceful jaw closure habit, myositis (bruxism) |
| **TMJ disorders** | Disc-condyle incoordination, disc-condyle restriction, osteoarthritis, inflammatory polyarthritis, open dislocation, traumatic articular disease, arthralgia |
| **Disorders of mobility** | Ankylosis, intracapsular adhesions, muscle fibrosis, coronoid elongation, hypermobility |
| **Disorders of growth** | Muscle hypertrophy or atrophy, neoplasia, hypoplasia or hyperplasia of jaws or condyle |""",
     "Three categories in the McNeill classification?|Cranial bones, TMJ disorders and masticatory muscle disorders [DMR p726]",
     "Four categories in the Clark classification?|Muscle and facial, TMJ, mandibular mobility, and maxillomandibular growth disorders [DMR p727]")

_new("om_m22_classification", {
    "id": "om_m22_diagnostic_criteria",
    "title": "Diagnostic Criteria for Temporomandibular Disorders (DMR Table 30.5)",
    "badge": "Short Essay Model",
    "category": _CAT,
    "reading_time": "9 min read",
    "key_points": [
        "Displacement with reduction: noise at variable positions, no restriction (DMR p730).",
        "Displacement without reduction: marked limited opening, straight-line deviation to the affected side (DMR p730).",
        "Osteoarthrosis is non-inflammatory; osteoarthritis adds synovitis (DMR p730).",
        "Myofascial pain: trigger points that reproduce pain, eased by local anesthetic or spray and stretch (DMR p730).",
        "Splinting: severe pain with function but not at rest (DMR p731)."
    ],
    "clinical_pearl": "Ask three questions: is there noise, is opening limited, and does pain come at rest? The answers separate disc, synovium, bone and muscle (built from DMR p730-731; the shortcut is extra).",
    "sections": [
        _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Long Essay (15 Marks):** Give the diagnostic terms and clinical criteria for temporomandibular disorders.
* **Short Notes (5 Marks each):** (a) Disc displacement with reduction; (b) Disc displacement without reduction; (c) Osteoarthrosis versus osteoarthritis; (d) Protective muscle splinting; (e) Deviation in form.
* **Brief Answers (2 Marks each):** (1) Contracture; (2) Delayed onset myositis; (3) Capsulitis; (4) Trigger point; (5) MRI sign of synovitis.

### Say It Word for Word *(DMR p730-731)*
* **Deviation in form:** "painless mechanical dysfunction or altered function due to irregularities or aberrations in form of the intracapsular soft and hard articular tissues".
* **Disc displacement with reduction:** "abrupt alteration or interference of the disk-condyle structural relation during mandibular translation with mouth opening and closing; from a closed mouth position, the 'temporary' misaligned disk reduces or improves its structural relation with the condyle when mandibular translation occurs with mouth opening, which produces joint noise described as clicking or popping".
* **Disc displacement without reduction:** "altered or misaligned disk-condyle structural relation that is maintained during mandibular translation".
* **Osteoarthrosis:** "degenerative noninflammatory condition of the joint, characterized by structural changes of joint surfaces secondary to excessive straining of the remodeling mechanism".
* **Protective muscle splinting:** "restricted or guarded mandibular movement due to cocontraction of muscles as a means of avoiding pain caused by movement of the parts".
* **Contracture:** "chronic resistance of a muscle to passive stretch, as a result of fibrosis of the supporting tendon, ligaments, or muscle fibers themselves"."""),
        _sec("2. Joint Disorders", """### Terms and Criteria *(DMR p730)*
| Term | Criteria |
| :--- | :--- |
| **Deviation in form** | Complaint of faulty joint mechanics; reproducible noise, usually at the **same position** on opening and closing; radiographic evidence of abnormal bone shape; pain, when present, on movement |
| **Disc displacement with reduction** | Reproducible noise, usually at **variable positions**; soft tissue imaging shows the disc improving its position on opening. Supporting: pain on movement, deviation coinciding with a click, no restriction (momentary catching under **35 mm** that self-reduces) |
| **Disc displacement without reduction** | Pain on function; marked limited opening; **straight-line deviation to the affected side**; marked limited laterotrusion to the opposite side; imaging shows no reduction. Supporting: pain on forced opening, clicking that ceased with the lock, tender joint, ipsilateral hyperocclusion |
| **Synovitis or capsulitis** (inflammation of the synovial or capsular lining) | Localized pain at rest, worse on function, especially superior and posterior loading; limited range from pain; T2-weighted MRI may show joint fluid |
| **Osteoarthrosis** | Crepitus; limited range with deviation to the affected side; subchondral sclerosis, osteophytes, joint space narrowing |
| **Osteoarthritis** (degeneration with secondary synovitis) | As above, plus crepitus or multiple noises, pain with function due to inflammation, point tenderness |"""),
        _sec("3. Muscle Disorders", """### Terms and Criteria *(DMR p730-731)*
| Term | Criteria |
| :--- | :--- |
| **Myofascial pain** (regional dull ache with trigger points that reproduce pain, may refer pain or cause autonomic symptoms) | Regional dull pain; localized tenderness in firm bands of muscle or fascia; less pain after local anesthetic, or vapocoolant spray and stretch |
| **Myositis, delayed onset** (intermittent overuse) | More pain with movement; onset up to **48 hours** after prolonged or unaccustomed use |
| **Myositis, generalized** (constant acute inflammation of the entire muscle) | Acute localized pain; tenderness over the whole muscle; more pain with movement; moderate to severe limitation from pain and swelling; after injury or infection |
| **Protective muscle splinting** | Severe pain with function but **not at rest**; marked limitation without significant increase on passive stretch |
| **Contracture** | Limited range; **unyielding firmness** on passive stretch; history of trauma or infection |"""),
        _sec("4. Viva Pearls & Must-Draw", """* **Same place is shape, varying place is disc** *(DMR p730)*.
* **Hurts at rest: synovium. Only on use: splinting** *(DMR p730-731)*.

**Must-draw:** Opening paths: straight, deviating then returning (with reduction), and deviating to one side (without reduction). """ + _VIEW),
    ],
    "comparisons": [
        _cmp("Opening in Disc Displacement (DMR p730)", "Feature|With reduction|Without reduction",
             "Noise|Present, variable position|Ceased with the lock",
             "Opening|Not restricted|Marked limitation",
             "Deviation|Coincides with the click|Straight line to the affected side"),
        _cmp("Osteoarthrosis versus Osteoarthritis (DMR p730)", "Feature|Osteoarthrosis|Osteoarthritis",
             "Inflammation|Absent|Secondary synovitis",
             "Pain|Not a criterion|With function, point tenderness"),
    ],
    "must_draw": "Three opening paths of the incisal point: straight, S-shaped return, and straight-line deviation to the affected side.",
    "viva_questions": _vq(
        "What is deviation in form?|Painless mechanical dysfunction from irregular form of the articular tissues [DMR p730]",
        "Where is the noise in deviation in form?|Usually at the same position on opening and closing [DMR p730]",
        "Where is the noise in displacement with reduction?|Usually at variable positions [DMR p730]",
        "Main movement sign of displacement without reduction?|Marked limited opening with straight-line deviation to the affected side [DMR p730]",
        "Laterotrusion in displacement without reduction?|Markedly limited to the contralateral side [DMR p730]",
        "What may T2-weighted MRI show in synovitis?|Joint fluid [DMR p730]",
        "Difference between osteoarthrosis and osteoarthritis?|Osteoarthritis has secondary inflammation of the synovium [DMR p730]",
        "Three radiographic signs of osteoarthrosis?|Subchondral sclerosis, osteophytes and joint space narrowing [DMR p730]",
        "What relieves myofascial pain?|Local anesthetic injection or vapocoolant spray with stretch [DMR p730]",
        "When does delayed onset myositis appear?|Up to 48 hours after unaccustomed use [DMR p730]",
        "How does splinting pain behave?|Severe with function but not at rest [DMR p731]",
        "How does a contracture feel on passive stretch?|Unyielding and firm [DMR p731]"
    )
})

_dmr("om_m22_condylar_hyperplasia", "What DMR Adds", """### Say It Word for Word
* "This results in the enlargement and/or deformity of the condylar head. It may be due to overactive cartilage or persistent cartilaginous rests, increasing the thickness of the entire cartilaginous and pre-cartilaginous layers." *(DMR p723)*

### Clinical *(DMR p723)*
* More common in **males before 20 years** (TOM p596: either sex, 15 to 19 years).
* Usually unilateral, with some hyperplasia of the ipsilateral mandible.
* **Self-limiting:** stops when skeletal growth ends. Slow or rapid.
* Chin to the unaffected side, or greater vertical dimension of ramus, body or alveolar process.
* **Posterior open bite** on the affected side; limited or deviated opening. Bilateral: anterior cross bite with obtuse angle.

### Radiographic Features *(DMR p726)*
* Symmetrically enlarged condyle, or conical, spherical, elongated, lobulated or irregular.
* Elongated head and neck with a compensating forward bend: **inverted L**.
* AP view: neck elongated, thick and laterally bent.
* **Normal cortical thickness and trabecular pattern:** separates it from a neoplasm.
* Fossa enlarged at the expense of the posterior slope of the eminence.
* Depression of the inferior border at the midline where the enlarged side joins the normal side.
* Ramus taller and thicker, so posterior teeth do not meet; angle right or more obtuse.

### Differential Diagnosis and Management *(DMR p726)*
* **Osteochondroma:** more irregular, surface irregularities, keeps growing after skeletal growth stops. **Condylar osteoma** or a large osteophyte may simulate it.
* **Management:** orthodontics with orthognathic surgery (TOM p597: condylectomy, maxillary osteotomy, orthodontics).""",
     "Which letter shape does a hyperplastic condyle and neck form?|An inverted L [DMR p726]",
     "What separates hyperplasia from a condylar neoplasm?|Normal cortical thickness and trabecular pattern [DMR p726]",
     "When does condylar hyperplasia stop?|With the end of skeletal growth [DMR p723]",
     "Which bite may be seen on the affected side?|Posterior open bite [DMR p723]")

_dmr("om_m22_condylar_hypoplasia", "What DMR Adds on Hypoplasia", """### Definition and Causes *(DMR p726-727)*
* "This occurs due to failure of the condyle to attain its normal size because of developmental and congenital abnormalities or acquired disease that affect growth."
* The condyle is small but its **morphology is normal**. Inherited, spontaneous, birth injury or an intra-articular inflammatory lesion.
* **Congenital:** usually part of a general condition (micrognathia, Treacher Collins syndrome) with ear and zygomatic arch defects. **Acquired:** therapeutic radiation or infection during growth.
* Chin and movements deviate to the affected side. **Degenerative joint disease** is a long-term sequela.

### Radiographic Features *(DMR p729)*
* Condyle normal but slightly small, with a proportionately small fossa.
* Neck and coronoid very slender, in some cases short or elongated (TOM p595: coronoid relatively large and heavy; keep both).
* Posterior ramus and neck may incline **dorsally**.
* Small ramus and body, asymmetry, crowding; **deep antegonial notch**. More marked if the effect is early in life.
* If the auditory canal is absent, the tympanic plate is poor and the fossa looks large.

### Differential Diagnosis *(DMR p729)*
* **Juvenile rheumatoid arthritis:** survey other joints, test rheumatoid factor.
* **Severe degenerative disease or arthritis:** no mandibular hypoplasia unless it occurs during growth; other arthritic signs are visible.
* **Tuberculosis** of the condyle: the book's case showed resorption, an abscess on CT, raised uptake on bone scan, and new bone after 6 months of treatment.

**Management:** orthognathic surgery, bone grafts, orthodontics.""",
     "How does the shape of a hypoplastic condyle look in DMR?|Normal, but small [DMR p726]",
     "Which way may the ramus incline in hypoplasia?|Dorsally, that is posteriorly [DMR p729]",
     "Which disease mimics condylar hypoplasia in a child?|Juvenile rheumatoid arthritis [DMR p729]",
     "Long-term sequela of condylar hypoplasia?|Degenerative joint disease [DMR p728]")

_dmr("om_m22_condylar_hypoplasia", "What DMR Adds on Agenesis", """### Agenesis *(DMR p731)*
* Associated with **hemifacial microsomia** (TOM prints "hemifacialmacrostomia"), Goldenhar and Hallermann-Streiff syndromes.
* Eccentric movements, anterior open bite, asymmetry, altered occlusion, inability to masticate; shift to the affected side.
* Other anomalies: defective or absent external ear, small ramus or **microstomia** (TOM p595 prints macrostomia; keep both).
* Osteoplasty in severe derangement.""",
     "Which mouth anomaly does DMR list with condylar agenesis?|Microstomia, while TOM prints macrostomia [DMR p731]")

_dmr("om_m22_bifid_coronoid", "What DMR Adds on Bifid Condyle", """### Definition and Features *(DMR p731-732)*
* "The condyle may have a vertical depression, notch or deep cleft in the center of the head seen in the frontal or sagittal plane, or there may be an actual duplication of the condyle resulting in the appearance of a double or bifid condylar head."
* **Causes:** obstructed blood supply, other embryopathy, or trauma (longitudinal linear fracture of the condyle).
* Usually **asymptomatic**, an incidental finding on panoramic or AP views. Some have limited opening, mild deviation, noises and pain.

### Radiograph *(DMR p732)*
* Notch on the superior surface: **heart shape** in anteroposterior silhouette. Severe: duplicate head in the mediolateral plane. The fossa may remodel.
* **Differential:** slight medial depression as a normal variant (the depth that makes it bifid is unclear); vertical fracture through the head.
* **Management:** only if there is pain or functional impairment.""",
     "What shape does a bifid condyle show in the AP silhouette?|A heart shape [DMR p732]",
     "Which fracture resembles a bifid condyle?|A vertical fracture through the condylar head [DMR p732]")

_dmr("om_m22_bifid_coronoid", "What DMR Adds on Coronoid Hyperplasia", """### Types and Features *(DMR p733)*
* **Developmental** (unilateral or bilateral), or **acquired** as a response to restricted condylar movement such as ankylosis.
* Bilateral developmental type: males, from the onset of puberty; a 3-year-old has been reported.
* Progressive inability to open, may look like a closed lock; **painless**.

### Radiograph *(DMR p733-734)*
* Best on **panoramic, Waters, lateral tomographic views and CT**. An axial CT with the mouth **wide open** shows the interference. Always include the coronoid in TMJ images when the mouth will not open.
* Tip at least **1 cm above the inferior rim of the zygomatic arch**; impinges on its medial surface.
* Large but normal shape, or curved forward, and very radiopaque. Posterior surface of the zygomatic process of the maxilla may be remodeled. The TMJ itself is usually normal.
* **Differential:** osteoma or osteochondroma (irregular shape) in unilateral cases; other causes of trismus, such as soft tissue abnormality and ankylosis.
* **Management:** osteotomy or removal of the coronoid with postoperative physiotherapy.""",
     "How far does the coronoid tip extend in hyperplasia?|At least 1 cm above the inferior rim of the zygomatic arch [DMR p733]",
     "Is coronoid hyperplasia painful?|No, it is painless [DMR p733]",
     "Which CT position shows coronoid interference?|Axial CT with the mouth wide open [DMR p733]")

_new("om_m22_bifid_coronoid", {
    "id": "om_m22_juvenile_arthrosis_remodeling",
    "title": "Juvenile Arthrosis (Boering's Arthrosis) and Remodeling of the TMJ",
    "badge": "Short Notes Model",
    "category": _CAT,
    "reading_time": "7 min read",
    "key_points": [
        "Juvenile arthrosis: a normal condyle becomes abnormal during growth (DMR p732).",
        "More common in females; often an incidental panoramic finding (DMR p732).",
        "Toad stool condyle with flattening and dorsal inclination (DMR p732).",
        "Remodeling: adaptive flattening, cortical thickening, subchondral sclerosis (DMR p735).",
        "Remodeling is not necessarily a precursor of degenerative joint disease (DMR p735)."
    ],
    "clinical_pearl": "Flat and dense but with no erosion or osteophyte is remodeling. Treat only if there are symptoms (DMR p735).",
    "sections": [
        _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Short Notes (5 Marks each):** (a) Juvenile arthrosis; (b) Remodeling of the TMJ; (c) Remodeling versus degenerative joint disease; (d) Toad stool condyle.
* **Brief Answers (2 Marks each):** (1) Boering's arthrosis; (2) First site of remodeling; (3) How juvenile arthrosis differs from hypoplasia; (4) Three radiographic signs of remodeling.

### Say It Word for Word
* **Juvenile arthrosis:** "This is a condylar growth disturbance which manifests as hypoplasia and other characteristic morphological abnormalities." *(DMR p732)*
* **Remodeling:** "This is an adaptive response of cartilage and osseous tissue to forces applied to the joint that may be excessive, resulting in alteration of the shape of the condyle and articular eminence." *(DMR p734)*"""),
        _sec("2. Juvenile Arthrosis", """### Boering's Arthrosis, Arthrosis Deformans Juvenilis *(DMR p732-733)*
* Differs from hypoplasia: the condyle was **once normal** and became abnormal during growth. Unilateral or bilateral; predisposes to secondary degenerative change.
* **Clinical:** children and adolescents, more in **females**; usually no symptoms; may have asymmetry, TMJ dysfunction or both.
* **Radiograph:**
  * **Toad stool** condyle: marked flattening, apparent elongation of the articulating surface, dorsal inclination of condyle and neck.
  * Neck short or absent; condyle may rest on the upper margin of the ramus.
  * Temporal surface often flattened.
  * Progressive shortening of the ramus with a **deep antegonial notch**.
  * Superimposed degenerative changes in long-standing cases.
* **Differential:** developmental hypoplasia; destruction of the anterior head by rheumatoid arthritis or severe degenerative disease; severe condylar degeneration after orthognathic or joint surgery.
* **Management:** orthognathic surgery and orthodontics."""),
        _sec("3. Remodeling", """### Features *(DMR p734-735)*
* Occurs throughout adult life; abnormal only with pain or dysfunction, or if radiographically very severe. Signs usually relate to soft tissue parts, muscles or ligaments; internal derangement may be a factor.
* Flattening spreads the force over a **greater surface area**. May be unilateral.

### Radiograph *(DMR p735)*
* Condyle, temporal component or both. First on the **anterosuperior surface of the condyle and posterior slope of the eminence**. Lateral part first, then central and medial.
* More trabeculae make the subchondral bone denser.
* One or more of: **flattening, cortical thickening of articulating surfaces, subchondral sclerosis**.
* **Differential:** early degenerative disease. Erosions, osteophytes and loss of joint space mean degeneration. Microscopic change comes before radiographic change.
* **Management:** none without symptoms; relieve joint stress by finding the cause, splint therapy."""),
        _sec("4. Viva Pearls & Must-Draw", """* **Toad stool on a short stalk** *(DMR p732)*.
* **Flat, thick, dense: adapt. Eroded, spurred, narrow: disease** *(DMR p735)*.

**Must-draw:** Normal condyle, remodeled flat condyle and toad stool condyle. """ + _VIEW),
    ],
    "comparisons": [
        _cmp("Remodeling versus Degenerative Joint Disease (DMR p735)", "Feature|Remodeling|Degenerative disease",
             "Nature|Adaptation|Failure of adaptation",
             "Surface|Flat, cortex thick|Eroded",
             "Osteophyte|Absent|Present",
             "Joint space|Kept|Lost"),
        _cmp("Condylar Hypoplasia versus Juvenile Arthrosis (DMR p726, p732)", "Feature|Hypoplasia|Juvenile arthrosis",
             "Earlier condyle|Never reached normal size|Once normal",
             "Shape|Normal but small|Toad stool"),
    ],
    "must_draw": "Three condyles: normal, flat with subchondral sclerosis, toad stool with short neck and dorsal tilt.",
    "viva_questions": _vq(
        "Other names of juvenile arthrosis?|Boering's arthrosis and arthrosis deformans juvenilis [DMR p732]",
        "How does it differ from hypoplasia?|The condyle was once normal and became abnormal during growth [DMR p732]",
        "Which sex is more affected?|Females [DMR p732]",
        "Typical condylar shape?|Toad stool, with marked flattening [DMR p732]",
        "In which direction does the condyle incline?|Dorsally, that is posteriorly [DMR p732]",
        "Which notch deepens in juvenile arthrosis?|The antegonial notch [DMR p733]",
        "What is remodeling?|Adaptive change in the shape of condyle and eminence to applied forces [DMR p734]",
        "Where does remodeling first show?|Anterosuperior condyle and posterior slope of the eminence [DMR p735]",
        "Which aspect of the joint is affected first?|The lateral aspect [DMR p735]",
        "Three radiographic signs of remodeling?|Flattening, cortical thickening and subchondral sclerosis [DMR p735]",
        "Why does flattening help the joint?|It spreads force over a greater surface area [DMR p735]",
        "When is remodeling treated?|Only when there are clinical signs and symptoms [DMR p735]"
    )
})

_dmr("om_m22_osteoarthritis", "What DMR Adds: Degenerative Joint Disease", """### Definition *(DMR p735)*
* "This is a **non-inflammatory** disorder of the joints characterized by" joint deterioration (loss of cartilage, erosion; more in **acute** disease) and proliferation (new bone at the surface and subchondral region; more in **chronic** disease). TOM p598 notes some inflammatory components; keep both.
* Occurs when the ability to **remodel is exceeded**. Factors: acute trauma, hypermobility, parafunctional loading, internal derangement (controversial) *(DMR p737)*.

### Types *(DMR p737-738)*
* **By depth:** **shallow** (surface velvet-like to slightly scalloped); **deep** (loss of substance in soft tissue or underlying hard structures).
* **By etiology:** primary (wear and tear, over 50 years) and secondary.

### Clinical *(DMR p738)*
* Any age, more in females. May be asymptomatic. Sudden or gradual onset; symptoms may disappear and **return in cycles**; may burn out over a long period.

### Radiograph *(DMR p738)*
* Signs of previous remodeling may be hidden.
* Joint space narrow or absent in maximal intercuspation, which correlates with internal derangement; **perforation** with bone-to-bone contact is common.
* **Ely cysts** are not true cysts: fibrous tissue, granulation tissue and osteoid.
* **Osteophytes:** anterosuperior condyle and lateral temporal component; also lateral, medial and posterosuperior. In severe cases one from the fossa may **almost encase the condylar head**.
* Large fossa with a small condyle lets the condyle move forwards and upwards: **anterior open bite**.

### Differential Diagnosis and Management *(DMR p738)*
* Erosive form simulates **rheumatoid arthritis**; proliferative form simulates **osteoma or osteochondroma**.
* Splint for joint stress, NSAIDs for secondary inflammation, physiotherapy for mobility.""",
     "When does degenerative joint disease begin according to DMR?|When the ability of the joint to remodel is exceeded [DMR p737]",
     "Two types of degenerative joint disease by depth?|Shallow and deep [DMR p737-738]",
     "What do Ely cysts contain?|Fibrous tissue, granulation tissue and osteoid [DMR p738]",
     "Which tumor may a proliferative type simulate?|Osteoma or osteochondroma [DMR p738]",
     "Why may osteoarthritis cause an open bite?|A large fossa and small condyle let the condyle move forwards and upwards [DMR p738]")

_dmr("om_m22_rheumatoid_arthritis", "What DMR Adds on Adult Disease", """### Definition *(DMR p739)*
* "RA is a heterogeneous group of systemic disorders that manifests mainly as synovial membrane inflammation in several joints. The TMJ is involved in **50%** of the cases." Villous synovitis forms pannus, which grows into fibrocartilage and bone and releases enzymes.

### Clinical *(DMR p739)*
* Females; incidence **increases with age** (TOM p600: highest from 20 to 50 years). Hands, wrists, knees and feet in a bilateral symmetrical fashion.
* Receded chin and anterior open bite from bilateral destruction and **anterosuperior** positioning of the condyles (TOM p601 prints anteroposterior).
* Rose-Waaler positive in **70 percent**; antinuclear antibodies in **30 percent**.

### Radiograph *(DMR p739)*
* First: generalized **osteopenia** of condyle and temporal component.
* Erosion of the eminence and anterior condyle; sharpened pencil; whole head may go, leaving only the neck. A **concavity may replace the eminence**.
* Secondary degenerative changes. Fibrous, rarely osseous, ankylosis.
* Stages I to IV as in TOM, with stage I printed as "periarticular stage".

### Differential Diagnosis and Management *(DMR p740)*
* **Degenerative disease and psoriatic arthritis:** osteopenia and severe erosion, particularly of the eminence, favor rheumatoid arthritis.
* Analgesics, NSAIDs, **gold salts**, corticosteroids, physiotherapy; joint replacement in some.""",
     "In what share of rheumatoid cases is the TMJ involved?|50 percent [DMR p739]",
     "First radiographic change in rheumatoid arthritis?|Generalized osteopenia of the condyle and temporal component [DMR p739]",
     "How often are antinuclear antibodies found?|In 30 percent [DMR p739]",
     "What may replace the convex eminence?|A concavity [DMR p739]")

_dmr("om_m22_rheumatoid_arthritis", "What DMR Adds on Juvenile Chronic Arthritis", """### Still's Disease *(DMR p741)*
* "This is a chronic inflammatory disease that appears before the age of **16 years**." Rheumatoid factor may be absent, so it is now called **juvenile chronic arthritis**. (TOM p602: peak 1 to 3 years.)
* **TMJ in 40 percent.** Unilateral onset is common, the other joint usually follows.
* **Micrognathia** with posteroinferior chin rotation: **bird face**, may have anterior open bite. One joint worse: chin deviates to that side. Micrognathia is proportional to severity and early onset.

### Radiograph *(DMR p741)*
* Osteopenia only in the initial films.
* Erosion of the anterior or superior condyle to a **small pencil-shaped** remnant or complete loss; eminence may be destroyed.
* In quiet periods the **cortex may reappear** and look flat.
* Condyle anterosuperior in the fossa; hypomobility; fibrous ankylosis in some; secondary sclerosis and osteophytes.
* Inhibited growth: deep antegonial notch, short ramus, dorsal bending of ramus and neck, obtuse angle.
* **MRI with contrast:** enhancement of synovium and pannus in active disease.
* **Differential:** adult type; juvenile onset is earlier and systemic involvement more severe. Management follows the same principles.""",
     "Upper age limit for onset of juvenile chronic arthritis?|16 years [DMR p741]",
     "Why is the name juvenile chronic arthritis preferred?|Rheumatoid factor may be absent [DMR p741]",
     "TMJ involvement in juvenile chronic arthritis?|40 percent of cases [DMR p741]",
     "What does contrast MRI show in active disease?|Enhancement of the synovial membrane and pannus [DMR p741]")

_dmr("om_m22_psoriatic_ankylosing", "What DMR Adds", """### Psoriatic Arthritis *(DMR p741-742)*
* **Seronegative** systemic arthritis; joint disease in **7 percent** of patients with psoriasis. Third decade, no sex predilection.
* Radiograph cannot be told from rheumatoid arthritis, but **profound sclerosis** may be seen. Generalized osteopenia, irregular surface, reduced joint space.
* **Differential:** rheumatoid arthritis. Management: shortwave diathermy, physiotherapy, salicylates, steroid application for the skin.

### Ankylosing Spondylitis *(DMR p742-743)*
* Seronegative; mostly males; progresses to **spinal fusion**.
* Radiograph also cannot be told from rheumatoid arthritis: flattening, osteophytes, erosions.
* **Management:** NSAIDs, **sulfasalazine**, local corticosteroid injections.""",
     "How often does arthritis occur in psoriasis?|In 7 percent [DMR p741]",
     "Which film change favors psoriatic over rheumatoid arthritis?|Profound sclerosis [DMR p742]",
     "To what does ankylosing spondylitis progress?|Spinal fusion [DMR p742]",
     "Name a drug other than NSAIDs for ankylosing spondylitis.|Sulfasalazine [DMR p743]")

_dmr("om_m22_infective_arthritis", "What DMR Adds", """### Definition and Features *(DMR p742)*
* "This is an infection and inflammation of the joint that may result in joint destruction." Spread from cellulitis, parotid, ear, mastoid, osteomyelitis of the body and ramus, or blood.
* Rare compared with degenerative and rheumatoid disease. **No age or sex predilection** (TOM p603: usually young children). Usually unilateral.
* Trismus, fever, malaise, large tender nodes; deviation to the affected side.

### Radiograph *(DMR p742)*
* Early: only a **wide space** between the condyle and the roof of the fossa.
* Osteopenia of joint parts and ramus. Obvious bone changes **7 to 10 days** after the first symptoms.
* Later destruction of condyle, eminence and disc; **osseous ankylosis after the infection subsides**. Inhibited growth in the young.
* **CT:** mastoid cells, osteomyelitis, soft tissue. **T2-weighted MRI** helps. **Scintigraphy:** technetium scan followed by gallium scan.
* **Differential:** severe degenerative and severe rheumatoid disease. Unilateral with signs of infection favors sepsis.
* **Management:** antimicrobials, drainage, rest, then physiotherapy.""",
     "When do obvious bone changes appear in septic arthritis?|About 7 to 10 days after symptoms begin [DMR p742]",
     "Which nuclear scans are used in septic arthritis?|Technetium bone scan followed by gallium scan [DMR p742]",
     "What follows after the infection subsides?|Osseous ankylosis [DMR p742]")

_dmr("om_m22_gout_steroid", "What DMR Adds on Gout", """### Features *(DMR p744)*
* Two types: **acute gouty arthritis** and **chronic tophaceous gout**.
* White palmar streaks in **more than 50 percent** (TOM p616: half the cases).
* Punched out radiolucency on the condylar cartilage and carpal bones.
* **Management:** control excess purine and alcohol; **colchicine and allopurinol** (printed as uricosuric agents).""",
     "Two types of gout?|Acute gouty arthritis and chronic tophaceous gout [DMR p744]",
     "Which second drug does DMR name for gout?|Allopurinol [DMR p744]")

_dmr("om_m22_synovial_chondromatosis", "What DMR Adds", """### Definition *(DMR p743)*
* "This is an uncommon disorder characterized by metaplastic formation of multiple cartilaginous and osteocartilaginous nodules within connective tissue of the synovial membrane joints." Also called synovial chondrometaplasia or synovial osteochondromatosis. Loose bodies are nourished by synovial fluid.
* Usually **unilateral**; may be asymptomatic.

### Radiograph *(DMR p743)*
* May be normal, or like degenerative disease. Space may be wide. One or several radiopaque masses **around the condylar head** if nodules ossify.
* **CT:** exact site of calcification; erosion through the glenoid fossa into the **middle cranial fossa**.
* **Differential:** chondrocalcinosis, degenerative disease with joint mice, chondrosarcoma (severe bone destruction).
* **Management:** remove loose bodies and resect abnormal synovium.""",
     "What nourishes the loose bodies?|Synovial fluid [DMR p743]",
     "What can CT detect in synovial chondromatosis?|Site of calcification and erosion into the middle cranial fossa [DMR p743]",
     "Which malignant lesion is in the differential?|Chondrosarcoma, which shows severe bone destruction [DMR p743]")

_new("om_m22_synovial_chondromatosis", {
    "id": "om_m22_loose_bodies_effusion",
    "title": "Articular Loose Bodies, Chondrocalcinosis (Pseudogout) and Joint Effusion",
    "badge": "Short Notes Model",
    "category": _CAT,
    "reading_time": "6 min read",
    "key_points": [
        "Loose bodies: joint mice, chondromatosis, pseudogout, tumoral calcinosis (DMR p743).",
        "Pseudogout: calcium pyrophosphate dihydrate crystals, unilateral, more in males (DMR p743).",
        "Its opacities are finer and more even than in chondromatosis (DMR p743).",
        "Effusion: wide joint space; bright signal on T2-weighted MRI (DMR p744).",
        "Effusion is most often seen with internal derangement (DMR p744)."
    ],
    "clinical_pearl": "Fluid is white on T2. A wide joint space without fever is effusion; with fever and tender nodes it is sepsis (DMR p744).",
    "sections": [
        _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Short Notes (5 Marks each):** (a) Articular loose bodies; (b) Chondrocalcinosis; (c) Joint effusion; (d) Gout versus pseudogout.
* **Brief Answers (2 Marks each):** (1) Crystals of pseudogout; (2) MRI sign of effusion; (3) Tumoral calcinosis; (4) Differential diagnosis of loose bodies.

### Say It Word for Word
* **Loose bodies:** "These are radiopacities of varying origin located in the synovium, within the capsule in the joint space or outside the capsule in soft tissue." *(DMR p743)*
* **Chondrocalcinosis:** "This is characterized by acute or chronic synovitis and precipitation of calcium pyrophosphate dihydrate crystals in the joint space." *(DMR p743)*
* **Effusion:** "Is an influx of fluid into the joint, usually as a result of trauma (hemorrhage) or inflammation (exudates)." *(DMR p744)*"""),
        _sec("2. Articular Loose Bodies", """### Sources *(DMR p743)*
They look like soft tissue calcifications around the condylar head.
1. Bone separated from joint parts: **joint mice** of degenerative disease.
2. Hyaline cartilage metaplasia: **synovial chondromatosis**.
3. Crystals: **pseudogout**.
4. **Tumoral calcinosis** with renal disease."""),
        _sec("3. Chondrocalcinosis (Pseudogout)", """### Features *(DMR p743-744)*
* Synonyms: pseudogout, calcium pyrophosphate dihydrate deposition disease. Gout deposits **urate** instead.
* Unilateral, more in **males**. Knee, wrist, hip, shoulder, elbow; TMJ rare. Asymptomatic, or pain and swelling.
* **Radiograph:** like synovial chondromatosis, but opacities are **finer and more evenly spread**. Bone erosions and denser condyle may be seen. CT detects erosion of the glenoid fossa.
* **Differential:** synovial chondromatosis, degenerative disease with joint mice, chondrosarcoma.
* **Management:** surgical removal of crystalline deposits; analgesics and anti-inflammatory drugs; **colchicine** for acute symptoms and prophylaxis."""),
        _sec("4. Joint Effusion", """### Features *(DMR p744)*
* Swelling, limited movement; pain in the TMJ, preauricular region or ear; feeling of **fluid in the ear**, tinnitus, hearing difficulty; difficulty in occluding posterior teeth.
* Commoner with **internal derangement**, but described in normal joints.
* **Radiograph:** widened space. **T2-weighted MRI:** bright white signal next to the disc.
* **Differential:** septic arthritis, which has signs of infection.
* **Management:** anti-inflammatory drugs; surgical drainage sometimes."""),
        _sec("5. Viva Pearls & Must-Draw", """* **Fine and even: pseudogout. Round and many: chondromatosis** *(DMR p743)*.

**Must-draw:** Fine crystals, round loose bodies and joint fluid around three condyles. """ + _VIEW),
    ],
    "comparisons": [
        _cmp("Gout versus Pseudogout (DMR p743-744)", "Feature|Gout|Pseudogout",
             "Crystal|Monosodium urate|Calcium pyrophosphate dihydrate",
             "Sex|Equal|Males",
             "Film|Punched out radiolucency|Fine even opacities in the joint space"),
        _cmp("Chondromatosis versus Pseudogout (DMR p743)", "Feature|Synovial chondromatosis|Pseudogout",
             "Opacities|One or several masses|Finer, evenly spread",
             "Nature|Cartilage metaplasia|Crystal deposit"),
    ],
    "must_draw": "Three joints: fine even specks (pseudogout), round bodies (chondromatosis), widened space with fluid (effusion).",
    "viva_questions": _vq(
        "Name four sources of articular loose bodies.|Joint mice, synovial chondromatosis, pseudogout and tumoral calcinosis [DMR p743]",
        "Which disease is linked with tumoral calcinosis?|Renal disease [DMR p743]",
        "Which crystals are seen in pseudogout?|Calcium pyrophosphate dihydrate [DMR p743]",
        "Which sex is more affected by pseudogout?|Males [DMR p743]",
        "Is TMJ involvement common in pseudogout?|No, it is rare [DMR p743]",
        "How do its opacities differ from chondromatosis?|They are finer and more evenly distributed [DMR p743]",
        "Which drug is used for prophylaxis in pseudogout?|Colchicine [DMR p744]",
        "What is joint effusion?|Influx of fluid into the joint from trauma or inflammation [DMR p744]",
        "Ear symptoms of effusion?|Sensation of fluid, tinnitus and hearing difficulty [DMR p744]",
        "How does fluid appear on T2-weighted MRI?|Bright white [DMR p744]",
        "With which disorder is effusion commonly seen?|Internal derangement [DMR p744]",
        "Main differential diagnosis of effusion?|Septic arthritis [DMR p744]"
    )
})

_new("om_m22_diagnostic_criteria", {
    "id": "om_m22_imaging",
    "title": "Imaging of the TMJ and Its Normal Radiographic Appearance",
    "badge": "15-Mark Essay Model",
    "category": _CAT,
    "reading_time": "11 min read",
    "key_points": [
        "Image for recent injury, sensory or motor change, severe restriction, acute bite change, bony or disc disease (DMR p721).",
        "CT for bone: ankylosis, fracture, tumor, degenerative disease (DMR p721).",
        "MRI is the method of choice for disc position (DMR p722).",
        "Normal disc: posterior band at 12 o'clock, mouth closed (DMR p722).",
        "Condyle to tympanic plate is the widest part of the space (DMR p721)."
    ],
    "clinical_pearl": "CT for bone, MRI for disc and fluid, arthrography for perforation and adhesion, isotope scan for growth activity (DMR p721-723, p757).",
    "sections": [
        _sec("1. Likely Exam Questions", _PRED + """
* **Long Essay (15 Marks):** Describe the imaging methods for the TMJ with their indications and findings.
* **Short Notes (5 Marks each):** (a) MRI of the TMJ; (b) Arthrography; (c) Normal radiographic appearance of the TMJ; (d) CT of the TMJ; (e) Significance of condylar position.
* **Brief Answers (2 Marks each):** (1) 12 o'clock position; (2) T2-weighted image in effusion; (3) Marrow edema; (4) Radioisotope scan in hyperplasia; (5) Limits of plain films."""),
        _sec("2. Normal Radiographic Appearance", """### Lateral Radiograph *(DMR p720-721)*
* **Fossa:** concave recess with the eminence at its front end. The **tympanic plate** behind gives it depth.
* **External auditory meatus:** oval or round radiolucency behind the tympanic plate.
* **Condyle:** in the anterior part of the concavity. The space between condyle and tympanic plate is **wider** than that to the eminence or the roof.
* Articular surface sharply convex with a flat **beveled** anterior surface, where it faces the eminence.
* **Neck:** straight, up and back in line with the posterior border of the ramus, or concave with the surface facing up and slightly forwards. The length looks greater with a deep sigmoid notch.
* **AP projection:** sometimes a concavity on the medial aspect of the neck.
* Even a perfect routine film may show **no abnormality**."""),
        _sec("3. Condylar Position and Its Meaning", """### Significance *(DMR p720)*
| Position | May indicate |
| :--- | :--- |
| **Mild or moderate eccentricity** | Significance not clear |
| **Marked eccentricity** | Usually an abnormality |
| **Inferior** (wide space) | Fluid or blood in the joint |
| **Superior** (space reduced or absent) | Loss, displacement or perforation of soft tissue parts |
| **Posterior** | Disc displacement |
| **Anterior** | Juvenile rheumatoid arthritis |

* Condylar position varies widely on plain films and tomograms, and joint space narrowing did not differ between patients with and without symptoms. So these films are of **little value** for disc position *(DMR p721)*."""),
        _sec("4. Indications and Methods", """### Indications *(DMR p721)*
Recent injury; sensory and motor abnormality; severe restriction of movement; acute change in occlusion; degenerative bone change; disc displacement. For most cases imaging has not proved valuable for directing treatment or predicting outcome.

### Methods *(DMR p721-723)*
| Method | Use |
| :--- | :--- |
| **Plain film** | Bone, gross change |
| **Tomography** | Degenerative joint disease |
| **Arthrography** | Radiopaque material into the lower (sometimes upper) space under fluoroscopy; shape, location and function of the disc in motion |
| **CT** | Ankylosis, fracture, bone tumor, degenerative disease. Direct lateral section needs an extra lateral table and a flexible neck |
| **MRI** | Disc position, effusion, marrow |
| **Radioisotope scan** | Condylar hyperplasia, raised metabolic activity; also positive in physiological remodeling |
| **SPECT** | Listed; no detail given |"""),
        _sec("5. MRI in Detail", """### Technique and Findings *(DMR p722-723)*
* **Planes:** open and closed mouth in the **oblique sagittal** plane, perpendicular to the long axis of the condyle; **coronal** for medial or lateral displacement.
* **Normal disc:** posterior band above the condyle at **12 o'clock**, mouth closed. Open: disc between condyle and eminence (normal or reducing) or still in front (non-reducing).
* **Signals:** cortical bone black, marrow lighter, disc dark. **T2** may link pain with effusion.
* **Marrow on T2:** increased signal is **edema**; reduced signal is **sclerosis or fibrosis**. Both together are most reliable for "osteoradionecrosis" (as printed; osteonecrosis seems meant).
* **Pigmented villonodular synovitis:** low signal on T1 and T2 from hemorrhagic by-products; almost pathognomonic."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Twelve o'clock is home** for the posterior band *(DMR p722)*.
* **Down means fluid, up means disc lost, back means disc forward** *(DMR p720)*.

**Must-draw:** Clock face over the condyle with normal and displaced posterior band; normal lateral TMJ film. """ + _VIEW),
    ],
    "comparisons": [
        _cmp("CT versus MRI of the TMJ (DMR p721-723)", "Feature|CT|MRI",
             "Best for|Bone|Disc, fluid, marrow",
             "Indication|Ankylosis, fracture, tumor|Disc displacement, effusion",
             "Mouth position|Not specified|Open and closed"),
        _cmp("Condylar Position (DMR p720)", "Position|Space|Suggests",
             "Inferior|Wide|Fluid or blood",
             "Superior|Narrow|Soft tissue loss or perforation",
             "Posterior|Narrow behind (extra)|Disc displacement"),
    ],
    "must_draw": "Clock diagram: posterior band at 12 o'clock (normal) and 10 o'clock (partial anterior displacement); labelled lateral TMJ film.",
    "viva_questions": _vq(
        "What is the method of choice for disc position?|MRI [DMR p722]",
        "Where is the posterior band in a normal closed joint?|Superior to the condyle at the 12 o'clock position [DMR p722]",
        "Which plane shows medial or lateral disc displacement?|Coronal [DMR p722]",
        "In which plane is the usual TMJ MRI taken?|Oblique sagittal, perpendicular to the long axis of the condyle [DMR p722]",
        "What does increased marrow signal on T2 mean?|Marrow edema [DMR p723]",
        "What does reduced marrow signal mean?|Sclerosis or fibrosis [DMR p723]",
        "Which disease has low signal on both T1 and T2?|Pigmented villonodular synovitis [DMR p723]",
        "Four indications for CT of the TMJ?|Ankylosis, fracture, bone tumor and degenerative disease [DMR p721]",
        "Into which space is contrast usually injected in arthrography?|The lower joint space [DMR p721]",
        "What does an inferiorly placed condyle suggest?|Fluid or blood in the joint space [DMR p720]",
        "What does a posteriorly placed condyle suggest?|Disc displacement [DMR p720]",
        "In which disease is the condyle placed anteriorly?|Juvenile rheumatoid arthritis [DMR p720]",
        "Which part of the normal joint space is widest?|Between the condyle and the tympanic plate [DMR p721]",
        "What is the round radiolucency behind the joint?|The external auditory meatus [DMR p721]",
        "What is radioisotope scanning used for?|To detect condylar hyperplasia and raised metabolic activity [DMR p723]"
    )
})

_dmr("om_m22_condylar_fracture", "Trauma to the Developing Condyle and Neonatal Fracture", """### Developing Condyle *(DMR p747)*
* Fracture during growth may damage the growth center; the degree of hypoplasia depends on the stage of development.
* Hemorrhage or effusion may form **bone** during healing: severe hypoplasia with limited function.

### Neonatal Fracture *(DMR p747)*
* **Forceps delivery** may fracture and displace the rudimentary condyle.
* Seen later as mandibular hypoplasia with undeveloped fossa and eminence.
* **Panoramic view:** **partly opened pair of scissors**, from overlap of the medially displaced "carrot shaped" condyle with the remnants of the neck.
* **Differential:** developmental hypoplasia. Usually diagnosed later in life.
* **Management:** the fracture is usually not treated; asymmetry is corrected by orthodontics and orthognathic surgery.

DMR refers other condylar fractures to its Chapter 33 *(DMR p747)*; see the topic **Fractures of the Mandibular Condyle**.""",
     "What causes neonatal condylar fracture?|Use of forceps during delivery [DMR p747]",
     "Radiographic sign of neonatal condylar fracture?|Partly opened pair of scissors [DMR p747]",
     "What decides the degree of hypoplasia after childhood fracture?|The stage of mandibular development at the time of injury [DMR p747]")

_dmr("om_m22_ankylosis", "What DMR Adds", """### Definition and Types *(DMR p747-748)*
* "Ankylosis in Greek means 'stiff joint'. This is a condition in which the condylar movement is limited due to an abnormal consolidation of the joint." (TOM p607: fusion of body part.)
* **True:** both **bony** (osseous bridge between condyle or ramus and temporal bone; partial or complete) and **fibrous** (soft tissue union, bone parts look normal). TOM p607 labels fibrous as "false"; keep both.
* **False:** muscle spasm, myositis ossificans, coronoid hyperplasia.

### Causes *(DMR p749-750)*
Unilateral: mostly trauma or infection. Bilateral: rheumatoid arthritis, rarely fractures. **In infancy: mostly birth injury.**

### Radiograph *(DMR p750-751)*
* **Fibrous:** irregular eroded surfaces, very narrow space, surfaces fit like a **jigsaw puzzle**; little or no movement; remodeling from repeated attempts to open.
* **Bony:** osseous bridge from a slender segment to a large mass that may fuse to the cranial base; secondary degenerative change.
* Compensatory **progressive elongation of the coronoid**; deep antegonial notch from muscle action in attempted opening; inhibited growth if before maturity.
* **Coronal CT** is the best method; CT is better than MRI.
* **Differential:** condylar tumor (no history of trauma, infection or joint disease). Fibrous ankylosis is hard to separate from false ankylosis.
* **Management:** remove the osseous bridge or create a **pseudarthrosis**.""",
     "What does a fibrous ankylosis look like on the film?|Irregular surfaces that fit like a jigsaw puzzle with a very narrow space [DMR p750]",
     "Best imaging for ankylosis?|Coronal CT [DMR p751]",
     "Usual cause of ankylosis in infancy?|Birth injury [DMR p750]",
     "What is created surgically to restore movement?|A pseudarthrosis [DMR p751]")

_dmr("om_m22_dislocation", "What DMR Adds", """### Features *(DMR p745-746)*
* "This is abnormal positioning of the condyle out of the mandibular fossa but within the joint capsule." Usually **bilateral** and anterior.
* **By course:** acute, chronic, recurrent.
* Causes: failed muscular coordination, subluxation, external trauma; may go with a condylar fracture.
* Some patients can reduce it themselves by manipulation.
* **Radiograph:** both condyles **anterior and superior to the summits** of the eminences.
* **Differential:** normal movement may pass the summit, so clinical information matters. Slight fracture dislocations are hard to see.
* **Management:** manual manipulation; surgery if function is not adequate.""",
     "Classify dislocation by course.|Acute, chronic and recurrent [DMR p745]",
     "Where are the condyles in bilateral dislocation?|Anterior and superior to the summits of the eminences [DMR p745]",
     "Why is clinical information needed to diagnose dislocation?|A normal condyle may also pass the summit of the eminence [DMR p745]")

_dmr("om_m22_subluxation", "What DMR Adds", """### Points *(DMR p746-747)*
* Radiograph: **excessive translation** from rest to wide open. **Differential:** normal range of motion. Management as in TOM: sclerosing agent, surgery, shortening of the temporalis tendon.
* **Subluxation (partial dislocation):** disc displaced **without** loss of surface contact between condyle, disc and eminence. **Luxation (complete):** **with** loss of contact and collapse of the articular space *(DMR p765)*.""",
     "What is luxation?|Complete dislocation of the disc with loss of surface contact and collapse of the articular space [DMR p765]",
     "Differential diagnosis of subluxation on the film?|Normal range of motion of the condyle [DMR p747]")

_dmr("om_m22_internal_derangement", "What DMR Adds: Definition and Clinical Points", """### Definition *(DMR p751)*
* "This is an abnormality in the position and sometimes the morphology of the articular disk that may interfere with the normal function."
* Direction: most often **anterior**; also anteromedial, medial, anterolateral. Lateral and posterior are **extremely rare**. (TOM p612: usually anteromedial.)
* **Cause unknown;** parafunction, jaw injury, whiplash and forced opening are implicated.
* Chronic displacement: disc loses its biconcave shape, becomes thick and fibrotic; degenerative disease and perforation follow.
* **Classification A:** condyle-disc complex (displacement, dislocation with and without reduction) and structural incompatibility (adhesions and adherences, altered form). **B:** anterior with reduction, anterior without reduction, intermittent locking, perforation.

### Clinical *(DMR p751-756)*
* Also found in **healthy volunteers**, so it could be a normal variant.
* Click on opening, softer click on closing; noise absent or crepitus in chronic non-reducing discs.
* Headache, closed or open locking. Patient may press medially on the joint to open past the lock.
* **Fibrous adhesions** form particularly after TMJ surgery.""",
     "Is disc displacement always a disease?|No, it is also found in healthy volunteers [DMR p751]",
     "Which displacements are extremely rare?|Lateral and posterior [DMR p751]",
     "What is non-reduction of the disc?|The disc stays displaced through the whole range of movement [DMR p751]")

_dmr("om_m22_internal_derangement", "What DMR Adds: Imaging Signs", """### Disc Displacement *(DMR p756-757)*
* Best by **arthrography or MRI**; plain films and tomograms cannot show the disc. Neither condylar position nor reduced motion at maximal opening is a reliable sign.
* **Anterior:** posterior band in front of its normal place above the head; bone articulates with the posterior band or retrodiscal tissue. Partial displacement: band at about **10 o'clock** (figure).
* **Anteromedial:** sagittal images show a normal disc medially and an anterior disc laterally.
* **Medial:** coronal images show the disc at the medial aspect of the condyle.

### Other Signs *(DMR p757)*
| Problem | Sign |
| :--- | :--- |
| **Reduction** | Videofluoroscopy: sudden movement of the disc on opening and back on closing, with reciprocal clicks |
| **Non-reduction** | Disc bends or deforms as the condyle pushes it. Fibrosis of the bilaminar zone may mimic the disc on MRI |
| **Perforation** | Not reliable on MRI. **Arthrography:** contrast flows from the lower to the upper space |
| **Adhesion** | Arthrography: **resistance to injection**; may tear adhesions and improve mobility. MRI: low signal tissue |
| **Deformity** | Enlarged posterior band to bilinear or biconvex outline |
| **Effusion** | High signal on T2 |""",
     "How is disc perforation shown?|Contrast flows from the lower to the upper joint space during arthrography [DMR p757]",
     "How are adhesions identified on arthrography?|By resistance to injection of contrast [DMR p757]",
     "What may mimic the disc on MRI?|Fibrotic change of the bilaminar zone [DMR p757]")

_dmr("om_m22_gout_steroid", "What DMR Adds on Steroids", """### Point *(DMR p760)*
Same as TOM: dose, potency and duration decide the effect. Triamcinolone raised synthesis and secretion of **parathyroid hormone** in animal studies, leading to degenerative change.""",
     "Which hormone did triamcinolone raise in animal studies?|Parathyroid hormone [DMR p760]")

_dmr("om_m22_tumors", "What DMR Adds on Benign Tumors", """### Types *(DMR p757)*
* **Most common intrinsic:** osteoma, osteochondroma, Langerhans histiocytosis, osteoblastoma. **Less common:** chondroblastoma, fibromyxoma, benign giant cell lesion, aneurysmal bone cyst.
* Ameloblastoma, odontogenic keratocyst and simple bone cyst of the ramus may reach the condyle.

### Features *(DMR p757-759)*
* Slow; noticed only when large. Swelling, pain, less movement, malocclusion; deviation to the **unaffected** side (TOM p616 prints affected side; keep both).
* **Coronoid tumors:** painless, progressive limitation.
* **Radiograph:** irregular condylar enlargement, bulbous, globular or **pedunculated**; altered trabeculae, lucent or dense areas.
* **Osteochondroma:** the most common benign tumor of condyle and coronoid; grows from the anterior or superior condyle; erodes adjacent bone.
* **Differential:** false ankylosis; condylar hyperplasia (shape better preserved); coronoid hyperplasia.
* **Management:** excision of the tumor, or of the condylar head or coronoid.""",
     "Most common benign tumor of the condyle?|Osteochondroma [DMR p759]",
     "From which part of the condyle does osteochondroma extend?|Anterior or superior [DMR p759]",
     "Main complaint in coronoid tumors?|Painless progressive limitation of movement [DMR p757]")

_dmr("om_m22_tumors", "What DMR Adds on Malignant Tumors", """### Types *(DMR p759)*
* More often **metastatic**: breast, kidney, lung, colon, prostate, thyroid.
* **Primary intrinsic (rare):** chondrosarcoma, osteogenic sarcoma, synovial sarcoma, fibrosarcoma of the capsule.
* **Extrinsic:** parotid malignancy, **rhabdomyosarcoma** (especially in children), carcinoma from skin, ear and nasopharynx.

### Features *(DMR p759-760)*
* May be asymptomatic, or mimic TMJ dysfunction; many are **treated only for dysfunction** and missed.
* **Radiograph:** bone destruction with ill-defined irregular margins; no tumor bone except in osteogenic sarcoma.
* **Chondrosarcoma:** indistinct lucent destruction with discrete soft tissue calcifications like loose bodies.
* **Metastasis:** non-specific destruction (prostate is the exception).
* **Differential:** severe degenerative disease destroys the **periphery** with osteophytes and no mass; malignancy destroys the **center**, without proliferation, with a mass. Pseudogout shows less destruction.
* **Management:** wide excision for primary; palliative radiotherapy and chemotherapy for metastasis.""",
     "Are malignant tumors of the condyle usually primary?|No, more often metastatic [DMR p759]",
     "Name four sources of metastasis to the TMJ.|Breast, kidney, lung and prostate [DMR p759]",
     "Which extrinsic malignancy is seen in children?|Rhabdomyosarcoma [DMR p759]",
     "How does malignancy differ from degenerative disease on the film?|Central destruction with a soft tissue mass and no proliferative change [DMR p760]")

_dmr("om_m22_mpds_features", "What DMR Adds", """### Definition and Etiology *(DMR p760-761)*
* "Myofascial Pain Dysfunction Syndrome is a pain disorder, in which unilateral pain is referred from the trigger points of the myofacial structures to the muscles of the head and neck."
* Constant dull ache, unlike the sudden sharp intermittent pain of **neuralgia**; mild to intolerable. Typical: zone of reference, trigger points, occasional associated symptoms, contributing factors.
* **Three groups of cause:** psychologic or central; occlusal or peripheral; intrinsic joint disorder.
* **View points:** occlusal (altered proprioception), periodontal (self-protective change in closure strains muscle), prosthetic (myotactic stretch reflex), orthodontic, emotional, psychophysiological.
* **Laskin's pain** is "moderate on rising in the morning" here (TOM p619: worse on arising). The first negative sign adds absence of **clinical** evidence.""",
     "Three groups of cause of MPDS in DMR?|Psychologic or central, occlusal or peripheral, and intrinsic joint disorder [DMR p760]",
     "How does MPDS pain differ from neuralgia?|Constant dull ache, not sudden sharp shooting pain [DMR p760]")

_new("om_m22_mpds_management", {
    "id": "om_m22_drugs_splints_arthrocentesis",
    "title": "TMJ Disorders: Drug Doses, Physiotherapy, Splints and Arthrocentesis (DMR)",
    "badge": "Short Essay Model",
    "category": _CAT,
    "reading_time": "10 min read",
    "key_points": [
        "NSAIDs for 14 to 21 days; muscle relaxants for short periods only (DMR p762).",
        "Heat 15 to 20 minutes, 4 times a day; ice 20 minutes, 4 times a day (DMR p762).",
        "Stabilization splint: 12 to 18 hours a day for 4 to 6 months (DMR p763).",
        "Relaxation splint: up to 4 weeks (DMR p763).",
        "Arthrocentesis: two 18 or 19 gauge needles in the superior space, Ringer lactate (DMR p763)."
    ],
    "clinical_pearl": "Arthrocentesis needs a way in and a way out: fluid pushed through the first needle must flow freely from the second (DMR p763).",
    "sections": [
        _sec("1. Likely Exam Questions", _PRED + """
* **Long Essay (15 Marks):** Discuss the conservative management of TMJ disorders with drug doses and splints.
* **Short Notes (5 Marks each):** (a) Arthrocentesis; (b) Occlusal splints; (c) Drugs in MPDS; (d) Physiotherapy; (e) Intra-articular injection.
* **Brief Answers (2 Marks each):** (1) Stabilization splint; (2) Relaxation splint; (3) Cryotherapy; (4) Ultrasound dose; (5) Post-arthrocentesis medication."""),
        _sec("2. Drugs", """### Medication *(DMR p762)*
Counsel first: explain the role of stress and parafunction, modify diet, prescribe home exercise.

| Drug | Dose as printed |
| :--- | :--- |
| **Aspirin** | 2 tablets (0.3 to 0.6 g), 3 to 4 times a day |
| **Piroxicam** | 10 to 20 mg, 3 to 4 times a day (as printed; the usual adult limit is 20 mg once a day: extra, check before use) |
| **Ibuprofen** | 200 to 600 mg, 3 times a day |
| **Pentazocine** | 50 mg, 2 to 3 times a day |
| **Valium or Librium** | 5 to 10 mg, 2 to 3 times a day |
| **Methocarbamol** | 500 mg, 2 to 3 times a day |
| **Amitriptyline** | 10 to 25 mg, 3 times a day or at bedtime |
| **Ketoprofen, diclofenac sodium, indomethacin** | Listed without dose |

* **NSAIDs** for **14 to 21 days**.
* **Muscle relaxants** only for short periods (sedation, addiction): chlorzoxazone, diazepam 2 to 5 mg or cyclobenzaprine 10 mg at bedtime for 10 days, or meprobamate 400 mg 3 times a day for 7 days.
* **Antidepressants** inhibit neurotransmitters in the CNS and promote endorphins ("endomorphins") and enkephalins.
* **Muscle injection:** 2 percent lignocaine or 0.05 percent bupivacaine (as printed), then stretch exercise. Ethyl chloride spray also relieves.
* **Intra-articular:** hydrocortisone with **0.5 cc of 2 percent lignocaine**; not routine, may be given **once a month** (TOM p620: 0.5 mL of 0.5 percent xylocaine)."""),
        _sec("3. Physiotherapy", """### Modalities *(DMR p762)*
| Method | Detail |
| :--- | :--- |
| **Heat** | 15 to 20 minutes, 4 times a day; more circulation, less muscle tension |
| **Ultrasound** | 0.7 to 1 watt per square cm for 10 minutes on alternate days; deep heat |
| **Cryotherapy** | Ice 20 minutes, 4 times a day; counter irritation |
| **Massage, vibrators** | Friction: brief ischemia then hyperemia; inactivates trigger points |
| **Vapocoolant** | Fluoromethane or ethyl chloride for 5 seconds, then gentle stretch; protect eyes, nose and ears |
| **Tetanizing, sinusoidal currents** | Fatigue the muscle; gradual rhythmic movement returns |
| **Electrogalvanic stimulation** | Wide voltage range; circulation without painful heating |
| **TENS** | Interferes with pain sensation in the brain; more blood flow |
| **Active stretch** | Open and close 10 times against resistance |

**Stress management** *(DMR p762-763)*: biofeedback (audio and visual), acupressure, acupuncture, yoga, hypnosis, Zen, transcendental meditation, deep breathing."""),
        _sec("4. Occlusal Splints", """### Uses *(DMR p763)*
Disengage the teeth; balanced joint-tooth stabilization; reduce spasm, contracture and hypersensitivity; improve vertical dimension; protect.

### Types *(DMR p763)*
| Feature | Stabilization splint | Relaxation splint |
| :--- | :--- | :--- |
| **Cover** | All maxillary occlusal and incisal surfaces | Maxillary incisors, with a platform for the lower incisors |
| **Wear** | **12 to 18 hours** a day, **4 to 6 months** | Short, up to **4 weeks** |
| **Review** | Every 2 weeks until the occlusion is stable and muscles are not tender | Not stated |
| **Purpose** | Less load on the retrodiscal area; removes interferences in bruxism | Disengages the teeth |"""),
        _sec("5. Arthrocentesis", """### Lavage of the Joint *(DMR p763)*
* **For:** limited opening with severe pain; patients refractory to medication, bite appliance, physiotherapy and manipulation.
* **Objectives:** improve disc mobility, eliminate inflammation, remove resistance to translation, early physiotherapy, eliminate pain.

### Technique
1. Patient **supine, head turned**; prepare the preauricular area.
2. Palpate the moving joint; mark two points: **articular fossa** and **eminence**.
3. **Auriculotemporal nerve block** with 0.5 mL of 2 percent lignocaine.
4. **18 or 19 gauge, 1.5 inch** needle into the **superior** compartment at the posterior mark.
5. Second similar needle at the eminence mark.
6. 10 cc syringe of **Ringer lactate** into the first needle; distends the space and flows out of the second like a fountain.

### After Care
Naproxen sodium **275 mg** 3 times a day and diazepam **2.5 to 5 mg** at bedtime for **2 weeks**; bite appliance at night; soft diet; physiotherapy from the next day to regain maximum mouth opening."""),
        _sec("6. Viva Pearls & Must-Draw", """* **Full splint for months, front splint for weeks** *(DMR p763)*.
* **Fossa in, eminence out** *(DMR p763)*.

**Must-draw:** Two needle arthrocentesis in the superior joint space. """ + _VIEW),
    ],
    "comparisons": [
        _cmp("Stabilization versus Relaxation Splint (DMR p763)", "Feature|Stabilization|Relaxation",
             "Coverage|All maxillary teeth|Maxillary incisors",
             "Duration|4 to 6 months|Up to 4 weeks",
             "Aim|Stable occlusion, less retrodiscal load|Disengage teeth"),
        _cmp("Heat versus Ice (DMR p762)", "Feature|Heat|Ice",
             "Time|15 to 20 minutes, 4 times a day|20 minutes, 4 times a day",
             "Effect|Circulation, sedation|Counter irritation"),
    ],
    "must_draw": "Superior joint space with two needles: inflow at the fossa mark and outflow at the eminence mark.",
    "viva_questions": _vq(
        "For how long are NSAIDs given?|14 to 21 days [DMR p762]",
        "Why are muscle relaxants used only briefly?|They cause sedation and addiction [DMR p762]",
        "Dose of ibuprofen?|200 to 600 mg three times a day [DMR p762]",
        "Dose of amitriptyline?|10 to 25 mg three times a day or at bedtime [DMR p762]",
        "How often may intra-articular hydrocortisone be given?|Once a month, not routinely [DMR p762]",
        "Dose of ultrasound?|0.7 to 1 watt per square cm for 10 minutes on alternate days [DMR p762]",
        "How long is ice applied?|20 minutes, 4 times a day [DMR p762]",
        "How long is a stabilization splint worn?|12 to 18 hours a day for 4 to 6 months [DMR p763]",
        "How long is a relaxation splint used?|Up to 4 weeks [DMR p763]",
        "What is arthrocentesis?|Lavage or irrigation of the joint cavity [DMR p763]",
        "Which compartment is entered in arthrocentesis?|The superior joint compartment [DMR p763]",
        "Which nerve is blocked for arthrocentesis?|The auriculotemporal nerve [DMR p763]",
        "Which solution is used?|Ringer lactate [DMR p763]",
        "What size of needle is used?|18 or 19 gauge, 1.5 inch long [DMR p763]",
        "Which drugs are given after arthrocentesis?|Naproxen sodium 275 mg thrice daily and diazepam at bedtime for 2 weeks [DMR p763]"
    )
})

_new("om_m22_drugs_splints_arthrocentesis", {
    "id": "om_m22_pain_trismus",
    "title": "TMJ Pain and Trismus",
    "badge": "Short Essay Model",
    "category": _CAT,
    "reading_time": "9 min read",
    "key_points": [
        "TMJ pain is deep, somatic and musculoskeletal: disc attachment, retrodiscal, capsular, arthritic (DMR p763).",
        "Retrodiscal pain: condyle pushed forward, posterior teeth of that side do not meet (DMR p765).",
        "Capsular pain comes with every translation (DMR p765).",
        "Trismus: motor disturbance of the trigeminal nerve with muscle spasm (DMR p765).",
        "Causes: traumatic, inflammatory, neoplastic, cystic, systemic, developmental, miscellaneous (DMR p764)."
    ],
    "clinical_pearl": "Slow painless loss of opening is a tumor until proved otherwise; painful loss after a mandibular block is usually muscle injury (DMR p764-765; the second half is extra).",
    "sections": [
        _sec("1. Likely Exam Questions & Definitions", _PRED + """
* **Long Essay (15 Marks):** Define trismus and classify its causes.
* **Short Notes (5 Marks each):** (a) Causes of trismus; (b) TMJ pain; (c) Retrodiscal pain; (d) Capsulitis; (e) Intra-articular causes of limited opening.
* **Brief Answers (2 Marks each):** (1) Lock jaw; (2) Drugs that cause trismus; (3) Systemic causes of trismus; (4) Disc interference pain; (5) Trotter's syndrome in trismus.

### Say It Word for Word
* **Trismus:** "This is defined as a motor disturbance of the trigeminal nerve, producing spasms of the muscles with difficulty in opening of the mouth." *(DMR p765)*
* **Synonyms:** mandibular hypomobility, lock jaw. It impairs chewing, swallowing and hygiene, and limits the dentist's access."""),
        _sec("2. TMJ Pain", """### Types of Arthralgic Pain *(DMR p763-765)*
| Type | Features |
| :--- | :--- |
| **Disc attachment** | Strain and inflammation of the discal ligaments that resist displacement; intermittent, with occlusal disharmony in maximum intercuspation |
| **Retrodiscal** | Condyle displaced posteriorly by overclosure from missing teeth, or trauma. Swelling then pushes the condyle **anteriorly**: acute malocclusion, contralateral premature contact of anterior teeth, **ipsilateral posterior disocclusion** |
| **Capsular (capsulitis)** | Pain each time the capsule is stretched by translation |
| **Arthritic** | Dull ache or burning with capsulitis and synovitis; occlusal pressure increases it. Loss of ramus height causes occlusal disharmony, in severe cases anterior open bite |

* **Internal derangement** is the most common disorder of the TMJ *(DMR p765)*.
* **Degenerative disease:** narrow space, flat condyle, anterior lipping. **Traumatic arthritis:** evidence of trauma or malocclusion from fracture. **Periarticular inflammation:** trauma or otitis media.
* **Neoplasm:** slow progressive immobilization **without pain**; early signs resemble fibrous ankylosis *(DMR p765)*."""),
        _sec("3. Trismus: Traumatic and Inflammatory Causes", """### A. Traumatic *(DMR p764)*
* **Intra-articular:** trauma to growth center, disc, capsule or temporomandibular ligament; monoarticular arthritis like spasm or subluxation from chronic malocclusion; fracture with or without dislocation of the head; ankylosis; foreign bodies.
* **Extra-articular:** muscle trauma, extraction trauma, **faulty mandibular block**, fracture of coronoid, zygomatic arch or styloid process, misplaced fixative or augmentative device, scar tissue.

### B. Inflammatory *(DMR p764)*
* **Intra-articular:** pyogenic infection, rheumatic fever, rheumatoid arthritis, gout, tuberculosis, syphilis, actinomycosis, osteomyelitis, synovitis.
* **Extra-articular:** **pericoronitis**, osteomyelitis, dentoalveolar abscess, mandibular infection (tuberculosis, syphilis, actinomycosis), cancrum oris, abscess of infratemporal, lateral pharyngeal, submasseteric and pterygomandibular spaces, phosphorus necrosis, quinsy, otitis media, mumps, acute generalized stomatitis, angular cheilitis, pharyngitis, parotitis."""),
        _sec("4. Trismus: Other Causes", """### C. Neoplastic *(DMR p764)*
* **Intra-articular, benign:** osteoma, chondroma, osteochondroma, myxoma, benign giant cell tumor, Trotter's syndrome (as printed). **Malignant:** osteosarcoma, chondrosarcoma, fibrosarcoma, metastatic carcinoma.
* **Extra-articular:** tumors of mandible and maxilla (premolar and molar region), nasopharynx, maxillary sinus, parotid.

### D. Cystic *(DMR p764)*
Large cysts of the mandible, ramus and posterior maxilla.

### E. Systemic *(DMR p764)*
**Tetanus**, tetany, fibrous dysplasia, Paget's disease, acromegaly, epilepsy and hysteria, hydrophobia, sudden shock (physical, chemical, electrical), hemorrhage, brain tumors, scleroderma, strychnine poisoning, myelofibrosis, amyotrophic lateral sclerosis, hypocalcemia.

### F. Congenital or Developmental *(DMR p764)*
Condylar hyperplasia; coronoid exostosis; hyperplasia of coronoid or zygomatic arch; fusion of coronoid with zygomatic arch; absent coronoid; **arthrogryposis multiplex congenita** (multiple muscle contractions, rigid joints, atrophy, fusiform extremities, ligament contractures); fusion of maxillary and mandibular processes; unilateral jaw hyperplasia.

### G. Miscellaneous *(DMR p764)*
**Oral submucous fibrosis**, osteoradionecrosis, myositis ossificans, disuse atrophy, MPDS, facial burns with keloid and scar, dystrophic epidermolysis bullosa, catalepsy, trichinosis (infected pork), drugs (**metoclopramide, phenothiazine**: extrapyramidal reactions)."""),
        _sec("5. Viva Pearls & Must-Draw", """* **TINCS-DM:** Traumatic, Inflammatory, Neoplastic, Cystic, Systemic, Developmental, Miscellaneous *(memory aid is extra)*.
* **Swollen pad opens the bite behind** *(DMR p765)*.

**Must-draw:** Chart of the seven groups of trismus, each split into inside and outside the joint. """ + _VIEW),
    ],
    "comparisons": [
        _cmp("Retrodiscal versus Capsular Pain (DMR p765)", "Feature|Retrodiscal|Capsular",
             "Source|Retrodiscal pad|Fibrous and synovial capsule",
             "Trigger|Posterior displacement of the condyle|Translation stretches the capsule",
             "Occlusion|Ipsilateral posterior disocclusion|No change stated"),
        _cmp("Intra-articular versus Extra-articular Trismus (DMR p764)", "Group|Intra-articular|Extra-articular",
             "Traumatic|Condylar fracture, ankylosis|Faulty block, coronoid or arch fracture",
             "Inflammatory|Septic or rheumatoid arthritis|Pericoronitis, space abscess",
             "Neoplastic|Osteochondroma, chondrosarcoma|Nasopharynx, antrum, parotid"),
    ],
    "must_draw": "Wheel of seven causes of trismus around a mouth with limited opening.",
    "viva_questions": _vq(
        "Define trismus.|Motor disturbance of the trigeminal nerve producing muscle spasm with difficulty in opening the mouth [DMR p765]",
        "Two synonyms of trismus?|Mandibular hypomobility and lock jaw [DMR p765]",
        "Four types of TMJ arthralgic pain?|Disc attachment, retrodiscal, capsular and arthritic [DMR p763]",
        "What causes retrodiscal pain?|Posterior displacement of the condyle from overclosure or trauma [DMR p765]",
        "Bite change in retrodiscal inflammation?|Ipsilateral posterior disocclusion with contralateral anterior contact [DMR p765]",
        "When does capsular pain occur?|Whenever translation stretches the capsule [DMR p765]",
        "Most common disorder of the TMJ according to DMR?|Internal derangement [DMR p765]",
        "How do neoplasms of the joint present?|Slow progressive immobilization without pain [DMR p765]",
        "Seven groups of causes of trismus?|Traumatic, inflammatory, neoplastic, cystic, systemic, developmental and miscellaneous [DMR p764]",
        "Dental injection fault that causes trismus?|A faulty mandibular block [DMR p764]",
        "Name three space infections with trismus.|Submasseteric, pterygomandibular and lateral pharyngeal [DMR p764]",
        "Which poison causes trismus?|Strychnine [DMR p764]",
        "Two drugs that may cause trismus?|Metoclopramide and phenothiazine [DMR p764]",
        "Which oral premalignant condition is in the miscellaneous group?|Oral submucous fibrosis [DMR p764]"
    )
})

# Number the sections of every topic in order once both books are merged.
for _c in CHAPTERS:
    for _i, _s in enumerate(_c["sections"], 1):
        _s["title"] = f"{_i}. " + _s["title"].split(". ", 1)[1]
