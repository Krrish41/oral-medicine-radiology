# -*- coding: utf-8 -*-
"""
Oral Medicine and Radiology Pro - Part B: Radiology
DMR Reference Chapter 17: Digital Radiography (PDF pages 352-362)

1. Digital Radiography: Purpose, Dose, Methods and Equipment
2. Digital Image Formation: Analog versus Digital, Pixels, ADC, Terminology and Detector Characteristics
3. Digital Detectors: CCD, CMOS, CID, PSP and Flat Panel
4. Film, CCD/CMOS and PSP Compared
5. Digital Image Display and Processing
6. Digital Subtraction Radiography
7. Advantages, Disadvantages and Other Clinical Applications
"""

CHAPTERS = [
    {
        "id": "rad_r17_digital_methods_equipment",
        "title": "Digital Radiography: Definition, Purpose, Radiation Exposure, Intraoral and Extraoral Methods, and Equipment",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "8 min read",
        "key_points": [
            "Image captured by a sensor, broken into electronic pieces, and presented and stored by a computer (DMR Reference, p352).",
            "Exposure time is 50 to 80 percent less than with E-speed film (p352).",
            "Three intraoral methods: direct, indirect and storage phosphor imaging (p352).",
            "Direct: sensor in the mouth, image within seconds; indirect: existing film digitized with a CCD camera (p352).",
            "Storage phosphor: wireless, reusable flexible plate, read by a high-speed scanner (p352).",
            "Extraoral: PSP (CR) or CCD (DR); PSP is the most commonly used (p352-353).",
            "Components: X-radiation source, sensor, digital image display (p353)."
        ],
        "clinical_pearl": "For root canal length and implant placement choose a direct sensor: the picture is on the screen within seconds, while the patient and the instrument are still in position.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** What is digital radiography? Describe the methods of obtaining a digital image, the equipment, and its advantages and disadvantages.
* **Short Notes (5 Marks each):** (a) Direct digital imaging; (b) Indirect digital imaging; (c) Storage phosphor imaging; (d) Equipment for digital radiography.
* **Brief Answers (2 Marks each):** (1) Define digital radiography; (2) Dose reduction in digital radiography; (3) Expand PSP and CCD; (4) CR and DR systems.

### Formal Verbatim Definitions *(DMR Reference)*
> **Digital radiography:** "The term digital radiography refers to a method of capturing a radiographic image using a sensor, breaking it into electronic pieces and presenting and storing the image using a computer." *(p352)*

> **Direct digital imaging:** "Here a sensor is placed in the patient's mouth and exposed to radiation. The sensor captures the radiographic image and then transmits the image to a computer monitor, and within seconds the image appears on the computer screen." *(p352)*

> **Indirect digital imaging:** "In this method an existing X-ray film is digitized using a CCD camera, which scans the image, digitizes or converts the image and then displays it on the computer monitor." *(p352)*

> **Storage phosphor imaging:** "It is a wireless digital radiography system. A reusable imaging plate coated with phosphors is used." *(p352)*"""
            },
            {
                "title": "2. Purpose and Radiation Exposure",
                "content": """### Uses *(DMR Reference, p352)*
1. Detect lesions, diseases and conditions of the teeth and surrounding structures.
2. Confirm or classify suspected disease.
3. Provide information **during procedures** (root canal instrumentation, surgical placement of implants).
4. Evaluate growth and development.
5. Illustrate changes secondary to caries, periodontal disease or trauma.
6. Document the condition of a patient at a specific point of time.

Not limited to intraoral images: panoramic and cephalometric images may also be obtained.

### Radiation Exposure *(p352)*
The sensor is **more sensitive to X-rays** than film. Exposure time is **50 to 80 percent less** than for conventional radiography using **E-speed film**, so the absorbed dose is much lower."""
            },
            {
                "title": "3. Methods of Obtaining a Digital Image",
                "content": """### Intraoral *(DMR Reference, p352)*
| Method | How it works | Speed |
| :--- | :--- | :--- |
| **Direct** | Sensor in the mouth sends the image to the monitor | Within seconds |
| **Indirect** | An **existing film** is scanned by a **CCD camera** and digitized | After film processing |
| **Storage phosphor** | Wireless, **flexible reusable plate**; a **high-speed scanner** converts the information to electronic files | After scanning |

### Extraoral *(p352-353)*
| System | Features |
| :--- | :--- |
| **PSP based (Computed Radiography, CR)** | Extraoral projections and image analysis, including panoramic; **most commonly used** |
| **CCD systems (DR)** | Solid state linear array of photodiodes (printed "photoiodides"). Larger CCD sensors are **extremely expensive** and usually need a new X-ray generator, although a **retro-fit** system has been developed |"""
            },
            {
                "title": "4. Equipment",
                "content": """### Essential Components of a Direct System *(DMR Reference, p353-354)*
1. **X-radiation source:** a conventional X-ray unit, with the **timer adapted** to allow exposures in a time frame of **1/100th of a second**. It still works for conventional radiography.
2. **Sensor:** extraoral, **PSP plates**; intraoral, a small **detector** placed in the mouth instead of film.
3. **Digital image display.**"""
            },
            {
                "title": "5. High-Yield Viva Pearls & Must-Draw",
                "content": """* **50 to 80 percent less exposure than E-speed film** (p352).
* **Direct, indirect, storage phosphor** (p352).
* **CR = PSP; DR = CCD** (p352).
* **Timer 1/100th of a second** (p354).

**Must-draw:** three parallel flow charts: direct (sensor to computer), indirect (film, CCD camera, computer) and storage phosphor (plate, scanner, computer). View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Direct versus Indirect versus Storage Phosphor Imaging (DMR p352)",
                "headers": ["Feature", "Direct", "Indirect", "Storage phosphor"],
                "rows": [
                    ["Receptor", "Electronic sensor", "Existing film", "Phosphor coated plate"],
                    ["Converted by", "The sensor itself", "CCD camera", "High-speed scanner"],
                    ["Image ready", "Within seconds", "After the film is processed", "After scanning"],
                    ["Wire", "Usually a cable", "Not applicable", "Wireless"]
                ]
            }
        ],
        "must_draw": "Three routes to a digital image: direct sensor, indirect scanning of a film, and storage phosphor plate with scanner.",
        "viva_questions": [
            "Define digital radiography. (Answer: Capturing a radiographic image with a sensor, breaking it into electronic pieces and presenting and storing it with a computer [p352].)",
            "By how much is exposure reduced? (Answer: 50 to 80 percent less than with E-speed film [p352].)",
            "Why is less radiation needed? (Answer: The sensor is more sensitive to X-rays than film [p352].)",
            "Three intraoral methods? (Answer: Direct, indirect and storage phosphor imaging [p352].)",
            "What does indirect imaging digitize? (Answer: An existing X-ray film, with a CCD camera [p352].)",
            "Which system is wireless? (Answer: Storage phosphor imaging [p352].)",
            "What are CR and DR? (Answer: CR uses PSP plates; DR uses a CCD solid state array [p352].)",
            "Which extraoral system is most used, and why? (Answer: PSP, because large CCD sensors are extremely expensive [p353].)",
            "Three components of a direct system? (Answer: X-radiation source, sensor, digital image display [p353].)",
            "Which X-ray unit is used? (Answer: A conventional unit with an adapted timer [p353-354].)",
            "Exposure time frame? (Answer: 1/100th of a second [p354].)",
            "Can the adapted unit still expose film? (Answer: Yes [p354].)",
            "Is digital imaging only intraoral? (Answer: No, panoramic and cephalometric images are possible [p352].)"
        ]
    },
    {
        "id": "rad_r17_digital_image_formation",
        "title": "Digital Image Formation: Analog versus Digital, Pixels, Analog-to-Digital Conversion, Terminology and Detector Characteristics",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "10 min read",
        "key_points": [
            "Film is an analog medium with a continuous density spectrum; a digital image is numeric and discrete (DMR Reference, p354).",
            "Discrete in two ways: spatial distribution of pixels and shades of gray (p354).",
            "Pixel: digital equivalent of a silver crystal, but in an ordered arrangement (p354).",
            "ADC has two steps: sampling and quantization (p355).",
            "Resolution is measured in line pairs per millimeter; at least two pixels resolve one line pair (p355).",
            "PSP has the largest latitude: linear response to five orders of magnitude (p355).",
            "Brightness is the digital equivalent of density (p353)."
        ],
        "clinical_pearl": "Enlarging a digital image too far shows only blocks. The limit is the pixel size: zooming in cannot add detail the sensor never recorded.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Explain how a digital radiographic image is formed. Add a note on detector characteristics.
* **Short Notes (5 Marks each):** (a) Pixel; (b) Analog-to-digital conversion; (c) Spatial and contrast resolution; (d) Detector latitude and sensitivity.
* **Brief Answers (2 Marks each):** (1) What is sampling; (2) What is quantization; (3) Define a line pair; (4) What is dynamic range; (5) What is signal to noise ratio.

### Formal Verbatim Definitions *(DMR Reference)*
> **Pixel:** "A pixel is a small box or "well" into which the electrons produced by the X-ray exposure are deposited. A pixel is the digital equivalent of a silver crystal used in conventional radiography." *(p354)*

> **Sampling:** "Sampling, that is a small range of voltage values are grouped together as a single value" *(p355)*

> **Quantization:** "Quantization, that is that every sampled signal is assigned a value." *(p355)*

> **Contrast resolution:** "It is the ability to distinguish different densities in a radiographic image." *(p355)*

> **Spatial resolution:** "It is the capacity for distinguishing fine detail." *(p355)*

> **Detector latitude:** "The ability of an imaging receptor to capture a range of X-ray exposures is termed latitude." *(p355)*

> **Detector sensitivity:** "It is the ability to respond to small amounts of radiation." *(p355)*"""
            },
            {
                "title": "2. Analog versus Digital",
                "content": """### The Difference *(DMR Reference, p354; Fig. 17.2)*
* **Analog (film):** size and distribution of black metallic silver give a **continuous density spectrum**.
* **Digital:** **numeric and discrete** in two ways:
  1. Spatial distribution of the picture elements (**pixels**).
  2. Shades of **gray** of each pixel.
* Pixels lie in a **matrix of rows and columns**; a row and a column coordinate identify each one.
* Film emulsion has a **random** arrangement of silver crystals; pixels are in an **ordered** arrangement.

### From X-ray to Screen *(p354-355)*
1. X-ray photons release **electrons from the silicon** and produce a charge.
2. Each pixel, or **electron potential well**, holds a charge proportional to the electrons that react within it.
3. The charge pattern is the **electronic latent image**. Each well corresponds to a specific area on the screen.
4. It is transmitted, stored, and shown on screen or printed on paper."""
            },
            {
                "title": "3. Analog-to-Digital Conversion (ADC)",
                "content": """### Steps *(DMR Reference, p355)*
At each pixel, absorbed X-rays generate a small voltage that can fluctuate between a minimum and a maximum: an **analog signal**.
1. **Sampling:** a small range of voltage values is grouped as a single value.
2. **Quantization:** every sampled signal is assigned a value.

The computer organizes the pixels in their proper locations and gives each the **shade of gray** that corresponds to its number."""
            },
            {
                "title": "4. Digital Detector Characteristics",
                "content": """### Four Characteristics *(DMR Reference, p355)*
| Characteristic | Points |
| :--- | :--- |
| **Contrast resolution** | Depends on attenuation of the tissues, capacity of the receptor to distinguish numbers of photons, ability of the computer display, and ability of the observer |
| **Spatial resolution** | Theoretical limit set by **pixel size**; measured in **line pairs per millimeter**. A line and its space = a line pair; **at least two pixels** are needed to resolve one |
| **Latitude** | CCD and CMOS similar to film, extended by digital enhancement. **PSP larger**, with a linear response to **five orders of magnitude** of exposure |
| **Sensitivity** | Affected by detector efficiency, pixel size and system noise. High resolution CCD and CMOS systems achieve **less dose reduction** than lower resolution PSP systems |"""
            },
            {
                "title": "5. Terminology: Film versus Digital (Table 17.1)",
                "content": """### Paired Terms *(DMR Reference, p353)*
| Film-based imaging | Digital imaging |
| :--- | :--- |
| **Density:** overall degree of darkening of an exposed film | **Brightness:** digital equivalent to density, or overall degree of image darkening |
| **Latitude:** range of exposures that produce usefully distinguishable densities | **Dynamic range:** numerical range of each pixel; the number of shades of gray that can be represented |
| **Film speed:** amount of radiation needed for a standard density; the faster the film, the less radiation | **Linearity:** linear relationship between exposure and image density; contrast is not affected, but density can be altered after acquisition |
| **Contrast:** difference in densities between areas; high contrast has few shades of gray | **Contrast resolution:** ability to differentiate small differences in density as displayed |
| **Resolution:** ability to distinguish small objects close together; line pairs per mm | **Spatial frequency:** measure of resolution in line pairs per mm. **Modulation transfer function:** image fidelity as a function of spatial frequency |
| **Radiographic mottle (noise):** uneven density or graininess | **Background electronic noise:** small current that conveys no information but obscures the signal |
| **Sharpness:** ability to define an edge | **Signal to noise ratio:** output related to diagnostic information against output that is not |"""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Sampling then quantization** (p355).
* **Two pixels per line pair** (p355).
* **Pixel = silver crystal, but ordered** (p354).
* **PSP: five orders of magnitude** (p355).

**Must-draw:** four panels: X-ray shadow, shadow on the pixel grid, numbers in the pixels, gray image on the screen. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Analog versus Digital Image (DMR p354)",
                "headers": ["Feature", "Analog (film)", "Digital"],
                "rows": [
                    ["Density", "Continuous spectrum", "Discrete shades of gray"],
                    ["Basic unit", "Silver crystal, random", "Pixel, ordered in rows and columns"],
                    ["Content", "Metallic silver", "Numbers"],
                    ["After exposure", "Fixed by processing", "Can be altered on the computer"]
                ]
            },
            {
                "title": "Sampling versus Quantization (DMR p355)",
                "headers": ["Feature", "Sampling", "Quantization"],
                "rows": [
                    ["Order", "First", "Second"],
                    ["What is done", "A small range of voltages is grouped as one value", "Each sampled signal is given a value"],
                    ["Result", "Fewer separate voltages", "A number that sets the shade of gray"]
                ]
            }
        ],
        "must_draw": "Formation of a digital image in four panels: X-ray shadow, pixel grid, numerical values, screen image; with sampling and quantization marked.",
        "viva_questions": [
            "Why is film called analog? (Answer: Metallic silver gives a continuous density spectrum [p354].)",
            "In what two ways is a digital image discrete? (Answer: Spatial distribution of pixels and shades of gray [p354].)",
            "What is a pixel? (Answer: A small box or well in which electrons produced by the exposure are deposited [p354].)",
            "Digital equivalent of a silver crystal? (Answer: The pixel [p354].)",
            "How do pixels differ from silver crystals? (Answer: They are in an ordered arrangement; crystals are random [p354].)",
            "What is the electronic latent image? (Answer: The pattern of charges in the pixels before it is displayed [p354-355].)",
            "Two steps of ADC? (Answer: Sampling and quantization [p355].)",
            "What does quantization do? (Answer: Assigns a value to every sampled signal [p355].)",
            "What limits spatial resolution? (Answer: Pixel size [p355].)",
            "Unit of resolution? (Answer: Line pairs per millimeter [p355].)",
            "How many pixels resolve a line pair? (Answer: At least two [p355].)",
            "Which receptor has the widest latitude? (Answer: Photostimulable phosphor [p355].)",
            "Digital equivalent of density? (Answer: Brightness [p353].)",
            "What is dynamic range? (Answer: The numerical range of each pixel, that is the shades of gray available [p353].)",
            "What is signal to noise ratio? (Answer: Output related to diagnostic information against output that is not [p353].)"
        ]
    },
    {
        "id": "rad_r17_detector_types",
        "title": "Digital Detectors: Charge Coupled Device, CMOS, Charge Injection Device, Photostimulable Phosphor Plates and Flat Panel Detectors",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "12 min read",
        "key_points": [
            "Five types: CCD, CMOS, CID, PSP and flat panel (DMR Reference, p355-358).",
            "CCD: thin silicon wafer; pixel 20 to 70 microns; read in a bucket brigade fashion (p355-358).",
            "Scintillating layer such as gadolinium oxybromide raises X-ray absorption (p357).",
            "CMOS: each pixel joined to its own transistor; believed 25% more resolution, cheaper, more durable (p358).",
            "CID: like the CCD but no computer is required to process the images (p358).",
            "PSP: europium doped barium fluorohalide; red light of about 600 nm releases light of 300 to 500 nm (p358).",
            "Erase PSP plates before use; process soon after exposure (p358)."
        ],
        "clinical_pearl": "A faint second image on a phosphor plate is usually a ghost from the last patient: the plate was not erased. A pale image from a plate left lying about is loss of trapped electrons.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Classify digital detectors and describe the structure and working of CCD and PSP receptors.
* **Short Notes (5 Marks each):** (a) Charge coupled device; (b) CMOS sensor; (c) Photostimulable phosphor plates; (d) Flat panel detectors.
* **Brief Answers (2 Marks each):** (1) What is bucket brigade reading; (2) Role of europium in PSP; (3) What are ghost images; (4) How does CID differ from CCD.

### Formal Verbatim Text *(DMR Reference)*
> **CCD:** "This is a solid state detector that contains a thin wafer of silicon chip with an electronic circuit embedded in it." *(p355)*

> **CMOS:** "These are silicon based semiconductors where the pixel is isolated from its neighboring pixels and is directly connected to the transistor." *(p358)*

> **CID:** "It is another sensor technology, structurally it is very much like the CCD, but in this case no computer is required to process the images." *(p358)*

> **PSP:** "These absorb and store energy from X-rays and then release this energy as light (phosphorescence) when stimulated by other light of appropriate wavelength." *(p358)*"""
            },
            {
                "title": "2. Charge Coupled Device (CCD)",
                "content": """### Structure *(DMR Reference, p355, p357)*
* Silicon chip sensitive to **X-rays or light**; matrix, readout and amplifier are enclosed in a **plastic housing** against the oral environment. The book prints the name as "Charged Couple Device".
* **Pixel size 20 to 70 microns**; may contain about **307,200 pixels**. Active areas roughly match the intraoral film sizes.
* More sensitive to light than X-rays, so a **scintillating layer** (gadolinium oxybromide compounds) is coated on, or coupled by fiberoptics.

### Connection *(p355)*
| Type | Features |
| :--- | :--- |
| **Wired** | Fiberoptic cable to the computer and ADC; **8 to 35 feet**; a shorter cable limits the range of motion |
| **Wireless or cordless** | Phosphor coated plate not linked by a cable; the cable is replaced by a **microwave transmitter** (as printed) |

### Working *(p357-358)*
1. Radiation breaks **covalent bonds** between silicon atoms: **electron hole pairs**.
2. Electrons move to the more positive potential and form **charge packets**, one per pixel. This pattern is the **latent image**.
3. Each row of charges is transferred from one pixel to the next: **bucket brigade**.
4. At the end of the row the charge passes to a **read out amplifier** and as a voltage to the **ADC**.
5. Voltages are sampled and given a number for the **gray level**."""
            },
            {
                "title": "3. CMOS and CID",
                "content": """### Complementary Metal Oxide Semiconductors (CMOS) *(DMR Reference, p358)*
* Each pixel is **isolated** from its neighbors and **directly connected to a transistor**.
* Electron-hole pairs form in proportion to X-ray energy absorbed; the charge goes to the transistor as a small voltage, read separately by a **frame grabber**.
* Common in digital cameras. Believed to give **25% more resolution**; the chip is **less expensive** and **more durable** than the CCD.

### Charge Injection Device (CID) *(p358)*
* Structurally like the CCD, but **no computer** is needed to process images.
* A CID X-ray sensor, cord and plug fit into the light source on the **camera platform**, the same docking platform as the **intraoral camera**. Images appear on the system monitor within seconds; they can be printed or saved."""
            },
            {
                "title": "4. Photostimulable Phosphor Plates (PSP)",
                "content": """### Material *(DMR Reference, p358)*
**Europium doped barium fluorohalide.** Barium with iodine, chlorine or bromine forms a crystal lattice; europium creates **imperfections** in it.

### Working *(p358)*
1. X-rays excite valence electrons of europium into the **conduction band**.
2. They are trapped at **halogen vacancies** in a metastable state. The number trapped is proportional to exposure: the **latent image**.
3. **Red light of around 600 nm** releases them.
4. When an electron returns to the europium ion, energy is released in the **green spectrum, between 300 and 500 nm** (as printed).
5. **Fiberoptics** carry the light to a **photomultiplier tube**; a **red filter** removes the stimulating light (as printed).
6. The voltage is quantified by the **ADC** and displayed.

### Handling *(p358)*
* Sizes similar to intraoral films, and those used for panoramic and cephalometric imaging.
* **Erase plates before use** to remove **ghost images**.
* **Process as soon as possible:** trapped electrons are released spontaneously over time.
* Latent image read by **stationary** or **rotating** plate scans."""
            },
            {
                "title": "5. Flat Panel Detectors",
                "content": """### Flat Panel Detectors *(DMR Reference, p358)*
Relatively large matrix areas with pixel sizes **less than 100 microns**; allow direct digital imaging of larger areas, including the **head**.

| Type | Working |
| :--- | :--- |
| **Indirect** | Sensitive to visible light; an **intensifying screen** converts X-ray photons to light |
| **Direct** | A photoconductor, **selenium**, similar to silicon but with a higher atomic number, which absorbs X-rays more efficiently |"""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **CCD: bucket brigade; CMOS: one transistor per pixel** (p358).
* **PSP: europium, red light in, green light out** (p358).
* **CID: no computer** (p358).
* **Direct flat panel: selenium** (p358).

**Must-draw:** charge transfer in a CCD row, a CMOS pixel with its transistor, and the PSP cycle of exposure, red light and emitted light. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "CCD versus CMOS versus PSP (DMR p355-358)",
                "headers": ["Feature", "CCD", "CMOS", "PSP"],
                "rows": [
                    ["Material", "Silicon wafer", "Silicon semiconductor", "Europium doped barium fluorohalide"],
                    ["Reading", "Row by row, bucket brigade", "Each transistor separately", "Red light scan, photomultiplier tube"],
                    ["Link", "Usually cable", "Solid state sensor", "Wireless plate"],
                    ["Notes", "Expensive for large sizes", "Cheaper and more durable", "Must be erased; flexible"]
                ]
            },
            {
                "title": "Indirect versus Direct Flat Panel Detectors (DMR p358)",
                "headers": ["Feature", "Indirect", "Direct"],
                "rows": [
                    ["Converter", "Intensifying screen", "Selenium photoconductor"],
                    ["Senses", "Visible light", "X-rays"]
                ]
            }
        ],
        "must_draw": "CCD bucket brigade read-out, CMOS pixel with transistor, and PSP latent image released by red light into a photomultiplier tube.",
        "viva_questions": [
            "Name the five detector types. (Answer: CCD, CMOS, CID, PSP and flat panel [p355-358].)",
            "What is a CCD made of? (Answer: A thin wafer of silicon chip with an embedded circuit [p355].)",
            "Pixel size of a CCD? (Answer: 20 to 70 microns [p357].)",
            "Why add a scintillating layer? (Answer: CCDs are more sensitive to light than X-rays; it raises absorption efficiency [p357].)",
            "What are charge packets? (Answer: Electrons collected at each pixel; together they form the latent image [p357-358].)",
            "What is bucket brigade reading? (Answer: Passing each row of charges from pixel to pixel to the amplifier [p358].)",
            "Length of the sensor cable? (Answer: 8 to 35 feet [p355].)",
            "How is a CMOS pixel read? (Answer: Through its own transistor by a frame grabber [p358].)",
            "Three advantages of CMOS? (Answer: About 25% more resolution, less expensive, more durable [p358].)",
            "How does CID differ? (Answer: No computer is needed to process the image [p358].)",
            "Phosphor used in PSP? (Answer: Europium doped barium fluorohalide [p358].)",
            "Which light reads a PSP plate? (Answer: Red light of around 600 nm [p358].)",
            "What is the function of the photomultiplier tube? (Answer: Converts the emitted light into electrical energy [p358].)",
            "How are ghost images avoided? (Answer: By erasing the plate before use [p358].)",
            "Why process PSP plates soon? (Answer: Trapped electrons are spontaneously released with time [p358].)",
            "Material of direct flat panel detectors? (Answer: Selenium [p358].)"
        ]
    },
    {
        "id": "rad_r17_receptor_comparison",
        "title": "Film versus CCD/CMOS versus PSP: Clinical Handling, Physical Properties and Radiation Dose Ranges",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "10 min read",
        "key_points": [
            "Intraoral spatial resolution: film > CCD = CMOS > PSP (DMR Reference, p357).",
            "Exposure latitude: PSP far above CCD = CMOS, above film (p357).",
            "Time to image: CCD and CMOS much faster than PSP and film (p357).",
            "CCD/CMOS sensors are rigid and bulky, with a cable and more discomfort (p356).",
            "Bending a PSP plate may damage it irreversibly (p356).",
            "Solid-state sensors have a narrow exposure range; PSP hides overexposure (p361).",
            "Digital copies lose no quality; film duplicates are always inferior (p356)."
        ],
        "clinical_pearl": "With phosphor plates a good looking image does not prove a correct exposure. Set the exposure by a chart, or the patient may be overexposed without any warning.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Compare film, CCD/CMOS and PSP receptors in clinical handling and physical properties.
* **Short Notes (5 Marks each):** (a) Clinical handling of PSP plates; (b) Limitations of rigid sensors; (c) Exposure latitude and patient dose.
* **Brief Answers (2 Marks each):** (1) Order of spatial resolution; (2) Which receptor has the widest latitude; (3) Why is a sleeve used on a sensor; (4) Risk of wide latitude.

### Formal Verbatim Text *(DMR Reference)*
> **Dose and sensors:** "The solid-state sensor systems have a narrow exposure range, which provides adequate feedback in case of under-or overexposure." *(p361)*

> **Image quality:** "Digital and film imaging are not significantly different when used for common diagnostic tasks" *(p357)*"""
            },
            {
                "title": "2. Clinical Steps Compared (Table 17.2)",
                "content": """### Intraoral Imaging Alternatives *(DMR Reference, p356)*
| Step | Film | CCD/CMOS | PSP |
| :--- | :--- | :--- | :--- |
| **Receptor preparation** | None | Protective plastic sleeve; connect to the computer and enter patient information | **Erase** plates; package in protective plastic envelope |
| **Receptor placement** | Many holders; film may be bent to fit the anatomy | Special holder; **inflexible and bulky**; cable routed out of the mouth; more discomfort | Many film holders can be adapted; **bending may irreversibly damage** it |
| **Exposure** | Simple | **Computer must be activated first** | Simple |
| **Processing** | Darkroom or daylight loader; chemistry prepared or replenished; temperature control; wrapper removed, **lead foil recycled** | Almost **immediate** | **Dim light**; processor programmed with patient information; wrapper removed; plates loaded on drum systems |
| **Display preparation** | Mounts, labeled with patient information | Software may place images in the mount if exposed in sequence; may need rotation | Images placed individually in the mount; may need rotation |
| **Display** | Subdued light and masked viewbox; any light source for a quick look | Subdued light; computer and software needed | Same as CCD/CMOS |
| **Duplication** | Always inferior; sometimes nondiagnostic | Electronic copies **without loss**; paper or film output is inferior | Same as CCD/CMOS |

**Display of all digital images:** viewing is restricted to the location of the computer; laptops add flexibility but may reduce quality; display size limits how many images can be seen together."""
            },
            {
                "title": "3. Physical Properties Compared (Table 17.3)",
                "content": """### Order of Receptors *(DMR Reference, p357)*
| Feature | Order | Clinical comment |
| :--- | :--- | :--- |
| **Spatial resolution, intraoral** | Film > CCD = CMOS > PSP | Limits seen as a blocky or pixilated look on magnifying |
| **Panoramic** | Film = CCD = PSP | Limited by mechanical motion to about 5 lp/mm |
| **Cephalometric** | Film > CCD = PSP | |
| **Exposure latitude** | PSP >> CCD = CMOS > film | More exposure than necessary is possible with PSP |
| **Receptor dimensions, equal imaged area** | Film = PSP smaller than CCD = CMOS | Active area is smaller than the housing |
| **Time for image acquisition** | CCD = CMOS << PSP = film (shortest first) | Speed helps in endodontics and implant placement |

### Other Features *(p357)*
* **Image quality:** subjective quality is best with carefully exposed and well processed film; for common tasks no significant difference.
* **Image adjustment:** improves appearance, takes time, may not improve diagnostic performance.
* **Cost:** higher initial cost for digital; later costs vary with wear and abuse of receptors.
* **Reliability:** mechanical problems affect PSP and film; software reliability varies.
* **Storage:** data **backup is critical**; data can be lost by power, storage or operator failure. Films can be misfiled, lost or damaged.
* **Transmission:** rapid; helps communication with colleagues and insurance companies."""
            },
            {
                "title": "4. Radiation Dose Ranges",
                "content": """### Figure 17.5 *(DMR Reference, p361)*
| Receptor | Brands shown | Exposure range |
| :--- | :--- | :--- |
| **Solid-state sensors** | Sidexis, MPDX | **Narrow**, low doses; adequate feedback on under or overexposure |
| **Film** | Ektaspeed plus | Intermediate |
| **Phosphor plates** | Denoptix, Digora | **Much larger** range with good image quality |

**The risk with phosphor plates:** fewer incorrect settings, but **overexposure without being warned** by poor image quality."""
            },
            {
                "title": "5. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Resolution: film first, PSP last** (p357).
* **Latitude: PSP first, film last** (p357).
* **Speed: CCD and CMOS** (p357).
* **Never bend a PSP plate** (p356).

**Must-draw:** three ladders for resolution, latitude and speed, with film, CCD/CMOS and PSP placed in order. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Film versus CCD/CMOS versus PSP (DMR p356-357)",
                "headers": ["Feature", "Film", "CCD/CMOS", "PSP"],
                "rows": [
                    ["Resolution (intraoral)", "Highest", "Middle", "Lowest"],
                    ["Latitude", "Least", "Middle", "Widest"],
                    ["Speed of image", "Slow", "Almost immediate", "Slow"],
                    ["Flexibility", "Can be bent", "Rigid", "Bending may damage"],
                    ["Processing", "Chemical, dark", "None", "Scanner, dim light"],
                    ["Reuse", "No", "Yes", "Yes, after erasing"]
                ]
            }
        ],
        "must_draw": "Ranking ladders of film, CCD/CMOS and PSP for spatial resolution, exposure latitude and speed.",
        "viva_questions": [
            "Order of intraoral spatial resolution? (Answer: Film, then CCD equal to CMOS, then PSP [p357].)",
            "Which receptor has the widest latitude? (Answer: PSP [p357].)",
            "Which gives the fastest image? (Answer: CCD and CMOS [p357].)",
            "Why is speed useful? (Answer: Endodontic procedures and implant placement [p357].)",
            "What must be done to a PSP plate before exposure? (Answer: Erase it and pack it in a plastic envelope [p356].)",
            "Can a PSP plate be bent? (Answer: No, bending may irreversibly damage it [p356].)",
            "What must be ready before exposing a CCD sensor? (Answer: The computer must be activated [p356].)",
            "Why are CCD sensors uncomfortable? (Answer: They are inflexible, bulky and have a cable [p356].)",
            "What lighting does PSP processing need? (Answer: A dimly lit environment, to prevent loss of image information [p356].)",
            "What limits panoramic resolution? (Answer: Mechanical motion, to about 5 lp/mm [p357].)",
            "Quality of a digital copy? (Answer: No loss [p356].)",
            "Main risk of PSP latitude? (Answer: Overexposure without warning from the image [p361].)",
            "Which receptors have a narrow exposure range? (Answer: Solid-state sensors [p361].)",
            "How can digital data be lost? (Answer: Power or storage failure and operator error, so backup is critical [p357].)"
        ]
    },
    {
        "id": "rad_r17_display_processing",
        "title": "Digital Image Display and Processing: Restoration, Enhancement, Analysis, Compression and Synthesis",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "9 min read",
        "key_points": [
            "Displays: cathode ray tube and thin film transistor (DMR Reference, p359).",
            "Five groups of processing: restoration, enhancement, analysis, compression, synthesis (p359-360).",
            "Restoration corrects defects in raw data before the image is seen (p359).",
            "Enhancement: brightness and contrast, sharpening and smoothening, color, subtraction (p359).",
            "Segmentation separates foreground from background (p359).",
            "Compression: lossless (reversible) or lossy (irreversible) (p359).",
            "Synthesis: tomosynthesis, TACT, localized CT (p359-360)."
        ],
        "clinical_pearl": "Adjusting brightness and contrast changes only how the image is shown, not the stored data. Keep the original file, because the edited one may be questioned in a legal case.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe digital image processing and its applications in dentistry.
* **Short Notes (5 Marks each):** (a) Image enhancement; (b) Image compression; (c) Image synthesis; (d) Digital image display.
* **Brief Answers (2 Marks each):** (1) What is segmentation; (2) Lossless versus lossy; (3) What is split screen technology; (4) What is tomosynthesis; (5) Two parts of the drum scan system.

### Formal Verbatim Text *(DMR Reference)*
> **Image restoration:** "Defects in the raw data received are corrected before the image becomes visible on screen." *(p359)*

> **Image synthesis:** "Synthesizing new images based upon image data acquired from multiple projections." *(p359)*

> **Tomosynthesis:** "This is based on selective focusing of an arbitrary slice through the object by shifting and adding a set of basic projections." *(p359)*

> **Digital image processing of radiographs:** "This is a method by which film images are converted into a digital format and then enhanced, so that a better image quality is achieved." *(p361)*"""
            },
            {
                "title": "2. Display and Storage",
                "content": """### Display *(DMR Reference, p359)*
1. **Cathode ray tube (CRT):** conventional computer monitors.
2. **Thin film transistor (TFT):** laptops and flat panel displays.

Immediate viewing is extremely useful during **surgical implant placement** and **root canal instrumentation**.

### The Image May Be *(p359)*
1. Stored permanently in the computer.
2. Printed as a hard copy: film printer or paper printer.
3. Transmitted electronically to insurance companies or referring specialists.

### Viewing Features *(p359)*
* **Split screen technology:** multiple images side by side, to compare disease progression and treatment results.
* **Magnification:** also linear and angular measurements, e.g. **root length**."""
            },
            {
                "title": "3. Digital Image Processing Tools",
                "content": """### Tools for Dental Applications *(DMR Reference, p359-360)*
| Group | Tools | Purpose |
| :--- | :--- | :--- |
| **a. Enhancement** | Contrast enhancement, filtering, subtraction, color | Makes the image visually more appealing: brightness and contrast (display changed, image unchanged), sharpening and smoothening, color, digital subtraction |
| **b. Restoration** | System defects, geometric transformation | Corrects defects in the raw data |
| **c. Analysis** | Measurement, **segmentation**, feature extraction, object classification | Extracts non-pictorial information that is diagnostically relevant. Segmentation reduces the image to its basic components, foreground and background |
| **d. Compression** | **Lossless** (reversible), **lossy** (irreversible) | Smaller files for storage or transmission |
| **e. Synthesis** | Tomosynthesis, TACT, localized CT | New images from multiple projections; information in three dimensions |"""
            },
            {
                "title": "4. Image Synthesis",
                "content": """### Types *(DMR Reference, p359)*
CT, MRI and Positron Emission Tomography are the most well known image synthesizers.
* **Tomosynthesis:** shifts and adds basic projections to focus a slice; limited applications in dentistry.
* **Localized CT (micro-CT, microtomography):** same principles as CT; useful **in vitro** for the study of mineral tissues.
* **CT uses:** pathological processes and their extent, trauma, paranasal sinuses, bony component of the TMJ, presurgical implant sites, complex facial fractures."""
            },
            {
                "title": "5. Digital Image Processing of Dentomaxillofacial Radiographs",
                "content": """### Drum Scan System *(DMR Reference, p361-362)*
Film images are converted to a digital format and enhanced. Two parts:
1. The **drum scan** with reading and writing units.
2. **Mini computer** with its subsystems.

**Advantages:**
* Overall contrast is improved; structures are more clearly visualized.
* Fine trabecular marrow spaces are excellently visualized.
* Low and high density structures are equally enhanced.

**Disadvantage:** artifacts and noise may be evident, especially in periapical radiographs."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **CRT = monitor; TFT = laptop** (p359).
* **Five tools: enhance, restore, analyse, compress, synthesize** (p360).
* **Lossy cannot be reversed** (p359).
* **Micro-CT: in vitro mineral tissue** (p359).

**Must-draw:** a tree of the five groups of digital image processing with their tools. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Restoration versus Enhancement versus Analysis (DMR p359)",
                "headers": ["Feature", "Restoration", "Enhancement", "Analysis"],
                "rows": [
                    ["When", "Before the image is visible", "On the displayed image", "On the image data"],
                    ["Aim", "Correct defects", "More appealing image", "Diagnostic information that is not pictorial"],
                    ["Example", "System defects", "Contrast, color, subtraction", "Segmentation, measurement"]
                ]
            },
            {
                "title": "Lossless versus Lossy Compression (DMR p359)",
                "headers": ["Feature", "Lossless", "Lossy"],
                "rows": [
                    ["Reversible", "Yes", "No"],
                    ["Original data", "Can be recovered", "Cannot be fully recovered"]
                ]
            }
        ],
        "must_draw": "Tree of digital image processing: enhancement, restoration, analysis, compression, synthesis, each with its tools.",
        "viva_questions": [
            "Two types of digital display? (Answer: Cathode ray tube and thin film transistor [p359].)",
            "What is split screen technology used for? (Answer: Comparing images to evaluate disease progression and treatment [p359].)",
            "Five groups of image processing tools? (Answer: Enhancement, restoration, analysis, compression, synthesis [p360].)",
            "What is image restoration? (Answer: Correction of defects in raw data before display [p359].)",
            "Name four ways to enhance an image. (Answer: Brightness and contrast, sharpening and smoothening, color, subtraction [p359].)",
            "Does brightness adjustment change the image data? (Answer: No, only the display [p359].)",
            "What is segmentation? (Answer: Simplifying the image into foreground and background [p359].)",
            "Lossless versus lossy? (Answer: Reversible versus irreversible compression [p359].)",
            "What is image synthesis? (Answer: Making new images from multiple projections [p359].)",
            "Basis of tomosynthesis? (Answer: Shifting and adding basic projections to focus a slice [p359].)",
            "Use of micro-CT? (Answer: In vitro study of mineral tissues [p359].)",
            "Two parts of a drum scan system? (Answer: Drum scan with reading and writing units, and a mini computer [p361].)",
            "Disadvantage of processed radiographs? (Answer: Artifacts and noise, especially in periapical films [p362].)",
            "Who may receive transmitted images? (Answer: Insurance companies and referring specialists [p359].)"
        ]
    },
    {
        "id": "rad_r17_subtraction_radiography",
        "title": "Digital Subtraction Radiography: Principle, Technique, Interpretation and Applications",
        "badge": "Short Note Model",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "5 min read",
        "key_points": [
            "Shows mineral change over time against a uniform background of unchanged anatomy (DMR Reference, p359).",
            "Unwanted normal structures are called noise (p361).",
            "Reference radiograph is digitized and converted to a positive; the later one is aligned to it (p361).",
            "Gray levels of the two images are subtracted (p361).",
            "Loss of bone is dark; gain of bone is light (p361).",
            "Uses: bone level before and after periodontal therapy, periapical region, superior surface of the condyle (p361)."
        ],
        "clinical_pearl": "Subtraction works only if the two films are taken with the same geometry. Plan for it at the first visit by standardizing the holder and angulation.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Discuss digital subtraction radiography and its role in monitoring periodontal disease.
* **Short Notes (5 Marks each):** (a) Digital subtraction radiography; (b) Noise in radiographic interpretation.
* **Brief Answers (2 Marks each):** (1) How does bone gain appear in a subtraction image; (2) Two uses of subtraction radiography; (3) What is a reference radiograph.

### Formal Verbatim Text *(DMR Reference)*
> **Digital subtraction radiography:** "Enhances visualization of the mineral changes that have occurred over time against a homogeneous background of unchanged anatomy." *(p359)*

> **Noise:** "The "other structures" which do not contain diagnostic information of interest have been termed as 'noise.'" *(p361)*

> **Interpretation:** "Loss of bone is seen as dark areas and gain of bone as light areas." *(p361)*"""
            },
            {
                "title": "2. Why It Is Needed",
                "content": """### The Problem *(DMR Reference, p360-361)*
The features of disease are **buried in a background of normal anatomical structures**. The desired part must be separated from the irrelevant distribution of other structures (**noise**). Subtraction removes what has not changed."""
            },
            {
                "title": "3. Technique",
                "content": """### Steps *(DMR Reference, p361)*
1. The **reference radiograph** is digitized and converted into its **positive** image by the computer.
2. The **subsequent radiograph** is displayed on the same server, **aligned** to the reference image and digitized.
3. The **gray levels** of the two images are **subtracted**.
4. Any change shows up as a light or dark area.

| Change | Appearance |
| :--- | :--- |
| **Loss of bone** | Dark area |
| **Gain of bone** | Light area |
| No change | Uniform background |

**Example (Fig. 17.4):** baseline image, standardized 1-year follow-up, and subtraction image showing an increase in periodontal bone."""
            },
            {
                "title": "4. Applications",
                "content": """### Applications *(DMR Reference, p361)*
1. Subtle changes in bone (printed "stuble"), e.g. bone levels **before and after periodontal therapy**.
2. Study of the **periapical region**.
3. Study of the **superior surface of the condyle**."""
            },
            {
                "title": "5. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Dark = lost; light = gained** (p361).
* **Positive of the first + aligned second = difference** (p361).
* **Noise = normal anatomy that hides the lesion** (p361).

**Must-draw:** baseline image, follow-up image, and the subtraction result with a light area of bone gain and a dark area of bone loss. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Bone Loss versus Bone Gain on a Subtraction Image (DMR p361)",
                "headers": ["Change", "Appearance"],
                "rows": [
                    ["Loss of bone", "Dark"],
                    ["Gain of bone", "Light"],
                    ["No change", "Homogeneous background"]
                ]
            }
        ],
        "must_draw": "Baseline minus follow-up equals subtraction image, with bone gain light and bone loss dark.",
        "viva_questions": [
            "What is digital subtraction radiography? (Answer: A method that shows mineral change over time against a uniform background of unchanged anatomy [p359].)",
            "What is noise in this context? (Answer: Normal structures that hold no diagnostic information of interest [p361].)",
            "First step? (Answer: Digitize the reference radiograph and convert it into a positive image [p361].)",
            "What is done with the later radiograph? (Answer: It is aligned to the reference image and digitized [p361].)",
            "What is subtracted? (Answer: The gray levels of the two images [p361].)",
            "How does bone loss look? (Answer: Dark [p361].)",
            "How does bone gain look? (Answer: Light [p361].)",
            "How does unchanged anatomy look? (Answer: A homogeneous background [p359].)",
            "Periodontal use? (Answer: Bone levels before and after periodontal therapy [p361].)",
            "TMJ use? (Answer: Superior surface of the condyle [p361].)",
            "Third use? (Answer: The periapical region [p361].)",
            "Under which group of processing does it fall? (Answer: Image enhancement [p359-360].)"
        ]
    },
    {
        "id": "rad_r17_merits_other_applications",
        "title": "Digital Radiography: Advantages, Disadvantages and Other Clinical Applications of Digital Imaging",
        "badge": "Short Note Model",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "7 min read",
        "key_points": [
            "Main advantages: less radiation, speed, enhancement, easy storage and patient education (DMR Reference, p359-360).",
            "Main disadvantages: initial cost, thick sensor, infection control, legal issues (p360).",
            "The original image can be manipulated, so its value as evidence is debatable (p360).",
            "Sensors cannot be used bare: cover with a disposable plastic wrapper (p360).",
            "Other uses: microscopic imaging, intraoral cameras, fiberoptic imaging, PPR, digital photography (p360).",
            "Fiberoptic probe 0.7 mm fits inside the root canal (p360)."
        ],
        "clinical_pearl": "An intraoral sensor is reused from patient to patient, so cover it fully with a new disposable plastic wrapper every time.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Discuss the advantages and disadvantages of digital radiography over conventional radiography.
* **Short Notes (5 Marks each):** (a) Advantages of digital radiography; (b) Legal issues in digital radiography; (c) Intraoral cameras; (d) Fiberoptic imaging of root canals.
* **Brief Answers (2 Marks each):** (1) Two disadvantages of digital sensors; (2) Uses of an intraoral camera; (3) What is PPR.

### Formal Verbatim Text *(DMR Reference)*
> **Legal issues:** "Legal issues, because the original digital image can be manipulated, it is debatable whether digital radiographs can be used as evidence in lawsuits." *(p360)*

> **Photostimulable Phosphor Radiography:** "This system is more accurate for assessing trial file length for endodontic measurements over the film based measurements." *(p360)*"""
            },
            {
                "title": "2. Advantages",
                "content": """### Advantages *(DMR Reference, p359-360)*
1. Superior **gray scale resolution**.
2. Easy reproducibility.
3. **Reduced exposure** to radiation.
4. Increased **speed** of image viewing.
5. Lower equipment and film cost.
6. Increased efficiency.
7. **Enhancement** of the diagnostic image.
8. Excellent quality with no loss of the kind associated with chemical processing.
9. Processing, enlargement and reconstruction for a specific diagnostic purpose.
10. Computer aided detection of defects and **three dimensional visualization**.
11. Effective **patient education** tool."""
            },
            {
                "title": "3. Disadvantages",
                "content": """### Disadvantages *(DMR Reference, p360)*
1. Initial **set-up is costly**.
2. Image quality is still a source of debate.
3. Sensor is **thicker than intraoral film**, so not patient compliant.
4. **Infection control:** sensor must be covered in a disposable plastic wrapper.
5. **Legal issues:** the image can be manipulated.

**Note:** "lower equipment and film cost" *(p359)* is listed as an advantage and "initial set-up is costly" *(p360)* as a disadvantage; Table 17.3 states that the initial costs of digital systems are greater than film *(p357)*."""
            },
            {
                "title": "4. Other Clinical Applications",
                "content": """### Besides Radiographic Imaging *(DMR Reference, p360)*
| Application | Points |
| :--- | :--- |
| **1. Microscopic imaging** | Single frame digital cameras attached to **dental microscopes**; images and video to the computer by USB, fire-wire port or memory card |
| **2. Intraoral cameras** | A single tooth, a group or the full face; soft and hard tissues for **documentation and patient education**; barrier sheaths |
| **3. Fiberoptic imaging** | Endoscopes for the oral cavity and root canals. Probes **0.7 mm** (inside the canal) and **11.8 mm** (as printed); metal halide light source; image capture device; disposable plastic sheaths |
| **4. Photostimulable phosphor radiography (PPR)** | More accurate **trial file length** in endodontics than film |
| **5. Digital photography** | Inexpensive, high accuracy, better resolution and color, no ghost images or distortion |"""
            },
            {
                "title": "5. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Less dose, more speed, but costly set-up** (p359-360).
* **Cover the sensor every time** (p360).
* **Can be manipulated: legal value debatable** (p360).
* **0.7 mm probe enters the canal** (p360).

**Must-draw:** balance of advantages and disadvantages, with the five other applications below. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Digital versus Conventional Radiography (DMR p352-360)",
                "headers": ["Feature", "Digital", "Conventional film"],
                "rows": [
                    ["Exposure", "50 to 80 percent less than E-speed", "Standard"],
                    ["Viewing", "Within seconds (direct)", "After chemical processing"],
                    ["Receptor", "Thicker sensor", "Thin, flexible film"],
                    ["Altering the image", "Possible, so legal doubt", "Not after processing"],
                    ["Copies", "No loss", "Always inferior"],
                    ["Initial cost", "Greater", "Less"]
                ]
            }
        ],
        "must_draw": "Two-sided chart of advantages and disadvantages with the five other digital applications.",
        "viva_questions": [
            "Give five advantages of digital radiography. (Answer: Less radiation, speed, enhancement, no chemical processing, patient education [p359-360].)",
            "Give four disadvantages. (Answer: Costly set-up, thick sensor, infection control, legal issues [p360].)",
            "Why is there a legal issue? (Answer: The original digital image can be manipulated [p360].)",
            "How is a sensor protected from contamination? (Answer: A disposable plastic wrapper [p360].)",
            "Why is a sensor less comfortable than film? (Answer: It is thicker [p360].)",
            "Uses of an intraoral camera? (Answer: Recording soft and hard tissues for documentation and patient education [p360].)",
            "Diameter of the probe for the root canal? (Answer: 0.7 mm [p360].)",
            "Light source of the fiberoptic endoscope? (Answer: Metal halide [p360].)",
            "Endodontic use of PPR? (Answer: More accurate trial file length than film [p360].)",
            "How are microscope images sent to the computer? (Answer: USB, fire-wire port or memory card [p360].)",
            "Advantages of digital photography? (Answer: Inexpensive, accurate color, better resolution, no ghost images [p360].)",
            "Is digital equipment cheaper? (Answer: The book lists lower equipment and film cost, but the initial set-up is costly [p357, p359-360].)"
        ]
    }
]
