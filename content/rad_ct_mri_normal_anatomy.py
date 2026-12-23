# -*- coding: utf-8 -*-
"""
Oral Medicine and Radiology Pro - Part B: Radiology
DMR Reference Chapter 20: Normal Anatomical Landmarks on Head and Neck CT and MRI (PDF pages 397-421)

1. CT Imaging: Scout View, Hounsfield Scale and Windowing
2. CT Image Evaluation: Two-dimensional and Three-dimensional Displays
3. MR Imaging: Signal, Weighting, Relaxation and Encoding
4. Neck: Muscles, Vessels, Nerves, Lymph Node Levels and Thyroid
5. Nasopharynx, Parapharyngeal Space and Masticator Muscles
6. Tongue and Floor of the Mouth
7. Salivary Glands
8. Sinonasal Region
9. Dentascan: Locating the Mandibular Canal
10. Sectional Atlas: Labelled Landmarks by Level

CT and MRI physics are covered in full in the modules for DMR Reference Chapters 14 and 15.
"""

CHAPTERS = [
    {
        "id": "rad_r20_ct_hounsfield_windowing",
        "title": "CT Imaging for Anatomy: Scout View (SPR), Hounsfield Scale and Windowing",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Normal Anatomy and Implants",
        "reading_time": "8 min read",
        "key_points": [
            "CT gives non-superimposed cross-sectional images with smaller contrast differences than conventional films (DMR Reference, p397).",
            "Scout view or scanogram: the fan beam is fixed and the couch moves slowly through it (p397).",
            "Each scout line is 1.5 to 2 mm wide (p397).",
            "CT number = 1000 x (mu - mu water) / mu water; water 0 HU, air -1000 HU (p397).",
            "Medical scanners work from -1024 HU to +3071 HU (p397).",
            "The human eye discerns only about 80 gray values, so windowing is needed (p398).",
            "Window level chooses the center; window width chooses the range and so the contrast (p398-399)."
        ],
        "clinical_pearl": "Ask for both bone and soft tissue windows when you refer a jaw lesion. One data set answers both questions, but only if both windows are displayed.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** What does a CT image show? Explain the Hounsfield scale and windowing.
* **Short Notes (5 Marks each):** (a) Scanned projection radiography (scout view); (b) Hounsfield units; (c) Window level and window width.
* **Brief Answers (2 Marks each):** (1) CT number of water and air; (2) Why is windowing needed; (3) CT number range of spongy bone.

### Formal Verbatim Text *(DMR Reference)*
> **CT number:** "The CT image does not show μ values directly, but the CT numbers according to Hounsfield" *(p397)*

> **Water and air:** "The CT number of water and air is defined as 0 HU and –1000 HU respectively; this scale has no limit in the positive range of values." *(p397)*

> **Windowing:** "For this reason, the density range of diagnostic relevance is assigned the whole range of discernible gray values. This process is called windowing." *(p398)*"""
            },
            {
                "title": "2. Place of CT",
                "content": """### Development *(DMR Reference, p397)*
* First used in diagnosis in the **seventies**; it kept a special and exclusive character throughout the eighties; **spiral CT** came in the nineties.
* Considered the greatest innovation in radiology since the discovery of X-rays.

### What It Offers *(p397)*
* **Non-superimposed, cross-sectional** images of the body.
* Shows smaller contrast differences than conventional X-ray images.
* Better visualization of specific, differently structured **soft tissue** regions."""
            },
            {
                "title": "3. Scout View: Scanned Projection Radiography",
                "content": """### Method *(DMR Reference, p397)*
1. **Purpose:** establishes a consistent set of anatomical markers for all later procedures. Also called **scout view** or **scanogram**.
2. The fan beam is **not rotated**; it is fixed while the couch moves slowly through the beam.
3. Each detector element measures varying radiation intensity as the anatomy changes.
4. The signals are digitised, not processed to any great extent, and stored as a series of **line images**.
5. Each line is **1.5 - 2 mm** wide, corresponding to the finite width of the fan beam.
6. The lines are combined into a projection radiograph with a suitable gray scale.
7. The volume to be examined is defined on this image; the computer then controls the CT procedure automatically once the scanning factors are selected."""
            },
            {
                "title": "4. Hounsfield Scale (Table 20.1)",
                "content": """### Formula *(DMR Reference, p397)*
**CT number = 1000 x (mu - mu water) / mu water**, in Hounsfield units (HU).

**Working range of medical scanners:** -1024 HU to +3071 HU. The scale has no limit in the positive range.

### Values Read from the Page Image *(Table 20.1, p398)*
| Tissue | CT number (HU) |
| :--- | :--- |
| **Compact bone** | From 250 upwards (bar drawn to above 1000) |
| **Spongy bone** | 50 to 200 |
| **Liver** | 50 to 70 |
| **Blood** | 50 to 60 |
| **Pancreas** | 30 to 50 |
| **Kidneys** | 20 to 40 |
| **Water** | -4 to +4 |
| **Fat** | -80 to -100 |
| **Lungs** | -550 to -950 |
| **Air** | -990 to -1000 |

**Conflict within the book:** Table 14.1 in Chapter 14 gives different values for some tissues, for example lung -300. Quote the table you are asked about."""
            },
            {
                "title": "5. Windowing",
                "content": """### Why *(DMR Reference, p398)*
* High attenuation appears **white**, low attenuation **black**, as in conventional radiography.
* CT has a much wider range of gray, but the eye discerns only about **80** gray scale values.

### How *(p398)*
1. Decide which CT number the **central gray value** is assigned to (window level).
2. Set the **window width**: which CT numbers above and below the center can still be told apart. Black is the lowest density and white the highest.

### Effect of the Window Level *(p399)*
| Setting | Appearance |
| :--- | :--- |
| **Low level** | Bone white; all soft tissues white or light gray; air black; gas or air filled structures in greater detail |
| **Raised** | Some soft tissue structures become apparent; air black; bone gray |
| **Raised further** | Image darkens; soft tissue dark; dense bone at a level that can be viewed |
| **Gradual raising** | Fat becomes visible first, then water |

### Effect of the Window Width *(p399)*
* **Low setting:** high contrast, mostly black and white, very little gray scale. The text prints "window level" here; the paragraph is about width.
* **Increased width:** less contrast."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Water 0, air -1000** (p397).
* **About 80 gray values** for the eye (p398).
* **Scout:** beam fixed, couch moves (p397).
* **Level = center, width = range** (p398).

**Must-draw:** the Hounsfield scale with tissue bars and a window placed on it. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Window Level versus Window Width (DMR p398-399)",
                "headers": ["Feature", "Window level", "Window width"],
                "rows": [
                    ["Sets", "CT number of the central gray value", "Range of CT numbers shown as gray"],
                    ["Main effect", "Which tissue is visible", "Contrast"],
                    ["Increase", "Image darkens, bone detail appears", "Less contrast"],
                    ["Low value", "Air filled structures in detail", "High contrast, mostly black and white"]
                ]
            },
            {
                "title": "Scout View versus Axial CT (DMR p397)",
                "headers": ["Feature", "Scout view", "Axial CT"],
                "rows": [
                    ["Beam", "Fixed", "Rotates about the patient"],
                    ["Couch", "Moves slowly through the beam", "Positioned from the scout"],
                    ["Image", "Projection radiograph from line images", "Cross section"],
                    ["Use", "Planning and anatomical markers", "Diagnosis"]
                ]
            }
        ],
        "must_draw": "Hounsfield scale from air -1000 to compact bone with tissue ranges, showing window level at the center and window width as the range.",
        "viva_questions": [
            "What is the scout view? (Answer: A projection radiograph made with a fixed beam and moving couch, used to plan the scan [p397].)",
            "Other names of the scout view? (Answer: Scanned projection radiography or scanogram [p397].)",
            "Width of each line in the scout image? (Answer: 1.5 to 2 mm [p397].)",
            "Give the CT number formula. (Answer: 1000 x (mu - mu water) / mu water [p397].)",
            "CT number of water? (Answer: 0 HU [p397].)",
            "CT number of air? (Answer: -1000 HU [p397].)",
            "Range of medical scanners? (Answer: -1024 to +3071 HU [p397].)",
            "How many gray values can the eye discern? (Answer: About 80 [p398].)",
            "What is windowing? (Answer: Giving the diagnostic density range the whole range of discernible gray values [p398].)",
            "What does window level set? (Answer: The CT number of the central gray value [p398].)",
            "What does a wide window do? (Answer: Reduces contrast [p399].)",
            "CT number of fat in Table 20.1? (Answer: -80 to -100 HU [p398].)",
            "CT number of spongy bone? (Answer: 50 to 200 HU [p398].)",
            "When was spiral CT introduced? (Answer: In the nineties [p397].)"
        ]
    },
    {
        "id": "rad_r20_ct_displays",
        "title": "CT Image Evaluation and Processing: Region of Interest, Multiplanar Reformation, Sliding Thin Slab and Three-dimensional Displays",
        "badge": "5-Mark Short Note Model",
        "category": "Radiology: Normal Anatomy and Implants",
        "reading_time": "6 min read",
        "key_points": [
            "The first result of a CT examination is the axial cross-sectional image (DMR Reference, p399).",
            "Distance, area, angle, volume and density can be measured (p399).",
            "Density is averaged over a Region Of Interest, ROI (p399).",
            "Multi Planar Reformation (MPR) builds any plane from stacked axial images (p399).",
            "Sliding-Thin-Slab (STS) combines thin slices into slabs, useful for vessels (p399).",
            "3D views suit structures that stand out, such as bone and contrast-filled vessels (p399)."
        ],
        "clinical_pearl": "Measure on the 2D images, not on the 3D surface picture. The 2D display gives direct, accurate CT numbers and unambiguous image values.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Discuss image evaluation and image processing in CT.
* **Short Notes (5 Marks each):** (a) Multiplanar reformation; (b) Three-dimensional displays; (c) Advantages of two-dimensional displays.
* **Brief Answers (2 Marks each):** (1) What is ROI; (2) What is STS; (3) Two structures suited to 3D display.

### Formal Verbatim Text *(DMR Reference)*
> **Region of interest:** "The tissue density is determined using the CT number averaged over a defined evaluation area, the so-called Region Of Interest (ROI)." *(p399)*

> **Multiplanar reformation:** "With MPR, a series of axial images are combined to form a stack. By aligning the same columns and rows of all images of a series, the computer reconstructs contiguous images for any arbitrary plane." *(p399)*

> **2D and 3D:** "The terms "two-dimensional" (2D) and "three-dimensional" (3D) refer to the image content. Views showing entire volumes are referred to as "3D displays"." *(p399)*"""
            },
            {
                "title": "2. Image Evaluation",
                "content": """### Measurements *(DMR Reference, p399)*
* Geometrical: **distance, area, angle, volume**. More accurate than conventional radiography, since superimposition and distortion do not exist in CT.
* **Density**, averaged over the ROI.

### 2D Post Processing Capabilities *(p399)*
1. Display of the CT numbers of arbitrary pixels.
2. Display of CT number profiles along arbitrary intervals.
3. Zoom and shift of image segments.
4. Filtering of images.
5. Addition, subtraction or other image overlapping."""
            },
            {
                "title": "3. Two-dimensional Displays",
                "content": """### Principle *(DMR Reference, p399)*
* CT mainly uses the **transverse** plane, so other views are reconstructed by **Multi Planar Reformation (MPR)**.
* The examiner can page through the images interactively (**iMPR**) to find the one that shows the detail best.
* **Four-quadrant displays** with axial, sagittal, coronal and oblique slices are standard.
* **Sliding-Thin-Slab (STS):** thin slices combined interactively into slabs of any thickness; better for structures such as **vessels** that extend across several slices.

### Advantages of Two-dimensional Displays *(p399)*
1. Direct, accurate display of CT numbers.
2. Easy orientation in the volume.
3. Unambiguous interpretation of image values.
4. Interactive evaluation on the monitor.
5. Basis for 3D images."""
            },
            {
                "title": "4. Three-dimensional Displays",
                "content": """### Principle *(DMR Reference, p399)*
* The **position and viewing direction** relative to the volume of interest must be given.
* Along this direction a spatial image is reconstructed from the CT numbers **pixel by pixel**.
* Best for structures which clearly stand out against the surroundings: the **skeletal system** or **contrast-filled vessels**."""
            },
            {
                "title": "5. High-Yield Viva Pearls & Must-Draw",
                "content": """* **ROI = averaged CT number over an area** (p399).
* **MPR = any plane from axial slices** (p399).
* **STS = slabs for vessels** (p399).
* **2D is the basis for 3D** (p399).

**Must-draw:** a stack of axial slices reformatted into sagittal, coronal and oblique planes, then a 3D view. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Two-dimensional versus Three-dimensional Displays (DMR p399)",
                "headers": ["Feature", "2D", "3D"],
                "rows": [
                    ["Content", "Slices in any plane", "Entire volume"],
                    ["CT numbers", "Direct and accurate", "Used to build a spatial image pixel by pixel"],
                    ["Needs", "Axial stack", "Position and viewing direction"],
                    ["Best for", "Measurement and interpretation", "Skeleton and contrast-filled vessels"]
                ]
            }
        ],
        "must_draw": "Stack of axial images giving sagittal, coronal and oblique reformations, a thick slab for a vessel, and a 3D display.",
        "viva_questions": [
            "First images obtained in CT? (Answer: Axial cross-sectional images [p399].)",
            "What can be measured on CT? (Answer: Distance, area, angle, volume and density [p399].)",
            "Why are CT measurements more accurate than on films? (Answer: No superimposition or distortion [p399].)",
            "Expand ROI. (Answer: Region Of Interest [p399].)",
            "How is density determined? (Answer: CT number averaged over the ROI [p399].)",
            "Expand MPR. (Answer: Multi Planar Reformation [p399].)",
            "How does MPR work? (Answer: Axial images are stacked, and rows and columns are realigned into any plane [p399].)",
            "What is iMPR? (Answer: Interactive paging through the reformatted images [p399].)",
            "Expand STS. (Answer: Sliding-Thin-Slab [p399].)",
            "Best use of STS? (Answer: Vessels that extend across several slices [p399].)",
            "Which planes are in the four-quadrant display? (Answer: Axial, sagittal, coronal and oblique [p399].)",
            "Which structures suit 3D display? (Answer: Skeleton and contrast-filled vessels [p399].)",
            "Two advantages of 2D display? (Answer: Accurate CT numbers and easy orientation [p399].)"
        ]
    },
    {
        "id": "rad_r20_mri_contrast_weighting",
        "title": "MR Imaging for Anatomy: Signal Formation, Image Contrast, T1, T2 and Proton Density Weighting, T2* and Spatial Encoding",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Normal Anatomy and Implants",
        "reading_time": "11 min read",
        "key_points": [
            "MRI gives superior soft tissue contrast, flow void, direct multiplanar images and no ionizing radiation (DMR Reference, p399).",
            "Pixel brightness reflects the RF signal from the matching voxel (p400).",
            "Fat has short T1 and T2; water has long T1 and T2 (p400).",
            "T1 weighted: bright fat, dark water. T2 weighted: bright water, intermediate fat (p400).",
            "T1: TR 250-700 ms, TE 10-25 ms. T2: TE 60 ms or more, TR 2000 ms or more (p401).",
            "Proton density: long TR and short TE (p401).",
            "Gradients do slice selection, frequency encoding and phase encoding (p401)."
        ],
        "clinical_pearl": "To name the sequence in a spotter, look at fluid first. Bright cerebrospinal fluid means T2 weighting; dark fluid with bright fat means T1.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Explain image contrast in MRI. How are T1, T2 and proton density weighted images obtained?
* **Short Notes (5 Marks each):** (a) T1 and T2 weighting; (b) T2* decay and the spin echo; (c) Spatial encoding; (d) Contrast agents in MRI; (e) Advantages of MRI over CT.
* **Brief Answers (2 Marks each):** (1) Appearance of water on T1 and T2; (2) TR and TE for proton density; (3) Three tasks of gradients.

### Formal Verbatim Text *(DMR Reference)*
> **T1 weighted image:** "A T1 weighted image is one where the contrast depends predominantly on the differences in the T1 times between fat and water" *(p400)*

> **T2 weighted image:** "A T2 weighted image is one where the contrast predominantly depends on the differences in the T2 times between fat and water" *(p400)*

> **Proton density image:** "A proton density image is one where the difference in the number of protons per unit volume in the patient is the main determining factor in forming image contrast." *(p401)*

> **Gradients:** "Gradients are alterations to the main magnetic field and are generated by coils of wire located within the bore of the magnet through which current is passed" *(p401)*

> **Spin-lattice relaxation:** "Spin-lattice relaxation describes the rate of recovery of the z component of magnetization toward equilibrium after it has been disturbed by RF pulses." *(p402)*

> **Spin-spin relaxation:** "Spin-spin relaxation describes the rate at which the NMR signal decays after it has been created." *(p402)*"""
            },
            {
                "title": "2. Advantages of MR Imaging",
                "content": """### Advantages *(DMR Reference, p399-400)*
1. Superior **soft tissue contrast**.
2. Identifies blood vessel flow by the characteristic flow related **signal void**.
3. **Direct multiplanar** image acquisition.
4. No need for **iodinated contrast**.
5. No **ionizing radiation**.
6. Free of the **streak artifact** commonly met with CT."""
            },
            {
                "title": "3. How the Signal Becomes an Image",
                "content": """### Pixels and Voxels *(DMR Reference, p400)*
* The image is a set of **N x M** numerical values, the pixels, produced from MRI signals by the **Fourier transform**.
* Pixel intensity reflects the cumulative strength of the RF signal from the matching **voxel** in the tissue slice.

### The RF Signal Depends On *(p400)*
1. Strength of the magnetic field.
2. Size and location of the RF detector (antenna, coil, surface coil).
3. Relaxation parameters T1 and T2 of the tissue.
4. Amount of mobile protons in the tissue.
5. Parameters of MRI acquisition.

### Sequence of Events *(p400)*
1. Proton magnetic moments **precess** about the static field; net magnetization first points along it.
2. A brief RF pulse is absorbed and changes their orientation.
3. On realignment the nuclei act as miniature **RF transmitters**; an external coil measures the signal.
4. A second magnetic field from the **gradient coils** is varied so that individual areas can be excited selectively.
5. The spatially localized data are processed into the scan.

### Image Contrast Rules *(p400)*
* **High signal (white):** a large component of magnetism in the **transverse** plane.
* **Low signal (dark):** a small transverse component."""
            },
            {
                "title": "4. T1, T2 and Proton Density Weighting",
                "content": """### Appearance *(DMR Reference, p400)*
| Image | Fat | Water | Other |
| :--- | :--- | :--- | :--- |
| **T1 weighted** | Bright | Dark | Fat has a short T1 |
| **T2 weighted** | Intermediate | Bright | Water has a long T2 |
| **Proton density** | | | High proton density bright; low proton density dark |

### Weighting Parameters (Table 20.2) *(p401)*
| Weighting | TR | TE |
| :--- | :--- | :--- |
| **T1** | Short, 250-700 ms (exaggerates T1) | Short, 10-25 ms (diminishes T2) |
| **T2** | Long, 2000 ms++ (diminishes T1) | Long, 60 ms+ (exaggerates T2) |
| **Proton density** (printed "Protein Density") | Long, 2000 ms+ (diminishes T1) | Short, 10-25 ms (diminishes T2) |

### Reason *(p400-401)*
* **T1:** TR must be short enough that neither fat nor water has time to recover its longitudinal magnetism fully. If both recover completely, the T1 difference is not shown.
* **T2:** TE must be long enough for both fat and water to decay. If TE is too short, neither has decayed and the T2 difference is not shown.
* **Proton density:** a long TR lets both recover (removes T1 effect); a short TE prevents decay (removes T2 effect)."""
            },
            {
                "title": "5. Relaxation in More Detail",
                "content": """### T1, Spin-Lattice *(DMR Reference, p402)*
* Recovery toward equilibrium: **Mz(t) = M0 (1 - e^(-t/T1)) + Mz(0) e^(-t/T1)**, where M0 is the equilibrium magnetization (read from the page image).
* The **short T1** component recovers faster and gives **more signal** on a T1 weighted image.
* The very bright ring of subcutaneous fat is due to its short T1. **White matter** has a shorter T1 than gray matter, so it is brighter.

### T2, Spin-Spin *(p402)*
* The signal is proportional to the transverse magnetization and decays with time. The formula is missing from the printed page.
* Contrast comes from **delaying** the data acquisition: the **longer T2** component persists and gives more signal.
* **Cerebrospinal fluid** is bright because of its long T2. White matter has a shorter T2 than gray matter, so it is darker.

### T2* *(p401-402)*
* T2* decay is the decay of the **Free Induction Decay (FID)** after the RF pulse is removed.
* It is **faster than T2** decay because field inhomogeneities add dephasing. The book prints "T1 decay itself and dephasing"; the comparison with T2 suggests T2 decay is meant.
* A **180 degree RF pulse** compensates for the dephasing. This is the **spin echo pulse sequence**; the maximum signal in the coil is the **spin echo**.
* T2* (printed "To2" on p402) is useful in **functional imaging**.

### Other Contrast Mechanisms *(p402)*
* Different chemical species have slightly different resonant frequencies, so one component can be imaged.
* Moving spins alone can be shown: **MR angiography**, a noninvasive picture of the vessels.
* **Contrast agents** are given intravenously or orally; the most popular decrease both T1 and T2. **Gadolinium DTPA** (printed "DPTA") is approved for clinical use. A lower T1 gives a higher signal on T1 weighted images."""
            },
            {
                "title": "6. Encoding",
                "content": """### Three Tasks of Gradients *(DMR Reference, p401)*
1. **Slice selection:** locates a slice within the scan plane selected.
2. **Frequency encoding:** locates signal along the **long axis** of the anatomy.
3. **Phase encoding:** locates signal along the **short axis** of the anatomy.

Gradients add to or subtract from the main static field **B0**; they can also dephase or rephase the nuclei.

**Data path:** signal data are stored in the array processor in **K space**, then converted by **Fast Fourier Transform**."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Fat bright, water dark = T1. Water bright = T2** (p400).
* **T1: short TR, short TE. T2: long TR, long TE. PD: long TR, short TE** (p401).
* **180 degree pulse = spin echo** (p401).
* **Three gradients: slice, frequency, phase** (p401).

**Must-draw:** the T1 recovery and T2 decay curves with the point of contrast marked. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "T1 versus T2 Weighted Images (DMR p400-402)",
                "headers": ["Feature", "T1 weighted", "T2 weighted"],
                "rows": [
                    ["TR", "Short, 250-700 ms", "Long, 2000 ms or more"],
                    ["TE", "Short, 10-25 ms", "Long, 60 ms or more"],
                    ["Fat", "Bright", "Intermediate"],
                    ["Water, cerebrospinal fluid", "Dark", "Bright"],
                    ["White matter compared with gray", "Brighter", "Darker"]
                ]
            },
            {
                "title": "MRI versus CT (DMR p397-400)",
                "headers": ["Feature", "MRI", "CT"],
                "rows": [
                    ["Radiation", "None ionizing", "X-rays"],
                    ["Soft tissue contrast", "Superior", "Good"],
                    ["Planes", "Direct multiplanar", "Mainly transverse, others reformatted"],
                    ["Iodinated contrast", "Not needed", "Used"],
                    ["Streak artifact", "Absent", "Common"]
                ]
            }
        ],
        "must_draw": "T1 recovery curves (short and long T1) and T2 decay curves (short and long T2) with contrast marked, beside a TR and TE grid for T1, T2 and proton density.",
        "viva_questions": [
            "Three advantages of MRI over CT? (Answer: Better soft tissue contrast, direct multiplanar images, no ionizing radiation [p399].)",
            "Why does flowing blood look dark? (Answer: Flow related signal void [p399].)",
            "Which process turns MRI signals into pixels? (Answer: Fourier transform [p400].)",
            "When is a tissue white on MRI? (Answer: When it has a large transverse component of magnetism [p400].)",
            "T1 and T2 of fat? (Answer: Both short [p400].)",
            "T1 and T2 of water? (Answer: Both long [p400].)",
            "Water on a T2 image? (Answer: Bright [p400].)",
            "TR and TE for T1 weighting? (Answer: 250-700 ms and 10-25 ms [p401].)",
            "TE for T2 weighting? (Answer: 60 ms or more [p401].)",
            "How is proton density weighting obtained? (Answer: Long TR and short TE [p401].)",
            "What is T2*? (Answer: Decay of the free induction decay, faster than T2 because of field inhomogeneity [p401].)",
            "What does a 180 degree pulse do? (Answer: Compensates for dephasing and produces the spin echo [p401].)",
            "Three encoding tasks? (Answer: Slice selection, frequency encoding and phase encoding [p401].)",
            "Where are raw data stored? (Answer: In K space [p401].)",
            "Name the MRI contrast agent in the text. (Answer: A gadolinium chelate, printed gadolinium DPTA [p402].)",
            "How does gadolinium act? (Answer: It decreases T1, giving a higher signal on T1 images [p402].)"
        ]
    },
    {
        "id": "rad_r20_neck_anatomy",
        "title": "CT and MRI Anatomy of the Neck: Muscles, Vessels, Nerves, Cervical Lymph Node Levels and Thyroid",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Normal Anatomy and Implants",
        "reading_time": "10 min read",
        "key_points": [
            "The neck is a cylinder: spine and muscles behind, viscera in front (DMR Reference, p401).",
            "The cricoid is the only complete cartilage ring in the airway (p401-403).",
            "Muscle density on unenhanced CT is 30-70 HU (p403).",
            "Vessels stay constant in size over many slices; nodes change (p403).",
            "The internal jugular vein lies lateral to the common carotid; the right is often larger (p403).",
            "Cervical nodes over 10 mm are often abnormal, but the jugulodigastric may be up to 15 mm (p404).",
            "Six surgical levels of nodes, I to VI; pretracheal nodes are the Delphian nodes (p404)."
        ],
        "clinical_pearl": "Submandibular lump on CT: find the anterior facial vein. If the vein separates the mass from the gland, think of a node; if it does not, the mass arises in the gland.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe the CT and MRI anatomy of the neck with special reference to cervical lymph nodes.
* **Short Notes (5 Marks each):** (a) Surgical levels of cervical lymph nodes; (b) Differentiating vessels from nodes on CT; (c) Sternocleidomastoid as a landmark; (d) Thyroid gland on CT and MRI.
* **Brief Answers (2 Marks each):** (1) Size limit of a normal cervical node; (2) What are Delphian nodes; (3) Importance of the anterior facial vein.

### Formal Verbatim Text *(DMR Reference)*
> **The neck:** "The neck is a cylinder. The vertebral column, with its surrounding musculature, occupies the posterior half of the cylinder." *(p401)*

> **Node size:** "Cervical lymph nodes greater than 10 mm are often considered as abnormal, but for the jugulo-digastric nodes which are normally upto 15 mm in diameter." *(p404)*

> **Delphian nodes:** "The pre-tracheal nodes are also known as Delphian nodes." *(p404)*"""
            },
            {
                "title": "2. Boundaries and Framework",
                "content": """### Plan of the Neck *(DMR Reference, p401-403)*
| Part | Contents or limit |
| :--- | :--- |
| **Posterior half** | Vertebral column and its musculature |
| **Anterior half** | Cervical viscera: pharynx, larynx, esophagus, trachea, thyroid and parathyroid glands |
| **Superior limit** | Mandible and mylohyoid in front; base of the skull behind |
| **Inferior limit** | Scapulae behind; thoracic inlet centrally (sternum, first ribs, first thoracic vertebral body) |

### Midline Landmarks from Above Down *(p401-403)*
1. **Hyoid bone:** anterior midline just below the mandible, where the neck narrows to a cylinder.
2. **Thyroid cartilage:** below the hyoid.
3. **Cricoid cartilage:** just below the thyroid cartilage; the **only complete cartilage ring** in the airway."""
            },
            {
                "title": "3. Muscles",
                "content": """### Appearance *(DMR Reference, p403)*
* Muscles form the majority of the cervical soft tissue.
* **Unenhanced CT:** soft tissue density, **30-70 HU**.
* **MRI:** moderately low signal on both T1 and T2.

| Muscle | Landmark value |
| :--- | :--- |
| **Trapezius** | Broad, flat muscle covering the back of the neck |
| **Sternocleidomastoid** | Thick, round; rotates the head; runs antero-inferiorly across the lateral neck and divides into two heads for the sternum and medial clavicle |"""
            },
            {
                "title": "4. Vessels and Nerves",
                "content": """### Vessels *(DMR Reference, p403)*
* Run vertically, so they look **circular** on axial images, oval if the section is slightly oblique.
* They **enhance markedly** with contrast.
* They remain nearly **constant in size** over many axial images, while nodes change size.
* The largest are the **common carotid artery** and **internal jugular vein**. They run together **beneath** the sternocleidomastoid in the lower neck and **medial** to it in the upper neck.
* The internal jugular vein lies **lateral** to the artery, is usually larger, and the **right** is frequently larger than the left.

### Anterior Facial Vein *(p403)*
* Lies on the lateral surface of the submandibular gland, between the gland and nearby nodes.
* It **does not separate** the gland from masses arising within the gland; it **does separate** the gland from a lymph node.

### Nerves *(p404)*
* Radiographically inconspicuous: soft tissue density on CT, lower signal than muscle on T1 and T2.
* Normal nerves do **not enhance**; mild perineural enhancement is expected from the vasa vasorum."""
            },
            {
                "title": "5. Cervical Lymph Nodes",
                "content": """### Why They Matter *(DMR Reference, p404)*
Knowledge of the lymph channels directs attention to regions likely to be affected by metastasis or infection and prevents visceral or musculoskeletal pathology being labelled as lymphadenopathy.

### Appearance *(p404)*
| Modality | Node |
| :--- | :--- |
| **Unenhanced CT** | Same density as muscle |
| **Contrast CT** | Enhances slightly more than muscle |
| **Fatty hilum on CT** | Hypodense; must be differentiated from the lucent center of metastatic malignancy |
| **T1 MRI** | Same as muscle |
| **T2 MRI** | Slightly higher than muscle |
| **Size** | Over 10 mm often abnormal; jugulodigastric normal up to 15 mm; children slightly larger than adults |

### Arrangement *(p404)*
* **Clusters:** submental, submandibular, retropharyngeal.
* **Chains:** juxtavisceral, external jugular, internal jugular, spinal accessory, transverse cervical.

### Surgical Levels (Zones or Regions) *(p404, fractions read from the page image)*
| Level | Nodes |
| :--- | :--- |
| **I** | Submental and submandibular |
| **II** | Superior 1/3 of the internal jugular chain and superior 1/2 of the spinal accessory chain |
| **III** | Middle 1/3 of the internal jugular chain |
| **IV** | Inferior 1/3 of the internal jugular chain |
| **V** | Inferior 1/2 of the spinal accessory chain (posterior triangle) |
| **VI** | Anterior cervical, external jugular, juxtacervical |

**Juxtacervical group:** prelaryngeal, prethyroid, pretracheal (**Delphian**), paratracheal."""
            },
            {
                "title": "6. Thyroid and Parathyroid Glands",
                "content": """### Thyroid *(DMR Reference, p404)*
* Two lobes joined by the isthmus.
* **Inherently dense on unenhanced CT** because it is avid for iodine; enhances vigorously with intravenous contrast (vascular).
* **MRI:** signal lower than muscle on T1, slightly higher than muscle on T2.

### Parathyroid *(p404)*
Normally not identified as discrete structures on CT. If seen, they usually have the density of the adjacent soft tissue."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Must-Draw",
                "content": """* **10 mm; 15 mm for the jugulodigastric node** (p404).
* **Vessels constant, nodes change** (p403).
* **Jugular lateral to carotid; right larger** (p403).
* **Level I: submental and submandibular** (p404).
* **Delphian: pretracheal** (p404).

**Must-draw:** side view of the neck with levels I to VI, and an axial sketch at the level of the trachea. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Vessel versus Lymph Node on CT (DMR p403-404)",
                "headers": ["Feature", "Vessel", "Lymph node"],
                "rows": [
                    ["Contrast enhancement", "Marked", "Slightly more than muscle"],
                    ["Size over consecutive slices", "Nearly constant", "Changes"],
                    ["Center", "Uniform", "Fatty hilum hypodense"]
                ]
            },
            {
                "title": "Level II versus Level V Nodes (DMR p404)",
                "headers": ["Feature", "Level II", "Level V"],
                "rows": [
                    ["Internal jugular chain", "Superior 1/3", "None"],
                    ["Spinal accessory chain", "Superior 1/2", "Inferior 1/2"],
                    ["Site", "Upper neck", "Posterior triangle"]
                ]
            }
        ],
        "must_draw": "Lateral neck with sternocleidomastoid and node levels I to VI; axial section at the trachea with thyroid, common carotid artery, internal jugular vein and sternocleidomastoid.",
        "viva_questions": [
            "What shape is the neck described as? (Answer: A cylinder [p401].)",
            "What fills the posterior half? (Answer: The vertebral column and its muscles [p401].)",
            "Only complete cartilage ring of the airway? (Answer: Cricoid [p403].)",
            "CT density of muscle? (Answer: 30-70 HU [p403].)",
            "Muscle signal on MRI? (Answer: Moderately low on T1 and T2 [p403].)",
            "Two ways to tell a vessel from a node? (Answer: Marked enhancement and constant size over slices [p403].)",
            "Position of the internal jugular vein? (Answer: Lateral to the common carotid artery [p403].)",
            "Which jugular is often larger? (Answer: The right [p403].)",
            "Use of the anterior facial vein? (Answer: It separates the submandibular gland from a node, not from a mass within the gland [p403].)",
            "Do normal nerves enhance? (Answer: No, only mild perineural enhancement is expected [p404].)",
            "Normal size limit of a cervical node? (Answer: 10 mm, but 15 mm for the jugulodigastric [p404].)",
            "Level III nodes? (Answer: Middle third of the internal jugular chain [p404].)",
            "Level V nodes? (Answer: Inferior half of the spinal accessory chain [p404].)",
            "What are Delphian nodes? (Answer: Pretracheal nodes [p404].)",
            "Why is the thyroid dense on plain CT? (Answer: It is avid for iodine [p404].)",
            "What mimics a metastatic lucent center in a node? (Answer: The normal fatty hilum [p404].)"
        ]
    },
    {
        "id": "rad_r20_nasopharynx_parapharyngeal",
        "title": "CT Anatomy of the Nasopharynx, Fossa of Rosenmuller, Parapharyngeal Space and Muscles of Mastication",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Normal Anatomy and Implants",
        "reading_time": "10 min read",
        "key_points": [
            "Torus tubarius: mucosal prominence of the eustachian cartilage, inverted J shape (DMR Reference, p405).",
            "Fossa of Rosenmuller lies posterior and superior to the torus, below the foramen lacerum: route of intracranial spread (p405).",
            "Valsalva: the fossa expands in tonsillar hypertrophy but not in a tumor (p405).",
            "Pharyngobasilar fascia is not seen on CT but maintains the airway (p405).",
            "The styloid process divides the parapharyngeal space into prestyloid and retrostyloid compartments (p406).",
            "Retrostyloid = carotid space: internal carotid artery, jugular vein, lateral pharyngeal nodes (p406).",
            "Carotid space tumors push the lucent space forward: capping deformity (p406)."
        ],
        "clinical_pearl": "Look at which way the dark parapharyngeal fat is pushed. The direction tells you where the tumor started before you can name it.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe the CT anatomy of the nasopharynx and parapharyngeal space and its importance in tumor spread.
* **Short Notes (5 Marks each):** (a) Fossa of Rosenmuller; (b) Parapharyngeal space; (c) Carotid space; (d) CT of the masseter.
* **Brief Answers (2 Marks each):** (1) What is the torus tubarius; (2) Capping deformity; (3) Contents of the retrostyloid compartment.

### Formal Verbatim Text *(DMR Reference)*
> **Parapharyngeal space, broad:** "an anatomic recess encased by the ascending ramus of the mandible, the parotid gland, the mastoid bone, the vertebral column, and the pharyngeal wall" *(p406)*

> **Parapharyngeal space, narrow:** "a fibro-fatty space between the deglutitional and masticatory muscle layers" *(p406)*

> **Torus tubarius:** "The cartilaginous end of the eustachian tube bulges into the airway, producing the mucosal prominence named the torus tubarius." *(p405)*

> **Pharyngeal bursa:** "The pharyngeal bursa is a blind sac located in the midline of the nasopharynx." *(p405)*"""
            },
            {
                "title": "2. Nasopharynx",
                "content": """### Shape and Walls *(DMR Reference, p404-405)*
* Roughly **tubular**. The posterior and superior roof is lined by the adenoids and mucosa covering the **sphenoid and clivus**.
* Posteriorly and laterally the mucosa lies on the **pharyngobasilar fascia** or the pharyngeal and palatal musculature.
* The medial pterygoid plates continue the more anteriorly placed soft tissues.
* The skull base, upper cervical spine and prevertebral muscles limit the soft tissue spaces behind.
* The fascia gives relative structural rigidity laterally.

### Landmarks *(p405)*
| Landmark | What it is | Significance |
| :--- | :--- | :--- |
| **Torus tubarius** | Prominence of the cartilaginous end of the eustachian tube; inverted J, long limb continuous with the salpingopharyngeal fold | Guide to the tube and fossa |
| **Eustachian tube orifice** | Slightly inferior and on the anterior surface of the torus | Seen readily on CT, usually symmetrical |
| **Fossa of Rosenmuller** (lateral pharyngeal recess) | Posterior and superior to the torus, directly inferior to the **foramen lacerum** | Important route in **intracranial spread** of nasopharyngeal neoplasms |
| **Pharyngobasilar fascia** | Not seen separately on CT | Its integrity maintains the airway; separates intrapharyngeal muscles from the deeper musculofascial plane |
| **Tensor and levator palatini, salpingopharyngeus** | Lie between the fascia and the mucosa; area of density similar to fat but filled with muscles | Levator palatini gives most of the muscle density |
| **Pharyngeal bursa** | Midline blind sac | Site of Tornwaldt's cyst (printed "Tomwaldt's"), from infection and fluid accumulation |

### Blunted Fossa: Lymphoid Tissue or Tumor? *(p405)*
* Hypertrophied lymphoid tissue in **younger** patients: discrete margins, does **not pierce** the pharyngobasilar fascia, fascial planes intact.
* A prominent **tubal tonsil** in an older person may be indistinguishable from an infiltrating neoplasm.
* Rescan during the **Valsalva maneuver**: the fossa **expands** in tonsillar hypertrophy and is **unchanged** in a tumor."""
            },
            {
                "title": "3. Study of Normal CT Anatomy of the Nasopharynx",
                "content": """### Six Conclusions (Anthony, Livia et al) *(DMR Reference, p405-406)*
1. Superficial landmarks are often **asymmetric**.
2. Deep tissue planes are **symmetric**.
3. Adenoids are pliable and limited to the mucosa and submucosa.
4. Changes with aging are due to lymphoid and deep tissue **atrophy**.
5. Lesions that infiltrate deep to the mucosa must be considered aggressive inflammatory lesions or **malignancies**.
6. CT is the radiographic examination that best complements clinical evaluation of the nasopharynx."""
            },
            {
                "title": "4. Parapharyngeal Space",
                "content": """### Boundaries *(DMR Reference, p405-406)*
* **Superior:** closed by the junction of the palatal and pterygoid muscles at the skull base near the foramen lacerum.
* **Inferior:** closed posteriorly by the **styloglossus**, which inserts into the base of the tongue.
* It appears as a **fatty plane** separating the muscles of mastication from the muscles of deglutition.

### Compartments, Divided by the Styloid Process *(p406)*
| Compartment | Contents | On CT |
| :--- | :--- | :--- |
| **Prestyloid** | Fibrofatty tissue | The only part consistently seen, a lucent or fibrofatty band |
| **Retrostyloid (carotid space)** | Internal carotid artery, jugular vein, lateral pharyngeal lymph nodes | Behind the styloid |

### Displacement by Tumors *(p406)*
| Tumor | Aspect impinged on |
| :--- | :--- |
| Nasopharyngeal carcinoma | Medial |
| Parotid tumors (especially mixed) and pterygoid region tumors (especially metastases) | Lateral |
| Neurogenic tumors (schwannomas, paragangliomas) and lymph node tumors of the carotid space | Posterior, producing an anteriorly convex lucent curve, the **capping deformity** |

* The distinction tells the surgeon to look behind the **stylopharyngeal fascia** for a tumor in the carotid space.
* Parapharyngeal tumors are usually **vascular and enhance**; lymph nodes do not, and can thus be differentiated."""
            },
            {
                "title": "5. Checklist and Muscles of Mastication",
                "content": """### What to Look for on a Nasopharyngeal CT *(DMR Reference, p406)*
1. Obliteration of the fossa of Rosenmuller.
2. Soft tissue masses.
3. Mucosal thickening.
4. Enhancement of the pharyngobasilar membrane.
5. Obliteration of the adjacent parapharyngeal space.

### In the Oropharyngeal Area *(p406)*
Asymmetry of the airway, thickening of the tonsillar pillar, exophytic masses, ulceration and bone destruction indicate pathology.

### Muscles of Mastication *(p406)*
* Medial pterygoid, lateral pterygoid and masseter are clearly seen on an axial scan through the oropharynx.
* CT was concluded to be the test of choice for masseteric lesions (Steve and Ay-Ming Wang, as named in the text).
* **Normal masseter:** well-defined oval soft tissue structure, high density mandible medially, low density fibro-fatty tissue posterolaterally."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Fossa of Rosenmuller is below the foramen lacerum** (p405).
* **Valsalva opens the fossa in lymphoid hypertrophy, not in tumor** (p405).
* **Styloid divides the space** (p406).
* **Capping deformity: carotid space tumor** (p406).
* **Superficial asymmetry is normal; deep asymmetry is not** (p405).

**Must-draw:** axial sketch of the nasopharynx with torus, fossa and prestyloid and retrostyloid compartments, with arrows showing displacement. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Prestyloid versus Retrostyloid Compartment (DMR p406)",
                "headers": ["Feature", "Prestyloid", "Retrostyloid"],
                "rows": [
                    ["Other name", "Parapharyngeal space proper", "Carotid space"],
                    ["Contents", "Fibrofatty tissue", "Internal carotid artery, jugular vein, lateral pharyngeal nodes"],
                    ["CT", "Consistently seen as a lucent band", "Not consistently seen"],
                    ["Typical tumors", "Parotid and pterygoid region tumors impinge on it", "Neurogenic and lymph node tumors"]
                ]
            },
            {
                "title": "Lymphoid Hypertrophy versus Nasopharyngeal Tumor (DMR p405)",
                "headers": ["Feature", "Lymphoid hypertrophy", "Invasive tumor"],
                "rows": [
                    ["Margins", "Discrete", "Infiltrating"],
                    ["Pharyngobasilar fascia", "Not pierced", "Pierced"],
                    ["Fossa on Valsalva", "Expands", "Unchanged"],
                    ["Age", "Younger, occasionally older", "Not stated"]
                ]
            }
        ],
        "must_draw": "Axial nasopharynx: torus tubarius, eustachian orifice, fossa of Rosenmuller, styloid process, prestyloid fat, carotid space; arrows for medial, lateral and posterior displacement.",
        "viva_questions": [
            "What is the torus tubarius? (Answer: The mucosal prominence of the cartilaginous end of the eustachian tube [p405].)",
            "Shape of the torus? (Answer: Inverted J [p405].)",
            "Where is the fossa of Rosenmuller? (Answer: Posterior and superior to the torus, below the foramen lacerum [p405].)",
            "Why is this fossa important? (Answer: It is a route of intracranial spread of nasopharyngeal neoplasms [p405].)",
            "Use of the Valsalva maneuver? (Answer: The fossa expands in lymphoid hypertrophy but not in tumor [p405].)",
            "Is the pharyngobasilar fascia seen on CT? (Answer: Not separately [p405].)",
            "Which muscle gives most of the muscle density? (Answer: Levator palatini [p405].)",
            "Which cyst arises in the pharyngeal bursa? (Answer: Tornwaldt's cyst [p405].)",
            "Are superficial nasopharyngeal landmarks symmetric? (Answer: Often asymmetric; deep planes are symmetric [p405].)",
            "What divides the parapharyngeal space? (Answer: The styloid process [p406].)",
            "Contents of the carotid space? (Answer: Internal carotid artery, jugular vein, lateral pharyngeal nodes [p406].)",
            "What is the capping deformity? (Answer: Anteriorly convex lucent curve from a carotid space tumor [p406].)",
            "Which tumors impinge on the medial aspect? (Answer: Nasopharyngeal carcinomas [p406].)",
            "Which tumors impinge laterally? (Answer: Parotid and pterygoid region tumors [p406].)",
            "How does a normal masseter look on CT? (Answer: Well-defined oval soft tissue with mandible medially and fat posterolaterally [p406].)"
        ]
    },
    {
        "id": "rad_r20_tongue_floor_mouth",
        "title": "CT and MRI Anatomy of the Tongue and Floor of the Oral Cavity",
        "badge": "5-Mark Short Note Model",
        "category": "Radiology: Normal Anatomy and Implants",
        "reading_time": "7 min read",
        "key_points": [
            "The tongue is divided into an anterior two thirds and a posterior one third (DMR Reference, p406).",
            "Mucosa enhances and is denser than the intrinsic muscles (p406).",
            "Tissue planes are not apparent in the body and tip, so look for density change (p406).",
            "The lingual tonsil is isodense with mucosa and must not be called a mass (p406-408).",
            "The fibrofatty lingual septum is the midline guide; its alteration suggests contralateral spread (p408).",
            "Genioglossus forms most of the tongue bulk and looks less dense than geniohyoid (p408).",
            "Mylohyoid forms the floor of the oral cavity (p408)."
        ],
        "clinical_pearl": "Before planning surgery for a lateral tongue cancer, check the midline septum on the scan. If it is displaced or lost, suspect spread to the other side.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe the CT and MRI anatomy of the tongue and floor of the mouth.
* **Short Notes (5 Marks each):** (a) Lingual septum; (b) Lingual tonsil on CT; (c) Contents of the sublingual space.
* **Brief Answers (2 Marks each):** (1) Which muscle forms the floor of the mouth; (2) Why is genioglossus less dense; (3) What is the ranine vein.

### Formal Verbatim Text *(DMR Reference)*
> **Tongue:** "The tongue is composed principally of muscles covered by a specialized mucosa and divided into an anterior two thirds and posterior one third." *(p406)*

> **Lingual tonsil:** "The increased lymphoid component within the submucosal tissues of the base of the tongue represents the lingual tonsil, a component of Waldeyer's lymphatic ring" *(p406)*"""
            },
            {
                "title": "2. Tongue",
                "content": """### Muscles and Mucosa *(DMR Reference, p406)*
* The main substance is **intrinsic and extrinsic** muscle.
* Normal mucosal enhancement: mucosa is **denser** than the intrinsic musculature.
* Orientation of the intrinsic muscles is not well appreciated on CT.
* Tissue planes in the **body and apex** are not apparent. For small masses rely on **abnormal tissue density**, not on displaced planes.

### Lingual Tonsil *(p406-408)*
* Soft tissue density, **isodense with mucosa**; mucosal thickness more prominent than elsewhere on the tongue.
* Part of **Waldeyer's ring**; should not be confused with a mass.
* A **smooth** surface favors normal tissue; carcinoma or lymphoma frequently has **surface irregularity**."""
            },
            {
                "title": "3. Floor of the Mouth",
                "content": """### From the Midline Outwards *(DMR Reference, p408)*
| Structure | What it is | Significance |
| :--- | :--- | :--- |
| **Lingual septum** | Midline fibrofatty septum; low density on CT, high signal on MRI | Readily seen between the paired geniohyoid and genioglossus; not easily seen toward the dorsum. Compression, displacement or invasion suggests **contralateral spread** |
| **Genioglossus** | Fans into the entire inferior surface of the tongue; great majority of the bulk | Fanning makes it **less dense** than the geniohyoid; best seen on **coronal CT** |
| **Geniohyoid** | Lies beneath the genioglossus | Denser |
| **Mylohyoid** | From the mylohyoid line on the medial mandible | Forms the **floor of the oral cavity** |

Extrinsic tongue muscles lie superior and medial within the muscular sling of the **suprahyoid** muscles.

### Contents of the Sublingual Space *(p408)*
1. Sublingual glands.
2. Submandibular duct.
3. Lingual nerve.
4. Deep lingual and sublingual veins, which form the **ranine vein** (accompanying vein of the hypoglossal nerve).
5. Hypoglossal nerves."""
            },
            {
                "title": "4. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Lost septum: contralateral spread** (p408).
* **Smooth base of tongue: lingual tonsil** (p408).
* **Genioglossus: most of the bulk, less dense** (p408).
* **Mylohyoid: the floor** (p408).

**Must-draw:** coronal section of the floor of the mouth with septum, genioglossus, geniohyoid, mylohyoid, anterior digastric and sublingual gland. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Lingual Tonsil versus Tumor at the Tongue Base (DMR p406-408)",
                "headers": ["Feature", "Lingual tonsil", "Carcinoma or lymphoma"],
                "rows": [
                    ["Surface", "Smooth", "Frequently irregular"],
                    ["Density", "Isodense with mucosa", "Abnormal tissue enhancement"],
                    ["Meaning", "Normal, Waldeyer's ring", "Pathology"]
                ]
            },
            {
                "title": "Genioglossus versus Geniohyoid (DMR p408)",
                "headers": ["Feature", "Genioglossus", "Geniohyoid"],
                "rows": [
                    ["Position", "Above", "Below"],
                    ["Pattern", "Fan shaped", "Not fanned"],
                    ["Density", "Less dense", "Denser"]
                ]
            }
        ],
        "must_draw": "Coronal floor of mouth: tongue, lingual septum, genioglossus, geniohyoid, mylohyoid sling, anterior belly of digastric, sublingual gland and space, mandible.",
        "viva_questions": [
            "Main substance of the tongue? (Answer: Intrinsic and extrinsic muscles [p406].)",
            "Which is denser after contrast, mucosa or intrinsic muscle? (Answer: Mucosa [p406].)",
            "How are small tongue masses detected? (Answer: By abnormal tissue density, since planes are not apparent [p406].)",
            "What is the lingual tonsil part of? (Answer: Waldeyer's ring [p406].)",
            "How is lingual tonsil told from cancer? (Answer: Smooth surface; cancer is frequently irregular [p408].)",
            "What is the lingual septum? (Answer: A midline fibrofatty septum [p408].)",
            "Septum on CT and MRI? (Answer: Low density on CT, high signal on MRI [p408].)",
            "What does alteration of the septum suggest? (Answer: Contralateral spread of pathology [p408].)",
            "Which muscle forms most of the tongue bulk? (Answer: Genioglossus [p408].)",
            "Why is genioglossus less dense? (Answer: Its fanning pattern [p408].)",
            "Which muscle forms the floor of the oral cavity? (Answer: Mylohyoid [p408].)",
            "Name the contents of the sublingual space. (Answer: Sublingual gland, submandibular duct, lingual nerve, ranine vein, hypoglossal nerve [p408].)",
            "Which plane shows genioglossus best? (Answer: Coronal CT [p408].)"
        ]
    },
    {
        "id": "rad_r20_salivary_gland_anatomy",
        "title": "CT and MRI Anatomy of the Salivary Glands: Parotid, Facial Nerve Landmarks and Submandibular Gland",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Normal Anatomy and Implants",
        "reading_time": "8 min read",
        "key_points": [
            "CT is the method of choice for masses in or about the salivary glands; sensitivity nearly 100% (DMR Reference, p408).",
            "Parotid CT number is low, -10 to 10 HU, because of fibro-fatty tissue (p408).",
            "80 percent of the parotid overlies the masseter and mandible, 20 percent the retromandibular region (p408).",
            "The facial nerve lies just lateral to the retromandibular vein (p409).",
            "In lower axial sections the nerve lies 8.5 mm posterior to the ramus (p410).",
            "The submandibular gland is denser, 35-60 HU, like muscle (p410).",
            "Mylohyoid divides the submandibular gland into superficial and deep lobes (p410)."
        ],
        "clinical_pearl": "The facial nerve is hard to see on CT, but the retromandibular vein is not. If the vein is pushed laterally, warn the surgeon that the nerve is displaced too.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe the CT anatomy of the major salivary glands.
* **Short Notes (5 Marks each):** (a) Locating the facial nerve on CT; (b) Submandibular gland on CT; (c) Deep lobe parotid tumor versus parapharyngeal tumor.
* **Brief Answers (2 Marks each):** (1) CT number of the parotid gland; (2) Structures within the parotid; (3) What divides the submandibular gland.

### Formal Verbatim Text *(DMR Reference)*
> **Parotid position:** "80 percent of it over lies the masseter and mandible, and 20 percent over the retromandibular region. The isthmus of the parotid lies in the stylomandibular tunnel." *(p408)*

> **CT for salivary masses:** "CT is the method of choice in the examination of masses in or about the salivary glands. The sensitivity of CT scan in the detection of salivary gland lesion is nearly 100%." *(p408)*

> **Submandibular gland:** "The sub mandibular gland is an L-shaped gland divided into superficial and deep lobes by the mylohyoid muscle." *(p410)*"""
            },
            {
                "title": "2. General Points",
                "content": """### Glands *(DMR Reference, p408)*
* **Major:** parotid, submandibular, sublingual. **Minor:** throughout the submucosa of the oral cavity.
* CT shows the presence or absence of a mass, its **extent**, and whether it arose **within or outside** the gland.
* The glands are also depicted well on **MRI**."""
            },
            {
                "title": "3. Parotid Gland",
                "content": """### Form and Density *(DMR Reference, p408)*
* Triangular gland, posterolateral to the mandible. The isthmus lies in the stylomandibular tunnel.
* Mostly fibro-fatty tissue: **-10 to 10 HU**, slightly **hypodense** on CT.
* Enhances with contrast, CT number rising up to **10-20 HU**.

### Structures Within the Gland *(p408)*
1. **Facial nerve:** most important; enters from the posteromedial surface and divides into **5 terminal branches** before leaving.
2. **Retromandibular vein.**
3. **External carotid artery.**

### Four Ways to Locate the Facial Nerve *(p408-410)*
1. Small soft tissue density on an axial CT just inferior to the **stylomastoid foramen**.
2. **Just lateral to the retromandibular vein**, which is prominent on plain and contrast images; lateral displacement of the vein goes with displacement of the nerve.
3. A **straight line** from between the posterior belly of digastric and sternocleidomastoid to the lateral border of the mandible, on a section through the superior aspect of the gland.
4. **8.5 mm posterior to the ramus** in the lower axial sections."""
            },
            {
                "title": "4. Deep Lobe Tumor or Parapharyngeal Tumor?",
                "content": """### Differentiation *(DMR Reference, p410)*
| Feature | Deep lobe parotid tumor | Parapharyngeal tumor |
| :--- | :--- | :--- |
| **Lucent line between mass and gland** | Not described | **Present**: compressed fibro-fatty tissue |
| **Usual type** | Mixed tumor | Neurogenic |
| **Contrast** | Does not enhance | Enhances |"""
            },
            {
                "title": "5. Submandibular Gland and Nearby Nodes",
                "content": """### Submandibular Gland *(DMR Reference, p410)*
* **L-shaped**; superficial and deep lobes divided by the **mylohyoid**.
* Density **35-60 HU**, higher than the parotid and comparable to muscle.
* **Superficial part:** between the angle of the mandible and the hyoid; a well-defined oval mass surrounded by fat on axial CT.
* **Deep lobe:** not readily identified on axial scans because its density is close to adjacent tissue; may be shown on **direct coronal** scans.
* Both glands enhance with contrast, as bilaterally symmetrical oval masses (figure legend).

### Lymph Nodes *(p410)*
* Many small nodes lie near the parotid and submandibular glands. They are focal areas of slightly **increased density** on plain films.
* **CT sialography** (contrast in the gland) helps differentiate glandular from nodal pathology."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Parotid -10 to 10 HU; submandibular 35-60 HU** (p408, p410).
* **80 and 20 percent** (p408).
* **Nerve lateral to the vein** (p409).
* **8.5 mm behind the ramus** (p410).
* **Lucent line: parapharyngeal origin** (p410).

**Must-draw:** axial section through the parotid with ramus, masseter, retromandibular vein, external carotid artery and facial nerve. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Parotid versus Submandibular Gland on CT (DMR p408-410)",
                "headers": ["Feature", "Parotid", "Submandibular"],
                "rows": [
                    ["Shape", "Triangular", "L-shaped"],
                    ["CT number", "-10 to 10 HU", "35-60 HU"],
                    ["Look", "Slightly hypodense", "Like muscle"],
                    ["Reason", "Fibro-fatty tissue", "Denser gland (reason not stated)"],
                    ["Divided by", "Lobes about the facial nerve (extra, not in this chapter)", "Mylohyoid muscle"]
                ]
            }
        ],
        "must_draw": "Axial parotid region: masseter, ramus, medial pterygoid, retromandibular vein, facial nerve just lateral to it, external carotid artery, deep lobe near the parapharyngeal space.",
        "viva_questions": [
            "Imaging method of choice for salivary masses in this chapter? (Answer: CT [p408].)",
            "Sensitivity of CT for salivary lesions? (Answer: Nearly 100% [p408].)",
            "CT number of the parotid? (Answer: -10 to 10 HU [p408].)",
            "Why is the parotid hypodense? (Answer: It is mostly fibro-fatty tissue [p408].)",
            "How much of the parotid overlies the masseter and mandible? (Answer: 80 percent [p408].)",
            "Where is the isthmus of the parotid? (Answer: In the stylomandibular tunnel [p408].)",
            "Three structures in the parotid? (Answer: Facial nerve, retromandibular vein, external carotid artery [p408].)",
            "How many terminal branches has the facial nerve? (Answer: 5 [p408].)",
            "Relation of the facial nerve to the retromandibular vein? (Answer: Just lateral to it [p409].)",
            "Distance of the nerve behind the ramus? (Answer: 8.5 mm [p410].)",
            "What suggests that a mass is parapharyngeal and not deep lobe? (Answer: A thin lucent line between the mass and the gland [p410].)",
            "Shape of the submandibular gland? (Answer: L-shaped [p410].)",
            "CT number of the submandibular gland? (Answer: 35-60 HU [p410].)",
            "How is the deep lobe of the submandibular gland shown? (Answer: Direct coronal scans [p410].)",
            "Use of CT sialography? (Answer: To differentiate glandular from nodal pathology [p410].)"
        ]
    },
    {
        "id": "rad_r20_sinonasal_anatomy",
        "title": "CT Anatomy of the Sinonasal Region: Maxillary Sinus Recesses, Septa, Ethmomaxillary Plate, Lamina Papyracea and Retroantral Fat",
        "badge": "5-Mark Short Note Model",
        "category": "Radiology: Normal Anatomy and Implants",
        "reading_time": "6 min read",
        "key_points": [
            "The scan should include all paranasal sinuses and adjacent structures (DMR Reference, p410).",
            "Maxillary sinuses are the largest, air filled spaces in the body of the maxilla (p410).",
            "Complete septa can form a blind compartment in which pathology may arise (p410).",
            "The osteomeatal unit must be evaluated (p410).",
            "Ethmomaxillary plate separates the ethmoid and maxillary sinuses (p410).",
            "Lamina papyracea is the ethmoid part of the medial orbital wall (p410-411).",
            "Loss of the retroantral fat pad means transmural extension of disease (p411)."
        ],
        "clinical_pearl": "On an axial scan of a sinus mass, look at the fat behind the sinus first. If the retroantral fat pad is gone, the disease has left the sinus.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe the CT anatomy of the maxillary sinus and the features to be evaluated in sinonasal disease.
* **Short Notes (5 Marks each):** (a) Retroantral fat pad; (b) Septa of the maxillary sinus; (c) Checklist for a paranasal sinus CT.
* **Brief Answers (2 Marks each):** (1) What is the lamina papyracea; (2) What is the ethmomaxillary plate; (3) Recesses of the maxillary sinus.

### Formal Verbatim Text *(DMR Reference)*
> **Ethmomaxillary plate:** "The ethmo-maxillary plate is a thin plate of bone separating the ethmoid and the maxillary sinuses." *(p410)*

> **Retroantral fat:** "Loss of this fat pad can occur as a result of the transmural extension of an inflammatory or neoplastic process involving the sinus." *(p411)*"""
            },
            {
                "title": "2. Normal Anatomy",
                "content": """### Maxillary Sinuses *(DMR Reference, p410)*
* Largest of the paranasal sinuses; air filled on axial and coronal CT.
* **Superior segment (infraorbital extension):** seen on axial sections through the lower orbits, posterior and lateral to the posterior ethmoid air cells.
* **Zygomatic and alveolar recesses:** seen on axial sections through the middle and lower thirds.
* **Septa:** occasional; when complete they can form a **blind non-communicating compartment** in which pathology may arise.

### Walls and Plates *(p410-411)*
| Structure | Description |
| :--- | :--- |
| **Medial walls of the maxillary sinuses** | Form the lateral walls of the **lower two thirds** of the nose |
| **Ethmoid bones** | Form the lateral walls of the **upper third** of the nose |
| **Osteomeatal unit** | Important area to evaluate |
| **Ethmomaxillary plate** | Thin plate between the ethmoid and maxillary sinuses |
| **Lamina papyracea** | Lateral portion of the ethmoid labyrinth, a large segment of the medial wall of the orbit |
| **Retroantral (buccal) fat pad** | Adjacent to the lateral wall of the sinus |"""
            },
            {
                "title": "3. What to Evaluate",
                "content": """### Checklist *(DMR Reference, p410-411)*
1. **Air-fluid levels.**
2. **Mucosal thickening** and enhancement.
3. **Soft tissue masses.**
4. **Hyperostotic changes.**
5. **Bone displacement or destruction**; bowing of the sinus wall or nasal septum.
6. **Nasal airways:** masses, foreign bodies.
7. **Retroantral fat pad** on axial sections: loss means transmural extension.
8. **Overlying soft tissues** of the anterior, lateral and oral surfaces of the sinus.

**Trap *(p411-412)*:** a neoplasm arising on any of these surfaces may invade the sinus and, without adequate history, be indistinguishable from an advanced neoplasm arising within the sinus."""
            },
            {
                "title": "4. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Lower two thirds of the lateral nasal wall: maxillary sinus** (p410).
* **Blind compartment: complete septum** (p410).
* **Lamina papyracea: ethmoid and orbit** (p411).
* **Retroantral fat loss: spread through the wall** (p411).

**Must-draw:** coronal section with maxillary and ethmoid sinuses, turbinates, lamina papyracea and orbit. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Ethmomaxillary Plate versus Lamina Papyracea (DMR p410-411)",
                "headers": ["Feature", "Ethmomaxillary plate", "Lamina papyracea"],
                "rows": [
                    ["Separates", "Ethmoid and maxillary sinuses", "Ethmoid sinus and orbit"],
                    ["Nature", "Thin plate of bone", "Lateral portion of the ethmoid labyrinth"]
                ]
            }
        ],
        "must_draw": "Coronal sinonasal section: crista galli, cribriform plate, ethmoid cells, lamina papyracea, orbit, ethmomaxillary plate, middle and inferior turbinates, septum, maxillary sinus and hard palate.",
        "viva_questions": [
            "What must a sinonasal scan include? (Answer: All paranasal sinuses and adjacent structures [p410].)",
            "Largest paranasal sinus? (Answer: Maxillary [p410].)",
            "Where is the infraorbital extension seen? (Answer: On axial sections through the lower orbits [p410].)",
            "Where are the zygomatic and alveolar recesses seen? (Answer: Axial sections through the middle and lower thirds of the sinus [p410].)",
            "Why do complete septa matter? (Answer: They form a blind compartment in which pathology may arise [p410].)",
            "What forms the lateral wall of the lower two thirds of the nose? (Answer: Medial walls of the maxillary sinuses [p410].)",
            "What forms the upper third? (Answer: Ethmoid bones [p410].)",
            "What is the ethmomaxillary plate? (Answer: Thin bone between the ethmoid and maxillary sinuses [p410].)",
            "What is the lamina papyracea? (Answer: Lateral part of the ethmoid labyrinth in the medial orbital wall [p410-411].)",
            "Where is the retroantral fat pad? (Answer: Adjacent to the lateral wall of the sinus [p411].)",
            "What does its loss mean? (Answer: Transmural extension of inflammation or neoplasm [p411].)",
            "Four abnormalities to look for? (Answer: Air-fluid level, mucosal thickening, mass, bone destruction [p411].)"
        ]
    },
    {
        "id": "rad_r20_dentascan_canal",
        "title": "Dentascan Images: Locating the Mandibular Canal by Cortical Niche Sign, Triangulation and Interpolation",
        "badge": "5-Mark Short Note Model",
        "category": "Radiology: Normal Anatomy and Implants",
        "reading_time": "5 min read",
        "key_points": [
            "Dentascan images are used after the lateral and axial scout images to locate the inferior alveolar canal (DMR Reference, p412).",
            "Cortical niche sign: the canal indents the inner aspect of the lingual cortex (p412).",
            "Triangulation: use tick marks when the canal is seen on one image but not another (p412).",
            "Interpolation: distance from the inferior cortex to the lower border of the canal is constant in one patient (p412).",
            "It stays constant because resorption always occurs on the superior surface of the bone (p412)."
        ],
        "clinical_pearl": "If the canal vanishes on the slice where the implant is planned, measure up from the inferior border on a slice where it is seen. That distance carries over.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Not usually set alone; include it in an essay on implant imaging.
* **Short Notes (5 Marks each):** (a) Methods of locating the mandibular canal on dentascan images; (b) Interpolation.
* **Brief Answers (2 Marks each):** (1) Cortical niche sign; (2) Why is interpolation reliable; (3) When is triangulation used.

### Formal Verbatim Text *(DMR Reference)*
> **Cortical niche sign:** "The mandibular canal creates an indentation on the inner aspect of the lingual cortex as it traverses the mandible." *(p412)*

> **Triangulation:** "This is used to locate the canal if it is seen only on one image, but not on another image." *(p412)*

> **Interpolation:** "The distance from the inferior cortex of the mandible to the lower border of the mandibular canal is noted. This remains constant for all para-axial images of the same patient because bone resorption occurs always on the superior surface of the bone" *(p412)*"""
            },
            {
                "title": "2. The Three Methods",
                "content": """### Steps *(DMR Reference, p412)*
| Method | How | Caution or basis |
| :--- | :--- | :--- |
| **Cortical niche sign** | Find the indentation on the inner aspect of the lingual cortex (later printed "central niche sign") | Seen on a number of consecutive para-axial images; do not confuse it with pathology |
| **Triangulation** | Locate the canal on the **panoramic** image; note the tick marks below and at the side; select the same **para-axial** image; count the **axial** tick marks | Works like longitude and latitude in an atlas |
| **Interpolation** | Note the distance from the inferior cortex to the lower border of the canal, then apply it to other cross-sectional images | Constant in the same patient, since resorption is always on the superior surface |"""
            },
            {
                "title": "3. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Niche: lingual cortex, inner aspect** (p412).
* **Triangulation: tick marks** (p412).
* **Interpolation: measure from the lower border** (p412).

**Must-draw:** three cross sections of the mandible, one for each method. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Triangulation versus Interpolation (DMR p412)",
                "headers": ["Feature", "Triangulation", "Interpolation"],
                "rows": [
                    ["Used when", "Canal is seen on one image but not on another", "Canal must be found on cross-sectional images"],
                    ["Tool", "Tick marks on panoramic, para-axial and axial images", "Distance from the inferior cortex"],
                    ["Basis", "Coordinates, like an atlas", "Resorption occurs only on the superior surface"]
                ]
            }
        ],
        "must_draw": "Three mandibular cross sections: niche in the lingual cortex, tick marks linking panoramic and para-axial images, and equal distances from the inferior cortex.",
        "viva_questions": [
            "What are dentascan images used for here? (Answer: To locate the inferior alveolar canal [p412].)",
            "Which images are taken first? (Answer: Lateral and axial scout images [p412].)",
            "Three methods of locating the canal? (Answer: Cortical niche sign, triangulation, interpolation [p412].)",
            "Where is the cortical niche? (Answer: Inner aspect of the lingual cortex [p412].)",
            "How is the niche told from pathology? (Answer: It is seen on a number of consecutive para-axial images [p412].)",
            "When is triangulation used? (Answer: When the canal is seen on one image but not on another [p412].)",
            "What guides triangulation? (Answer: Tick marks at the side and below the images [p412].)",
            "What is triangulation compared to? (Answer: Longitude and latitude in an atlas [p412].)",
            "Which distance is used in interpolation? (Answer: From the inferior cortex to the lower border of the canal [p412].)",
            "Why is that distance constant? (Answer: Resorption always occurs on the superior surface [p412].)",
            "Is the distance constant between patients? (Answer: No, only for images of the same patient [p412].)",
            "Another name for the cross-sectional images? (Answer: Para-axial images [p412].)"
        ]
    },
    {
        "id": "rad_r20_sectional_atlas",
        "title": "Sectional Atlas of the Head and Neck: Labelled CT Landmarks by Level and the Book's Key to 157 Structures",
        "badge": "Spotter Reference",
        "category": "Radiology: Normal Anatomy and Implants",
        "reading_time": "9 min read",
        "key_points": [
            "Landmarks are learned level by level: trachea, larynx, submandibular, tongue base, mandible, pharynx (DMR Reference, p403-408).",
            "At the trachea: thyroid, common carotid artery, internal jugular vein (p403).",
            "At the submandibular level: hyoid, vallecula, epiglottis, piriform sinus (p407).",
            "At the pharynx: torus tubarius, fossa of Rosenmuller, clivus (p405).",
            "The book lists 157 structures for its section figures (p412-421).",
            "Numbers on some figures do not match the printed key (p418)."
        ],
        "clinical_pearl": "Fix the level first, then name the structures. The bone in the section tells you the level: hyoid, symphysis, or clivus with condyles.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Not usually set alone; it is used for spotters and labelled diagrams.
* **Short Notes (5 Marks each):** (a) Landmarks on an axial CT at the level of the pharynx; (b) Landmarks on a coronal CT of the sinonasal region.
* **Brief Answers (2 Marks each):** Name four structures seen at the level of (1) the trachea; (2) the tongue base; (3) the mandible.

### Source Note *(DMR Reference, p403-421)*
The tables below list the labels printed on the book's figures, read from the page images. The numbered key is the book's own list."""
            },
            {
                "title": "2. Axial CT Levels from Below Upwards",
                "content": """### Labelled Structures *(DMR Reference, p403-408)*
| Level | Structures labelled |
| :--- | :--- |
| **Trachea** (Fig. 20.4, p403) | Trachea, thyroid, left common carotid artery, internal, external and anterior jugular veins, sternocleidomastoid, anterior and posterior triangles; muscle groups printed LC-LCa, AS and MS-PS |
| **Larynx** (Fig. 20.5, p403) | Thyroid cartilage, cricoid cartilage, arytenoid cartilage (vocal process), true cord, anterior commissure, strap muscle, common, external and internal carotid arteries, internal, external and anterior jugular veins, vertebral artery (VA), intervertebral foramen |
| **Submandibular** (Fig. 20.13, p407) | Hyoid bone, glossoepiglottic fold, vallecula, epiglottis, piriform sinus, submandibular gland, sternocleidomastoid, levator scapulae, posterior triangle, trapezius |
| **Floor of the mouth** (Fig. 20.15, p408) | Anterior belly and intermediate tendon of digastric, geniohyoid, tongue base, lingual tonsil, oropharynx, submandibular gland, parotid gland |
| **Base of the tongue** (Fig. 20.16, p408) | Hyoglossus, mylohyoid, geniohyoid, masseter, medial pterygoid, retromandibular vein, posterior belly of digastric, parotid gland |
| **Mandible** (Fig. 20.12, p407) | Symphysis, body and angle of the mandible, uvula, palatine tonsil, superficial and deep parotid, facial nerve, posterior belly of digastric |
| **Pharynx** (Fig. 20.8, p405) | Clivus, torus tubarius, eustachian tube orifice, fossa of Rosenmuller, lateral and medial pterygoid, masseter, temporalis, buccinator, parotid duct (Stensen's), neck and condyle of the mandible, external auditory canal |"""
            },
            {
                "title": "3. Sinonasal Sections",
                "content": """### Labelled Structures *(DMR Reference, p411)*
| Section | Structures labelled |
| :--- | :--- |
| **Coronal, sinonasal region** (Fig. 20.23) | Cribriform plate, crista galli, roof of orbit, zygoma, superior alveolar ridge, hard palate, inferior concha, infraorbital foramen, optic foramen, anterior clinoid process, foramen rotundum, nasal septum, body of the mandible, pterygoid plates |
| **Coronal, frontal sinuses** (Fig. 20.24) | Frontal sinus, nasofrontal suture, nasal bone, cartilaginous nasal septum, anterior nasal spine, nasopalatine duct, incisive foramen |
| **Coronal, three sinuses** (Fig. 20.25) | Cribriform plate, frontal, ethmoid and maxillary sinuses, anterior ethmoidal foramen, oral cavity, tongue |
| **Axial, maxilla** (Fig. 20.26) | Anterior and posterior nasal spines, incisive foramen, maxillary alveolar ridge, hard palate, medial and lateral pterygoid plates, ramus |
| **Axial, maxillary sinus** (Fig. 20.27) | Nasolacrimal duct, infraorbital canal, inferior turbinate and meatus, vomer, zygomatic arch, foramen ovale, foramen spinosum, TMJ, eustachian tube, pterygopalatine fossa, carotid canal |
| **Axial, ethmoid and sphenoid** (Fig. 20.28) | Ethmoid sinuses, lamina papyracea, sphenoid sinus, greater sphenoid wing, sella turcica, superior orbital fissure |"""
            },
            {
                "title": "4. The Book's Key, 1 to 75",
                "content": """### Numbered List for Figures 20.30 to 20.38 *(DMR Reference, p412-414)*
**1-25:** 1 adenoidal tissue (nasopharyngeal tonsil); 2 alveolar recess of maxillary sinus; 3 anterior belly of digastric; 4 anterior nasal spine; 5 base of tongue; 6 buccal space fat; 7 buccinator; 8 carotid canal; 9 clivus; 10 concha bullosa; 11 coronoid process; 12 crista galli; 13 dens axis; 14 epiglottis; 15 ethmoid sinus; 16 eustachian tube; 17 external auditory canal; 18 external carotid artery; 19 external jugular vein; 20 facial vein; 21 foramen ovale; 22 foramen rotundum; 23 fossa of Rosenmuller (lateral pharyngeal fold); 24 frontal bone; 25 frontal process of maxilla.

**26-50:** 26 frontal sinus; 27 genial process of mandible; 28 genioglossus; 29 geniohyoid; 30 glenoid fossa; 31 greater palatine canal; 32 greater palatine foramen; 33 greater wing of sphenoid; 34 hamulus of medial pterygoid plate; 35 hard palate; 36 hyoglossus; 37 hyoid bone; 38 incisive artery canal; 39 incisive canal; 40 incisive foramen; 41 inferior meatus; 42 inferior orbital fissure; 43 inferior turbinate; 44 infraorbital canal; 45 infratemporal fossa; 46 internal carotid artery; 47 internal jugular vein; 48 lacrimal bone; 49 lacrimal sac fossa; 50 lamina papyracea of ethmoid.

**51-75:** 51 lateral pterygoid muscle; 52 lateral pterygoid plate; 53 lateral recess of sphenoid sinus; 54 lesser palatine canal; 55 levator labii superioris; 56 lingual septum; 57 longus colli; 58 major zygomatic muscle; 59 mandible; 60 mandibular alveolar bone; 61 mandibular canal; 62 mandibular condyle; 63 mandibular foramen; 64 mandibular notch; 65 mandibular ramus; 66 mandibular tooth; 67 to 74 mandibular teeth 1 to 8 (central incisor, lateral incisor, canine, first premolar, second premolar, first molar, second molar, third molar); 75 mandibular tooth crown pulp."""
            },
            {
                "title": "5. The Book's Key, 76 to 157",
                "content": """### Numbered List, Continued *(DMR Reference, p414-421)*
**76-100:** 76 mandibular tooth root; 77 mandibular tooth root canal; 78 masseter; 79 mastoid process; 80 maxilla; 81 maxillary alveolar bone; 82 maxillary sinus; 83 maxillary tooth; 84 to 91 maxillary teeth 1 to 8 (central incisor to third molar, same order); 92 maxillary tooth crown pulp; 93 maxillary tooth root; 94 maxillary tooth root canal; 95 maxillary tuberosity; 96 medial pterygoid muscle; 97 medial pterygoid plate; 98 medial wall of maxillary sinus; 99 mental foramen; 100 middle meatus.

**101-125:** 101 middle turbinate; 102 middle suture of hard palate; 103 mylohyoid line (ridge); 104 mylohyoid muscle; 105 nasal ala; 106 nasal bone; 107 nasal cavity airway; 108 nasal septum; 109 nasal vestibule; 110 nasofrontal suture; 111 nasolacrimal canal (printed "11"); 112 nasopharynx; 113 olfactory recess; 114 orbicularis oris; 115 orbit; 116 oropharynx; 117 palatal recess of maxillary sinus; 118 palatine tonsil; 119 parapharyngeal space; 120 parotid gland; 121 accessory parotid gland; 122 parotid, deep lobe; 123 parotid, superficial lobe; 124 perpendicular plate of ethmoid; 125 platysma.

**126-157:** 126 posterior belly of digastric; 127 pterygoid fossa; 128 pterygoid process of sphenoid; 129 pterygomandibular space; 130 pterygopalatine fossa; 131 retromandibular vein; 132 retromolar trigone; 133 soft palate; 134 sphenoid bone; 135 sphenoid sinus; 136 sphenoid sinus septum; 137 sphenozygomatic suture; 138 Stensen's duct; 139 sternocleidomastoid; 140 styloid process; 141 sublingual gland; 142 sublingual space; 143 submandibular gland; 144 submandibular space; 145 submental space; 146 superior turbinate; 147 temporalis; 148 tongue, oral; 149 torus tubarius; 150 uvula; 151 vomer; 152 zygoma; 153 zygomatic arch; 154 temporomandibular joint (Fig. 20.39); 155 foramen ovale (Fig. 20.40); 156 foramen rotundum (Fig. 20.41); 157 superior and inferior orbital fissure (Fig. 20.42).

**[NOTE]** On Figures 20.34 and 20.35 (p418) several printed numbers run one or two behind this key. For example, the mandibular canal is marked 60 but is 61 in the key, and the submandibular gland is marked 141 but is 143. Trust the anatomy, not the number."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Hyoid in the section: submandibular level** (p407).
* **Clivus with condyles: pharynx level** (p405).
* **Foramen ovale and spinosum: axial maxillary sinus level** (p411).
* **Piriform sinus and vallecula: submandibular level** (p407).

**Must-draw:** a side view of the head and neck with the axial levels marked and two key structures for each. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Trachea Level versus Larynx Level on Axial CT (DMR p403)",
                "headers": ["Feature", "Trachea level", "Larynx level"],
                "rows": [
                    ["Airway wall", "Trachea with thyroid beside it", "Thyroid and cricoid cartilages, arytenoids, true cords"],
                    ["Carotid labels", "Common carotid", "Common, external and internal carotid"],
                    ["Other label", "Anterior and posterior triangles", "Vertebral artery, intervertebral foramen"]
                ]
            }
        ],
        "must_draw": "Side view of the head and neck with axial levels: pharynx, mandible, tongue base, floor of mouth, submandibular, larynx, trachea, each with its key landmarks.",
        "viva_questions": [
            "Name four landmarks at the level of the trachea. (Answer: Thyroid, common carotid, internal jugular vein, sternocleidomastoid [p403].)",
            "Which cartilages are seen at the laryngeal level? (Answer: Thyroid, cricoid and arytenoid [p403].)",
            "Which bone marks the submandibular level? (Answer: Hyoid [p407].)",
            "Name two air spaces at the submandibular level. (Answer: Vallecula and piriform sinus [p407].)",
            "Which bone lies behind the nasopharynx at pharynx level? (Answer: Clivus [p405].)",
            "Which duct is labelled at the pharynx level? (Answer: Parotid or Stensen's duct [p405].)",
            "Which midline structure is seen at the mandible level? (Answer: Uvula [p407].)",
            "Which lymphoid tissue is labelled at the floor of the mouth level? (Answer: Lingual tonsil [p408].)",
            "Which vein is labelled at the tongue base level? (Answer: Retromandibular vein [p408].)",
            "Which foramina are labelled on the axial maxillary sinus section? (Answer: Ovale and spinosum [p411].)",
            "Which structure lies between the sphenoid wing and orbit on the axial section? (Answer: Superior orbital fissure [p411].)",
            "What crosses the midline above the cribriform plate on a coronal section? (Answer: Crista galli [p411].)",
            "How many structures are in the book's key? (Answer: 157 [p412-421].)"
        ]
    }
]
