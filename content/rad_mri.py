# -*- coding: utf-8 -*-
"""
Oral Medicine and Radiology Pro - Part B: Radiology
DMR Reference Chapter 15: Magnetic Resonance Imaging (PDF pages 302-339)

Essay topics:
1. MRI: History, Indications and Physical Principle
2. MRI Equipment: Magnets and Coils
3. Relaxation Times, TR, TE and T1/T2 Weighting
4. Other Factors Affecting the MR Signal, and the MR Imaging Process
5. Basic Pulse Sequences: Spin-echo, Inversion-recovery, STIR, Gradient-echo and Multi-echo
6. Fast Pulse Sequences: FSE, HASTE, Turbo IR, Fast GRE, EPI, GRASE and Spiral
7. MR Contrast Media: Mechanism, Chemistry, Relaxivity and Dosage
8. Groups of MR Contrast Media
9. Advantages, Limitations, Safety and Current Trends in MRI
10. MRI Glossary

T2-star is the time constant printed in the book as T2 with an asterisk.
"""

CHAPTERS = [
    {
        "id": "rad_r15_mri_principles",
        "title": "Magnetic Resonance Imaging: History, Indications, Nuclear Spin, Precession, Larmor Frequency and Resonance",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "11 min read",
        "key_points": [
            "MRI uses nonionizing radiofrequency waves, not X-rays; the signal comes from magnetized hydrogen protons (DMR Reference, p302).",
            "Rabi 1939 observed the phenomenon; Bloch and Purcell 1946 described NMR independently and received the Nobel Prize (p302).",
            "Hydrogen has a solitary proton that behaves like a small bar magnet; the body is almost 70% water (p303).",
            "Protons align parallel (lower energy) or antiparallel (higher energy); a slight parallel excess gives the net magnetization (p303-304).",
            "Larmor frequency = gyromagnetic ratio x field strength; 63.9 MHz at 1.5 T (p304).",
            "External field usually 0.5-1.5 Tesla; RF pulse at 90 degrees to the field (p304).",
            "TMJ indication: marrow changes and soft tissue components including the disk (p303)."
        ],
        "clinical_pearl": "For a suspected internal derangement of the TMJ, MRI is the investigation that shows the disk itself, both before and after surgery, without ionizing radiation.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe the principle of magnetic resonance imaging and its applications in the maxillofacial region.
* **Short Notes (5 Marks each):** (a) Indications of MRI in dentistry; (b) Larmor frequency; (c) Net magnetization vector; (d) Precession; (e) Resonance.
* **Brief Answers (2 Marks each):** (1) Why is hydrogen used in MRI; (2) What are parallel and antiparallel states; (3) State the Larmor equation; (4) Field strength used in clinical MRI; (5) Who received the Nobel Prize for MR.

### Formal Verbatim Text *(DMR Reference)*
> **Basis of MRI:** "Magnetic Resonance Imaging (MRI) is based on totally different physical principles than Computerized Tomography in that the radiant energy is in the form of radiofrequency waves, rather than X-rays" *(p302)*

> **Precession:** "In a strong magnetic field, the long axis of the rotating hydrogen proton gyrates with a slight tilt from absolute parallel; similar to a spinning top that does not spin in a true upright position. In MRI this gyrating motion is called 'precession'." *(p304)*

> **Resonance:** "Resonance is a transfer of vibration energy from one system to another." *(p304)*

> **Resonance frequency:** "The resonance frequency is the frequency at which energy transfer is most efficient." *(p304)*

> **Principle behind the equipment:** "Perturbation of the net magnetization by applying an RF field at the resonance frequency and the measurement of its precession about the static field and its return to equilibrium is the underlying principle behind the MRI equipment." *(p304)*"""
            },
            {
                "title": "2. History",
                "content": """### Milestones *(DMR Reference, p302)*
| Year | Person | Contribution |
| :--- | :--- | :--- |
| **1939** | Rabi and co-workers | First observed the phenomenon in particle beams |
| **1946** | **Bloch and Purcell**, independently | Successful nuclear magnetic resonance (NMR) experiments; led to NMR spectroscopy in chemistry and biology. Both received the **Nobel Prize** |
| | Bloch | Placed his own finger in the spectrometer and observed a strong signal from hydrogen nuclei |
| **1972** | Lauterbur (printed "Lautrbere") | First announced the technique |
| **1972, 1973** | Damadian (printed "Domadian"), Lauterbur | Indicated the potential of NMR to image the intact human body |

### How MRI Differs from Photography and Radiography *(Fig. 15.1, p302)*
| Method | What is recorded |
| :--- | :--- |
| Photography | Light reflected off the object is received by the plate in a camera |
| X-rays | Radiation penetrates the object and reaches the plate behind it |
| **MRI** | An RF pulse is transmitted into the patient and a **signal is received from magnetized spins (protons)** in the body |"""
            },
            {
                "title": "3. Indications",
                "content": """### Indications *(DMR Reference, p302-303)*
1. **Intracranial lesions and the pituitary; the spinal cord.**
2. **Tumor staging:** site, size and extent of soft tissue tumors and tumor like lesions involving the **salivary glands, the pharynx and the larynx**.
3. **TMJ:** marrow changes and soft tissue components of the joint, **including the disk**.

Because of its **excellent soft tissue contrast resolution**, MRI has also proved useful for:
* Diagnosing a suspected **internal derangement of the TM joint** and evaluating its treatment after surgery.
* Identifying and localizing **orofacial soft tissue lesions**.
* Images of the **salivary gland parenchyma**."""
            },
            {
                "title": "4. Nuclear Spin, Magnetism and Net Magnetization",
                "content": """### The Hydrogen Proton *(DMR Reference, p303; Figs 15.2 to 15.4)*
* Atomic nuclei have a property called **nuclear spin**. Nuclei with an odd number of individual protons have a net spinning charge.
* The human body is almost **70% water**, of which hydrogen is a major component. The hydrogen nucleus is a **solitary proton**; its moving charge creates a tiny magnetic field. It behaves like a small **bar magnet (magnetic dipole)** oriented along the spin axis.
* **Without an external field**, billions of these magnets are randomly oriented and cancel each other: the **net magnetic force of the body is zero**.
* **In an external field (B0)** the nucleus precesses about the field, as a spinning top precesses about the earth's gravitational field.

### Two Alignments *(p303-304)*
| State | Direction | Energy |
| :--- | :--- | :--- |
| **Parallel (spin-up)** | With the field | Lower |
| **Antiparallel (spin-down)** | Opposite to the field | Higher |

* A slight excess lies in the parallel direction. This excess is the **net magnetization**, or **net magnetic vector (NMV)** *(Fig. 15.5)*, and it generates the MRI signal.
* In clinical imaging only **one or two protons out of each million** make up this difference, so only a small portion of nuclei generates the signal.
* Net magnetization, and so signal strength, **increases with field strength**; stronger magnets give a stronger signal."""
            },
            {
                "title": "5. Larmor Frequency, Resonance and Signal",
                "content": """### Larmor Frequency *(DMR Reference, p304)*
**f Larmor = gyromagnetic ratio x B0**

* f Larmor = Larmor or resonance frequency; B0 = applied magnetic field strength. (The book prints the gyromagnetic ratio here with the symbol mu.)
* For protons: **63.9 MHz at 1.5 T** *(p304)*; 42.58 MHz at 1 T and 63.86 MHz at 1.5 T *(p306)*.

### Resonance *(p304)*
Every physical system can be made to vibrate and has its own resonance frequency. For protons it lies within the **radiofrequency band**. Energy is transferred to the spinning protons at this frequency.

### Sequence of Events *(p304; Figs 15.6 to 15.8)*
1. The patient lies inside a large magnet, usually **0.5-1.5 Tesla**.
2. Protons align; a weak **net magnetic vector parallel with the field** results.
3. **Radio waves are pulsed by the body coil transmitter at 90 degrees** to the field. RF energy at the Larmor frequency shifts the net magnetization from the parallel to the antiparallel state.
4. The RF field is removed. The dipoles return to equilibrium and **release the energy, also at the Larmor frequency**.
5. The **receiver coil** detects it and the computer constructs the MR image."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Rabi 1939; Bloch and Purcell 1946** (p302).
* **Hydrogen: solitary proton; body 70% water** (p303).
* **Parallel = low energy; antiparallel = high energy** (p303).
* **63.9 MHz at 1.5 T** (p304).
* **MRI shows the TMJ disk** (p303).

**Must-draw:** four panels - random protons, alignment in B0 with the net vector, RF pulse tipping the vector by 90 degrees, and relaxation with signal to the receiver coil. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "MRI versus CT (DMR p302-303, p325-326, and p274)",
                "headers": ["Feature", "MRI", "CT"],
                "rows": [
                    ["Energy", "Radiofrequency waves, nonionizing", "X-rays"],
                    ["Signal source", "Hydrogen protons in a magnetic field", "Attenuation of the beam"],
                    ["Best shown", "Soft tissue, marrow, TMJ disk", "Hard and soft tissue sections; bone detail"],
                    ["Cortical bone", "Not imaged", "Well shown (600-3000 HU)"],
                    ["Planes", "Direct multiplanar without moving the patient", "Reformatted from axial data"]
                ]
            },
            {
                "title": "Parallel versus Antiparallel Protons (DMR p303-304)",
                "headers": ["Feature", "Parallel", "Antiparallel"],
                "rows": [
                    ["Direction", "With B0", "Against B0"],
                    ["Energy", "Lower", "Higher"],
                    ["Number", "Slight excess", "Slightly fewer"]
                ]
            }
        ],
        "must_draw": "Principle of MRI in four steps: random spins, alignment with B0 and net vector, 90 degree RF pulse, relaxation with emitted signal.",
        "viva_questions": [
            "What energy does MRI use? (Answer: Nonionizing radiofrequency waves [p302].)",
            "Who first observed the phenomenon? (Answer: Rabi and co-workers, 1939, in particle beams [p302].)",
            "Who received the Nobel Prize for MR in solids and liquids? (Answer: Bloch and Purcell [p302].)",
            "Why is hydrogen used? (Answer: It is a major component of body water and has a solitary proton that acts as a small magnet [p303].)",
            "What is the net magnetic force of the body outside a magnet? (Answer: Zero, because the protons are randomly oriented [p303].)",
            "What are the two alignments in a field? (Answer: Parallel, lower energy, and antiparallel, higher energy [p303].)",
            "What is net magnetization? (Answer: The slight excess of dipoles in the parallel direction, which generates the signal [p303-304].)",
            "What is precession? (Answer: Gyration of the rotating proton with a slight tilt, like a spinning top [p304].)",
            "On what does precessional frequency depend? (Answer: The strength of the external field and the gyromagnetic ratio [p304].)",
            "Larmor frequency at 1.5 T? (Answer: 63.9 MHz [p304].)",
            "Define resonance. (Answer: Transfer of vibration energy from one system to another [p304].)",
            "Usual clinical field strength? (Answer: 0.5-1.5 Tesla [p304].)",
            "At what angle is the RF pulse applied? (Answer: 90 degrees to the magnetic field [p304].)",
            "How many protons per million give the signal? (Answer: One or two [p304].)",
            "TMJ structures shown by MRI? (Answer: Marrow changes and soft tissue components including the disk [p303].)"
        ]
    },
    {
        "id": "rad_r15_mri_magnets_coils",
        "title": "MRI Equipment: Types of Magnet, Gradient Coils, Shim Coils and Radiofrequency Coils",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "11 min read",
        "key_points": [
            "Coil: one or more loops of conductive wire that create a magnetic field or detect a changing one (DMR Reference, p306).",
            "Gradient coils (x, y, z) give spatial localization; shim coils correct inhomogeneity; RF coils transmit and receive (p306).",
            "Operating range 0.02 to 4 T corresponds to 0.85 to 170.3 MHz (p306).",
            "Closer coil gives a stronger signal; smaller volume gives a higher SNR (p307).",
            "Body coil diameter 50-60 cm; head coil typically 28 cm (p308).",
            "Surface coils: high SNR for a local region but not uniform sensitivity (p308).",
            "Magnets: permanent up to 0.3 T, resistive about 0.6 T, superconducting above 0.5 T (p333, p335, p337)."
        ],
        "clinical_pearl": "For a small structure near the surface, such as a joint, a surface coil placed directly over it gives a better signal than the body coil; the usual practice is a large coil to transmit and a small surface coil to receive.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe the equipment of an MRI scanner with special reference to the coils.
* **Short Notes (5 Marks each):** (a) Gradient coils; (b) Radiofrequency coils; (c) Surface coils; (d) Types of magnets in MRI.
* **Brief Answers (2 Marks each):** (1) What is a shim coil; (2) What is a transceiver coil; (3) Diameter of a head coil; (4) What is a phased array system; (5) Why are transmitter and receiver coils decoupled.

### Formal Verbatim Text *(DMR Reference)*
> **Coil:** "A coil consists of one or more loops of conductive wire, looped around the core of the coil. A coil is used to create a magnetic field or to detect a changing magnetic field by voltage induced in the wire." *(p306)*

> **Transmit receive coil:** "Also called transceiver coil. An RF coil that acts as a transmitter (T) producing the B1 excitation field and as a receiver (R) of the MRI signal." *(p307)*

> **Receiver coil:** "A coil, or antenna, positioned within the imaging volume and connected to the receiver circuitry that is used to detect or receive the MR signal from the patient as the disturbed spins relax back into their equilibrium distribution." *(p308)*

> **Multiply tuned coil:** "RF coil designed to operate at more than one resonance frequency, so that NMR of more than one kind of nucleus can be observed with the same coil." *(p308)*"""
            },
            {
                "title": "2. The Magnet",
                "content": """### Orientation *(DMR Reference, Fig. 15.6, p305)*
Magnets mounted **vertically** create a **horizontal** field; magnets mounted **horizontally** create a **vertical** field. Magnets arranged perpendicularly to each other give a consistent field. The patient lies on a table that slides inside the machine.

### Types of Magnet *(from the MRI glossary, p329 to 337)*
| Type | How the field is made | Limit and features |
| :--- | :--- | :--- |
| **Permanent** | Blocks of ferromagnetic material | Maximum about **0.3 T** (weight); no power or cooling needed; limited fringe field, **no missile effect** |
| **Resistive, iron-core** | Electromagnetism; large currents, significant cooling | About **0.6 T**; vertical field; limited fringe field, little if any missile effect |
| **Resistive, air-core** | As above | About **0.6 T**; horizontal field; **large fringe fields** unless shielded; prone to missile effects |
| **Superconductive** | Current in niobium-titanium wires with no resistance near absolute zero (-273 C, -459 F), cooled by liquid helium | **Above 0.5 T**; horizontal field; prone to missile effects without shielding; can **quench** |"""
            },
            {
                "title": "3. Gradient and Shim Coils",
                "content": """### Three Groups of Coils *(DMR Reference, p306)*
1. **Gradient coils:** controlled variations in the main field (B0) for **spatial localization**, and reversal pulses in some techniques.
2. **Radiofrequency coils:** receive and/or transmit the RF signal.
3. **Shim coils:** auxiliary fields that **compensate for inhomogeneities** in the main field.

### Gradient Coils *(p306)*
* Three gradient fields, one each for the **x, y and z** directions, code position information into the signal and permit **thin anatomic slices**. With their larger size, gradient coils **distinguish MRI scanners from conventional NMR systems** used in analytical chemistry.
* Three separate coils are needed, each with its **own power supply under independent computer control**.
* They are wound on a cylindrical form surrounding the patient inside the **warm bore** of the magnet. The **z-gradient** uses circular coils with the current reversed on opposite sides of the magnet center (z = 0); the transverse **x and y** gradients need a more complex current pattern.
* **Spin-warp imaging:** a slice-selection gradient selects spins in a thin **(3-10 mm)** slice; readout and phase-encoding gradients in two orthogonal directions encode two-dimensional information. The currents are switched rapidly by computer-controlled power supplies."""
            },
            {
                "title": "4. Radiofrequency Coils: Classification and Functions",
                "content": """### Basics *(DMR Reference, p306-307)*
RF coils are components of every scanner, used for **transmitting and receiving** signals at the resonant frequency of the protons. The frequency is **42.58 MHz at 1 T**; for whole-body scanners of **0.02 to 4 T** it ranges from **0.85 to 170.3 MHz**; at **1.5 T it is 63.86 MHz**.

### Classification by Function *(p307)*
1. Transmit receive coil
2. Receive only coil
3. Transmit only coil
4. Multiply tuned coil

### Classification by Type *(p307)*
| Volume coil | Surface coil | Gradient coil |
| :--- | :--- | :--- |
| Bird cage | Array | Figure 8 |
| Circularly polarized | Body wrap around | Golay |
| Crossed | Linearly polarized | Helmholtz |
| Helmholtz pair | Phased array | Maxwell |
| Paired saddle | Saddle | Paired saddle |
| Quadrature | Surface coil NMR | Shielded gradient |
| Single turn solenoid | | |

### Coil Functions *(p307-308)*
| Coil | Function | Notes |
| :--- | :--- | :--- |
| **Transmit receive (transceiver)** | Produces the **B1 excitation field** and receives the signal | Needs a **T/R switching circuit**. The body coil is typically T/R; smaller head or extremity coils are often used at high field to reduce RF power absorption (**SAR**) |
| **Transmitter (transmit-only)** | Creates the B1 field; sends bursts of RF pulses that disturb the spins | |
| **Receiver (receive-only)** | Detects the signal as spins relax | Types include solenoid, planar, volume and quadrature |
| **Multiply tuned** | Works at more than one resonance frequency | More than one kind of nucleus with the same coil |
| **Phased array system** | Four or more coils with four separate receivers | Optimizes SNR |

* **Usually transmitter and receiver:** multi turn solenoid, bird cage, single turn solenoid and saddle coil. **Usually receive only:** surface and phased array coils *(p307)*."""
            },
            {
                "title": "5. Signal-to-Noise Ratio, Body, Head and Surface Coils",
                "content": """### Coil Choice and SNR *(DMR Reference, p307)*
* Image quality depends on the **signal-to-noise ratio (SNR)**. **Large coils: large field but low SNR**, and vice versa.
* The **closer the coil** to the object, the stronger the signal; the **smaller the volume**, the higher the SNR.
* The best homogeneity comes from the right coil type and correct positioning. The coil should be **perpendicular to the static magnetic field**.
* The RF signal is in the range **10 to 100 MHz**; the spectrum of interest is only about **10 kHz**, so single-frequency matching can be used.

### Three Classes Commonly Used *(p308)*
| Coil | Size | Features |
| :--- | :--- | :--- |
| **Body coil** | **50-60 cm** diameter | Surrounds the body; uniform RF field |
| **Head coil** | Typically **28 cm** | Surrounds the head; uniform RF field (bird cage, Fig. 15.9) |
| **Surface coil** | Small, many shapes | Applied closely to a restricted region; **better SNR** locally, **sensitivity not uniform** |

* These lie between the patient and the gradient coils. **Conducting shields** just inside the gradient coils prevent electromagnetic coupling with the rest of the scanner.
* Ideally the RF field is perpendicular to the static field. The most efficient field results from **quadrature excitation**: simultaneous x and y fields with a **90 degree phase shift**.
* **Common practice:** a large coil (body coil) transmits with uniform excitation and a small surface coil receives. The two must be **electronically decoupled**, because they are tuned to the same frequency and interact harmfully."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Gradient = position; shim = uniformity; RF = transmit and receive** (p306).
* **Body coil 50-60 cm; head coil 28 cm** (p308).
* **Surface coil: high SNR, uneven sensitivity** (p308).
* **Permanent 0.3 T; resistive 0.6 T; superconductive above 0.5 T** (p333, p335, p337).

**Must-draw:** cross-section of the scanner from outside inwards: main magnet, shim coils, gradient coils, RF coil, patient; with the computer controlling each. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Body or Head Coil versus Surface Coil (DMR p308)",
                "headers": ["Feature", "Body or head coil", "Surface coil"],
                "rows": [
                    ["Coverage", "Surrounds the region", "Restricted region"],
                    ["RF field", "Uniform", "Not uniform sensitivity"],
                    ["SNR", "Lower for a local region", "Higher for a local region"],
                    ["Usual role", "Transmitter (body coil)", "Receiver"]
                ]
            },
            {
                "title": "Permanent versus Resistive versus Superconductive Magnet (DMR p333-337)",
                "headers": ["Feature", "Permanent", "Resistive", "Superconductive"],
                "rows": [
                    ["Field strength", "Maximum 0.3 T", "About 0.6 T", "Above 0.5 T"],
                    ["Power and cooling", "None", "Large current, significant cooling", "Liquid helium"],
                    ["Missile effect", "None", "Little (iron-core); prone (air-core)", "Prone without shielding"],
                    ["Quench", "No", "No", "Yes, only in this type"]
                ]
            }
        ],
        "must_draw": "Cross-section of an MRI scanner: main magnet, shim coils, gradient coils (x, y, z), RF body coil, surface coil on the patient, and the computer.",
        "viva_questions": [
            "What is a coil in MRI? (Answer: Loops of conductive wire used to create a magnetic field or detect a changing one [p306].)",
            "Function of gradient coils? (Answer: Controlled variations in B0 for spatial localization of the signal [p306].)",
            "Function of shim coils? (Answer: Compensate for inhomogeneities in the main field [p306].)",
            "Two purposes of RF coils? (Answer: Transmitting and receiving signals at the resonant frequency [p306].)",
            "What distinguishes MRI scanners from conventional NMR systems? (Answer: Larger size and the use of gradient coils [p306].)",
            "Slice thickness selected in spin-warp imaging? (Answer: 3-10 mm [p306].)",
            "Operating frequency at 1.5 T? (Answer: 63.86 MHz [p306].)",
            "Classify RF coils by function. (Answer: Transmit receive, receive only, transmit only, multiply tuned [p307].)",
            "Name four volume coils. (Answer: Bird cage, Helmholtz pair, paired saddle, single turn solenoid [p307].)",
            "Name four gradient coils. (Answer: Figure 8, Golay, Helmholtz, Maxwell [p307].)",
            "How does coil size affect SNR? (Answer: Large coils have a large field but low SNR [p307].)",
            "How should the RF coil lie to the static field? (Answer: Perpendicular [p307].)",
            "Body and head coil diameters? (Answer: 50-60 cm and typically 28 cm [p308].)",
            "Limitation of a surface coil? (Answer: Its sensitivity is not uniform [p308].)",
            "Why decouple transmitter and receiver coils? (Answer: They are tuned to the same frequency and interact harmfully [p308].)",
            "Maximum strength of a permanent magnet? (Answer: 0.3 T [p333].)",
            "Which magnet can quench? (Answer: Only the superconducting magnet [p334].)"
        ]
    },
    {
        "id": "rad_r15_mri_relaxation_weighting",
        "title": "MRI Relaxation: T1, T2 and T2-star, Repetition Time, Echo Time, and T1-weighted versus T2-weighted Images",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "12 min read",
        "key_points": [
            "Relaxation: release of energy and return of nuclei to their original spin state; the signal is the free induction decay (DMR Reference, p308).",
            "T1 = spin-lattice (longitudinal) relaxation; T2 = spin-spin (transverse) relaxation (p308, p310).",
            "Fat T1 is 200 to 300 msec (bright); tumors about 1000 msec (darker) (p309).",
            "T1-weighted: short TR, short TE = fat image; shows normal anatomy and small regions such as the TMJ (p309-311).",
            "T2-weighted: long TR, long TE = water image; shows disease, inflammation (p310-311).",
            "CSF is black on T1 and white on T2 (p310).",
            "T2-star (both molecular and field effects) is always much shorter than T2 (p310)."
        ],
        "clinical_pearl": "Look at the CSF first: black CSF means T1 (read the anatomy), white CSF means T2 (look for the disease). Fat is bright on both in this book's table.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Explain T1 and T2 relaxation. Compare T1-weighted and T2-weighted images with the signal of common tissues.
* **Short Notes (5 Marks each):** (a) T1 relaxation; (b) T2 relaxation; (c) TR and TE; (d) T1-weighted images; (e) T2-star.
* **Brief Answers (2 Marks each):** (1) Why are T1 images called fat images; (2) Why are T2 images called water images; (3) What is repetition time; (4) What is echo time; (5) Appearance of CSF on T1 and T2.

### Formal Verbatim Definitions *(DMR Reference)*
> **Relaxation and FID:** "This process is called relaxation, and the energy loss is detected as a signal, which is called free induction decay (FID)" *(p308)*

> **T1 relaxation time:** "The time constant that describes the rate at which net magnetization returns to equilibrium by this transfer of energy is called the T1 relaxation time or spin-lattice time." *(p308)*

> **T2 relaxation time:** "The time constant that describes the rate of loss of transverse magnetization is called the T2-relaxation time or transverse (spin-spin) relaxation time." *(p310)*

> **Repetition time:** "The time between excitations is called the repetition time (TR)." *(p309)*

> **Echo time:** "Signal is measured at a certain time interval following RF excitation. This time interval, which is user determined, is called the echo time (TE)." *(p310)*"""
            },
            {
                "title": "2. T1 (Spin-lattice, Longitudinal) Relaxation",
                "content": """### Mechanism *(DMR Reference, p308-309)*
When the RF pulse is turned off, two events occur simultaneously: **release of energy** and **return of the nuclei to their original spin state**. In T1 relaxation, energy passes from the hydrogen nuclei (**spin**) to the surrounding molecules (**lattice**), and the nuclei realign with the main field.

### Factors Influencing T1 *(p309)*
1. The chemical substance and its physical state.
2. **Field strength:** T1 increases with field strength, so recovery is slower.
3. **Temperature:** longer T1 with increased temperature in biological samples.
4. The liquid surrounding the protons.
5. The mobility of the protons.

### T1 of Tissues *(p309-310)*
| Tissue | T1 | On a T1-weighted image |
| :--- | :--- | :--- |
| **Fat** | Shortest: **200 to 300 msec**; steepest recovery curve | Realigns quickly, **bright** |
| Proteinaceous fluid | Also short | |
| Solid tissue | Intermediate | |
| **Tumors** | Longer, for example **1000 msec** | Recover slowly, **darker** |
| **Water** | Longest; slowest recovery curve | **CSF is black** |

### Repetition Time (TR) *(p309)*
* Protons must be excited many times to give enough data. **Long TR:** full realignment and a strong signal. **Short TR:** partial realignment and a weaker signal, so differences in T1 become differences in tissue signal.
* **Short TR:** contrast depends largely on **T1**. **Long TR:** contrast depends primarily on **proton density**.

### T1-weighted Images *(p309-310)*
* Produced by a **short repetition time and a short signal recovery time**.
* Called **fat images**, because fat has the shortest T1 and appears bright.
* Good contrast; helpful for small anatomical regions like the **TM joint**; **show normal tissue well**."""
            },
            {
                "title": "3. T2 (Spin-spin, Transverse) Relaxation and T2-star",
                "content": """### Mechanism *(DMR Reference, p310)*
* The magnetic moments of adjacent hydrogen nuclei interfere with one another; the nuclei **dephase** and transverse magnetization is lost. This is an **incoherent exchange of energy among neighboring spins**.
* Immediately after a 90 degree pulse the transverse vectors have identical phases and the signal is strong. Nuclei in a stronger local field then precess faster and those in a weaker field more slowly, so the signal falls.
* **T2 value:** the time taken for the signal to **lose 63%** of its initial intensity.

### T2 and T2-star *(p310)*
| Term | Dephasing due to |
| :--- | :--- |
| **T2** | **Microscopic** magnetic interactions among neighboring molecules alone |
| **T2-star** (printed T2 with an asterisk) | Both the microscopic effects and the **macroscopic** spatial variation of the external field; **always much shorter than T2**, so signal is lost faster |

* **Gradient echo sequences** (one RF pulse) are sensitive to **T2-star** effects.
* **Spin echo sequences** (additional 180 degree pulse) are primarily sensitive to **T2**.

### Echo Time (TE) *(p310)*
As TE is lengthened relative to T2, there is more time for dephasing and the signal falls. For a given TE, a tissue with a long T2 loses less signal than one with a short T2.

### T2-weighted Images *(p310)*
* Acquired with a **long repetition time and a long signal recovery time**.
* Called **water images**, because water has the longest T2 and appears bright; **CSF is white**.
* Used to look for **inflammatory or pathologic changes**; they **show disease well**.
* The book also prints that a tissue with a long T2 "produces a high intensity signal and a dark image". This conflicts with its own statement that water appears bright; see the Viva PDF list of doubtful places."""
            },
            {
                "title": "4. Tables: TR, TE and Tissue Signal",
                "content": """### TR, TE and Image Contrast *(DMR Reference, p311)*
| | Short TE | Long TE |
| :--- | :--- | :--- |
| **Short TR** | **T1-weighted** | T1- and T2-weighted: no practical application |
| **Long TR** | Not T1, not T2 but **density weighted** | **T2-weighted** |

The glossary gives values: **short TR below 1000 ms** for T1 contrast, **long TR above 1500 ms** for T2 contrast *(p335)*.

### Signal Strength of Various Tissues *(p311)*
| Tissue | T1W image | T2W image |
| :--- | :--- | :--- |
| Fat | Bright | Bright |
| Aqueous liquids | Dark | Bright |
| Tumor | Dark | Bright |
| Inflammatory tissue | Dark | Bright |
| Muscle | Dark | Dark |
| Connective tissue | Dark | Dark |
| Hematoma, acute | Dark | Dark |
| Hematoma, subacute | "No signal due to outflow effect" (as printed) | Bright |
| Blood, flowing | Blank in the table | Blank in the table |
| Fibrous cartilage | Dark | Dark |
| Hyaline cartilage | Blank in the table | Bright |
| Compact bone | Dark | Dark |
| Air | No signal | No signal |

The outflow effect belongs to flowing blood in the text *(p316)*, so the entry against subacute hematoma looks like a printing shift of one row; it is kept as printed.

### Relative T1 and T2 Values *(p310)*
| | Long T1 (low SI) | Intermediate T1 | Short T1 (high SI) |
| :--- | :--- | :--- | :--- |
| **Long T2 (high SI)** | Water/CSF, pathology, edema | | Extracellular methemoglobin (printed "D (EC met Hgb)") |
| **Intermediate T2** | | Muscle, gray matter (GM), oxyhemoglobin, white matter (WM) | |
| **Short T2 (low SI)** | Air, cortical bone, heavy calcium, deoxyhemoglobin, hemosiderin, fibrosis, tendons | | Fat, proteinaceous solutions, intracellular methemoglobin, paramagnetic materials (Gd, etc) |"""
            },
            {
                "title": "5. High-Yield Viva Pearls & Must-Draw",
                "content": """* **T1: spin-lattice; T2: spin-spin** (p308, p310).
* **T1W: fat bright, CSF black; T2W: water bright, CSF white** (p309-310).
* **Short TR and TE = T1; long TR and TE = T2; long TR, short TE = proton density** (p311).
* **T2-star is shorter than T2** (p310).

**Must-draw:** T1 recovery curves (fat steep, water slow) beside T2 decay curves (T2 slow, T2-star fast), with the TR and TE table. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "T1-weighted versus T2-weighted Images (DMR p309-311)",
                "headers": ["Feature", "T1-weighted", "T2-weighted"],
                "rows": [
                    ["Relaxation", "Spin-lattice, longitudinal", "Spin-spin, transverse"],
                    ["TR and TE", "Short, short", "Long, long"],
                    ["Other name", "Fat image", "Water image"],
                    ["CSF", "Black", "White"],
                    ["Tumor and inflammation", "Dark", "Bright"],
                    ["Best for", "Normal anatomy, small regions such as the TMJ", "Inflammatory and pathologic change"]
                ]
            },
            {
                "title": "T2 versus T2-star (DMR p310)",
                "headers": ["Feature", "T2", "T2-star"],
                "rows": [
                    ["Cause of dephasing", "Molecular interactions alone", "Molecular interactions and field inhomogeneity"],
                    ["Length", "Longer", "Always much shorter"],
                    ["Sequence sensitive to it", "Spin echo", "Gradient echo"]
                ]
            }
        ],
        "must_draw": "T1 recovery curves of fat and water, T2 and T2-star decay curves, and the two by two TR/TE table.",
        "viva_questions": [
            "What is relaxation? (Answer: Release of energy and return of nuclei to their original spin state after the RF pulse [p308].)",
            "What is T1? (Answer: Spin-lattice relaxation time; rate of return of net magnetization to equilibrium by energy transfer to the lattice [p308].)",
            "What is T2? (Answer: Spin-spin relaxation time; rate of loss of transverse magnetization [p310].)",
            "What is the T1 of fat? (Answer: 200 to 300 msec [p309].)",
            "Why are tumors darker on T1? (Answer: Longer T1, for example 1000 msec, so slower recovery [p309].)",
            "Effect of field strength on T1? (Answer: T1 increases, so recovery is slower [p309].)",
            "What is TR? (Answer: The time between excitations [p309].)",
            "What is TE? (Answer: The time between RF excitation and signal measurement [p310].)",
            "Why are T1 images called fat images? (Answer: Fat has the shortest T1 and appears bright [p309].)",
            "Why are T2 images called water images? (Answer: Water has the longest T2 and appears bright [p310].)",
            "CSF on T1 and T2? (Answer: Black on T1, white on T2 [p310].)",
            "Which weighting is used for TMJ anatomy? (Answer: T1-weighted [p309].)",
            "Which weighting is used for inflammation? (Answer: T2-weighted [p310].)",
            "Long TR with short TE gives? (Answer: A density weighted image [p311].)",
            "What is T2-star? (Answer: Dephasing from molecular interactions plus field inhomogeneity; shorter than T2 [p310].)",
            "Signal of muscle on T1 and T2? (Answer: Dark on both [p311].)",
            "Signal of air? (Answer: No signal on either [p311].)"
        ]
    },
    {
        "id": "rad_r15_mri_signal_factors_process",
        "title": "Other Factors Affecting the MR Signal (Flip Angle, FID, Proton Density, Susceptibility, Hemorrhage, Flow, Chemical Shift) and the MR Imaging Process",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "11 min read",
        "key_points": [
            "Factors: relaxation times (most important), proton density, magnetic susceptibility, chemical shift, flow and contrast agents (DMR Reference, p308).",
            "Flip angle = amount of rotation of the net vector; increases with strength and duration of the RF pulse (p311).",
            "Cortical bone and dense calcification give no signal; protons in solids are essentially frozen in position (p311-312).",
            "Diamagnetic repels weakly; paramagnetic attracts; superparamagnetic (hemosiderin) attracts more; ferromagnetic stays magnetized (p312).",
            "Pulsatile flow of blood or CSF causes ghost artifacts (p312).",
            "Chemical shift: altered resonance frequency from electron cloud shielding; fat and water give a bright and a dark band (p312-313).",
            "Fourier transform converts the signal into an image (p313)."
        ],
        "clinical_pearl": "Do not rely on MRI to rule out a sialolith or a cortical break: calcium and cortical bone give no signal, so a black area may be bone, calculus, air or metal. Use CT or a plain film for hard tissue.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Enumerate and explain the factors that affect the MR signal. Outline the steps in the production of an MR image.
* **Short Notes (5 Marks each):** (a) Flip angle; (b) Magnetic susceptibility; (c) Chemical shift; (d) Proton density; (e) Free induction decay; (f) MR imaging process.
* **Brief Answers (2 Marks each):** (1) Why does cortical bone give no signal; (2) What is a ghost artifact; (3) Name a superparamagnetic substance; (4) Use of the Fourier transform; (5) Which hemoglobin product is diamagnetic.

### Formal Verbatim Definitions *(DMR Reference)*
> **Flip angle:** "The amount of rotation is referred to as the flip angle." *(p311)*

> **Free induction decay:** "A receiving antenna or coil can be used to detect the time varying magnetization during precession. The resulting signal is referred to as free induction decay (FID)" *(p311)*

> **Proton density:** "Proton density represents the number of MR-visible protons in a unit volume of tissue and is usually expressed as a percentage of the proton density of water." *(p311)*

> **Magnetic susceptibility:** "Magnetic susceptibility represents the tendency of a substance to attract or repel magnetic lines of force." *(p312)*

> **Chemical shift:** "The alteration in resonance frequency produced by the shielding effect of the electron cloud is called the chemical shift." *(p312)*"""
            },
            {
                "title": "2. Flip Angle, FID and Proton Density",
                "content": """### Flip Angle *(DMR Reference, p311; Fig. 15.13)*
The RF pulse rotates each proton's magnetic moment, and so the net vector, away from the z-axis. **The greater the strength and duration of the pulse, the greater the flip angle.** It is chosen by the user according to the sequence.

### Free Induction Decay *(p311; Fig. 15.14)*
For spin echo imaging a **90 degree pulse** flips the magnetization (M) entirely into the **transverse plane**. This transverse component is entirely responsible for the signal. M precesses around the z-axis at the Larmor frequency and returns to equilibrium; the decaying sinusoidal signal received is the FID.

### Proton Density *(p311-312)*
* Generally **increases with water content**.
* Protons in solids such as **cortical bone and dense calcifications give no signal**: they are essentially frozen in position and dephased by their neighbors, so T2 is on the order of **microseconds**.
* Calcium may give a visible signal when **hydrated**, owing to free water.
* Fine detail of cortical bone is often **inferior to plain films and CT**. Calcifications are poorly shown, although **gradient-echo** sequences can enhance detection of soft tissue calcification through susceptibility effects."""
            },
            {
                "title": "3. Magnetic Susceptibility and Hemorrhage",
                "content": """### Types of Magnetic Susceptibility *(DMR Reference, p312)*
Determined mainly by electrons, whose magnetic moments are **1000 times greater** than those of protons.

| Type | Electrons and behaviour | Example |
| :--- | :--- | :--- |
| **1. Diamagnetic** | Paired electrons only; **weakly repel** lines of force | Most tissues |
| **2. Paramagnetic** | Unpaired electrons; **attract** | Hemoglobin breakdown products |
| **3. Superparamagnetic** | Attract **more strongly** | **Hemosiderin** |
| **4. Ferromagnetic** | **Remain permanently magnetized** after removal from the field | Iron and cobalt-containing alloys |

* Variations within a voxel (for example calcium with water) cause field inhomogeneity, dephasing and **signal loss**. It also occurs at borders such as between the **brain and air-containing paranasal sinuses**.
* It is a source of artifacts, but useful to delineate **hemorrhage and calcification**. **Gradient-echo images are more sensitive** to it than spin-echo images.

### Hemorrhage *(p312)*
* **Oxyhemoglobin** is diamagnetic, with little effect on signal.
* **Deoxyhemoglobin, methemoglobin and hemosiderin** are paramagnetic or superparamagnetic; they appear **bright on T1-weighted or dark on T2-weighted** images, respectively."""
            },
            {
                "title": "4. Flow and Chemical Shift",
                "content": """### Flow *(DMR Reference, p312)*
Flow may increase or decrease the signal, through changes in proton phase and longitudinal magnetization. In general, **signal decreases as flow velocity increases**. **Pulsatile flow of blood or CSF** mispositions the signal and causes **ghost artifacts**.

### Chemical Shift *(p312-313; Fig. 15.15)*
Between fat and water the effect gives:
* A **bright band** towards the **lower** frequencies (overlap of fat and water signals).
* A **dark band** towards the **higher** frequencies (subtraction of the signals)."""
            },
            {
                "title": "5. The MR Imaging Process and Digital Data Processing",
                "content": """### Steps in Producing an MR Image *(DMR Reference, p313)*
1. Randomly oriented tissue nuclei are **aligned** by a powerful uniform magnetic field.
2. The alignment is **disrupted by properly tuned RF pulses**. As nuclei recover by relaxation they produce radiosignals proportional to the initial alignment. Contrast develops because nuclei realign at different rates.
3. The **position** of nuclei is localized by spatially dependent fields called **gradients**.
4. The signals are **read out** after a user determined time from the initial RF excitation.
5. The computer transforms the signal into an image by the **Fourier transform (FT)**.

### Digital Data Processing *(Table 15.1, p313)*
| Item | Value |
| :--- | :--- |
| RF and gradient pulses | Duration controlled in steps of 0.1 ms |
| Digital-to-analog converters | 12- to 16-bit |
| RF signal | Usually 1 to 200 MHz, mixed with a local oscillator to give a baseband signal of **16 to 32 kHz** bandwidth |
| Sampling (Nyquist rate) | One data point every 5 to 20 ms, as printed |
| Analog-to-digital converters | 16 to 18 bits |
| Acquisition rate | About **800 kilobytes per second**; an image can contain up to a megabyte |
| Array processor (AP) | Specialized computer for the **fast Fourier transform (FFT)** |
| Image matrix | 256 x 128, 256 x 256 or 512 x 512; viewable within about **1 sec** |
| Pixel brightness | Typically 16 bits of gray-scale information |

* Three-dimensional data need more processing and take longer to display.
* Display techniques: multi-image displays, rapid sequential displays (**cine loop**) and three-dimensional renderings, often on workstations.
* Images are distributed over local area networks (LANs, printed "arena") and sent long distance for **teleradiology**.
* Data and commands flow between the **digital and analog domains**; a general purpose computer controls the pulse sequence *(Figs 15.16A to C, p314)*."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Stronger, longer RF pulse = larger flip angle** (p311).
* **Solids: no signal** (p312).
* **Hemosiderin = superparamagnetic** (p312).
* **Pulsatile flow = ghosting** (p312).
* **Fourier transform = signal to image** (p313).

**Must-draw:** flow chart of the MR imaging process (align, RF pulse, gradients, read out, Fourier transform) and the net vector tipped through the flip angle. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Diamagnetic, Paramagnetic, Superparamagnetic and Ferromagnetic (DMR p312)",
                "headers": ["Type", "Electrons", "Effect on lines of force", "Example"],
                "rows": [
                    ["Diamagnetic", "Paired only", "Weakly repels", "Most tissues, oxyhemoglobin"],
                    ["Paramagnetic", "Unpaired", "Attracts", "Hemoglobin breakdown products"],
                    ["Superparamagnetic", "More potent effect", "Attracts more strongly", "Hemosiderin"],
                    ["Ferromagnetic", "Permanent magnetization", "Attracts strongly", "Iron and cobalt alloys"]
                ]
            }
        ],
        "must_draw": "Net magnetization vector tipped from the z-axis through the flip angle into the transverse plane with the FID, beside the five step MR imaging process.",
        "viva_questions": [
            "List the tissue factors that affect the MR signal. (Answer: Relaxation times, proton density, magnetic susceptibility, chemical shift, flow and contrast agents [p308].)",
            "What is the flip angle? (Answer: The amount of rotation of the net magnetization vector away from the z-axis [p311].)",
            "What increases the flip angle? (Answer: Greater strength and duration of the RF pulse [p311].)",
            "What is FID? (Answer: The signal received from the time varying transverse magnetization as it decays [p311].)",
            "What is proton density? (Answer: Number of MR-visible protons in a unit volume, as a percentage of water [p311].)",
            "Why does cortical bone give no signal? (Answer: Protons in solids are frozen in position, so T2 is extremely short [p312].)",
            "Which sequence helps detect calcification? (Answer: Gradient-echo, through susceptibility effects [p312].)",
            "Classify magnetic susceptibility. (Answer: Diamagnetic, paramagnetic, superparamagnetic, ferromagnetic [p312].)",
            "Example of a superparamagnetic substance? (Answer: Hemosiderin [p312].)",
            "Is oxyhemoglobin paramagnetic? (Answer: No, it is diamagnetic [p312].)",
            "Cause of ghost artifacts? (Answer: Pulsatile flow of blood or CSF [p312].)",
            "What is chemical shift? (Answer: Alteration in resonance frequency by the shielding effect of the electron cloud [p312].)",
            "How does chemical shift look between fat and water? (Answer: A bright band at lower and a dark band at higher frequencies [p313].)",
            "What localizes the nuclei? (Answer: Gradient fields [p313].)",
            "What does the Fourier transform do? (Answer: Converts the signal into an image [p313].)"
        ]
    },
    {
        "id": "rad_r15_mri_basic_sequences",
        "title": "Basic MR Pulse Sequences: Spin-echo, Outflow Effect, Multislice Imaging, Inversion-recovery, STIR, Gradient-echo and Multi-echo",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "13 min read",
        "key_points": [
            "Steps of any sequence: excitation, phase encoding, echo generation, measurement (DMR Reference, p315).",
            "Three dominant sequences: spin-echo, inversion-recovery, gradient-echo (p315).",
            "Spin-echo: 90 degree pulse, then 180 degree pulse at half the echo time; cancels static field inhomogeneity; slow, motion sensitive (p315-316).",
            "Outflow effect: flowing blood is black on spin-echo (p316).",
            "Inversion-recovery begins with a 180 degree pulse, then 90 degrees after the inversion time (p316-317).",
            "STIR: inversion time of about 150 ms suppresses fat at 1.5 T (p317).",
            "Gradient-echo: no 180 degree pulse, very short TR, fast, T2-star contrast (p317)."
        ],
        "clinical_pearl": "On a spin-echo image a normal vessel is black. If a neck vessel looks bright, think of slow flow, a vessel running within the slice, or a fresh thrombus.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe the basic pulse sequences used in MRI.
* **Short Notes (5 Marks each):** (a) Spin-echo sequence; (b) Inversion-recovery sequence; (c) STIR; (d) Gradient-echo sequence; (e) Outflow effect; (f) Multislice imaging.
* **Brief Answers (2 Marks each):** (1) What is inversion time; (2) Other names of gradient-echo; (3) Effect of gadolinium on T1; (4) Why is blood black on spin-echo; (5) Inversion time for fat suppression at 1.5 T.

### Formal Verbatim Text *(DMR Reference)*
> **Inversion time:** "The time between applying the 180 degree and 90 degree pulses is called the inversion time" *(p317; the book prints its symbol as T1, the glossary as TI)*

> **Outflow effect:** "It causes, in general, blood vessels to be black, i.e. they do not generate any signal." *(p316)*

> **T2-star contrast:** "The image contrast, which results from the differences between the T2*-decay times of the various tissues, is called T2*-contrast." *(p317)*"""
            },
            {
                "title": "2. Steps of a Pulse Sequence",
                "content": """### Steps *(DMR Reference, p315; Fig. 15.17)*
1. **Excitation:** slice-selection gradient on, RF pulse, gradient off.
2. **Phase encoding:** phase-encoding gradient on for a short time, each time with a different strength.
3. **Echo generation:** by a 180 degree pulse or by gradient reversal.
4. **Measurement:** frequency encoding gradient on; the echo is received.

The steps are repeated many times, depending on the desired image quality.

### Why Measurement Cannot Start at Once *(p315)*
* The phase-encoding gradient must be on for a certain time for spatial encoding.
* Switching one gradient off and another on takes a finite time.
* Generating the echo is itself time consuming.

Varying the frequency and timing of the RF input highlights different tissues. **Gadolinium** shortens the T1 of tissues, giving a **high signal on a T1-weighted image**."""
            },
            {
                "title": "3. Spin-echo Sequence, Outflow Effect and Multislice Imaging",
                "content": """### (a) Spin-echo (SE) *(DMR Reference, p315-316; Figs 15.18A and B)*
1. A **90 degree pulse** excites the spins. Transverse magnetization decays with T2-star, because field inhomogeneity makes some spins rotate faster (**dephasing**).
2. After **half the echo time**, a **180 degree pulse** reverses the relative phases: those furthest ahead become the furthest behind.
3. The fastest catch up, and after the second half of TE all are in phase: an **echo** occurs.

**Analogy in the book:** three runners turned round at time tau; the slowest is now in the lead, and all reach the start together at 2 tau.

* The effect of **static field inhomogeneity is cancelled**: decay follows T2 instead of T2-star. The T2 decay itself cannot be influenced.
* **Advantage:** insensitive to static inhomogeneity; excellent image quality.
* **Disadvantage:** relatively long measuring time, so large sensitivity to **motion artifacts**.

### Outflow Effect *(p316)*
Vessels are black on spin-echo because of the long echo time:
1. Blood flows partly or totally **out of the slice**, so the 180 degree pulse cannot reach it.
2. Flow is more or less **turbulent**, and the switching gradients cause dephasing that cannot be reversed.

**When it does not occur (the vessel gives a signal):** slow flow; a vessel that runs a longer distance within the slice; a **thrombotic vessel** (fresh thrombus bright, old organized thrombus somewhat darker).

### Multislice Imaging *(p316)*
* The scanner is idle during TR, so it uses the waiting time to excite further slices. A T1-weighted image with **256 excitations 500 ms apart takes almost 3 min**; **12 slices** can be measured in the same time. With TR of **2000-4000 ms** (T2-weighted), up to **30 slices** are possible.
* **Disadvantage:** protons outside the selected slice are also excited, which may reduce the signal."""
            },
            {
                "title": "4. Inversion-recovery and STIR",
                "content": """### (b) Inversion-recovery (IR) *(DMR Reference, p316-317)*
* Generally used for **T1-weighted images or fat-suppression**; T2-weighted images are also possible.
1. A **180 degree pulse** flips the longitudinal magnetization into the opposite longitudinal direction. There is no transverse vector, so no signal at first.
2. T1 relaxation carries the vector back through the transverse plane towards its initial direction.
3. A **90 degree pulse**, applied before full relaxation, switches the vector into the transverse plane and a signal is received. The interval is the **inversion time**.
4. Another **180 degree pulse** is then given to achieve a spin echo.

* Changing the inversion time alters T1 contrast: if it is lengthened the signal weakens; if long enough for full relaxation the signal becomes stronger again.
* Choosing the time so that a tissue with a short T1 has a **null vector** when the 90 degree pulse arrives separates it clearly from a tissue with a long T1.

### (c) STIR (Short Tau Inversion Recovery) *(p317)*
* Mostly employed for **suppression** of fat; can suppress other tissues with suitable inversion times.
* An inversion time of about **150 ms** achieves **fat suppression at 1.5 T**. The glossary sets it at **0.69 times the T1 of fat** *(p337)*.
* The book's explanation of this sequence also states that "fluids do not generate a signal"; the passage is unclear and is listed as doubtful."""
            },
            {
                "title": "5. Gradient-echo and Multi-echo Sequences",
                "content": """### (d) Gradient-echo *(DMR Reference, p317-318; Fig. 15.19)*
**Names:** gradient-echo (GRE), GRASS, fast-field echo (FFE).
1. The echo is made with the **gradient coils only**, not an RF pulse.
2. The frequency-encoding gradient is switched on with **negative polarity**: spins dephase.
3. It is switched to **positive polarity**: spins **rephase** and an echo appears.

* **Main advantage:** no 180 degree pulse, so very short TR, much **faster acquisition** and less sensitivity to motion.
* **Problems:** with a 90 degree pulse, short TR leaves little time for T1 relaxation, so saturation may reduce SNR. Static field inhomogeneities are **not compensated**; the signal decays with **T2-star**.
* **For T1 weighting:** TE as short as possible (also reduces susceptibility artifacts).
* **For T2-star contrast:** longer TE with a long TR. Useful for **calcium deposits or blood products** in tissues with a very short T2, for example connective tissue.

### (e) Multi-echo *(p318; Fig. 15.20)*
Several echoes are generated: by additional 180 degree pulses (spin-echo) or by reversing the gradient again (gradient-echo). **Reasons:**
1. Several T2 weightings in one measurement. Example: TR 2000 ms with TE **20 ms (proton-weighted)** and **80 ms (T2-weighted)**.
2. A measurement can be completed more quickly, allowing ultrafast sequences."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **SE: 90 then 180. IR: 180, 90, 180. GRE: gradient reversal, no 180** (p315-317).
* **Blood is black on spin-echo** (p316).
* **STIR 150 ms at 1.5 T = fat suppressed** (p317).
* **GRE detects calcium and blood products** (p318).

**Must-draw:** three timing lines for spin-echo, inversion-recovery and gradient-echo showing pulses, TE, TI and the echo. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Spin-echo versus Inversion-recovery versus Gradient-echo (DMR p315-318)",
                "headers": ["Feature", "Spin-echo", "Inversion-recovery", "Gradient-echo"],
                "rows": [
                    ["First pulse", "90 degrees", "180 degrees", "RF excitation, for example 90 degrees"],
                    ["Echo made by", "180 degree pulse", "Second 180 degree pulse", "Reversal of the frequency-encoding gradient"],
                    ["Decay", "T2", "Strong T1 weighting", "T2-star"],
                    ["Speed", "Slow", "Slower than gradient-echo", "Fast, very short TR"],
                    ["Special use", "Excellent image quality", "Fat suppression (STIR)", "Calcium, blood products, motion"],
                    ["Field inhomogeneity", "Compensated", "Compensated by the spin echo", "Not compensated"]
                ]
            }
        ],
        "must_draw": "Timing diagrams of spin-echo (90, 180, echo at TE), inversion-recovery (180, TI, 90, 180, echo) and gradient-echo (RF pulse, negative then positive gradient, echo).",
        "viva_questions": [
            "Name the four steps of a pulse sequence. (Answer: Excitation, phase encoding, echo generation, measurement [p315].)",
            "Which three sequences dominate? (Answer: Spin-echo, inversion-recovery, gradient-echo [p315].)",
            "What does the 180 degree pulse do in spin-echo? (Answer: Reverses the relative phases so the spins come back into phase as an echo [p316].)",
            "When is the 180 degree pulse given? (Answer: After half of the echo time [p315-316].)",
            "Advantage of spin-echo? (Answer: Insensitive to static field inhomogeneity, excellent image quality [p316].)",
            "Disadvantage of spin-echo? (Answer: Long measuring time and sensitivity to motion [p316].)",
            "What is the outflow effect? (Answer: Blood leaves the slice before the 180 degree pulse, so vessels are black [p316].)",
            "When does a vessel give a signal on spin-echo? (Answer: Slow flow, long course within the slice, or thrombosis [p316].)",
            "What is multislice imaging? (Answer: Exciting further slices during the idle time of TR [p316].)",
            "How does inversion-recovery begin? (Answer: With a 180 degree pulse [p316].)",
            "What is the inversion time? (Answer: Time between the 180 and 90 degree pulses [p317].)",
            "Expand STIR. (Answer: Short tau inversion recovery [p317].)",
            "Inversion time for fat suppression? (Answer: About 150 ms at 1.5 T [p317].)",
            "How is the echo made in gradient-echo? (Answer: By reversing the frequency-encoding gradient [p317].)",
            "Other names for gradient-echo? (Answer: GRE, GRASS, FFE [p317].)",
            "Clinical use of T2-star images? (Answer: Detecting calcium deposits or blood products [p318].)",
            "Why use multi-echo sequences? (Answer: Several T2 weightings in one measurement, or quicker completion [p318].)"
        ]
    },
    {
        "id": "rad_r15_mri_fast_sequences",
        "title": "Fast MR Pulse Sequences: Fast Spin-echo, SSFSE/HASTE, Turbo Inversion Recovery, Fast Gradient-echo, Echo-planar, GRASE and Spiral",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "10 min read",
        "key_points": [
            "Reasons for speed: dynamic studies, fewer motion artifacts, breath hold imaging (DMR Reference, p318).",
            "FSE acquisition time = TR x phase encoding steps x number of measurements / ETL (p318).",
            "FSE TR is 4000 ms and longer; spin-echo about 2000-2500 ms (p319).",
            "SSFSE/HASTE: 1 s or less; free liquids only: MR myelography, urography, MRCP (p319).",
            "Fast GRE: TE down to 0.6 ms, TR around 1.5 ms; one slice in 2-3 s (p319).",
            "EPI: up to 128 echoes; image in 70 ms, 16 images per second; not clinical routine because of distortion, noise and low contrast (p319-320).",
            "GRASE = fast spin-echo plus echo-planar (p320)."
        ],
        "clinical_pearl": "In an uncooperative patient or a region that moves, choose a fast sequence that can be finished within one breath hold; speed prevents motion artifact better than repetition does.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Discuss fast imaging sequences in MRI.
* **Short Notes (5 Marks each):** (a) Fast or turbo spin-echo; (b) HASTE; (c) Echo-planar imaging; (d) GRASE; (e) Effective echo time.
* **Brief Answers (2 Marks each):** (1) What is echo train length; (2) Formula of acquisition time in FSE; (3) Two problems of EPI; (4) Uses of HASTE; (5) What is K-space.

### Formal Verbatim Text *(DMR Reference)*
> **ETL:** "ETL means 'echo-train length' and refers to the number of echoes in an echo-train." *(p318)*

> **Fast spin-echo:** "Fast spin-echo sequences are modified spin-echo sequences considerably reducing image acquisition times, as compared with conventional spin-echo sequences." *(p318)*

> **GRASE:** "The GRASE sequence is a combination of fast spin-echo sequences and echo-planar sequences." *(p320)*

> **Effective echo time:** "For this reason we always select one of these echoes as the one which is supposed to influence mainly the T2 contrast. This echo time is called effective echo time (effective TE)." *(p320)*"""
            },
            {
                "title": "2. Why and How to Shorten Acquisition",
                "content": """### Reasons *(DMR Reference, p318)*
1. **Dynamic investigations**, for example following a bolus of contrast medium.
2. Less sensitivity to **motion artifacts**; useful in uncooperative patients.
3. Imaging during a **breath hold**.

### Techniques *(p318)*
1. Exploiting modern gradient and RF systems with better timing: **(ultra-)fast gradient echo**.
2. **Several echoes per excitation** with different phase encoding steps: fast-spin echo and echo-planar.
3. **Fewer K-lines:** fractional-echo sampling, half-Fourier technique, rectangular field of view."""
            },
            {
                "title": "3. Fast Spin-echo, SSFSE/HASTE and Turbo Inversion Recovery",
                "content": """### (g) Fast or Turbo Spin-echo (FSE) *(DMR Reference, p318-319)*
Several 180 degree pulses are applied per TR; the phase-encoding gradient is switched on briefly between echoes. The series of echoes is an **echo train**.

**Image acquisition time = TR x number of encoding steps in the phase direction x number of measurements / ETL**

* **TR 4000 ms and longer** (spin-echo about **2000-2500 ms**), so FSE is especially suitable for **T2- and proton-weighted** images. Echo times are also longer.
* **Double echo:** ETL is halved. With an ETL of 8, the first four echoes make the proton-weighted image and the second four the T2-weighted image.

### (h) SSFSE and HASTE *(p319)*
* SSFSE = single shot fast-spin echo; **HASTE = half-Fourier acquisition single shot fast-spin echo**.
* Measurement time **1 s or less**; half of K-space is filled with a **single RF pulse**. Barely susceptible to motion.
* With longer echo times only compartments of **free liquid** give enough signal. Suitable for **MR myelography, MR urography and MR cholangiopancreatography (MRCP)**.

### (i) Fast or Turbo Inversion Recovery *(p319)*
The initial 180 degree pulse and inversion time are the same as in conventional STIR, but an **echo train follows the 90 degree pulse**, each echo with a different phase encoding. Especially effective because IR has long TR times."""
            },
            {
                "title": "4. Fast Gradient-echo and Echo-planar Imaging",
                "content": """### (j) Fast Gradient-echo *(DMR Reference, p319)*
* Also "turbo" or "ultrafast" gradient-echo. With modern gradients (active shielding): **echo times down to 0.6 ms, repetition times around 1.5 ms**; incomplete K-space sampling.
* One slice in **2-3 s** with excellent quality. Suited to dynamic studies of contrast inflow and to the **thoracic and abdominal regions**.
* **Fast spoiled gradient-echo** uses a smaller flip angle, typically **less than 45 degrees**, for optimal T1-weighting and better SNR.

### (k) Echo-planar Imaging (EPI) *(p319-320)*
* The frequency gradient is switched back and forth repeatedly; an echo train of up to **128 echoes**. A **256 x 128 pixel** image with one excitation (single-shot) within **70 ms, that is 16 images per second** (as printed). Suited to **dynamic and functional** imaging.
* **Problems that have prevented routine use:**
  1. Based on gradient-echo, so it cannot compensate for field inhomogeneity (T2-star decay).
  2. Repeated gradient switching adds inhomogeneities, causing **geometrical distortion**.
  3. Rapid decay needs very steep, rapid gradients. This is technically difficult, may **stimulate nerves**, and is so **noisy** that auditory protection is needed.
  4. **Low image contrast** (no repetition, so no T1 influence). A presaturation pulse helps but lowers the SNR further."""
            },
            {
                "title": "5. Hybrid Sequences and Echo Time in Fast Sequences",
                "content": """### (l) Hybrid Sequences *(DMR Reference, p320)*
Combinations of spin-echo and gradient-echo methods: GRASE and spiral sequences.

### (m) GRASE (Gradient-echo and Spin-echo) *(p320)*
A series of 180 degree pulses gives several spin-echoes, and several measurements are made per echo by switching the frequency gradient. **Faster than fast spin-echo**, without loss of quality, because decay follows T2 and not T2-star.

### (n) Spiral Sequences *(p320)*
Fill K-space in a **spiral** fashion; based on gradient-echo with **two oscillating gradients**. Potential in **real-time imaging of the heart**.

### (o) Echo Time and T2 Contrast *(p320)*
* Conventional sequences generate one echo per excitation, so all echoes have the same T2 weighting.
* FSE and EPI generate several echoes with different echo times. One is chosen as the **effective TE** and placed in the **middle of K-space**, where data dominate the image contrast. The other echoes also contribute."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Divide by ETL to get FSE time** (p318).
* **HASTE = free fluid = MRCP** (p319).
* **EPI = 70 ms, 128 echoes, noisy, distorts** (p319-320).
* **Middle of K-space = contrast** (p320).

**Must-draw:** a 90 degree pulse followed by a train of 180 degree pulses with echoes, the acquisition time formula, and K-space filled line by line, half, and in a spiral. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Fast MR Sequences (DMR p318-320)",
                "headers": ["Sequence", "Key feature", "Time", "Use"],
                "rows": [
                    ["Fast spin-echo", "Several 180 degree pulses per TR", "Reduced by the ETL", "T2 and proton-weighted images"],
                    ["SSFSE/HASTE", "Half of K-space with one RF pulse", "1 s or less", "Myelography, urography, MRCP"],
                    ["Fast gradient-echo", "TE 0.6 ms, TR 1.5 ms", "2-3 s per slice", "Contrast inflow, thorax, abdomen"],
                    ["Echo-planar", "Up to 128 echoes", "70 ms", "Dynamic and functional imaging"],
                    ["GRASE", "FSE plus EPI", "Faster than FSE", "Quality as for spin-echo"],
                    ["Spiral", "Two oscillating gradients", "Real time", "Heart"]
                ]
            }
        ],
        "must_draw": "Echo train of a fast spin-echo sequence with the acquisition time formula, and three K-space filling patterns (linear, half-Fourier, spiral).",
        "viva_questions": [
            "Why are fast sequences needed? (Answer: Dynamic studies, less motion artifact and breath hold imaging [p318].)",
            "What is ETL? (Answer: Echo-train length, the number of echoes in an echo-train [p318].)",
            "Formula for FSE acquisition time? (Answer: TR x phase encoding steps x measurements / ETL [p318].)",
            "TR of fast spin-echo? (Answer: 4000 ms and longer [p319].)",
            "Which weighting suits FSE? (Answer: T2 and proton-weighted [p319].)",
            "Expand HASTE. (Answer: Half-Fourier acquisition single shot fast-spin echo [p319].)",
            "Clinical uses of HASTE? (Answer: MR myelography, urography and MRCP [p319].)",
            "Shortest TE of fast gradient-echo? (Answer: 0.6 ms [p319].)",
            "Flip angle in fast spoiled gradient-echo? (Answer: Typically less than 45 degrees [p319].)",
            "How many echoes in an EPI train? (Answer: Up to 128 [p319].)",
            "Time for one EPI image? (Answer: 70 ms [p319].)",
            "Name three problems of EPI. (Answer: Geometric distortion, loud noise with nerve stimulation, low contrast [p320].)",
            "What is GRASE? (Answer: A combination of fast spin-echo and echo-planar sequences [p320].)",
            "Potential use of spiral sequences? (Answer: Real-time imaging of the heart [p320].)",
            "Where is the effective echo placed? (Answer: In the middle of K-space [p320].)"
        ]
    },
    {
        "id": "rad_r15_mr_contrast_mechanism",
        "title": "MR Contrast Media: Mechanism of Action, Chemical Structure, Relaxivity, Dosage and Side Effects",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "12 min read",
        "key_points": [
            "MR contrast media increase the signal intensity difference between tissues; only their effect on protons is seen, not the medium itself (DMR Reference, p320-321).",
            "Electron magnetic moment is 680 times that of the hydrogen nucleus (p321).",
            "Positive media (gadolinium) shorten T1 and brighten T1 images; negative media (SPIO) darken T2 images (p321-322).",
            "Metal ions are toxic, so they are bound to ligands such as DTPA and DOTA (p322).",
            "Relaxivity R1 = 1/T1, R2 = 1/T2; higher value, lower dose (p322).",
            "Dose 0.1-0.3 mmol/kg BW; 0.2 ml/kg of a 0.5 molar solution (p323).",
            "Mild side effects in 1-2%; anaphylactic shock about 1:50,000 (p324)."
        ],
        "clinical_pearl": "For MR arthrography never inject undiluted gadolinium into a joint: the signal falls instead of rising. The ideal dilution is 2.0-2.5 mmol Gd/L.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Discuss contrast media used in MRI: mechanism, chemistry, dosage and adverse effects.
* **Short Notes (5 Marks each):** (a) Gadolinium; (b) Relaxivity; (c) Positive and negative contrast media; (d) MR arthrography.
* **Brief Answers (2 Marks each):** (1) Dose of gadolinium; (2) Why is gadolinium chelated; (3) Define relaxivity; (4) Give an example of a negative contrast medium; (5) Side effects of gadolinium.

### Formal Verbatim Text *(DMR Reference)*
> **MR contrast media:** "MR contrast media are pharmaceuticals which, in order to improve diagnostic information, increase the SI-difference." *(p320)*

> **Relaxivity:** "The relaxivity determines the strength of an MR contrast medium." *(p322)*

> **Visibility:** "Contrary to X-ray contrast media, we cannot see the contrast media (e.g. Gd compounds) themselves, but only their influence on the relaxation properties of the protons surrounding them." *(p321)*"""
            },
            {
                "title": "2. Basis and Magnetic Classes",
                "content": """### Image Contrast *(DMR Reference, p320-321)*
Contrast depends on **intrinsic** (body related) factors and **extrinsic** (instrument related) factors, especially the pulse sequence. Contrast media change the intrinsic properties:
1. **Directly**, by changing the proton density of a tissue.
2. **Indirectly**, by changing the local magnetic field and so T1 and/or T2.

The effect depends on the interaction of **unpaired electron spins** with hydrogen nuclei of water, fat or protein. It has "inner-spherical" (tightly bound water) and "outer-spherical" (diffusing water) parts.

### Magnetic Classes *(p321)*
| Class | Features | Examples |
| :--- | :--- | :--- |
| **Paramagnetic** | Unpaired outer electrons; magnetized only in an external field | Co2+, Co3+, Fe2+, Fe3+, **Gd3+**, Mn2+, Mn3+, Ni3+ |
| **Superparamagnetic** | Especially pronounced; ions held in a fixed crystal lattice | Iron oxide nanoparticles |
| **Ferromagnetic** | Permanent magnetic moment without an external field | Iron (Fe) |
| **Diamagnetic** | Very weak magnetization **opposite** to the field | Remaining substances |"""
            },
            {
                "title": "3. Four Ways Contrast Media Change the Image",
                "content": """### Mechanisms *(DMR Reference, p321-322)*
| Mechanism | Effect | Examples |
| :--- | :--- | :--- |
| **1. Changing spin or proton density** | Mostly fewer protons per voxel: **signal loss** | Freon-type compounds such as perfluorooctyl bromide (PFOB), barium sulphate, fatty emulsions |
| **2. Reducing T1 and T2** | Protons relax faster: signal increases on T1. **Positive contrast media.** At high concentration T2 shortening reduces the signal, especially on T2 | **Gadolinium, manganese compounds, ferric solutions** |
| **3. Faster dephasing by local field inhomogeneity (susceptibility)** | Strong signal reduction, clearest on T2-weighted images. **Negative contrast media** | **Superparamagnetic iron oxide (SPIO)**, specific for the reticuloendothelial system, suppresses normal liver |
| **4. Shifting the resonance frequency** | Reduces measurable proton signal | **Dysprosium**; not clinically applicable |

### Relaxation Times by Surroundings *(p321)*
* In vacuum, spontaneous: **10^16 years**.
* In aqueous solution: about **1 s**.
* In aqueous contrast medium solution: a **few milliseconds**.

Tissue containing the medium shows a stronger signal on T1-weighting and a weaker signal on T2-weighting. Gadolinium needs predominantly T1-weighting with a **short TR**."""
            },
            {
                "title": "4. Chemical Structure and Relaxivity",
                "content": """### Chemical Structure *(DMR Reference, p322)*
* Most of these substances are **toxic metallic ions**, so they are bound into complexes by ligands: **DTPA, DOTA, DTPA-BMA, HP-DO3A, BT-DO3A, BOPTA**.
* Binding is reversible: a small, non-toxic proportion (mostly Gd) can be released, depending on pH, temperature and competing substances (Cu, Ca, Zn, protons from stomach acid).
* **Free complexes** (mostly Ca, Na-complexes) are added to capture free gadolinium.
* **Toxicity of gadolinium ions:** ion diameter practically identical to **calcium**. It blocks **calcium channels**, impairing cellular respiration and blood coagulation.

### Relaxivity *(p322)*
**R1 = 1/T1 and R2 = 1/T2**, measured with 1 mol in 1 L of water at 20 C and a given Larmor frequency. Higher R means better interaction with protons and a **lower dose**.

| Medium | R1 | R2 |
| :--- | :--- | :--- |
| GdCl3 | 9.1 | 10.3 |
| Gd-DTPA | 3.4 | 3.8 |
| Gd-DOTA | 3.4 | 4.3 |
| Gd-DTPA-BMA | 3.9 | 5.1 |
| Gd-HP-DO3A | 3.7 | 4.8 (at 0.5 T) |
| Gd-HP-DO3A (second entry) | 3.6 | Blank in the table |
| Gd-BOPTA | 4.6 | 6.2 |
| ENDOREM (SPIO) | 40 | 160 |
| SINEREM (USPIO) | 21.6 | 44.1 |

* **Albumin binding** (Gd-BOPTA, MultiHance; MS-325, AngioMARK) changes the relaxivity in blood compared with water *(p323)*.
* Effect curves are **not linear**: they have a peak, so there is an **optimum concentration** *(p323)*."""
            },
            {
                "title": "5. Dosage, Timing and Side Effects",
                "content": """### Dose *(DMR Reference, p322-324)*
| Use | Dose |
| :--- | :--- |
| **Extracellular media, intravenous** (bolus or drip) | **0.1-0.3 mmol/kg BW** |
| Sequential MR angiography | Up to **0.5 mmol/kg BW** |
| Volume of a **0.5 mol/L** solution | **0.2 ml/kg BW** |
| **Gadovist 1.0 (gadobutrol)**, 1.0 mol/L | **0.1 ml/kg BW**; higher osmolarity and viscosity must be considered |
| **MR arthrography** | Dilute **1:100 to 1:500** (5 to 1 mmol Gd/L); ideal **2.0-2.5 mmol Gd/L** |
| Triple dose (exceptional) | Single dose, then a double dose within **30 min**; may detect more CNS lesions |

### Kinetics *(p323)*
* Distribution half-life about **2.5 min**: wait after injection for extravascular accumulation.
* Plasma elimination half-life about **90 min**; almost complete renal excretion by **passive glomerular filtration**.
* Normally does **not cross the blood-brain barrier**, so enhancement shows a defective barrier. Fat suppression optimizes enhancement.

### Dynamic Phases after a Bolus *(p324)*
| Time | Shows |
| :--- | :--- |
| About **30 s** | Arterial anatomy and vascularisation |
| About **1 min** | Parenchyma (portal-venous phase in the liver) |
| About **3 min** | Extracellular distribution (vascular and interstitial) |
| Late images | Clearance phenomena, such as late enhancement after a myocardial infarct |

### Side Effects *(p324)*
* **Mild, 1-2%:** warming, headache, nausea, slight pseudo allergic skin and mucous membrane reactions.
* **Anaphylactic shock:** rare, about **1:50,000**.
* **Renal effects** are controversial; for a given volume fewer problems than X-ray contrast media. Nonspecific gadolinium complexes **can be dialyzed** in terminal kidney insufficiency."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Gadolinium: positive, T1 bright** (p321). **SPIO: negative, T2 dark** (p322).
* **0.1-0.3 mmol/kg; 0.2 ml/kg** (p323).
* **Gd3+ mimics calcium** (p322).
* **Anaphylaxis 1:50,000** (p324).
* **Arthrography 2.0-2.5 mmol Gd/L** (p323).

**Must-draw:** flow chart of the four mechanisms with the image effect of each, and a dose panel. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Positive versus Negative MR Contrast Media (DMR p321-322)",
                "headers": ["Feature", "Positive", "Negative"],
                "rows": [
                    ["Main effect", "Shortens T1", "Accelerates dephasing, shortens T2"],
                    ["Signal", "Increased on T1-weighted images", "Reduced, clearest on T2-weighted images"],
                    ["Example", "Gadolinium compounds", "SPIO"],
                    ["Magnetic class", "Paramagnetic", "Superparamagnetic"]
                ]
            },
            {
                "title": "MR versus X-ray Contrast Media (DMR p321-324)",
                "headers": ["Feature", "MR contrast media", "X-ray contrast media"],
                "rows": [
                    ["What is seen", "Influence on surrounding protons", "The medium itself"],
                    ["Effect curve", "Not linear, has a peak", "Linear"],
                    ["Renal problems for a given volume", "Appear fewer", "More"]
                ]
            }
        ],
        "must_draw": "Four mechanisms of MR contrast media (proton density, T1/T2 shortening, susceptibility, frequency shift) with signal effect and example, and the dose panel.",
        "viva_questions": [
            "What do MR contrast media do? (Answer: Increase the signal intensity difference between tissues [p320].)",
            "Can we see gadolinium itself on MRI? (Answer: No, only its influence on surrounding protons [p321].)",
            "How strong is the electron moment against the hydrogen nucleus? (Answer: 680 times [p321].)",
            "What are positive contrast media? (Answer: Media that shorten T1 and increase the signal, such as gadolinium [p321].)",
            "What are negative contrast media? (Answer: Media that reduce the signal through susceptibility effects, such as SPIO [p322].)",
            "Why is gadolinium bound to a ligand? (Answer: The free metallic ion is toxic [p322].)",
            "Name four ligands. (Answer: DTPA, DOTA, DTPA-BMA, BOPTA [p322].)",
            "Why is free gadolinium toxic? (Answer: Its ion diameter matches calcium, so it blocks calcium channels [p322].)",
            "Define relaxivity. (Answer: The strength of an MR contrast medium; R1 = 1/T1 and R2 = 1/T2 [p322].)",
            "Intravenous dose of extracellular media? (Answer: 0.1-0.3 mmol/kg body weight [p323].)",
            "Volume of a 0.5 molar solution? (Answer: 0.2 ml/kg body weight [p323].)",
            "Ideal concentration for MR arthrography? (Answer: 2.0-2.5 mmol Gd/L [p323].)",
            "Plasma half-life? (Answer: About 90 min [p323].)",
            "How often do mild side effects occur? (Answer: In about 1-2 percent [p324].)",
            "Risk of anaphylactic shock? (Answer: About 1 in 50,000 [p324].)",
            "What is seen 1 minute after a bolus? (Answer: The parenchyma; portal-venous phase in the liver [p324].)"
        ]
    },
    {
        "id": "rad_r15_mr_contrast_groups",
        "title": "Groups of MR Contrast Media: Extracellular, Blood-pool, Hepatocyte, RES, Lymph Node, Tumor and Antigen Specific, Hyperpolarized Gases and Compartment Fillers",
        "badge": "Short Note Model",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "9 min read",
        "key_points": [
            "Nine groups by pharmacokinetics (DMR Reference, p323-325).",
            "Extracellular gadolinium(III) complexes are the most widely used clinically (p323).",
            "Blood-pool media stay in vessels because molecules are larger than the capillary interstices (p324).",
            "Hepatocyte media are taken up by normal hepatocytes, not metastases; Mn-DPDP (Teslascan) (p324).",
            "RES media: ferumoxides; normal liver darkens, neoplasia stays bright (p325).",
            "Lymph node media (USPIO): normal nodes darken 24-36 hrs after infusion; tumorous nodes do not (p325).",
            "Helium-3 and Xenon-129 show pulmonary ventilation (p325)."
        ],
        "clinical_pearl": "With iron oxide agents the logic is reversed: healthy liver and healthy nodes take up the agent and turn dark, so the tissue that stays bright is the suspicious one.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Classify MR contrast media according to their distribution in the body and describe each group.
* **Short Notes (5 Marks each):** (a) Extracellular contrast media; (b) Blood-pool contrast media; (c) Lymph node specific contrast media; (d) Hyperpolarized gases.
* **Brief Answers (2 Marks each):** (1) Name two extracellular agents; (2) What is USPIO; (3) Cheapest oral contrast medium for MRI; (4) Gases used for lung MRI; (5) Example of a hepatocyte-specific agent.

### Formal Verbatim Text *(DMR Reference)*
> **Extracellular contrast media:** "These are low-molecular water-soluble compounds distributed within the extracellular space of the body." *(p323)*

> **Intravascular contrast media:** "Intravascular or 'blood-pool' contrast media are higher-molecular compounds which can diffuse very slowly, or not at all, through the blood capillary walls (these molecules are larger than the capillary interstices) and consequently they have a longer retention time within the blood vessels." *(p324)*

> **RES-specific contrast media:** "RES-specific contrast media are mainly phagocytosed in the cells of the RES, i.e. predominantly in the liver and also, to a smaller extent, in the spleen, as well as in the bone marrow." *(p325)*"""
            },
            {
                "title": "2. Extracellular Contrast Media",
                "content": """### 1. Extracellular (Gadolinium(III)-Complexes) *(DMR Reference, p323)*
| Complex | Generic name | Trade name | Ligand |
| :--- | :--- | :--- | :--- |
| Gd-DTPA | Gadopentetate, dimeglumine | Magnevist | Ionic, linear |
| Gd-DOTA | Gadoterate, meglumine | Dotarem | Ionic, macrocyclic |
| Gd-DTPA-BMA | Gadodiamide | Omniscan | Non-ionic, linear |
| Gd-HP-DO3A | Gadoteridol | ProHance | Non-ionic, macrocyclic |
| Gd-DTPA-BMEA | Gadoversetamide | OptiMARK | Non-ionic, linear |
| Gd-BT-DO3A | Gadobutrol | Gadovist | Non-ionic, macrocyclic |
| Gd-BOPTA | Gadobenate, dimeglumine | MultiHance | Ionic, linear; also liver-specific |

* The standard dose lowers T1 and increases the signal through **tissue perfusion or a defective capillary barrier** (brain, spinal cord, eye, testes).
* Imaging effect is comparable to water-soluble X-ray contrast media: rapid diffusion and equalization between vascular and interstitial spaces.
* Concentration in the kidney reduces T2 and so the signal.
* Allow **dynamic imaging** and contrast enhanced MR angiography (arterial first-pass effect) *(p324)*."""
            },
            {
                "title": "3. Blood-pool, Hepatocyte and RES Specific Media",
                "content": """### 2. Intravascular or Blood-pool *(DMR Reference, p324)*
* Longer retention in vessels; to some extent higher relaxivities. They **leak through a disordered capillary barrier**, showing the permeability of lesions (tumor, trauma, bleeding, infection, irradiation).
* **Possible uses:** occult gastrointestinal bleeding, tumor tissue, perfusion under steady-state conditions. Imaging is not restricted to the arterial phase, but **venous overlap** can distort.
* **Types:**
  1. Gd or iron oxide **micelles, liposomes or nanoparticles** (SPIO, USPIO): long circulation, mostly inactivated by the RES.
  2. **Gd macromolecules** such as dextran or polylysine, and others (gadomelitol, Vistarem): higher relaxivity, **renal elimination**.
  3. **Albumin-binding low-molecular Gd complexes:** bind reversibly, so diffuse out more slowly.

### 3. Hepatocyte-specific *(p324)*
* Anion receptor active Gd(III) or Mn(II) complexes taken up by **normal hepatocytes but not by metastases** or other foreign tissue. Excreted partly by the gall bladder and partly by the kidney.
* **Mn-DPDP (Teslascan):** in clinical use; also taken up by other organs such as the pancreas.
* **Gd-BOPTA (MultiHance):** taken up by liver parenchyma after about **30-60 min**; licensed in some countries for focal liver lesions.
* **Gd-EOB-DTPA (Primovist):** preapproval stage in the book; about **50% hepatobiliary elimination**; use in MRCP under discussion.

### 4. RES Specific *(p325)*
* **Ferumoxides (AMI-25, Endorem, Feridex) and Ferrixan (SH U 555 A, Resovist)**, superparamagnetic, in clinical use.
* Marked T2 reduction: **normal liver and RES cells darken; neoplasia without RES cells stays bright**.
* Best with intermediate T2-weighted sequences: longer TR, TE not too long. T1 reduction in vessels also raises the signal and can be useful."""
            },
            {
                "title": "4. Lymph Node, Tumor and Antigen Specific Media",
                "content": """### 5. Lymph Node Specific *(DMR Reference, p325)*
* In clinical testing since **1995**; given subcutaneously (indirect), endolymphatically (direct) and intravenously.
* **Superparamagnetic iron oxide nanoparticles** (AMI-227, Ferumoxtran, Sinerem, Combidex); also called **USPIO or MION**.
* Accumulate in nodes and lymphatics about **24-36 hrs** after infusion. Phagocytosis by macrophages causes **signal decay in normal nodes; tumorous nodes do not take it up** and become recognisable.

### 6. Tumor-specific *(p325)*
* For example **metal porphyrins**, taken up by rapidly dividing cells (mechanism unknown). Confirm primary and secondary tumors and infected tissue.
* Allow simultaneous **photodynamic laser therapy (PDT)**. **High systemic toxicity**; tested only in animals.

### 7. Antigen-specific *(p325)*
Signal emitter + carrier structure (spacer) + a targeting part (monoclonal antibody, polysaccharide shell). Tested in **animal experiments only**."""
            },
            {
                "title": "5. Hyperpolarized Gases and Compartment Fillers",
                "content": """### 8. Hyperpolarized Gases *(DMR Reference, p325)*
Nuclear spin of noble gases is polarized with lasers. **Helium-3 and Xenon-129** depict **pulmonary ventilation** or other hollow structures (gastrointestinal tract, nasal cavities), which are otherwise difficult to image.

### 9. Compartment Fillers *(p325)*
* **MR arthrography:** diluted Gd solution injected directly into the articular space.
* **Gastrointestinal tract:** given orally or rectally; positive or negative media, which mix or do not mix with the contents. **Buscopan or glucagon** intravenously reduces peristaltic artefacts.
* **Water** is the least expensive oral medium: low signal on T1, high signal on T2."""
            },
            {
                "title": "6. High-Yield Viva Pearls & Must-Draw",
                "content": """* **Nine groups; extracellular is the routine one** (p323-325).
* **SPIO = liver (RES); USPIO = lymph nodes** (p325).
* **Teslascan = manganese** (p324).
* **Porphyrins = PDT** (p325).
* **Helium-3, Xenon-129 = lungs** (p325).

**Must-draw:** tree of the nine groups with one example each. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Extracellular versus Blood-pool Media (DMR p323-324)",
                "headers": ["Feature", "Extracellular", "Blood-pool"],
                "rows": [
                    ["Molecule", "Low-molecular, water-soluble", "Higher-molecular"],
                    ["Distribution", "Vascular and interstitial, equalizes rapidly", "Stays in vessels"],
                    ["Retention", "Elimination half-life about 90 min", "Longer retention"],
                    ["Example", "Gd-DTPA (Magnevist)", "SPIO, USPIO, Gd macromolecules"]
                ]
            },
            {
                "title": "Normal versus Tumorous Tissue with Iron Oxide Media (DMR p325)",
                "headers": ["Tissue", "Normal", "Tumorous"],
                "rows": [
                    ["Liver (RES specific)", "Takes up agent, darkens", "No RES cells, remains bright"],
                    ["Lymph node (USPIO)", "Phagocytosis, signal decays", "No uptake, recognisable"]
                ]
            }
        ],
        "must_draw": "Tree diagram of the nine groups of MR contrast media with target tissue and example.",
        "viva_questions": [
            "How are MR contrast media grouped here? (Answer: By pharmacokinetics into nine groups [p323-325].)",
            "Which group is most used clinically? (Answer: Extracellular gadolinium(III) complexes [p323].)",
            "Generic name of Magnevist? (Answer: Gadopentetate dimeglumine, Gd-DTPA [p323].)",
            "Name a non-ionic macrocyclic agent. (Answer: Gadoteridol (ProHance) or gadobutrol (Gadovist) [p323].)",
            "Why do blood-pool agents stay in vessels? (Answer: Molecules are larger than the capillary interstices [p324].)",
            "What do blood-pool agents reveal? (Answer: Permeability of a damaged capillary barrier [p324].)",
            "Which manganese agent is hepatocyte-specific? (Answer: Mn-DPDP, Teslascan [p324].)",
            "Do metastases take up hepatocyte agents? (Answer: No [p324].)",
            "Name an RES specific agent. (Answer: Ferumoxides, Endorem [p325].)",
            "How does neoplasia look after an RES agent? (Answer: Bright, as it has no RES cells [p325].)",
            "When do USPIO particles reach the nodes? (Answer: About 24-36 hours after infusion [p325].)",
            "Expand USPIO. (Answer: Ultrasmall superparamagnetic iron oxide particles [p325].)",
            "Which agents allow photodynamic therapy? (Answer: Metal porphyrins, tumor-specific [p325].)",
            "Which gases show lung ventilation? (Answer: Helium-3 and Xenon-129 [p325].)",
            "Least expensive oral contrast medium? (Answer: Water [p325].)"
        ]
    },
    {
        "id": "rad_r15_mri_safety_trends",
        "title": "MRI: Advantages, Limitations, Safety, Risks, Contraindications and Current Trends",
        "badge": "15-Mark Essay Model",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "12 min read",
        "key_points": [
            "Advantages: no ionizing radiation, higher soft tissue contrast, direct multiplanar imaging (DMR Reference, p325-326).",
            "Pacemakers, insulin pumps and ferromagnetic implants are contraindications (p326).",
            "Below 2.0 T no biological effects observed; above 2.0 T reversible effects such as fatigue, headache, hypotension (p326).",
            "Fetal imaging only after the first trimester (p326).",
            "Missile effect: test objects with a hand held bar magnet (p326).",
            "SAR in watts/kg measures RF heating (p327).",
            "Quenching releases helium, which replaces oxygen: evacuate at once (p327)."
        ],
        "clinical_pearl": "Before sending a dental patient for MRI, ask about a pacemaker, insulin pump, cochlear implant, aneurysm clip and metal in the eye, and note crowns and appliances, which may spoil the image of the jaws.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Discuss the advantages, limitations, hazards and contraindications of MRI.
* **Short Notes (5 Marks each):** (a) Contraindications of MRI; (b) Missile effect; (c) Quenching; (d) Fringe field; (e) Interventional MRI.
* **Brief Answers (2 Marks each):** (1) What is SAR; (2) MRI in pregnancy; (3) Effect of dental metal on MRI; (4) Why is an oxygen monitor kept in the scan room; (5) How is claustrophobia reduced.

### Formal Verbatim Text *(DMR Reference)*
> **Fringe fields:** "The stray magnetic radiations outside the bore of the magnet are called fringe fields." *(p326)*

> **Missile effect:** "Projectiles; ferromagnetic metal objects can become airborne as projectiles ('missile effect') in the presence of strong static magnetic fields." *(p326)*

> **Quenching:** "Is a process whereby there is a sudden loss of absolute zero of temperature in the magnet coils, so that they cease to be superconductive and become resistive, and leads to helium escaping from the cryogen bath." *(p327)*"""
            },
            {
                "title": "2. Advantages and Limitations",
                "content": """### Advantages *(DMR Reference, p325-326)*
1. No ionizing radiation.
2. No biological effects due to absence of radiation exposure.
3. Higher soft tissue contrast.
4. Excellent differentiation between normal and abnormal soft tissues.
5. Blood vessels clearly seen.
6. The region is controlled electronically: **direct multiplanar imaging without reorienting the patient**.
7. High resolution images in all planes.
8. No need for intravenous contrast media with their associated risks.

### Limitations *(p326)*
1. Expensive; the equipment is very expensive.
2. Potential hazard from **ferromagnetic metals** near the magnet.
3. Patients with **cardiac pace makers, insulin pumps and ferromagnetic implants cannot be investigated**.
4. **Metallic objects in the oral cavity** (appliances, crowns) may cause artifacts.
5. **Endotracheal tubes** need to be replaced by plastic.
6. Claustrophobic procedure.
7. Relatively long imaging times.
8. **Cortical bone is not imaged**; the signal is only from bone marrow.
9. Powerful magnets pose problems with siting the equipment.
10. Facilities are not widely available."""
            },
            {
                "title": "3. Main (Static) Magnetic Field: Risks",
                "content": """### Strength *(DMR Reference, p326)*
Superconducting magnets easily attain **1.5-3.0 T (15,000-30,000 Gauss)**, with risks for patients and staff.

| Field | Biological effect |
| :--- | :--- |
| **Below 2.0 T** | None observed; may cause a minimal increase in body temperature |
| **Above 2.0 T** | **Reversible:** fatigue, headache, hypotension, irritability. May affect certain molecules (DNA) and cellular subunits (sickled red cells) |

* There are a few reports of potential carcinogenesis.
* **Pregnancy (patients and employees):** no known effects on fetuses, but dividing cells could be harmed, especially in the first trimester. **Fetal imaging only after the first trimester.**
* **Fringe field:** passes through walls, floor and ceiling; considered when siting a system. Most imagers are shielded. The glossary adds that access to areas of **5 gauss and higher** must be strictly controlled *(p331)*.
* **Projectiles (missile effect):** test all objects with a **hand held bar magnet** before they enter the scan room."""
            },
            {
                "title": "4. Implants and Devices",
                "content": """### Metal Implants and Prostheses *(DMR Reference, p326)*
Risks are **torque, heating and image artifacts**. Examples:
* Aneurysmal clips, haemostatic vascular clips, carotid artery vascular clips.
* Intravascular coils, filters and stents; vascular access ports; heart valves.
* **Dental devices and materials**; penile, otologic and ocular implants.
* Intraocular ferrous foreign bodies; bullets, pellets and shrapnel.
* Orthopedic implants, materials and devices; surgical clips and pins; halo vests and similar external devices.

### Electrically, Magnetically or Mechanically Activated, or Conductive Devices *(p326)*
Cardiac pacemakers, tissue expanders, cochlear implants, ocular prostheses, **dental implants**, neurostimulators, bone growth stimulators, implantable cardiac defibrillators, implantable drug infusion pumps."""
            },
            {
                "title": "5. Gradient and RF Fields, Claustrophobia and Quenching",
                "content": """### Hazards *(DMR Reference, p326-327)*
| Source | Effect | Precaution |
| :--- | :--- | :--- |
| **Gradient (time varying) fields** | Mild cutaneous sensations, involuntary muscle contractions, visual disturbances (light flashes); **acoustic noise** with communication interference, annoyance and transient hearing loss | Auditory protection is mentioned for EPI (p320) |
| **RF fields** | **Tissue heating**, measured as the **specific absorption rate (SAR) in watts/kg** | |
| **RF antennae effect** | **Burns** from currents in conductive loops | Wires electrically and thermally insulated; no loops with itself or the patient |
| **Claustrophobia** | Anxiety in the bore | Controllable air movement, good patient contact and education |
| **Quenching** | Loss of superconductivity; helium escapes and **replaces oxygen** in the room | **Oxygen monitor with alarm**; immediate evacuation of patient and personnel |"""
            },
            {
                "title": "6. Current Trends",
                "content": """### Trends *(DMR Reference, p327-328)*
* **Aims:** lower cost, better image quality, shorter scans, more applications.
* **Niche scanners:** low-field breast imaging; orthopedic scanners for knees, wrists and elbows.
* **Cardiology:** wall motion, perfusion and coronary arteries with stress testing; short magnets and strong, rapidly switched gradients.
* **Speed:** spin-warp takes several minutes; **FSE about 20 s**; gradient-echo a few seconds; **EPI 40 to 60 ms**.
* **Field strength:** 1.5 T was the highest commonly used in the 1980s and 1990s; fields up to 4 T were studied, and **3, 4 and even 8 T** whole-body scanners have become possible.
* **Functional brain MRI** uses the magnetization difference between **oxygenated and deoxygenated hemoglobin**, which is enhanced at higher fields.
* **MRI-guided therapy:** biopsies and stereotactic surgery with submillimeter accuracy. **Open magnets** let the surgeon work at the patient's side *(Fig. 15.21)*, with field-compatible instruments, anesthesia stations and monitors."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Must-Draw",
                "content": """* **2.0 T is the dividing line for biological effects** (p326).
* **After the first trimester only** (p326).
* **SAR = watts/kg** (p327).
* **Quench: helium replaces oxygen, evacuate** (p327).
* **Dental crowns cause artifacts; cortical bone gives no signal** (p326).

**Must-draw:** scan room safety chart: static field, gradient field, RF field, quench, claustrophobia, each with effect and precaution. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Advantages versus Limitations of MRI (DMR p325-326)",
                "headers": ["Point", "Advantage", "Limitation"],
                "rows": [
                    ["Radiation", "None ionizing", "Strong magnetic field hazards"],
                    ["Tissue", "Excellent soft tissue contrast", "Cortical bone not imaged"],
                    ["Procedure", "Multiplanar without moving the patient", "Long, claustrophobic"],
                    ["Dental", "TMJ disk and salivary glands shown", "Crowns and appliances cause artifacts"]
                ]
            },
            {
                "title": "Hazards by Type of Field (DMR p326-327)",
                "headers": ["Field", "Main hazard", "Measure or precaution"],
                "rows": [
                    ["Static", "Missile effect, implants, pacemakers", "Bar magnet test, screening"],
                    ["Gradient", "Noise, muscle contraction, light flashes", "Hearing protection"],
                    ["Radiofrequency", "Heating, burns", "SAR in watts/kg, insulated wires"]
                ]
            }
        ],
        "must_draw": "MRI safety chart with the static, gradient and RF field hazards, quenching and claustrophobia, each with its precaution.",
        "viva_questions": [
            "Main advantage of MRI over CT? (Answer: No ionizing radiation and higher soft tissue contrast [p325].)",
            "Who cannot be examined by MRI? (Answer: Patients with cardiac pacemakers, insulin pumps and ferromagnetic implants [p326].)",
            "Effect of crowns and appliances? (Answer: They may cause artifacts [p326].)",
            "Is cortical bone imaged? (Answer: No, the signal is only from bone marrow [p326].)",
            "Biological effects below 2.0 T? (Answer: None observed; perhaps a minimal rise in temperature [p326].)",
            "Effects above 2.0 T? (Answer: Reversible fatigue, headache, hypotension and irritability [p326].)",
            "When may a fetus be imaged? (Answer: Only after the first trimester [p326].)",
            "What are fringe fields? (Answer: Stray magnetic fields outside the bore of the magnet [p326].)",
            "How is the missile effect prevented? (Answer: Test all objects with a hand held bar magnet [p326].)",
            "Three risks of metal implants? (Answer: Torque, heating and artifacts [p326].)",
            "What is SAR? (Answer: Specific absorption rate, RF energy dissipated by the body, in watts/kg [p327].)",
            "What causes RF burns? (Answer: Currents in conductive loops [p327].)",
            "What is quenching? (Answer: Sudden loss of superconductivity with escape of helium [p327].)",
            "Why keep an oxygen monitor? (Answer: Helium leaking into the room replaces oxygen [p327].)",
            "What does functional MRI detect? (Answer: Magnetization difference between oxygenated and deoxygenated hemoglobin [p327].)",
            "What is an open magnet for? (Answer: Surgical access during MRI-guided procedures [p328].)"
        ]
    },
    {
        "id": "rad_r15_mri_glossary",
        "title": "MRI Glossary: Complete List of Terms from Alternating Current to Voxel",
        "badge": "Definition Bank",
        "category": "Radiology: Advanced Imaging",
        "reading_time": "25 min read",
        "key_points": [
            "Complete MRI glossary of the chapter, 216 entries, in the book's own words (DMR Reference, p328-338).",
            "1 tesla = 10,000 gauss; the earth's field is about 0.5 to 1 G (p331, p337).",
            "Gyromagnetic ratio of hydrogen: 42.58 MHz/Tesla (p331).",
            "T1: magnetization grows to about 63% of its final value; T2: falls to about 37% of its original value (p332, p338).",
            "Short TR below 1000 ms (T1); long TR above 1500 ms (T2) (p335).",
            "SNR improves with the square root of the number of excitations (p336).",
            "STIR sets the inversion time at 0.69 times the T1 of fat (p337)."
        ],
        "clinical_pearl": "Learn the pairs together: TR and TE, T1 and T2, spin-lattice and spin-spin, phase and frequency encoding, tesla and gauss. Examiners rarely ask one without the other.",
        "sections": [
            {
                "title": "1. Likely Exam Questions and How to Use This List",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Short Notes (5 Marks each):** (a) K-space; (b) Signal-to-noise ratio; (c) Superconductive magnet; (d) MR angiography; (e) MR spectroscopy.
* **Brief Answers (2 Marks each):** (1) Define aliasing; (2) Define tesla; (3) Define crosstalk; (4) Define gating; (5) What is a Faraday shield.

All definitions below are quoted from the glossary of the chapter with the PDF page. Printed spelling is kept (for example "Qadrature", "imagining", "discreet"). Superscripts are written with ^. T2-star stands for the printed T2 with an asterisk."""
            },
            {
                "title": "2. A to C",
                "content": """### Glossary A to C *(DMR Reference)*
| Term | Definition as printed | Page |
| :--- | :--- | :--- |
| **AC** | Alternating Current is a continuously changing flow of electrons that alternates its polarity at a periodic rate. In the US, the current changes at a frequency of 60 Hz. | p328 |
| **Acquisition** | the process of measuring and acquiring image data. | p328 |
| **Acquisition matrix** | the total number of independent data samples in the frequency (f) and phase (phi) directions. | p328 |
| **Acquisition time** | the period of time required to collect the image data. This time does not include the time necessary to reconstruct the image. | p328 |
| **Aliasing (wrap around artifact)** | the phenomenon resulting from digitizing fewer than two samples per period in a periodic function. Aliasing can occur in MR imaging whenever the area of anatomy extends beyond the field of view. These areas extending beyond the field of view boundaries are aliased back into the image to appear at artifactual locations. | p328 |
| **Amplitude** | the signal height. The greater the amplitude of the signal, the larger the number of protons in the image and the brighter it will appear. | p328 |
| **Analog** | being continuous, or having a continuous range of values. | p328 |
| **Analog-to-digital converter (ADC)** | a system that receives analog input data and produces digital values at its output. Used by the MRI scanner to convert the received signal into a format more compatible with the computer systems. | p328 |
| **Angular momentum** | a vector quantity expressing the intensity of rotational motion. | p328 |
| **Antenna** | a device that enables the sending and/or receiving of electromagnetic waves. See also Transmitter, Receiver Coils and Surface Coils. | p328 |
| **Archiving** | the storage of image and patient data for future retrieval. | p328 |
| **Array processor** | a dedicated computer system used to perform Fourier transformations to accelerate the processing of the received numerical data relative to the MR imaging process. | p328 |
| **Averaging** | see Signal Averaging. | p328 |
| **Axial** | a plane, slice or section made by cutting the body or part of it at right angles to the long axis. If the body or part is upright, the cut would be parallel to the horizon. | p328 |
| **B or Bo** | a conventional symbol for the constant magnetic field produced by the large magnet in the MR scanner. | p328 |
| **B1** | the conventional symbol used for identifying the radio frequency (RF) magnetic field. | p328 |
| **Bandwidth (BW)** | an all-inclusive term referring to the preselected band or range of frequencies which can govern both slice select and signal sampling. | p328 |
| **Chemical shift** | a variation in the nominal Larmor frequency for a particular isotope within the imaging volume. The amount of shift introduced is directly proportional to the strength of the magnetic field, and is specified in parts per million (ppm) of the resonant frequency. | p329 |
| **Cine** | a series of rapidly recorded multiple images taken at sequential cycles of time and displayed on a monitor in a dynamic movie display format. This technique can be used to show true range of motion studies of joints and parts of the spine. | p329 |
| **Circle of willis** | a large network of interconnecting blood vessels at the base of the brain that when visualized resembles a circle. | p329 |
| **Claustrophobia** | a psychological reaction to being confined in a relatively small area. | p329 |
| **Coherence** | the act of maintaining a constant phase relationship between oscillating waves or rotating objects. | p329 |
| **Contrast** | the relative difference of signal intensities in two adjacent regions of an image. Image contrast is heavily dependent on the chosen imaging technique (i.e. TE, TR, TI), and is associated with such parameters as proton density and T1-or T2-relaxation times. | p329 |
| **Contrast reversal** | an image phenomenon where the darks become bright, and the brights become dark. This is usually most prevalent in sequences utilizing an extended TR. | p329 |
| **Contrast-to-noise ratio (CNR)** | the ratio of signal intensity differences between two regions, scaled to image noise. Improving CNR increases perception of the distinct differences between two clinical areas of interest. | p329 |
| **Coronal** | a plane, slice or section made by cutting across the body from side to side and therefore parallel to the coronal suture of the skull. | p329 |
| **Crosstalk** | an artifact introduced into images by interference between adjacent slices of a scan. This artifact can be eliminated by limiting the minimum spacing between slices. | p329 |
| **Cryogen** | a cooling agent, typically liquid helium or liquid nitrogen used to reduce the temperature of the magnet windings in a superconducting magnet. | p329 |"""
            },
            {
                "title": "3. D to F",
                "content": """### Glossary D to F *(DMR Reference)*
| Term | Definition as printed | Page |
| :--- | :--- | :--- |
| **dB/dt** | the rate of change of the magnetic field. This shows the ratio between the amount of change in amplitude of the magnetic field (dB) and the time it takes to make that change (dt). The value of dB/dt is measured in Tesla per second (T/s). | p329 |
| **Dephasing** | the fanning out or loss of phase coherence of signals within the transverse plane. See also T2. | p329 |
| **Dipole** | a magnetic field characterized by its own north and south magnetic poles separated by a finite distance. | p329 |
| **Direct current (DC)** | a continuous current that flows in only one direction. | p329 |
| **Display matrix** | the total number of pixels in the selected matrix, which is described by the product of its phase and frequency axis. | p329 |
| **Domain theory** | a theory of magnetism which assumes that groups of atoms produced by movement of electrons align themselves in groups called "domains" in magnetic materials. | p329 |
| **DTPA** | diethylene triamine penta-acetic acid. Gadolinium chelating (chemical bonding) agent that solves the problem of toxicity. | p329 |
| **Echo planar imaging (EPI)** | the utilization of rapid gradient reversal pulses of the readout gradient resulting in a series of gradient echo signals to reduce fast dephasing or signal loss. | p329 |
| **Echo time** | see TE. | p329 |
| **Echo train** | a series of 180 degrees RF rephasing pulses and their corresponding echoes for a Fast Spin Echo (FSE) pulse sequence. | p329 |
| **ETL** | Echo Train Length. | p329 |
| **Eddy current** | an induced spurious electrical current produced by time-varying magnetic fields. Eddy currents can cause artifacts in images and may seriously degrade overall magnet performance. | p329 |
| **Electromagnet** | a type of magnet that utilizes coils of wire, typically wound on an iron core, so that as current flows through the coil it becomes magnetized. See also Resistive Magnet, Superconducting Magnet. | p329 |
| **Electron spin resonance (ESR)** | the response of electrons to electromagnetic radiation and magnetic fields at discrete frequencies. | p329 |
| **Equilibrium** | a state of balance that exists between two opposing forces or divergent forms of influence. | p330 |
| **Excitation** | delivering (inducing, transferring) energy into the "spinning" nuclei via radio-frequency pulse(s), which puts the nuclei into a higher energy state. By producing a net transverse magnetization an MRI system can observe a response from the excited system. | p330 |
| **Fast Fourier transform (FFT)** | a mathematical technique used to convert data sampled from the MRI signal into image data. This version of the Fourier transform can be performed with particular efficiency on modern array processors. | p330 |
| **Faraday shield (Faraday Cage)** | an electrically conductive screen or shield that reduces or eliminates interference between outside radio waves and those from the MRI unit. | p330 |
| **Fast scanning** | a specialized technique usually associated with short TR, reduced flip angle and repeated 180 degrees rephasing pulses. | p330 |
| **Fast spin echo (FSE)** | a fast spin echo pulse sequence characterized by a series of rapidly applied 180 degrees rephasing pulses and multiple echoes, changing the phase encoding gradient for each echo. | p330 |
| **Fat saturation (fat-sat)** | a specialized technique that selectively saturates fat protons prior to acquiring data as in standard sequences, so that they produce negligible signal. The presaturation pulse is applied prior to each slice selection. This technique requires a very homogeneous magnetic field and very precise frequency calibration. See also Fat Suppression. | p330 |
| **Fat suppression** | the process of utilizing specific parameters, commonly with STIR (short T1 inversion recovery) sequences, to remove the deleterious effects of fat from the resulting images. See also STIR. | p330 |
| **FDA** | the United States Food and Drug Administration | p330 |
| **FID** | see Free Induction Decay | p330 |
| **Field of view (FOV)** | defined as the size of the two or three dimensional spatial encoding area of the image. Usually defined in units of cm^2. | p330 |
| **FFT (Fast Fourier Transform)** | a particularly fast and efficient computational method of performing a Fourier Transform, which is the mathematical process by which raw data is processed into a usable image. | p330 |
| **FIELD ECHO (FE) (also known as GRADIENT ECHO)** | echo produced by reversing the direction of the magnetic field gradient to cancel out the position-dependent phase shifts that have accumulated due to the gradient. | p330 |
| **FLAIR** | FLuid Attenuated Inversion Recovery. | p330 |
| **FLARE** | Fast Low-Angle Recalled Echoes. | p330 |
| **Flip angle (FA)** | the angle to which the net magnetization is rotated or tipped relative to the main magnetic field direction via the application of an RF excitation pulse at the Larmor frequency. The Flip Angle is used to define the angle of excitation for a Field Echo pulse sequence. | p330 |
| **Flow compensation** | a function of specific pulse sequences, i.e. CRISP (Complex Rephasing Integrated with Surface Probes) spin echo, wherein the application of strategic gradient pulses can compensate for the objectionable spin phase effects of flow motion. | p330 |
| **FLUX** | invisible lines of force that extend around a magnetic material. The greatest density is at the two poles of the magnet. | p330 |
| **Flux density** | the number of lines of force per unit area of a magnetic material. | p330 |
| **Fourier transform (FT)** | a mathematical procedure used in MRI scanners to analyze and separate amplitude and phases of the individual frequency components of the complex time varying signal. Fourier transform analysis allows spatial information to be reconstructed from the raw data. | p330 |
| **FOV** | See Field of View. | p330 |
| **Free induction decay (FID)** | if transverse magnetization of the spins is produced, e.g. by a 90 degrees RF pulse, a transient MR signal at the Larmor frequency results that decays toward zero with a characteristic time constant of T2-star. This decaying signal is the FID. | p330 |
| **Frequency** | the number of cycles or repetitions of any periodic wave or process per unit time. In electromagnetic radiation, it is usually expressed in units of hertz (Hz), where 1 Hz = 1 cycle per second. | p330 |
| **Frequency encoding** | the process of locating an MR signal in one dimension by applying a magnetic field gradient along that dimension during the period when the signal is being received. | p330 |
| **Fringe field** | a term usually relating to the extents of the magnetic field surrounding the magnet. Safety requirements dictate that the distances of particular field strengths from the magnet must be known, and that potentially unsafe areas must be indicated with appropriate warning signs. Access to areas with field strengths of 5 gauss and higher must be strictly controlled. | p331 |
| **FSE** | see Fast Spin Echo. | p331 |"""
            },
            {
                "title": "4. G to L",
                "content": """### Glossary G to L *(DMR Reference)*
| Term | Definition as printed | Page |
| :--- | :--- | :--- |
| **Gx, Gy, Gz** | the conventional symbols for the three orthogonal magnetic gradients. The subscripts designate the conventional spatial direction of the gradient. | p331 |
| **Gadolinium (Gd)** | gadolinium is a non-toxic paramagnetic contrast enhancement agent utilized in MR imaging. When injected during the scan, gadolinium will tend to change signal intensities by shortening T1 in its surroundings. | p331 |
| **Gating** | timing the acquisition of MR data to physiological motion in order to minimize motion artifacts (e.g., cardiac gating, respiratory gating). | p331 |
| **Gauss** | a unit of magnetic field strength that is approximately the strength of the earth's magnetic field at its surface (the earth's field is about 0.5 to 1G). The value of 1 gauss is defined as 1 line of flux per cm^2. As larger magnetic fields have become commonplace, the unit gauss (G) has been largely replaced by the more practical unit tesla (T), where 1 T = 10,000 G. | p331 |
| **Ghosting** | an image artifact primarily associated with the phase direction. | p331 |
| **Gradient coils** | three paired orthogonal current-carrying coils located within the magnet which are designed to produce desired gradient magnetic fields which collectively and sequentially are superimposed on the main magnetic field (B0) so that selective spatial excitation of the imaging volume can occur. Gradients are also used to apply reversal pulses in some fast imaging techniques. | p331 |
| **Gradient echo (GE)** | see Field Echo. | p331 |
| **Gradient magnetic field** | a small linear magnetic field applied in addition to (superimposed on) the large static magnetic field in an MRI scanner. The strength (amplitude) and direction of the gradient fields change during the scan, which allows each small volume element (voxel) within the imaging volume to resonate at a different frequency. In this way, spatial encoding may be performed. | p331 |
| **Gyromagnetic ratio (g)** | a constant for any given nucleus that relates the nuclear MR frequency and the strength of the external magnetic field. It represents the ratio of the magnetic moment (field strength) to the angular momentum (frequency) of a particle. The value of the gyromagnetic ratio for hydrogen (1H) is 4,258 Hz/Gauss (42.58 MHz/Tesla). | p331 |
| **HERTZ** | the standard unit of frequency equal to 1 cycle per second. The larger unit megahertz (MHz) = 1,000,000 Hz. | p331 |
| **Homogeneity** | uniformity of the main magnetic field. | p331 |
| **Hydrogen density (H+)** | the concentration of hydrogen atoms in water molecules or in some groups of fat molecules within tissue. Initial MR signal amplitudes are directly related to H+ density in the tissue being imaged. | p331 |
| **Image (data) acquisition time** | the time required to gather a complete set of image data. The total time for performing a scan must take into consideration the additional image reconstruction time when determining how quickly the image(s) may be viewed. | p331 |
| **Image reconstruction** | the mathematical process of converting the composite signals obtained during the data acquisition phase into an image. | p331 |
| **Inhomogeneity** | lack of homogeneity or uniformity in the main magnetic field. | p331 |
| **Inversion recovery (IR)** | an imaging sequence that involves successive 180 degrees and 90 degrees pulses, after which a heavily T1-weighted signal is obtained. The inversion recovery sequence is specified in terms of three parameters, inversion time (TI), repetition time (TR) and echo time (TE). | p331 |
| **Inversion time (TI)** | the time period between the 180 degrees inversion pulse and the 90 degrees excitation pulse in an Inversion Recovery pulse sequence. | p331 |
| **Isotope** | Atomic nuclei that contain the same number of protons, but differ in the number of neutrons in the nucleus of the atom for the element concerned. | p331 |
| **K-SPACE** | a data acquisition matrix containing raw image data prior to image processing. In 2DFT, a line of data corresponds to the digitized NMR signal at a particular phase-encoding level. | p331 |
| **K-space** | The reciprocal of object space, K-space describes MRI data acquisition in the spatial Fourier transform coordinate system. | p332 |
| **Larmor equation** | an equation that states that the frequency of precession of the nuclear magnetic moment is directly proportional to the product of the magnetic field strength (B0) and the gyromagnetic ratio (g). This is stated mathematically as a (ring above) = g B0 (symbols as printed). | p332 |
| **Larmor frequency** | the frequency at which magnetic resonance in a nucleus can be excited and detected. The frequency varies directly with magnetic field strength, and is normally in the radio frequency (RF) range. | p332 |
| **Lattice** | in MRI, the magnetic and thermal environment through which nuclei exchange energy in longitudinal (T1) relaxation. | p332 |
| **Longitudinal magnetization** | the component (MZ) of the net magnetization vector in the direction of the static magnetic field. After RF excitation, this vector returns to its equilibrium value at a rate characterized by the time constant T1. | p332 |
| **Longitudinal relaxation** | return of longitudinal magnetization to its equilibrium value after excitation due to the exchange of energy between the nuclear spins and the lattice. | p332 |
| **Longitudinal relaxation time** | the time constant, T1, which determines the rate at which excited protons return to equilibrium within the lattice. A measure of the time taken for spinning protons to realign with the external magnetic field. The magnetization will grow after excitation from zero to a value of about 63% of its final value in a time of T1. | p332 |"""
            },
            {
                "title": "5. M to P",
                "content": """### Glossary M to P *(DMR Reference)*
| Term | Definition as printed | Page |
| :--- | :--- | :--- |
| **Magnetization (M)** | The macroscopic ensemble of nuclear moments. The moments are induced by an applied magnetic field. At body temperatures, the amount of magnetization is linearly proportional (M0 = 4 x 10^-9 H0) to the applied magnetic field. | p332 |
| **Magnetic gradient** | one of three linear magnetization waveforms superimposed on the main magnetic field at specific times within a pulse sequence to select the imaging region or provide necessary spatial localization information. A magnetic gradient is defined as the amount and direction of the linear rate of change of the magnetic field in space. | p332 |
| **Magnetic field** | magnetic lines of force which extend from a north polarity and enter a south polarity to form a closed loop around the outside of a magnetic material. | p332 |
| **Magnetic moment** | a measure of the net magnetic properties of an object or particle. A nucleus with an intrinsic spin will have an associated magnetic dipole moment so that it will interact with a magnetic field (as if it were a tiny bar magnet) or a vector quantity whose magnitude measures the torque exerted on a magnetic system when placed in a magnetic field. | p332 |
| **Magnetic resonance** | the absorption or emission of energy by atomic nuclei in an external magnetic field after the application of RF excitation pulses using frequencies which satisfy the conditions of the Larmor equation. | p332 |
| **Magnetic resonance angiography (MRA)** | MR image visualization of selected vascular structures, such as the Circle of Willis or the carotid arteries. | p332 |
| **Magnetic resonance spectroscopy (MRS)** | an MR technique wherein a sample is placed in a strong, very uniform, magnetic field, and stimulated with RF electromagnetic energy. If the field is uniform over the volume of the sample, "similar" nuclei will contribute a particular frequency component to the detected response signal irrespective of their individual positions in the sample. Since nuclei of different elements resonate at different frequencies, each element in the sample contributes a different frequency component. A chemical analysis can then be conducted by analyzing the MR response signal into its frequency components. | p332 |
| **Magnetic susceptibility** | the extent to which a material becomes magnetized when placed within a magnetic field. Differences in magnetic susceptibilities at tissue borders are a frequent cause of MRI artifacts. | p332 |
| **Magnetization vector (Mz)** | the integration of all the individual nuclear magnetic moments which have a positive magnetization value at equilibrium versus those in a random state. | p332 |
| **Maximum intensity projection (MIP)** | a processing method for MRA images. A MIP is a record of a maximum intensity ray (generated through a mathematical algorithm) as it passes through an angiographic volume. Each point in an MIP represents the highest intensity experienced in that location on any partition within the imaging volume. | p332 |
| **MR Imaging** | the use of magnetic resonance principles in the production of diagnostic views of the human body where the resulting image is based upon three basic tissue parameters (proton density, T1 relaxation time, T2 relaxation time) and flow characteristics. | p333 |
| **MRA** | see Magnetic Resonance Angiography. | p333 |
| **MRS** | see Magnetic Resonance Spectroscopy. | p333 |
| **Multiangle oblique** | the ability to display anatomical structures in a variety of planes from the data acquired in just one scan. | p333 |
| **Multiecho imaging** | imaging using a series of echoes acquired as a train following a single excitation pulse. In spin-echo imaging, each echo is formed by a 180 degrees pulse. Typically, a separate image is produced from each echo of the train. | p333 |
| **Multislice imaging** | an imaging technique in which the repetition period (TR) is utilized for acquiring additional slices in other layers or planes. | p333 |
| **Net magnetization vector** | a vector which represents the sum of all of the contributions of the magnetic moments within the magnetic field; the magnitude and direction of the magnetization resulting from this collection of atomic nuclei. | p333 |
| **Neutron** | an uncharged neutral particle located in the nucleus of most atoms which serves as a stabilizer. | p333 |
| **Nex** | number of excitations. See also Number of Excitations, Signal Averaging. | p333 |
| **NMR signal** | the electromagnetic signal in the radiofrequency range produced by the precession of the transverse magnetization of the spins. The rotation of the transverse magnetization induces a voltage in a receiving antenna (coil) which is amplified and demodulated by the receiver circuits. | p333 |
| **Noise** | an undesirable background interference or disturbance that affects image quality. | p333 |
| **NSA** | the number of signal averages performed during the scan. See also NEX and Signal Averaging. | p333 |
| **Nuclear magnetism** | The magnetic properties arising from the small magnetic dipole moments possessed by the atomic nuclei of some materials. This form of magnetism is much weaker than the more familiar form that originates from the magnetic dipole moments of the atomic electrons. | p333 |
| **Nuclear spin** | also known as inherent spin, this defines the intrinsic property of certain nuclei (those with odd numbers of protons and/or neutrons in their nucleus) to exhibit angular momentum and a magnetic moment. Nuclei that do not exhibit this characteristic will not produce an NMR signal. | p333 |
| **Nucleus** | the core or center part of an atom, which contains protons having a positive charge and neutrons having no electrical charge, except in the common isotope of hydrogen, where the nucleus is a single proton. | p333 |
| **Number of excitations** | an indicator of how many times each line of K-space data is acquired during the scan. | p333 |
| **Oblique** | a plane or section not perpendicular to the xyz coordinate system, such as long and short axis views of the heart. | p333 |
| **Orthogonal** | a plane or section perpendicular to the xyz coordinate system. | p333 |
| **Oscillation** | rhythmic periodic motion. | p333 |
| **Paramagnetic substance** | a substance with weak magnetic properties due to its unpaired electrons. Researchers are developing certain paramagnetic materials, such as gadolinium, as MRI invasive contrast media. | p333 |
| **Partial voluming** | a loss of resolution due to excessively large voxels, typically caused by slices that are too thick. | p333 |
| **Permanent magnet** | a magnet design that utilizes blocks of ferromagnetic materials (permanent magnets) to generate a magnetic field between the two poles of the magnet. There is no requirement for additional electrical power or cooling, and the iron-core structure of the magnet leads to a limited fringe field and no missile effect. Due to weight considerations, permanent magnets are usually limited to maximum field strengths of 0.3T. | p333 |
| **Phantom** | an artificial object of known dimensions and properties that is used to test or monitor an MRI systems homogeneity, imaging performance and orientation aspects. | p333 |
| **Phase** | an angular relationship describing the degree of synchronism between two sinusoidal waveforms of the same frequency. | p334 |
| **Phase coherence** | a term describing the degree to which precessing nuclear spins are synchronous. | p334 |
| **Phase contrast** | an MRA technique utilizing the change in the phase shifts of the flowing protons in the region of interest to create an image. | p334 |
| **Phase encoding** | the process of locating an MR signal by altering the phase of spins in one dimension with a pulsed magnetic field gradient along that dimension prior to the acquisition of the signal. As each signal component has experienced a different phase encoding gradient pulse, its exact spatial reconstruction can be specifically and precisely located by the Fourier transformation analysis. Spatial resolution is directly related to the number of phase encoding levels (gradients) used. | p334 |
| **Pixel** | acronym for a picture element, the smallest discrete two-dimensional part of a digital image display. | p334 |
| **Planar imaging** | a method of scanning in which the data is collected simultaneously from an entire layer. | p334 |
| **Precession** | comparatively slow gyration of the axis of a spinning body so as to trace out a cone. Caused by the application of a torque tending to change the direction of the rotation axis and continuously directed at right angles to the plane of the torque. The magnetic moment of a nucleus with spin will experience such a torque when inclined at an angle to the magnetic field, resulting in precession at the Larmor frequency. | p334 |
| **Presaturation (PRE-SAT)** | a specialized technique employing repeated RF excitation of structures adjacent to the ROI for the purpose of reducing or eliminating their phase effect artifacts. | p334 |
| **Proton** | a positively charged particle located in the nucleus of an atom. The number of protons in the nucleus governs the chemical properties of that element. | p334 |
| **Proton density** | the concentration of mobile hydrogen atoms within a sample of tissue. See also hydrogen Density. | p334 |
| **Proton density weighted image** | an image produced by controlling the selection of scan parameters to minimize the effects of T1 and T2, resulting in an image dependent primarily on the density of protons in the imaging volume. | p334 |
| **Pulse programmer** | the computer-controlled component of the MRI scanner that determines the timing of the pulse sequence parameters of the scan, such as echo time, pulse amplitude, phase and frequency. | p334 |
| **Pulse sequence** | a preselected set of defined RF and gradient pulses, usually repeated many times during a scan, wherein the time interval between pulses and the amplitude and shape of the gradient waveforms will control NMR signal reception and affect the characteristics of the MR images. | p334 |"""
            },
            {
                "title": "6. Q to S",
                "content": """### Glossary Q to S *(DMR Reference)*
| Term | Definition as printed | Page |
| :--- | :--- | :--- |
| **Qadrature excitation and detection** | The use of circularly polarized, rather than linearly polarized, radio frequency fields to excite an detect the NMR signal. It provides a means of reducing the required excitation power by 1/2 and increasing the signal-to-noise ration by 2. | p334 |
| **Quench** | an event which can only occur in superconducting magnets, it is caused by a loss of superconductivity; a rapid increase in the resistivity of the magnet, which generates heat that results in the rapid evaporation of the magnet coolant (liquid helium). This evaporated coolant is a hazard that requires emergency venting systems to protect patients and operators. A quench can cause total magnet failure. | p334 |
| **Radiofrequency** | an electromagnetic wave with a frequency that is in the same general range as that used for the transmission of radio and television signals. Abbreviated RF. The RF pulses used in MR are commonly in the 1-100 megahertz range, and their principle effect upon a body is potential tissue heating caused by absorption of the applied pulses of RF energy. | p334 |
| **Radiofrequency (RF) coil** | A coil designed to excite and/or detect NMR signals. These coils can usually be tuned to resonate at the Larmor frequency of the nucleus being studied. | p334 |
| **Readout gradient** | magnetic field gradient applied during the period when the receiver components are on. The application of this gradient, which is active during the period when the echo is being formed, results in the frequency encoding of the object being imaged. See also Frequency Encoding. | p334 |
| **Receiver** | the portion of the MRI equipment that detects and amplifies the RF signals picked up by the receiver coil. Includes a preamplifier, NMR signal amplifier, and demodulator. | p335 |
| **Receiver coil** | a coil, or antenna, positioned within the imaging volume and connected to the receiver circuitry that is used to detect the NMR signal. In certain applications, the same coil can be used for both transmission and reception. Receiver coils types include solenoidal, planar, volume, quadrature and phased array coils. | p335 |
| **Reconstruction** | the mathematical process by which the displayed image is produced from the raw K-space data obtained from the receiver circuitry, typically utilizing Fourier transformation and selective filtering. | p335 |
| **Region of interest (ROI)** | the area of anatomy being scanned that is of particular importance in the image. | p335 |
| **Relaxation time** | after excitation the spins will tend to return to their equilibrium distribution in which there is no transverse magnetization and the longitudinal magnetization is at its maximum value and oriented in the direction of the static magnetic field. After excitation the transverse magnetization decays toward zero with a characteristic time constant T2, and the longitudinal magnetization returns toward equilibrium with a characteristic time constant T1. | p335 |
| **Repetition time (TR)** | the amount of time that exists between successive pulse sequences applied to the same slice. It is delineated by initiating the first RF pulse of the sequence then repeating the same RF pulse at a time t. Variations in the value of TR have an important effect on the control of image contrast characteristics. Short values of TR (< 1000 ms) are common in images exhibiting T1 contrast, and long values of TR (> 1500 ms) are common in images exhibiting T2 contrast. TR is also a major factor in total scan time. See also TR. | p335 |
| **Rephasing** | the process of returning out-of-phase magnetic moments back into phase coherence. Caused either by rapidly reversing a magnetic gradient (Field Echo) or by applying a 180 degrees RF pulse (Spin Echo). In the spin-echo pulse sequence this action effectively cancels out the spurious T2-star information from the signal. | p335 |
| **Resistive magnet** | a common type of magnet that utilizes the principles of electromagnetism to generate the magnetic field. Typically large current values and significant cooling of the magnet coils is required. Resistive magnets fall into two general categories - iron-core and air-core. Iron-core electromagnets provide the advantages of a vertically-oriented magnetic field, and a limited fringe field with little, if-any, missile effects due to the closed iron-flux return path. Air-core electromagnets exhibit horizontally oriented fields, which have large fringe fields (unless magnetically shielded) and are prone to missile effects. Resistive magnets are typically limited to maximum field strengths of approximately 0.6T. | p335 |
| **Resonance** | a large amplitude vibration in a mechanical or electrical system caused by a relatively small periodic stimulus with a frequency at or close to a natural frequency of the system. The exchange of energy at a particular frequency between two systems. | p335 |
| **ROI** | see Region of Interest. | p335 |
| **Sagittal** | a plane, slice or section of the body cutting from front to back through the sagittal suture of the skull, and continued down through the body in the same direction, dividing it into two parts, then turning one half to view it from its cut surface. | p335 |
| **Sampling** | the conversion of analog signals to discreet digital values through a preselected measurement process. | p335 |
| **SAR** | see Specific Absorption Rate. | p335 |
| **Saturation recovery** | a little-used pulse sequence that generates a predominately proton density dependent signal, basically employing a 90 degrees RF excitation pulse, with a very long repetition time. This procedure allows the saturated spins to return to equilibrium before the next pulse is activated. | p335 |
| **Selective excitation** | controlling the frequency spectrum (bandwidth) of an RF excitation pulse while imposing a gradient magnetic field on spins so that only a desired region will have a suitable resonant frequency to be excited. | p335 |
| **SCAN TIME** | a description of the total time required to acquire all the data needed to produce the programmed image. See also Acquisition Time, Image (Data) Acquisition Time. | p336 |
| **Shim coils** | coils positioned near the main magnetic field that carry a relatively small current that is used to provide localized auxiliary magnetic fields in order to improve field homogeneity. See also Shimming | p336 |
| **Shimming** | the process of improving field homogeneity by compensating for imbalances in the main magnetic field of an MRI system. This can be accomplished through a combination of passive (mechanical) shimming (e.g., adding or removing steel from the magnets poles) and active shimming (the use of shim coils) to fine-tune the magnetic field. | p336 |
| **Signal averaging** | a signal-to-noise improvement method that is accomplished by taking the average of several FIDs made under similar conditions. This is also referred to as the number of excitations (NEX) or the number of acquisitions. The approximate amount of improvement in signal-to-noise (S/N) ratio is calculated as the square root of the number of excitations. | p336 |
| **Signal-to-noise ratio (S/N, SNR)** | The ratio between the amplitude of the received signal and background noise, which tends to obscure that signal. SNR, and hence image quality, can be improved by such factors as increasing the number of excitations, increasing the field of view, increasing slice thickness, etc. SNR also depends on the electrical properties of the patient being studied and the type of receiving coil used. | p336 |
| **SLICE** | the term describing the planar region or the image slice selection region. | p336 |
| **Slice encoding** | relates to the addition of phase encoding steps for 3D volumetric imaging. | p336 |
| **Slice selection** | exclusive excitation of spins in one slice performed by the coincident combination of a gradient magnetic field and a narrow bandwidth or slice selective RF pulse at a specific Larmor frequency. | p336 |
| **Slice thickness** | the thickness of an imaging slice. Since the slice profile is not sharply edged, the distance between the points at half the sensitivity of the maximum (full width at half maximum) is used to determine thickness. | p336 |
| **SMART** | the acronym for slice-specific, multi-angle, multiresolution, multithickness scanning. This function allows the operator to individually customize the thickness, field-of-view and position of each slice in a multi-angle study. | p336 |
| **SNR** | see Signal-To-Noise Ratio | p336 |
| **Spatial resolution** | the ability to define minute adjacent objects/points in an image, generally measured in line pairs per mm (lp/mm). | p336 |
| **Specific absorption rate** | an RF exposure concern that describes the potential for heating of the patient's tissue due to the application of the RF energy necessary to produce the NMR signal. The RF induced heat load can be directly related. | p336 |
| **SAR (Specific Absorption Rate)** | which is defined as the RF power absorbed per unit of mass of an object, and is measured in watts per kilogram (W/kg). | p336 |
| **SPIN** | the property exhibited by atomic nuclei that contain either an odd number of protons or neutrons, or both. | p336 |
| **Spin-echo (SE)** | reappearance of the NMR signal after the FID has apparently died away, as a result of the effective reversal (rephasing) of the dephasing spins by techniques such as specific RF pulse sequences or pairs of field gradient pulses, applied in time shorter than or on the order of T2. Proper selection of the TE time of the pulse sequence can help control the amount of T1-or T2-contrast present in the image. Also a pulse sequence type that usually employs a 90 degrees pulse, followed by one or more 180 degrees pulses. | p336 |
| **Spin-lattice relaxation time** | see T1 and Longitudinal Relaxation Time. | p336 |
| **Spins M** | another name for magnetization. | p336 |
| **Spin-spin relaxation time** | see T2 and Transverse Relaxation Time. | p336 |
| **Spin-warp imagining** | the pulse sequence used in the most common method of MRI imaging. It uses a sequence of gradient field pulses to encode position information into the NMR signal and applies Fourier transform mathematics to this signal to calculate the image intensity value for each pixel. | p336 |
| **Static magnetic field** | the field of the main magnet that is used to magnetize the spins and to drive their Larmor precession. | p336 |
| **Steady-state free precession** | the name for any field echo or gradient echo sequence in which a non-zero steady state develops for both transverse and longitudinal components of magnetization. If the RF pulses are close enough together, the MR signal will never completely decay, implying that the spins in the transverse (x-z) plane never completely dephase. | p337 |
| **STIR** | the acronym for Short T1 Inversion Recovery. A specialized application of the Inversion Recovery pulse sequence that sets the inversion time (TI) of the sequence at 0.69 times the T1 of fat, thereby suppressing the fat in the image. See also Fat Suppression. | p337 |
| **Superconductive magnet** | a magnet whose field is generated by current in wires made of a superconducting material such as niobium-titanium, that has no resistance when operated at temperatures near absolute zero (-273 C, -459 F). Such magnets must be cooled by, for example, liquid helium. Superconducting magnets typically exhibit field strengths of >0.5T and have a horizontal field orientation, which makes them prone to missile effects without significant magnetic shielding. See also Quenching. | p337 |
| **Surface coil** | a type of receiver coil which is placed directly on or over the region of interest for increased magnetic sensitivity. These coils are specifically designed for localized body regions, and provide improved signal-to-noise ratios by limiting the spatial extent of the excitation or reception. | p337 |"""
            },
            {
                "title": "7. T to Z and 2D FT",
                "content": """### Glossary T to Z *(DMR Reference)*
| Term | Definition as printed | Page |
| :--- | :--- | :--- |
| **T** | tesla | p337 |
| **T1** | spin-lattice longitudinal relaxation time. The characteristic time constant for spins to realign themselves with the external magnetic field after excitation. | p337 |
| **T1-Weighted** | an image created typically by using short TE and TR times whose contrast and brightness are predominately determined by T1 signals. | p337 |
| **T1-Relaxation** | see Longitudinal Relaxation Time. | p337 |
| **T2** | spin-spin or transverse relaxation time. The time constant for loss of phase coherence among spins oriented at an angle to the static magnetic field due to interactions between the spins. Results in a loss of transverse magnetization and the MRI signal. | p337 |
| **T2-star ("T-two-star")** | the time constant for loss of phase coherence among spins oriented at an angle to the static magnetic field due to a combination of magnetic field inhomogeneities and the spin-spin relaxation. Results in a rapid loss of transverse magnetization and the MRI signal T2-star < T2. | p337 |
| **T2-Weighted** | an image created typically by using longer TE and TR times whose contrast and brightness are predominately determined by T2 signals. | p337 |
| **TAU** | the interpulse times (time between the 90 degrees and 180 degrees pulse, and between the 180 degrees pulse and the echo) used in a spin-echo pulse sequence. | p337 |
| **TE (Echo Time)** | represents the time in milliseconds between the application of the 90 degrees pulse and the peak of the echo signal in spin echo and inversion recovery pulse sequences. | p337 |
| **Tesla (T)** | the preferred unit of magnetic flux density. One tesla is equal to 10,000 gauss. The Tesla unit value is defined as a field strength of 1 Weber per meter^2, where 1 Weber represents 1 x 10^8 (100,000,000) flux lines. | p337 |
| **Three dimensional imaging (3DFT)** | a specialized imaging technique that uses computer processing to combine individual slice acquisitions together to produce an image that represents length, width and height. | p337 |
| **TI (Inversion Time)** | the time between the initial (inverting) 180 degrees pulse and the 90 degrees pulse used in inversion recovery pulse sequences. | p337 |
| **Time of flight (TOF)** | and MRA technique relying solely on the flow of unsaturated blood into a magnetized presaturated slice. The difference between the unsaturated and presaturated spins creates a bright vascular image without the invasive use of contrast media. | p337 |
| **Tip Angle** | angle between the net magnetization vector before and after an RF excitation pulse. Small tip angles allow a decrease in TR, which is used to decrease scan time in Field Echo pulse sequences. See Flip Angle. | p337 |
| **Torque** | a force that produces or tends to produce rotation. | p337 |
| **TR (Repetition Time)** | the amount of time that exists between successive pulse sequences applied to the same slice. See also Repetition Time. | p337 |
| **Transaxial** | a plane perpendicular (rotated 90 degrees) to the long axis of the human body. See also Axial. | p338 |
| **Transceiver coil** | an MRI surface coil that acts as both transmitter and receiver. | p338 |
| **Transmitter** | the portion of the MR scanner that produces the RF current and delivers it to the transmitting coil (antenna). The RF signal produced by the transmitter is used to excite the protons in the imaging volume. Electronic device generating radio frequency works. | p338 |
| **Transverse magnetization** | component of the net magnetization vector at right angles to the main magnetic field. Precession of the transverse magnetization at the Larmor frequency is responsible for the detectable NMR signal. In the absence of externally applied RF energy, the transverse magnetization will decay to zero with a characteristic time constant of T2, or more strictly T2-star. | p338 |
| **Transverse relaxation time** | the time constant, T2, which determines the rate at which excited protons reach equilibrium, or go out of phase with each other. A measure of the time taken for spinning protons to lose phase coherence among the nuclei spinning perpendicular to the main field due to interaction between spins, resulting in a reduction in the transverse magnetization. The transverse magnetization value will drop from maximum to a value of about 37% of its original value in a time of T2. | p338 |
| **Tuning** | the process of adjusting the transmitter and receiver circuitry so that it provides optimal signal performance at the Larmor frequency. A properly tuned scanner will produce images with a higher signal-to-noise ratio, and therefore improved diagnostic versatility. | p338 |
| **Two-dimensional imaging (2DFT)** | the Fourier transformation process reconstructs the detected frequency and phase encoded image information (which are rotated 90 degrees from each other) into a usable image. | p338 |
| **Vector** | a quantity that has both magnitude and direction and that is commonly represented by an arrow. The length of the line segment represents the magnitude, and its orientation in space represents its direction. Vector quantities can be added to or subtracted from one another. | p338 |
| **Velocity** | speed in a particular direction. | p338 |
| **Velocity encoding (VENC)** | a specialized technique used fro encoding flow velocities. | p338 |
| **Viscosity** | a property of a fluid or semi-fluid that affects its mobility, and therefore its intensity in an image. | p338 |
| **Volumetric imaging** | a specialized technique where all the MR signals are collected from the entire tissue sample and imaged as a whole entity. Compare with slice select. | p338 |
| **Vortex flow** | area within a blood vessel where the blood is suddenly accelerated, then rapidly decelerated. This would be commonly seen in blood passing through a vascular stenosis (narrowing), and becomes a factor in MRA. | p338 |
| **Voxel** | volume element; the element of the three-dimensional space corresponding to a pixel, for a given slice thickness. | p338 |
| **2D FT** | A rectilinear trajectory through K-space. This popular acquisition scheme requires several (usually 128 to 256) excitations separated by a time TR, which is determined by the desired contrast, RF flip angle, and the T1 of the desired components of the image. | p338 |"""
            },
            {
                "title": "8. High-Yield Viva Pearls & Must-Draw",
                "content": """* **1 T = 10,000 G** (p331, p337).
* **T1 = 63% regrowth; T2 = 37% left** (p332, p338).
* **Aliasing: anatomy beyond the field of view wraps round** (p328).
* **Crosstalk: slices too close** (p329).
* **5 gauss line: controlled access** (p331).

**Must-draw:** the three body planes (axial, coronal, sagittal) and a cube of tissue showing slice, pixel and voxel. View the vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Paired Terms (DMR p328-338)",
                "headers": ["Pair", "First", "Second"],
                "rows": [
                    ["T1 and T2", "Spin-lattice, longitudinal; grows to 63%", "Spin-spin, transverse; falls to 37%"],
                    ["TR and TE", "Between successive pulse sequences on the same slice", "Between the 90 degree pulse and the peak of the echo"],
                    ["Tesla and gauss", "Preferred unit of flux density", "1 T = 10,000 G"],
                    ["Phase and frequency encoding", "Gradient applied before the signal is acquired", "Gradient applied while the signal is received"],
                    ["Pixel and voxel", "Two-dimensional picture element", "Three-dimensional volume element"]
                ]
            },
            {
                "title": "Planes (DMR p328, p329, p335)",
                "headers": ["Plane", "Direction of the cut"],
                "rows": [
                    ["Axial", "At right angles to the long axis of the body"],
                    ["Coronal", "Side to side, parallel to the coronal suture"],
                    ["Sagittal", "Front to back, through the sagittal suture"]
                ]
            }
        ],
        "must_draw": "Axial, coronal and sagittal planes through the head, and a slice divided into voxels with one pixel marked.",
        "viva_questions": [
            "Define aliasing. (Answer: Wrap around artifact; anatomy beyond the field of view appears at artifactual locations [p328].)",
            "What is B0? (Answer: The constant magnetic field of the large magnet [p328].)",
            "What is crosstalk? (Answer: Artifact from interference between adjacent slices [p329].)",
            "What is a cryogen? (Answer: A cooling agent, typically liquid helium or nitrogen [p329].)",
            "What is a Faraday shield? (Answer: A conductive screen that reduces interference with outside radio waves [p330].)",
            "Define field of view. (Answer: Size of the two or three dimensional spatial encoding area of the image [p330].)",
            "What is gating? (Answer: Timing acquisition to physiological motion to minimize motion artifacts [p331].)",
            "How many gauss make one tesla? (Answer: 10,000 [p331].)",
            "Gyromagnetic ratio of hydrogen? (Answer: 42.58 MHz/Tesla [p331].)",
            "What is K-space? (Answer: A data acquisition matrix containing raw image data before processing [p331].)",
            "What is MRA? (Answer: MR visualization of selected vessels such as the Circle of Willis or the carotid arteries [p332].)",
            "What is a phantom? (Answer: An artificial object used to test or monitor an MRI system [p333].)",
            "What is partial voluming? (Answer: Loss of resolution due to excessively large voxels [p333].)",
            "How is SNR improved? (Answer: More excitations, larger field of view, thicker slices [p336].)",
            "What is shimming? (Answer: Improving homogeneity of the main field, passively or actively [p336].)",
            "How does time of flight MRA work? (Answer: Unsaturated blood flows into a presaturated slice and looks bright [p337].)",
            "What fraction of transverse magnetization is left after one T2? (Answer: About 37 percent [p338].)"
        ]
    }
]
