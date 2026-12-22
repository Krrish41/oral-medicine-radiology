# -*- coding: utf-8 -*-
"""
Oral Medicine and Radiology Pro - Part B: Radiology
DMR Reference Chapter 7: Ideal Radiographs (PDF pages 98-108)

Essay topics:
1. The Ideal Radiograph: Density, Contrast and the Characteristic Curve
2. Geometric Characteristics: Sharpness, Penumbra, Magnification and Distortion
3. Anatomical Accuracy, Radiographic Coverage and Image Quality
"""

CHAPTERS = [
    {
        "id": "rad_r07_density_contrast",
        "title": "The Ideal Radiograph: Visual Characteristics - Density, Contrast and the Characteristic Curve",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Films and Processing",
        "reading_time": "14 min read",
        "key_points": [
            "Ideal radiograph: great deal of information, proper density and contrast, sharp outlines, same shape and size as the object (DMR Reference, p98).",
            "Characteristics: A visual (density, contrast); B geometric (sharpness, magnification, distortion); C anatomical accuracy; D adequate coverage (p98).",
            "Density = overall blackness; first degree factors mA, exposure time, kVp, source film distance; second degree factors subject thickness, development, film type, screens, grids, filtration, fog (p98-99).",
            "Density varies directly with mA and time (mAs), with the square of kVp and inversely with the square of the source film distance: Density = (kVp)2 x mA x S / [(S-F) distance]2 (p99).",
            "Optical density = log10 (I0 / It); D = 0 passes 100 percent, D = 1 passes 10 percent, D = 2 passes 1 percent; useful range about 0.3 to 2 (p100).",
            "Characteristic (H and D) curve: Hurter and Driffield, 1890; best diagnostic value on the straight portion, 0.6 to 3 optical density units (p100).",
            "Contrast = difference in blackness between adjacent areas; kVp is the only exposure factor with a direct influence on contrast (p100-101).",
            "Short scale (low kVp, high contrast, black and white) versus long scale (high kVp, low contrast, many greys); shown with a penetrometer or stepwedge (p101)."
        ],
        "clinical_pearl": "mAs is the dial for blackness and kVp is the dial for greyness: change mAs and the film gets darker or lighter with no obvious change in contrast; change kVp and you change contrast and density together - so fix the kVp for the contrast you want, then trim the density with mAs.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Define an ideal radiograph and describe its visual characteristics. Discuss the factors that affect density and contrast of a dental radiograph.
* **Short Notes (5 Marks each):** (a) Factors affecting radiographic density; (b) Radiographic contrast and scale of contrast; (c) Characteristic curve; (d) Relationship between contrast and density; (e) Radiolucent and radiopaque.
* **Brief Answers (2 Marks each):** (1) Define optical density; (2) Useful range of film density; (3) Which exposure factor controls contrast; (4) Short scale contrast is produced by which kVp; (5) What is a penetrometer.

### Formal Verbatim Definitions *(DMR Reference)*
> **Ideal radiograph:** "An ideal radiograph is one that provides a great deal of information, the image exhibits proper density and contrast, has sharp outlines and is of the same shape and size as the object being radiographed." *(p98)*

> **Ideal radiograph (HM Worth):** "An Ideal Radiograph is one which has desired density and overall blackness and which shows the part completely without distortion with maximum details and has the right amount of contrast to make the details fully apparent". *(p98)*

> **Radiolucent:** "Radiolucent refers to that portion of a processed radiograph that is dark or black. A structure that appears radiolucent on a radiograph lacks density and permits the passage of the X-ray beam with little or no resistance, e.g. air space, pulp tissue." *(p98)*

> **Radiopaque:** "Radiopaque refers to that portion of the radiograph that appears light or white. Radiopaque structures are dense and absorb or resist the passage of the X-ray beam, e.g. enamel, dentin and bone." *(p98)*

> **Density:** "It is the overall blackness or darkness of a dental radiograph." *(p98)* "Density is this degree of silver blackening." *(p98)*

> **Contrast:** "It is the difference in the degree of blackness (densities) between adjacent areas on a dental radiograph." *(p100)*

> **Characteristic curve:** "A graphic plot of relationship between film density and exposure is called a Characteristic Curve or H and D Curve after Hurter and Driffield who first described this relationship in 1890." *(p100)*

> **Radiographic noise:** "It is the appearance of uneven density of a uniformly exposed radiographic film. It is seen on a small area of film as localized variations in density. The primary cause is radiographic mottle." *(p99)*

> **Film latitude:** "It is measured as a range of exposures that can be recorded as distinguishable densities on a film." *(p99)*"""
            },
            {
                "title": "2. Classification: Characteristics of an Ideal Radiograph",
                "content": """### Characteristics of an Ideal Radiograph *(DMR Reference, p98)*
| Group | Characteristic | Notes |
| :--- | :--- | :--- |
| **A. Visual** | i. Density; ii. Contrast | Dealt with in this topic |
| **B. Geometric** | i. Sharpness or detail, resolution or definition; ii. Magnification; iii. Distortion | See the geometric characteristics topic |
| **C. Anatomical accuracy** | Images reproduced in their true relationship | See the anatomical accuracy topic |
| **D. Adequate coverage** | Anatomic region of interest fully included | See the anatomical accuracy topic |

### Basic Principle *(p98)*
* The radiographic image is a **two dimensional representation of a three dimensional object**. To get maximum value the clinician must **mentally reconstruct an accurate three dimensional image** of the anatomical structures of interest.
* Two terms describe the black and white areas viewed: **radiolucent** and **radiopaque** (definitions above).
* A radiograph with **correct density** lets the radiographer view **black areas (air spaces), white areas (enamel, dentin, bone) and gray areas (soft tissue)** *(p99)*. If too dark, the images **cannot be visually separated** from each other."""
            },
            {
                "title": "3. Density: Mechanism and Factors Affecting It",
                "content": """### What Density Is *(DMR Reference, p98)*
Viewed against a light source, the relative transparency of an area depends on the **distribution of black silver particles in the emulsion**. **Darker areas = heavier deposits of black silver particles.**

### First Degree Factors *(p98-99)*
| Factor | Effect on density | Rule |
| :--- | :--- | :--- |
| **a. Milliamperage (mA)** | More X-rays reach the film | If mA increases, density increases; if mA decreases, density decreases; **density varies directly and proportionately as the milliamperage or tube current** |
| **b. Exposure time** | More total X-rays reach the film | Increase time = increase density; decrease time = decrease density. **Exposure time and milliamperage are interchangeable and considered a single factor - mAs** |
| **c. Operating kilovoltage peak (kVp)** | Higher energy, greater penetration | If kVp increases, density increases; **density varies directly with the square of the relative kVp: D proportional to (kVp)2**. *Thumb rule: an increase of 10 kVp doubles the output of the machine* |
| **d. Source film distance** | Beam intensity falls with distance | Intensity varies **inversely as the square of the (S-F) distance**, so density varies inversely as the square of the S-F distance |

**Formula as printed (p99):** Density = (kVp)2 x mA x S / [(S-F) distance]2 *(the symbol S in the numerator is not defined on the page; read as exposure time in seconds - unsure, recorded)*.

### Second Degree Factors *(p99)*
| Factor | Effect |
| :--- | :--- |
| **a. Subject thickness** | Fewer X-rays reach the film with more soft tissue or thick dense bone: **subject thickness up = density down**; thickness down = density up. mA, kVp or time can be adjusted to compensate |
| **b. Development conditions** | Film light or dark if **under or over developed** |
| **c. Type of film** | **Film speed** - high speed films need less mAs for a density change; **film latitude** - range of exposures recorded as distinguishable densities; **radiographic noise** - uneven density of a uniformly exposed film, primary cause radiographic mottle |
| **d. Screens** | **Require less mAs** for a density change |
| **e. Grids** | **Require more mAs** for a density change |
| **f. Amount of filtration** | **Reduction of added filtration increases** the number of photons reaching the film, so density increases |
| **g. Fog** | Undesirable darkening of the film |

### Exposure Adjustments for Patient and Pathology *(p99)*
* **Suspected destruction - exposure time decreased. Suspected deposition - exposure time increased.**
* **Fair skinned individuals:** increased circulation of blood per unit area of skin; blood contains calcium ions, so **increase exposure time** and use a **lower kVp and/or mA**.
* **Obese patients:** increased fat deposition, so **increase exposure time** and use a **higher kVp and/or mA**.
* **Small patient with narrow facial bone structure:** use the **next lower kVp and/or mA**.
* **Edentulous patient:** use the **next lower kVp and/or mA**.

### Degree of Desired Density *(p99-100)*
A matter of individual preference. A dental radiograph has the correct density when the dentist can see a **faint outline of the soft tissues in edentulous spaces or distal to the third molar teeth** when viewed under routine conditions."""
            },
            {
                "title": "4. Optical Density and the Characteristic (H and D) Curve",
                "content": """### Optical Density *(DMR Reference, p100)*
Optical density = log10 (I0 / It), where **I0** = intensity of incident light (for example from the view box) and **It** = intensity of light transmitted by the film.
| Optical density D | Light transmitted |
| :--- | :--- |
| **D = 0** | **100%** |
| **D = 1** | **10%** |
| **D = 2** | **1%** |

* In routine radiographs the **useful range of film density is approximately 0.3 (very light) to 2 (very dark)**. Beyond these limits the image has **no diagnostic value**.

### Characteristic Curve (Fig. 7.1) *(p100)*
* Plot of **film density against exposure**; also the **H and D curve** after **Hurter and Driffield, 1890**.
* The curve is **typical of a screen-film combination** and reveals information about **film contrast, speed and latitude**.
* As exposure increases, density also increases.
* The film has **greatest diagnostic value at the relatively straight portion** of the graph, **between 0.6 and 3 optical density units** (as printed; compare the 0.3 to 2 useful range above - both kept).
* Figure 7.1 caption: characteristic curve of **direct exposure film**; the **contrast (slope of the curve) is greater in the high density region than in the low density region**."""
            },
            {
                "title": "5. Contrast: Film Contrast, Subject Contrast, kVp and Scale",
                "content": """### Definition and Types *(DMR Reference, p100)*
* **High contrast** - very dark and very light areas, strikingly different. **Low contrast** - many shades of gray.
* Dental radiography prefers **a compromise between low and high contrast**.
* **Overall contrast = film contrast + subject contrast.**

### a. Film Contrast *(p100-101)*
**Inherent qualities of the film** (set by the manufacturer, cannot be changed by the radiographer):
* **Fast film** needs less exposure but gives **decreased contrast and sharpness**.
* **Double coated film** with less exposure produces **decreased contrast**.
* Films with a **thicker emulsion layer** need more developing time and give **increased contrast**.

**Film processing** (under the radiographer's control):
* **Increase in developing time = increased contrast.**
* **Increase in developer temperature = increased contrast.**
* **Only Elon (metol)** in the developer gives **indistinct contrast**; **only Hydroquinone** gives a **harsh black and white image**; a **combination of Elon and Hydroquinone** gives better results and adequate contrast.
* **Film fog** smothers the film with a dull gray shadow, giving **very poor contrast**.

### b. Subject Contrast *(p101)*
Determined by **thickness**, **density** and **composition (atomic number)** of the subject; controlled by regulating the **kVp**.
* **kVp above 90 = decreased subject contrast**, many shades of gray.
* **kVp 65 to 70 = increased subject contrast**, distinct black and white.

### c. Operating kVp *(p101)*
**The only exposure factor with a direct influence on the contrast of a dental radiograph.** Increase kVp - more energy, more penetrating power, less variation in tissue densities recorded, many shades of gray, **decreased contrast**. Decrease kVp - many areas of black and white, **increased contrast**.

### d. Exposure Time *(p101)*
Increase in time produces increased contrast, but any **excessive increase or decrease may decrease contrast**.

### Scale of Contrast *(p101)*
| Scale | How produced | Appearance |
| :--- | :--- | :--- |
| **Short scale contrast** | **Decreasing the kVp** | Black and white areas, **high contrast** |
| **Long scale contrast** | **Increasing the kVp** | Many shades of gray, **low contrast** |

* Illustrated with a **penetrometer** - a radiographic testing device made of **aluminum, built up in steps** (stepwedge, Figs 7.2 and 7.3). Radiographs at **40 kVp** are predominantly black and white (short scale); at **100 kVp** show many shades of gray (long scale).

### Worked Example of the Compromise *(p102)*
* Enamel has the **highest density of all body tissues**, but in mandibular posterior teeth the X-rays must penetrate **8 mm of bone**, and changes in the thin **lamina dura** must also be recorded.
* Intraoral film density is therefore a **compromise between a less exposed film that shows periodontal lesions optimally and a more exposed film that shows carious lesions clearly**.
* X-rays are absorbed **proportional to the total mass** traversed: a small amount of enamel can absorb as much as a large amount of soft tissue - for example the shadow of the **nose and lips** on intraoral radiographs.

### Relationship Between Contrast and Density *(p102)*
* **When contrast is altered, density also changes. When density is altered by itself, there is no obvious change in contrast.**
* A change in **kVp** changes **both** contrast and density; a change in **mA alone does not change contrast**.
* **mAs is the prime factor controlling density** but not a controlling factor in contrast."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Radiolucent = black = air space, pulp; radiopaque = white = enamel, dentin, bone** (p98).
* **mAs = density; kVp = contrast (and density)** (p100-102).
* **D proportional to kVp squared; 10 kVp rise doubles output** (p99).
* **D = 0, 1, 2 transmit 100, 10, 1 percent of light** (p100).
* **Useful density 0.3 to 2; straight portion 0.6 to 3** (p100).
* **H and D curve: Hurter and Driffield 1890** (p100).
* **Short scale = low kVp (40 kVp), long scale = high kVp (100 kVp); penetrometer = aluminum stepwedge** (p101).
* **kVp above 90 = low subject contrast; 65-70 = high** (p101).
* **Fair skinned or edentulous or small: lower kVp/mA; obese: higher** (p99).

**Must-draw:** characteristic (H and D) curve - film density on the vertical axis, exposure on the horizontal axis, and the relatively straight portion marked as the zone of greatest diagnostic value (extra, not in the source: label the lower curved part the toe and the upper curved part the shoulder); beside it a stepwedge radiographed at 40 kVp (few steps, black and white) and at 100 kVp (many grays). View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "First Degree versus Second Degree Density Factors (DMR p98-99)",
                "headers": ["Group", "Factors", "Effect on density"],
                "rows": [
                    ["First degree", "mA, exposure time, kVp, source film distance", "mA and time directly; kVp as its square; distance inversely as its square"],
                    ["Second degree", "Subject thickness, development, type of film, screens, grids, filtration, fog", "Thickness up = density down; screens need less mAs; grids need more mAs; less added filtration = more density"]
                ]
            },
            {
                "title": "Short Scale versus Long Scale Contrast (DMR p101)",
                "headers": ["Feature", "Short scale", "Long scale"],
                "rows": [
                    ["kVp", "Decreased (for example 40 kVp; 65-70 kVp)", "Increased (for example 100 kVp; above 90 kVp)"],
                    ["Appearance", "Black and white areas", "Many shades of gray"],
                    ["Contrast", "High", "Low"],
                    ["Fig. 8.25 note (p117)", "-", "Long scale is the contrast preferred by dentists (low kVp gives high contrast, Fig. 8.24)"]
                ]
            },
            {
                "title": "Effect of Developer Agents on Contrast (DMR p100-101)",
                "headers": ["Agent", "Result"],
                "rows": [
                    ["Elon (metol) only", "Indistinct contrast"],
                    ["Hydroquinone only", "Harsh black and white image"],
                    ["Elon plus hydroquinone", "Better results and adequate contrast"],
                    ["Film fog", "Dull gray shadow; very poor contrast"]
                ]
            }
        ],
        "must_draw": "Characteristic (H and D) curve of film density against exposure with the relatively straight portion (0.6 to 3 optical density units, greatest diagnostic value) marked, plus a stepwedge at 40 kVp (short scale) and 100 kVp (long scale).",
        "viva_questions": [
            "Define an ideal radiograph. (Answer: One that provides a great deal of information, proper density and contrast, sharp outlines and the same shape and size as the object [p98].)",
            "List the characteristics of an ideal radiograph. (Answer: Visual - density, contrast; geometric - sharpness, magnification, distortion; anatomical accuracy; adequate coverage [p98].)",
            "What is radiolucent and radiopaque? (Answer: Radiolucent is dark or black, lacks density, passes the beam - air space, pulp; radiopaque is light or white, absorbs the beam - enamel, dentin, bone [p98].)",
            "Define density. (Answer: The overall blackness or darkness of a radiograph - the degree of silver blackening [p98].)",
            "Name the first degree factors affecting density. (Answer: mA, exposure time, kVp, source film distance [p98-99].)",
            "How does kVp affect density? (Answer: Directly, in proportion to the square of the relative kVp [p99].)",
            "What does a 10 kVp increase do? (Answer: Doubles the output of the machine - thumb rule [p99].)",
            "How does source film distance affect density? (Answer: Inversely as the square of the S-F distance [p99].)",
            "Give the density formula as printed. (Answer: Density = (kVp)2 x mA x S / [(S-F) distance]2 [p99].)",
            "Effect of screens and grids on the mAs needed? (Answer: Screens need less mAs; grids need more [p99].)",
            "How is exposure adjusted for destruction and deposition? (Answer: Destruction - decrease time; deposition - increase time [p99].)",
            "How is exposure adjusted for an obese and for an edentulous patient? (Answer: Obese - longer time, higher kVp/mA; edentulous - next lower kVp/mA [p99].)",
            "Write the optical density formula. (Answer: log10 of incident light intensity over transmitted light intensity [p100].)",
            "What percentage of light passes at D = 0, 1 and 2? (Answer: 100, 10 and 1 percent [p100].)",
            "Useful range of film density? (Answer: About 0.3 to 2 [p100].)",
            "Who described the characteristic curve and when? (Answer: Hurter and Driffield, 1890 [p100].)",
            "Where is the film most diagnostic on the curve? (Answer: The relatively straight portion, 0.6 to 3 optical density units [p100].)",
            "Which exposure factor directly controls contrast? (Answer: kVp [p101].)",
            "What are short and long scale contrast? (Answer: Short scale - low kVp, black and white, high contrast; long scale - high kVp, many grays, low contrast [p101].)",
            "What is a penetrometer? (Answer: A radiographic testing device made of aluminum built up in steps - a stepwedge [p101].)",
            "What happens to contrast if only mA is changed? (Answer: No noticeable change; mAs controls density, not contrast [p102].)"
        ]
    },
    {
        "id": "rad_r07_geometric_characteristics",
        "title": "Geometric Characteristics: Sharpness (Penumbra, Five Types of Unsharpness), Magnification and Distortion",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Films and Processing",
        "reading_time": "16 min read",
        "key_points": [
            "Geometric alterations arise because X-rays come from an area not a point, travel in diverging lines, and a 2-D image represents a 3-D object (DMR Reference, p102).",
            "Sharpness = capability to reproduce distinct outlines; penumbra = the fuzzy unclear area around an image, from pene (almost) + umbra (shadow) (p102).",
            "Unsharpness types: geometric, motion, film, fog, intensifying screen (p102).",
            "Geometric unsharpness: smaller focal spot, smallest object film distance, largest target object distance; Ug = F x d / D (p102-103).",
            "Faster film = bigger grain = less sharpness; double coated film = parallax unsharpness; scatter controlled by collimation, filtration, lead backed packets, grids (p103-104).",
            "Magnification: longer PID = less; shorter object film distance = less; screens add some; percentage formula and S1/S2 = S-O/S-F rule (p105-106).",
            "Distortion = variation in true size and shape from unequal magnification; causes object-film alignment and beam angulation (p106).",
            "Vertical angulation increased = shortening; decreased = elongation; horizontal angle off = overlapping (p106)."
        ],
        "clinical_pearl": "The lingual cusps look sharper than the buccal cusps on an intraoral film because they sit closer to the film - the same penumbra rule (small object film distance = sharp) you apply when you ask for a long PID and a film pressed against the teeth.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe the geometric characteristics of a dental radiograph. Discuss the factors controlling sharpness, magnification and distortion.
* **Short Notes (5 Marks each):** (a) Penumbra; (b) Geometric unsharpness and its control; (c) Motion unsharpness; (d) Magnification and its formula; (e) Dimensional distortion - foreshortening and elongation; (f) Role of grids in radiography.
* **Brief Answers (2 Marks each):** (1) Define sharpness; (2) Meaning of penumbra; (3) Normal focal spot size; (4) Effect of long PID; (5) Why are lingual cusps sharper than buccal cusps.

### Formal Verbatim Definitions *(DMR Reference)*
> **Sharpness:** "Refers to the capability of X-rays to reproduce distinct outlines of an object or to reproduce the smallest details of an object on a dental radiograph." *(p102)* Also referred to as detail, resolution or definition.

> **Penumbra:** "The fuzzy, unclear area that surrounds a radiographic image is termed 'Penumbra'. Penumbra is derived from two latin words; 'pene' meaning almost and 'umbra' meaning shadow." *(p102)*

> **Umbra:** "Umbra is defined as that part of the shadow where all light is absorbed, or area of total darkness." *(p102)*

> **Penumbra (definition):** "Penumbra is defined as that part of the shadow of an object which is larger than a point and yet represents a single point of the object. It is thus the unsharpness of the image seen at the edge of the image." *(p102)*

> **Magnification:** "This refers to a radiographic image that appears larger than the actual size of the object it represents. This results because of the divergent path of the X-rays from the focal spot." *(p105)*

> **Dimensional distortion:** "Dimensional distortion of a radiographic image is a variation in the true size and shape of the object being recorded. A distorted image results from the unequal magnification of different parts of the same object." *(p106)*

> **Grid:** "A grid is a sheet of radiolucent material in which strips of lead are embedded. It is placed between the object and the film and allows only the X-rays which originate from the anode to pass through the object, without any change in direction to reach the film." *(p104)*"""
            },
            {
                "title": "2. Causes of Geometric Alteration and Sharpness",
                "content": """### Why Geometric Characteristics Change *(DMR Reference, p102)*
1. X-rays originate from a **definite area rather than a point source**.
2. X-rays **travel in diverging straight lines** from their source - an important source of **magnification**.
3. Dental radiographs are a **two dimensional representation of three dimensional structures**, causing **unequal magnification** of different parts because of the varying distances of the parts from the film.

### Sharpness *(p102)*
A certain degree of unsharpness is present in **all** dental radiographs.

### Factors Controlling Sharpness - Classification *(p102)*
| Type of unsharpness | Contributing factors |
| :--- | :--- |
| **a. Geometric** | Size of the focal spot; object film distance; target film distance |
| **b. Motion** | Patient; tube; film |
| **c. Film** | Grain size; single and double emulsion; film thickness |
| **d. Fog** | Scattered radiation; unsafe safe light in the darkroom; chemical fog |
| **e. Intensifying screen** | Crystal size; back screen scatter; mottle |"""
            },
            {
                "title": "3. Geometric, Motion and Film Unsharpness",
                "content": """### a. Geometric Unsharpness *(DMR Reference, p102-103; Figs 7.4 to 7.6)*
Due to **criss-crossing of rays at the edges of the object**, giving a fuzzy image border.
* **Size of the focal spot:** the **smaller the focal spot, the sharper the image**. If a **"point source"** is used (normal focal spot size **0.6 mm2 to 1 mm2**) **no unsharpness** is produced. *(Fig. 7.4: decreasing the angle of the target perpendicular to the long axis of the electron beam decreases the actual focal spot size, decreases heat dissipation and thereby tube life, and also decreases the effective focal spot size, increasing sharpness.)*
* **Object film distance:** should be **as small as possible** (Fig. 7.5).
* **Target object distance:** should be **as large as possible** (Fig. 7.6).

**Width of the zone of geometric unsharpness (penumbra):**
> **Ug = F x d / D**
where **Ug** = penumbra size; **F** = focal spot size; **D** = source to object distance in inches; **d** = object to film distance in inches. *(p103)*

* Structures **closest to the film have greater sharpness**: the **lingual cusps of teeth are sharper than the buccal cusps** on a dental radiograph (p103).

### b. Motion Unsharpness *(p103)*
Any movement of the **patient, tube or film** causes unsharpness. **Decreasing the exposure time** gives less time for movement and gives more sharpness.

### c. Film Unsharpness *(p103-104)*
* **Grain size:** composition of the emulsion influences sharpness. **Faster film speed = bigger grain size of the crystal = decreased image sharpness**, because larger crystals do not produce image outlines as well demarcated as smaller crystals.
* **Single and double emulsion and film thickness (Fig. 7.7):** double coated films are thicker and produce **unsharpness due to parallax** (slightly greater magnification on the side of the film away from the source)."""
            },
            {
                "title": "4. Fog and Intensifying Screen Unsharpness; the Grid",
                "content": """### d. Fog Unsharpness *(DMR Reference, p104-105)*
| Cause | Details | Control |
| :--- | :--- | :--- |
| **Scattered radiation** | Scattered, stray, leakage or any radiation not belonging to the primary beam produces film fog | **Intraoral films:** filtration, collimation and film packets with **lead backed sheets**. **Extraoral films:** **grids** (Fig. 7.8) |
| **Unsafe safe light in the darkroom** | Safe lights must follow specifications; fogging | Verified by the **"Coin Test"** in the darkroom |
| **Chemical fog** | Produced by **prolonged development or development at high temperatures** | **Potassium bromide (restrainer)** prevents chemical fogging by restraining the developing agents on unexposed silver halide |

**Film storage:** X-ray film is sensitive to **light, pressure and any other type of ionizing radiation**; unexposed silver halide crystals slowly convert to specks of silver. Safeguard films from **excessive temperature, humidity, chemicals and stray radiation**; use before the **expiry date** *(p104)*.

**Processing points that cause stains or artifacts** *(p105)*:
* If the radiograph is **not adequately rinsed** before the fixer, the **alkaline developer neutralizes the acidic fixer**, impairing fixing and hardening and causing **stains**.
* After fixing, **wash thoroughly** to remove residual chemicals and silver salts; otherwise they may attack the silver image or decompose to a **yellowish stain**.
* If the temperature difference between the processing solutions and the rinsing water exceeds **15 degrees F**, an **orange peel appearance (reticulations)** appears.
* A wet film touched or splashed during drying produces **spots that cannot be removed**.
* **Potassium alum** shrinks and hardens the gelatin so the radiograph withstands normal handling.

### The Grid *(p104)*
* A **sheet of radiolucent material with embedded lead strips**, placed **between the object and the film**; the lead strips **absorb secondary radiation** originating in the object and travelling in all directions.
* **Disadvantage:** lead strips produce **white lines** on the radiograph, **decreasing contrast** and producing distraction; **exposure time must be increased**.
* To prevent grid lines a **moving grid, the Potter Bucky Diaphragm**, is used - but the movement itself decreases contrast and density and adds unsharpness.
* Fig. 7.8: in a **focused grid** the absorber plates are angled toward the anode; in a **parallel grid** they are parallel.

### e. Intensifying Screen Unsharpness *(p105)*
Screens are used in **extraoral radiography to reduce patient exposure**; used singly or in pairs in a **metal cassette** with the film sandwiched; they work on the principle of **fluorescence**.
* Unsharpness arises from **improper film contact with the screens** (fluorescent crystals emit light in all directions, giving stray radiation), **screen mottle** and **quantum mottle**.
* Screens **reduce exposure time**, so less movement - **reducing motion unsharpness**."""
            },
            {
                "title": "5. Magnification",
                "content": """### Factors Influencing Magnification *(DMR Reference, p105-106)*
Magnification results from the **divergent path of the X-rays from the focal spot** (Fig. 7.9).
| Factor | Effect |
| :--- | :--- |
| **a. Target film distance** (set in intraoral machines by the **length of the PID**) | **Longer PID** - more parallel X-rays from the middle of the beam strike the object rather than diverging peripheral rays - **less magnification**. **Shorter PID** - more diverging rays - **more magnification** |
| **b. Object film distance** | **Decrease** the distance = **lesser** magnification; **increase** = **more** magnification |
| **c. Use of intensifying screens** | Screens **increase the film to object distance**, producing a certain amount of magnification |

### Magnification Formulas *(p106)*
* **Percentage of magnification** at any source film distance (SFD) and object film distance (OFD): printed as SFD over (SFD - OFD), with OFD x 100% = Percentage of magnification. *The formula is overprinted on a line of text on the page and cannot be read cleanly; recorded as printed, unsure of the exact arrangement of terms (SFD, OFD and SFD - OFD, x 100%). Checked against the page image.*
* **Rule for magnification:** the actual size of the object is proportional to the size of the projected radiographic image (tooth) as the **S-O distance is to the S-F distance**:
> **S1 (size of object) / S2 (size of image) = S-O distance / S-F distance** *(p106)*"""
            },
            {
                "title": "6. Distortion",
                "content": """### Dimensional Distortion *(DMR Reference, p106-107; Figs 7.10 and 7.11)*
Caused by **unequal magnification of different parts of the same object**. It may occur due to:

**a. Object-film alignment** - object and film should be **parallel**; if not parallel and an angular relationship results, the **variation of distances between tooth and film produces distortion** - the image may appear **too long or too short**.
* **Foreshortening (Fig. 7.10):** central ray perpendicular to the film but the object **not parallel with the film**.
* **Elongation (Fig. 7.11):** central ray perpendicular to the object but **not to the film**.

**b. X-ray beam angulation** - to minimize distortion the beam must be **perpendicular to the tooth and the film** so structures are recorded in their true spatial relationship.
* **Vertical angulation increased = shortening of the image.**
* **Vertical angulation decreased = elongation of the image.**
* **Horizontal angulation increased mesially or distally = overlapping of structures.**
* Teeth and alveolar process are units of the facial bone, fixed components of the skull; if the head is stabilized, tooth position is standardized: the **plane of occlusion should be parallel to the floor** and the **sagittal plane perpendicular to the floor**. These two base lines kept constant help reduce angulation errors.
* If the **height of the palatal arch is more, the vertical angulation should be decreased** (p107).

**c.** The **film should never be bent in the direction of the long axis of the tooth**, and a **film holder** should be used to prevent movement during exposure *(p107)*."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Ug = F x d / D** - penumbra grows with focal spot and object film distance, falls with source object distance (p103).
* **Focal spot 0.6 to 1 mm2 treated as point source** (p103).
* **Lingual cusps sharper than buccal cusps** (p103).
* **Faster film = bigger grain = less sharp; double emulsion = parallax unsharpness** (p103-104).
* **Intraoral scatter control: filtration, collimation, lead backed packet; extraoral: grid** (p104).
* **Coin test checks safe light fog** (p104).
* **Orange peel (reticulation) if solution and rinse water differ by more than 15 degrees F** (p105).
* **Long PID, short object film distance = less magnification** (p105).
* **Foreshortening: ray perpendicular to film, object not parallel; elongation: ray perpendicular to object, not film** (p106).
* **Occlusal plane parallel and sagittal plane perpendicular to the floor** (p106).

**Must-draw:** ray diagram with an extended focal spot, an object and a film showing umbra and penumbra, with F, D and d marked; second panel with the same object at a larger object film distance showing the wider penumbra and magnified image; third panel showing foreshortening and elongation. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Five Types of Unsharpness (DMR p102-105)",
                "headers": ["Type", "Factors", "How reduced"],
                "rows": [
                    ["Geometric", "Focal spot size, object film distance, target film distance", "Small focal spot, small object film distance, large target object distance"],
                    ["Motion", "Patient, tube, film", "Shorter exposure time, film holders, immobilization"],
                    ["Film", "Grain size, emulsion layers, film thickness", "Slower film with smaller grain, single emulsion"],
                    ["Fog", "Scatter, unsafe safe light, chemical fog", "Collimation, filtration, lead backing, grids, correct safe light, restrainer"],
                    ["Intensifying screen", "Crystal size, back screen scatter, mottle", "Good film screen contact, matched screens"]
                ]
            },
            {
                "title": "Foreshortening versus Elongation (DMR p106; Figs 7.10-7.11)",
                "headers": ["Feature", "Foreshortening", "Elongation"],
                "rows": [
                    ["Central ray", "Perpendicular to the film", "Perpendicular to the object, not the film"],
                    ["Object", "Not parallel with the film", "Film not parallel to the object"],
                    ["Vertical angulation", "Increased (too steep)", "Decreased (too flat)"],
                    ["Image", "Too short", "Too long"]
                ]
            },
            {
                "title": "Factors Controlling Magnification (DMR p105-106)",
                "headers": ["Factor", "Less magnification", "More magnification"],
                "rows": [
                    ["PID (target film distance)", "Longer", "Shorter"],
                    ["Object film distance", "Decreased", "Increased"],
                    ["Intensifying screens", "Not used", "Used (increase object film distance)"]
                ]
            }
        ],
        "must_draw": "Penumbra diagram: extended focal spot, object and film with umbra and penumbra, F, D and d labelled (Ug = F x d / D); beside it foreshortening and elongation drawn with film, object and central ray.",
        "viva_questions": [
            "Why do geometric characteristics change? (Answer: X-rays come from an area, travel in diverging lines, and a 2-D image represents a 3-D object [p102].)",
            "Define sharpness. (Answer: Capability of X-rays to reproduce distinct outlines of an object or its smallest details [p102].)",
            "What is penumbra? (Answer: The fuzzy unclear area surrounding a radiographic image - unsharpness at the edge [p102].)",
            "Derivation of the word penumbra? (Answer: Latin pene, almost, and umbra, shadow [p102].)",
            "Name the five types of unsharpness. (Answer: Geometric, motion, film, fog, intensifying screen [p102].)",
            "Write the penumbra formula. (Answer: Ug = F x d / D; F focal spot, D source object distance, d object film distance [p103].)",
            "Normal focal spot size? (Answer: 0.6 mm2 to 1 mm2 [p103].)",
            "Why are lingual cusps sharper than buccal cusps? (Answer: They are closer to the film [p103].)",
            "How does film speed affect sharpness? (Answer: Faster film has bigger grain and less sharpness [p104].)",
            "Why does double emulsion film cause unsharpness? (Answer: Parallax from greater magnification on the side away from the source [p104].)",
            "How is scatter controlled in intraoral and extraoral radiography? (Answer: Intraoral - filtration, collimation, lead backed packets; extraoral - grids [p104].)",
            "What is the disadvantage of a grid? (Answer: White lines, lower contrast, increased exposure time [p104].)",
            "Which test detects unsafe safe light? (Answer: Coin test [p104].)",
            "What causes chemical fog? (Answer: Prolonged development or high temperature development [p104].)",
            "What causes reticulation? (Answer: Temperature difference between solutions and rinse water over 15 degrees F [p105].)",
            "How does PID length affect magnification? (Answer: Longer PID, less magnification [p105].)",
            "State the rule for magnification. (Answer: Object size over image size equals S-O distance over S-F distance [p106].)",
            "Define dimensional distortion. (Answer: Variation in true size and shape from unequal magnification of parts of the object [p106].)",
            "What causes foreshortening? (Answer: Central ray perpendicular to film but object not parallel to film [p106].)",
            "Effect of increased vertical angulation? (Answer: Shortening; decreased gives elongation [p106].)",
            "Which two base lines reduce angulation errors? (Answer: Plane of occlusion parallel and sagittal plane perpendicular to the floor [p106].)"
        ]
    },
    {
        "id": "rad_r07_anatomical_accuracy_coverage",
        "title": "Anatomical Accuracy, Radiographic Coverage and Image Quality; Factors Affecting a Diagnostic Film",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Films and Processing",
        "reading_time": "7 min read",
        "key_points": [
            "Anatomical accuracy = structures reproduced in exact relationship with minimum superimposition (DMR Reference, p107).",
            "Five criteria: CEJs of anterior teeth superimposed; buccal and lingual cusps superimposed; contacts open in at least one projection; buccal and lingual alveolar crest superimposed; no zygoma over maxillary molar roots (p107).",
            "Periapical accuracy is best by the paralleling technique (p107).",
            "Coverage needs film and beam alignment, correct film type and correct projection technique (p107).",
            "Image quality = clinician's subjective judgement; DQE encompasses contrast, blur, speed and noise (p107).",
            "Table 7.1 matches each image factor to clarity, image size, shape distortion, film density and contrast; Table 7.2 groups four sets of factors (p107-108)."
        ],
        "clinical_pearl": "If the zygoma sits over the maxillary molar roots or the contacts are closed in every view, the film is anatomically inaccurate even when density and contrast are perfect - reshoot with the paralleling technique rather than report on it.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Enumerate the factors affecting the production of an ideal radiograph; discuss anatomical accuracy and coverage.
* **Short Notes (5 Marks each):** (a) Anatomical accuracy of a radiograph; (b) Radiographic coverage; (c) Image quality and DQE; (d) Factors affecting the radiographic quality of a diagnostic film.
* **Brief Answers (2 Marks each):** (1) List the criteria of anatomical accuracy; (2) What is DQE; (3) Which technique gives more accuracy in periapical radiography; (4) Factors adequate coverage depends on.

### Formal Verbatim Definitions *(DMR Reference)*
> **Anatomical accuracy:** "This occurs when the anatomical structures are reproduced on the film in exact relationship as they normally appear. A radiograph with anatomical accuracy will have a minimum of superimposition of images of adjacent tissues." *(p107)*

> **Image quality:** "This describes the subjective judgement by the clinician of the over all appearance of the radiograph. It combines the features of density, contrast, latitude, sharpness, resolution etc." *(p107)*

> **Detective quantum efficiency (DQE):** "The detective quantum efficiency (DQE) is a basic measure of the efficiency of an imaging system. It encompases image contrast, blur, speed and noise." *(p107)*"""
            },
            {
                "title": "2. Anatomical Accuracy and Radiographic Coverage",
                "content": """### A Radiograph Has Anatomical Accuracy When *(DMR Reference, p107)*
1. **Labial and lingual cemento enamel junctions of the anterior teeth are superimposed.**
2. **Buccal and lingual cusps of the posterior teeth are superimposed.**
3. **Contacts of the teeth are opened in at least one of the projections of a given area.**
4. **Buccal portion of the alveolar crest is superimposed over the lingual portion of the alveolar crest.**
5. **There is no superimposition of the zygoma over the roots of the maxillary molars.**

For intraoral periapical radiography, **more accuracy is achieved by the paralleling technique**.

### Radiographic Coverage *(p107)*
* The area of interest must be well covered. For an **intraoral periapical radiograph an adequate amount of bone surrounding the apices** of the teeth should be revealed.
* Adequate coverage depends on:
  1. **Proper alignment of the film and the radiation beam** to the area of interest.
  2. **Proper selection of the film types.**
  3. **Proper selection of the film projection techniques.**"""
            },
            {
                "title": "3. Image Quality, Table 7.1 and Table 7.2",
                "content": """### Image Quality and DQE *(DMR Reference, p107)*
Definitions above. DQE encompasses **image contrast, blur, speed and noise**.

### Table 7.1: Factors Affecting the Radiographic Quality of a Diagnostic Film *(p107; read from the page image)*
X = the factor affects that property.
| Image factor | Clarity | Image size | Shape distortion | Film density | Radiographic contrast |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **kVp** | | | | X | X |
| **mAs** | X | | | X | X |
| **Collimation** | | X | | X | X |
| **Filtration** | | | | X | X |
| **Focal spot size** | X | X | | | |
| **Object-to-film distance** | X | X | | | |
| **Focal spot-to-film distance** | X | X | | X | |
| **Motion** | X | X | | | |
| **Alignment** | | | X | | |
| **Subject density** | X | | | X | X |
| **Subject shape** | X | | | X | X |
| **Film speed** | X | | | X | X |
| **Developing time** | | | | X | X |
| **Technique** | X | X | X | | |
| **Screen speed** | X | X | | X | X |

### Table 7.2: Factors Affecting the Production of an Ideal Radiograph *(p108)*
| Group | Factors |
| :--- | :--- |
| **1. Related to the radiation beam** | Exposure time; milliamperage; kilovoltage peak; tube film distance; focal spot size; collimation; filtration; equipment efficiency |
| **2. Related to the absorbing medium or object** | Object thickness; object density |
| **3. Related to the technique** | Position of the patient's head; placement and position of the film; angulation of the X-ray beam |
| **4. Related to recording of the roentgen image of the object** | Reduction in secondary radiation; films and film storage; intensifying screens; film processing |"""
            },
            {
                "title": "4. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Five anatomical accuracy criteria** - CEJ, cusps, contacts, alveolar crest, zygoma (p107).
* **Paralleling technique gives greater periapical accuracy** (p107).
* **Coverage depends on film beam alignment, film type, projection technique** (p107).
* **DQE = contrast, blur, speed, noise** (p107).
* **Table 7.2 has four groups: beam, object, technique, recording of the image** (p108).

**Must-draw:** two bitewing or periapical sketches side by side - an anatomically accurate one (CEJs superimposed, contacts open, crests superimposed, zygoma above the molar apices) and an inaccurate one (overlapped contacts, zygoma over the molar roots). View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Accurate versus Inaccurate Radiograph (DMR p107)",
                "headers": ["Feature", "Anatomically accurate", "Inaccurate"],
                "rows": [
                    ["CEJs of anterior teeth", "Labial and lingual superimposed", "Separated"],
                    ["Posterior cusps", "Buccal and lingual superimposed", "Separated"],
                    ["Contacts", "Open in at least one projection", "Overlapped in all"],
                    ["Alveolar crest", "Buccal over lingual", "Doubled"],
                    ["Zygoma", "Not over maxillary molar roots", "Superimposed over the roots"]
                ]
            }
        ],
        "must_draw": "Side by side sketches of an anatomically accurate film (CEJs superimposed, contacts open, crests superimposed, zygoma clear of the molar roots) and an inaccurate film (overlapped contacts, zygoma over the roots).",
        "viva_questions": [
            "Define anatomical accuracy. (Answer: Anatomical structures reproduced in exact relationship, with minimum superimposition of adjacent tissue images [p107].)",
            "List the criteria of anatomical accuracy. (Answer: Superimposed labial and lingual CEJs of anterior teeth; superimposed buccal and lingual cusps; open contacts in at least one projection; superimposed buccal and lingual alveolar crest; no zygoma over maxillary molar roots [p107].)",
            "Which technique gives more accuracy in intraoral periapical radiography? (Answer: Paralleling technique [p107].)",
            "What should a periapical film reveal for coverage? (Answer: An adequate amount of bone surrounding the apices of the teeth [p107].)",
            "On what does adequate coverage depend? (Answer: Film and beam alignment, film type selection, projection technique selection [p107].)",
            "Define image quality. (Answer: The clinician's subjective judgement of the overall appearance, combining density, contrast, latitude, sharpness, resolution [p107].)",
            "What is DQE? (Answer: Detective quantum efficiency - a basic measure of imaging system efficiency encompassing contrast, blur, speed and noise [p107].)",
            "Which factors affect clarity in Table 7.1? (Answer: mAs, focal spot size, object film distance, focal spot film distance, motion, subject density, subject shape, film speed, technique, screen speed [p107].)",
            "Which factor alone affects shape distortion besides technique in Table 7.1? (Answer: Alignment [p107].)",
            "Name the four groups of factors in Table 7.2. (Answer: Radiation beam; absorbing medium or object; technique; recording of the roentgen image [p108].)",
            "Name the beam related factors. (Answer: Exposure time, milliamperage, kVp, tube film distance, focal spot size, collimation, filtration, equipment efficiency [p108].)",
            "Name the factors concerned with recording the image. (Answer: Reduction in secondary radiation, films and film storage, intensifying screens, film processing [p108].)"
        ]
    }
]
