# -*- coding: utf-8 -*-
"""Explorer presets, spotters and comparison pairs for Part B Radiology, DMR Reference Chapters 14 to 20 and 36. Merged at the end of interactive_data.py."""

PRESETS = {
    "rad_r14_ct_generations": {
        "title": "Generations of CT Scanners (DMR p286-288)",
        "types": [
            {"name": "First", "badge": "Rotate Translate", "hemodynamics": "Pencil Beam | 1-2 Detectors | 2.5 min", "summary": "Parallel beam 2 x 13 mm; slow, limited to parts such as the head."},
            {"name": "Second", "badge": "Rotate Translate", "hemodynamics": "Narrow Fan | 3-52 Detectors | 10 sec", "summary": "Fan of 3-10 degrees with a linear detector array."},
            {"name": "Third", "badge": "Rotate-Rotate", "hemodynamics": "Wide Fan | 256-1000 | 0.5 sec", "summary": "Tube and detector arc rotate together; ring artifacts; design of all current scanners."},
            {"name": "Fourth", "badge": "Rotate-Fixed", "hemodynamics": "Wide Fan | 600-4800 | 1 sec", "summary": "Stationary 360 degree detectors; scatter, streak artifacts, very high cost."},
            {"name": "Fifth", "badge": "Electron Beam", "hemodynamics": "1284 Detectors | 33 ms", "summary": "No moving parts; used for the heart."}
        ]
    },
    "rad_r14_three_dimensional_ct": {
        "title": "Three-dimensional CT Techniques (DMR p290-293)",
        "types": [
            {"name": "MPR and dental MPR", "badge": "Any Plane", "hemodynamics": "Interpolation", "summary": "Axial data reformatted into other planes; Dentascan is an example."},
            {"name": "Shaded surface display", "badge": "Threshold", "hemodynamics": "For Example 150 HU", "summary": "First voxel above threshold; density lost; for documentation."},
            {"name": "Maximum intensity projection", "badge": "Highest Density", "hemodynamics": "2D Projection", "summary": "Calcification and contrast clearly differentiated."},
            {"name": "Volume rendering", "badge": "All Voxels", "hemodynamics": "Opacity and Color", "summary": "Entire Hounsfield scale; perspective form gives virtual endoscopy."}
        ]
    },
}

SPOTTERS = [
    {
        "id": "spot_r14_ring_artifact",
        "title": "Concentric Rings on an Axial CT Image",
        "clue": "An axial CT image shows thin concentric rings around the center of the field, on every patient scanned that day.",
        "diagnosis": "Ring artifact of a third generation scanner: miscalibrated or faulty detector.",
        "viva_pearl": "Tube misalignment in a rotating system also gives concentric rings; in the translate/rotate system it gives streaks (DMR p276, p287)."
    },
    {
        "id": "spot_r14_parasite_lines",
        "title": "Horizontal White Streaks on a TMJ Tomogram",
        "clue": "A tomogram of the TMJ shows horizontal radiopaque streaks across the image.",
        "diagnosis": "Parasite lines of linear tomography.",
        "viva_pearl": "They are blurred objects lying outside the focal plane, parallel with the tube path; absent in spiral tomograms (DMR p272-273)."
    },
]

PAIRS = [
    {
        "id": "comp_r14_cbct_ct",
        "title": "CBCT versus CT (DMR p295-297)",
        "table": [
            ["CBCT", "Cone beam, 2D sensor; 80 kVp, 5 mA, 12-24 s", "0.1 mm slice; dose 3-20 percent of CT; lower contrast"],
            ["CT", "Fan beam; 150 kVp, 200 mA, 1 slice per second", "1-2 mm slice; higher contrast; more expensive"]
        ]
    },
    {
        "id": "comp_r14_ssd_mip",
        "title": "SSD versus MIP (DMR p291-292)",
        "table": [
            ["SSD", "First voxel above a threshold", "Density information lost; hardly suitable for diagnosis"],
            ["MIP", "Highest density voxel along the beam", "Calcification and contrast medium differentiated"]
        ]
    },
]


# ---------------------------------------------------------------- DMR Chapter 15
PRESETS.update({
    "rad_r15_mri_basic_sequences": {
        "title": "MR Pulse Sequences (DMR p315-320)",
        "types": [
            {"name": "Spin-echo", "badge": "90 + 180", "hemodynamics": "T2 Decay | Slow", "summary": "Field inhomogeneity cancelled; excellent quality; motion sensitive."},
            {"name": "Inversion-recovery", "badge": "180 + 90 + 180", "hemodynamics": "T1 Contrast", "summary": "STIR with inversion time 150 ms suppresses fat at 1.5 T."},
            {"name": "Gradient-echo", "badge": "No 180 Pulse", "hemodynamics": "T2-star Decay | Fast", "summary": "Shows calcium deposits and blood products."},
            {"name": "Fast spin-echo", "badge": "Echo Train", "hemodynamics": "Time Divided by ETL", "summary": "TR 4000 ms and longer; T2 and proton-weighted images."},
            {"name": "Echo-planar", "badge": "Up to 128 Echoes", "hemodynamics": "70 ms per Image", "summary": "Functional imaging; distortion, noise, low contrast."},
        ]
    },
    "rad_r15_mr_contrast_groups": {
        "title": "MR Contrast Media by Group (DMR p323-325)",
        "types": [
            {"name": "Extracellular", "badge": "Clinical Routine", "hemodynamics": "Gd-DTPA, Gd-DOTA", "summary": "Low-molecular; shows a defective capillary barrier."},
            {"name": "Blood-pool", "badge": "Intravascular", "hemodynamics": "SPIO, USPIO, Macromolecules", "summary": "Long retention in vessels."},
            {"name": "Hepatocyte", "badge": "Liver", "hemodynamics": "Mn-DPDP, Gd-BOPTA", "summary": "Normal hepatocytes only, not metastases."},
            {"name": "RES and lymph node", "badge": "Iron Oxide", "hemodynamics": "Ferumoxides, Ferumoxtran", "summary": "Normal tissue darkens; tumor does not."},
            {"name": "Tumor and antigen", "badge": "Animal Studies", "hemodynamics": "Porphyrins, Antibodies", "summary": "Not in clinical use in the book."},
            {"name": "Gases and fillers", "badge": "Compartments", "hemodynamics": "Helium-3, Xenon-129, Dilute Gd", "summary": "Lungs, joints and bowel."},
        ]
    },
})

SPOTTERS.extend([
    {"id": "spot_r15_t2_csf", "title": "Bright CSF on an MR Image", "clue": "An MR image of the head shows white CSF and a bright inflamed area, with dark muscle and compact bone.", "diagnosis": "T2-weighted image (long TR, long TE).", "viva_pearl": "On a T1-weighted image the CSF is black and fat is bright (DMR p310-311)."},
    {"id": "spot_r15_black_vessel", "title": "Black Vessels on Spin-echo MRI", "clue": "On a spin-echo image of the neck the large vessels appear as black round areas.", "diagnosis": "Outflow effect of normal flowing blood.", "viva_pearl": "Slow flow, a vessel within the slice or a thrombus gives a signal instead (DMR p316)."},
])

PAIRS.extend([
    {"id": "comp_r15_t1_t2", "title": "T1-weighted versus T2-weighted Images (DMR p309-311)", "table": [["T1-weighted", "Short TR, short TE; fat image", "CSF black; shows normal anatomy, TMJ"], ["T2-weighted", "Long TR, long TE; water image", "CSF white; shows inflammation and disease"]]},
    {"id": "comp_r15_positive_negative", "title": "Positive versus Negative MR Contrast Media (DMR p321-322)", "table": [["Positive", "Gadolinium; shortens T1", "Bright on T1-weighted images"], ["Negative", "SPIO; faster dephasing", "Dark on T2-weighted images"]]},
])


# ---------------------------------------------------------------- DMR Chapter 16
PRESETS.update({
    "rad_r16_diagnostic_ultrasound": {
        "title": "Ultrasound Scans (DMR p343-344)",
        "types": [
            {"name": "A-scan", "badge": "Amplitude", "hemodynamics": "Spikes | Depth", "summary": "Distances, cystic or solid, eye dimensions, root apex."},
            {"name": "Time position B-scan", "badge": "Brightness", "hemodynamics": "Motion", "summary": "Dynamic structures such as the cardiovascular system."},
            {"name": "Compound B-scan", "badge": "Brightness", "hemodynamics": "Two Dimensional", "summary": "Soft tissue swellings of salivary gland or thyroid."},
            {"name": "Continuous", "badge": "Two Transducers", "hemodynamics": "Frequency Change", "summary": "Heart sounds and patterns of blood flow."},
        ]
    },
})

SPOTTERS.extend([
    {"id": "spot_r16_salivary_scan", "title": "Cold Area on a Salivary Gland Scan", "clue": "A salivary scan 30 minutes after 99m technetium pertechnetate shows a sharply demarcated area of diminished uptake in one parotid.", "diagnosis": "Space occupying lesion of the parotid; in the book it proved to be a benign mixed tumor.", "viva_pearl": "The scan is a functional study and is done before sialography (DMR p341-342)."},
    {"id": "spot_r16_arthrogram", "title": "Contrast in Both TMJ Spaces", "clue": "After injecting only the lower joint space, contrast medium appears in the upper space as well.", "diagnosis": "Perforation of the disk or its attachment.", "viva_pearl": "There is no normal communication between the two spaces (DMR p345)."},
    {"id": "spot_r16_xeroradiograph", "title": "Lateral Skull Image with Sharp Outlined Edges", "clue": "A cephalometric image on paper shows bone and soft tissue together, with every border strongly outlined.", "diagnosis": "Xeroradiograph with edge enhancement.", "viva_pearl": "Wide latitude shows hard and soft tissue landmarks on one film (DMR p346-348)."},
])

PAIRS.extend([
    {"id": "comp_r16_contrast_media", "title": "Water Soluble versus Fat Soluble Sialographic Media (DMR p349-350)", "table": [["Water soluble", "Low viscosity, low pressure, less pain", "Rapid excretion; weaker opacity; Renografin"], ["Fat soluble", "Viscous, high pressure, painful", "Slow excretion; good opacity; foreign body reaction"]]},
    {"id": "comp_r16_scan_sialogram", "title": "Salivary Scan versus Sialogram (DMR p342)", "table": [["Salivary scan", "Functional; 99m Tc tracer", "Done first"], ["Sialogram", "Anatomic; contrast medium", "Done second"]]},
])


# ---------------------------------------------------------------- DMR Chapter 17
PRESETS.update({
    "rad_r17_detector_types": {
        "title": "Digital Detectors (DMR p355-358)",
        "types": [
            {"name": "CCD", "badge": "Silicon Wafer", "hemodynamics": "Bucket Brigade | 20-70 Microns", "summary": "Usually wired; fast; large sizes very expensive."},
            {"name": "CMOS", "badge": "Transistor per Pixel", "hemodynamics": "Frame Grabber", "summary": "Believed 25% more resolution; cheaper and more durable than the CCD."},
            {"name": "CID", "badge": "Like the CCD", "hemodynamics": "No Computer Needed", "summary": "Uses the docking platform of the intraoral camera."},
            {"name": "PSP", "badge": "Europium Phosphor", "hemodynamics": "Red Light | Photomultiplier", "summary": "Wireless; wide latitude; must be erased before use."},
            {"name": "Flat panel", "badge": "Large Matrix", "hemodynamics": "Under 100 Microns", "summary": "Indirect uses a screen and light; direct uses selenium."},
        ]
    },
})

SPOTTERS.extend([
    {"id": "spot_r17_ghost", "title": "Faint Second Image on a Phosphor Plate", "clue": "A periapical image from a phosphor plate shows a faint extra set of teeth behind the main image.", "diagnosis": "Ghost image: the plate was not erased after the previous exposure.", "viva_pearl": "Erase every PSP plate before use (DMR p358)."},
    {"id": "spot_r17_subtraction", "title": "Gray Image with One Light Patch", "clue": "A uniform gray image made from two standardized radiographs shows a light patch at the alveolar crest.", "diagnosis": "Digital subtraction radiograph showing gain of bone.", "viva_pearl": "Loss of bone would be dark (DMR p361)."},
])

PAIRS.extend([
    {"id": "comp_r17_ccd_psp", "title": "CCD versus PSP (DMR p355-358)", "table": [["CCD", "Silicon; cable; immediate image", "Rigid; narrow exposure range"], ["PSP", "Europium phosphor; wireless; scanned", "Flexible but must not be bent; wide latitude"]]},
    {"id": "comp_r17_analog_digital", "title": "Analog versus Digital Image (DMR p354)", "table": [["Analog", "Silver crystals, random", "Continuous density"], ["Digital", "Pixels, ordered", "Discrete numbers and grays"]]},
])


# ---------------------------------------------------------------- DMR Chapter 18
PRESETS.update({
    "rad_r18_quality_control_tests": {
        "title": "Quality Control Schedule (DMR p364-365)",
        "types": [
            {"name": "X-ray machine", "badge": "Yearly", "hemodynamics": "Seven Tests", "summary": "Output, focal spot, collimation, HVL, timer, mA and kV."},
            {"name": "Film", "badge": "Each New Box", "hemodynamics": "Fresh Film Test", "summary": "Clear with a slight blue tint is fresh; fogged is not."},
            {"name": "Cassettes and screens", "badge": "Periodically", "hemodynamics": "Closure | Leaks | Warping", "summary": "Film screen contact test on a regular basis."},
            {"name": "Darkroom", "badge": "Six Monthly", "hemodynamics": "Light Leak | Coin Test", "summary": "Coin outline means the safelight is too strong."},
            {"name": "Processing", "badge": "Daily", "hemodynamics": "Stepwedge | Clearing Test", "summary": "Replace solutions when densities differ by more than two steps."},
        ]
    },
})

SPOTTERS.extend([
    {"id": "spot_r18_coin", "title": "Pale Disk on a Developed Film", "clue": "A film developed without any X-ray exposure shows a pale round outline on a gray background after lying under the darkroom lamp.", "diagnosis": "Positive coin test: the safelight is too intense and not safe.", "viva_pearl": "Darkroom tests are done every six months (DMR p364-365)."},
    {"id": "spot_r18_blue_tint", "title": "Clear Film with a Slight Blue Tint", "clue": "An unexposed film from a new box is processed in fresh solutions and comes out clear with a slight blue tint.", "diagnosis": "Fresh film, properly stored and protected.", "viva_pearl": "A fogged film means expiry, poor storage or exposure to radiation (DMR p364)."},
])

PAIRS.extend([
    {"id": "comp_r18_barrier", "title": "Film Handling with and without Barrier Envelopes (DMR p368)", "table": [["With barrier", "Envelope opened in light with gloves", "Gloves off, then lights off"], ["Without barrier", "Packet opened in the dark with gloves", "Lights off, then gloves off"]]},
    {"id": "comp_r18_reference_stepwedge", "title": "Reference versus Stepwedge Radiograph (DMR p365)", "table": [["Reference", "A new film exposed daily", "Replace solutions if densities do not match"], ["Stepwedge", "20 films exposed on day 1, one processed daily", "Replace if more than two steps apart"]]},
])


# ---------------------------------------------------------------- DMR Chapter 19
PRESETS.update({
    "rad_r19_five_step_analysis": {
        "title": "Borders of Intraosseous Lesions (DMR p392-393)",
        "types": [
            {"name": "Punched out", "badge": "Well-defined", "hemodynamics": "Sharp | No Bone Reaction", "summary": "Multiple myeloma."},
            {"name": "Corticated", "badge": "Well-defined", "hemodynamics": "Thin Uniform Radiopaque Line", "summary": "Cysts."},
            {"name": "Sclerotic", "badge": "Well-defined", "hemodynamics": "Wide Radiopaque Border", "summary": "Periapical cemental dysplasia; width not necessarily uniform."},
            {"name": "Radiolucent rim", "badge": "Well-defined", "hemodynamics": "Soft Tissue Capsule", "summary": "Around radiopaque lesions such as odontomas and cementomas."},
            {"name": "Blending", "badge": "Ill-defined", "hemodynamics": "Gradual Transition", "summary": "Fibrous dysplasia and sclerosing osteitis."},
            {"name": "Invasive or permeative", "badge": "Ill-defined", "hemodynamics": "Rapid Growth", "summary": "Malignancy."},
        ]
    },
    "rad_r19_lesion_appearance_tables": {
        "title": "Radiopaque Lesions (Table 19.1, DMR p394)",
        "types": [
            {"name": "Abnormalities of teeth", "badge": "Group A", "hemodynamics": "Unerupted | Odontome | Root | Hypercementosis", "summary": "Unerupted and misplaced teeth, compound and complex odontomes, root remnants, hypercementosis."},
            {"name": "Conditions of bone", "badge": "Group B", "hemodynamics": "Developmental | Inflammatory | Tumor | Fibroosseous", "summary": "Tori, sclerosing osteitis, osteoma, osteosarcoma, fibrous dysplasia, Paget's disease, osteopetrosis."},
            {"name": "Soft tissue calcifications", "badge": "Group C", "hemodynamics": "Superimposed", "summary": "Salivary calculi, lymph nodes, tonsils, phleboliths, acne scars."},
            {"name": "Foreign bodies", "badge": "Group D", "hemodynamics": "Intrabony | Soft Tissue", "summary": "In bone, or within the soft tissues or overlying the skin."},
        ]
    },
})

SPOTTERS.extend([
    {"id": "spot_r19_incisive_foramen", "title": "Oval Radiolucency Between the Upper Central Incisors", "clue": "A small ovoid radiolucency lies between the roots of the maxillary central incisors, over the midline suture.", "diagnosis": "Incisive foramen, a normal landmark.", "viva_pearl": "It may be incorrectly identified as a cyst (DMR p375-376)."},
    {"id": "spot_r19_mental_foramen", "title": "Round Radiolucency at a Lower Premolar Apex", "clue": "A small round radiolucency lies in the apical region of a mandibular premolar.", "diagnosis": "Mental foramen.", "viva_pearl": "Frequently misdiagnosed as a periapical lesion because of its position (DMR p386)."},
    {"id": "spot_r19_coronoid", "title": "Triangle on a Maxillary Molar Film", "clue": "A triangular radiopacity overlies the maxillary tuberosity on an upper molar periapical film.", "diagnosis": "Coronoid process of the mandible.", "viva_pearl": "It is seen on the maxillary film, not on a mandibular one (DMR p388-389)."},
    {"id": "spot_r19_inverted_y", "title": "Upside Down Y Above the Canine", "clue": "Two radiopaque lines meet above the maxillary canine like an upside down Y.", "diagnosis": "Inverted Y: floor of the nasal fossa meeting the anterior border of the maxillary sinus.", "viva_pearl": "It marks the junction of sinus and nasal cavity (DMR p381)."},
])

PAIRS.extend([
    {"id": "comp_r19_oblique_ridges", "title": "External versus Internal Oblique Ridge (DMR p387)", "table": [["External", "Outer surface; upper band", "Ends at the third molar"], ["Internal", "Inner surface; lower band", "May continue as the mylohyoid ridge"]]},
    {"id": "comp_r19_interpretation_diagnosis", "title": "Interpretation versus Diagnosis (DMR p390)", "table": [["Interpretation", "Explains what is viewed", "From the radiograph"], ["Diagnosis", "Identifies the disease", "From history, examination, radiographs and tests"]]},
    {"id": "comp_r19_moth_soap", "title": "Moth Eaten versus Soap Bubble (DMR p395)", "table": [["Moth eaten", "Smaller, even size", "Carcinoma, lymphoma, chronic osteomyelitis"], ["Soap bubble", "Bigger, various sizes", "Ameloblastoma, giant cell tumor, hemangioma"]]},
])


# ---------------------------------------------------------------- DMR Chapter 20
PRESETS.update({
    "rad_r20_neck_anatomy": {
        "title": "Surgical Levels of Cervical Lymph Nodes (DMR p404)",
        "types": [
            {"name": "Level I", "badge": "Cluster", "hemodynamics": "Submental | Submandibular", "summary": "Submental and submandibular nodes."},
            {"name": "Level II", "badge": "Upper", "hemodynamics": "Upper 1/3 Jugular | Upper 1/2 Accessory", "summary": "Superior third of the internal jugular chain and superior half of the spinal accessory chain."},
            {"name": "Level III", "badge": "Middle", "hemodynamics": "Middle 1/3 Jugular", "summary": "Middle third of the internal jugular chain."},
            {"name": "Level IV", "badge": "Lower", "hemodynamics": "Lower 1/3 Jugular", "summary": "Inferior third of the internal jugular chain."},
            {"name": "Level V", "badge": "Posterior Triangle", "hemodynamics": "Lower 1/2 Accessory", "summary": "Inferior half of the spinal accessory chain."},
            {"name": "Level VI", "badge": "Anterior", "hemodynamics": "Anterior Cervical | External Jugular | Juxtacervical", "summary": "Includes the pretracheal or Delphian nodes."},
        ]
    },
    "rad_r20_mri_contrast_weighting": {
        "title": "MRI Weighting (Table 20.2, DMR p401)",
        "types": [
            {"name": "T1 weighted", "badge": "TR 250-700 | TE 10-25 ms", "hemodynamics": "Short TR | Short TE", "summary": "Fat bright, water dark."},
            {"name": "T2 weighted", "badge": "TR 2000+ | TE 60+ ms", "hemodynamics": "Long TR | Long TE", "summary": "Water bright, fat intermediate."},
            {"name": "Proton density", "badge": "TR 2000+ | TE 10-25 ms", "hemodynamics": "Long TR | Short TE", "summary": "High proton density areas are bright."},
        ]
    },
})

SPOTTERS.extend([
    {"id": "spot_r20_t2_brain", "title": "Axial MRI with White Ventricles", "clue": "An axial MRI of the head shows bright cerebrospinal fluid, and white matter darker than gray matter.", "diagnosis": "T2 weighted image.", "viva_pearl": "Fluid is bright because of its long T2 (DMR p402)."},
    {"id": "spot_r20_capping", "title": "Dark Fat Bowed Forward Beside the Pharynx", "clue": "On axial CT the lucent parapharyngeal band is narrowed and curved, convex anteriorly, by a mass behind the styloid process.", "diagnosis": "Capping deformity from a carotid space tumor, neurogenic or nodal.", "viva_pearl": "The surgeon must look behind the stylopharyngeal fascia (DMR p406)."},
    {"id": "spot_r20_niche", "title": "Notch on the Inner Side of the Lingual Cortex", "clue": "Consecutive cross-sectional images of the mandible show a small indentation on the inner aspect of the lingual cortex.", "diagnosis": "Cortical niche sign, marking the mandibular canal.", "viva_pearl": "It should not be confused with pathology (DMR p412)."},
])

PAIRS.extend([
    {"id": "comp_r20_t1_t2", "title": "T1 versus T2 Weighted Images (DMR p400-401)", "table": [["T1", "Short TR, short TE", "Fat bright, water dark"], ["T2", "Long TR, long TE", "Water bright, fat intermediate"]]},
    {"id": "comp_r20_parotid_submandibular", "title": "Parotid versus Submandibular Gland on CT (DMR p408-410)", "table": [["Parotid", "-10 to 10 HU, fibro-fatty", "Triangular"], ["Submandibular", "35-60 HU, like muscle", "L-shaped, divided by mylohyoid"]]},
    {"id": "comp_r20_level_width", "title": "Window Level versus Window Width (DMR p398-399)", "table": [["Level", "CT number of the central gray", "Decides which tissue is seen"], ["Width", "Range of CT numbers shown", "Wide window = less contrast"]]},
])


# ---------------------------------------------------------------- DMR Chapter 36
PRESETS.update({
    "rad_r36_bone_density": {
        "title": "Bone Quality Index of Lekholm and Zarb (DMR p933)",
        "types": [
            {"name": "Type 1", "badge": "All Compact", "hemodynamics": "Homogeneous compact bone", "summary": "Homogeneous compact bone."},
            {"name": "Type 2", "badge": "Thick Cortex", "hemodynamics": "Thick compact | Dense core", "summary": "Thick compact bone surrounds a core of dense trabecular bone."},
            {"name": "Type 3", "badge": "Thin Cortex", "hemodynamics": "Thin compact | Dense trabeculae", "summary": "Thin compact bone with dense trabecular bone of good strength."},
            {"name": "Type 4", "badge": "Poor Strength", "hemodynamics": "Very thin compact | Low density", "summary": "Very thin compact bone with low density trabecular bone of poor strength."},
        ]
    },
    "rad_r36_templates_guides": {
        "title": "Guides Used with CT (DMR p926-927)",
        "types": [
            {"name": "Circumferential lead strip", "badge": "Imaging Only", "hemodynamics": "Not surgical | Least specific", "summary": "Delineates the prosthesis over the site but does not guide the osteotomy."},
            {"name": "Vertical lead strip", "badge": "Imaging + Surgical", "hemodynamics": "Buccolingual latitude", "summary": "More confining than the circumferential strip; angulation may still be unacceptable."},
            {"name": "Gutta percha", "badge": "Imaging + Surgical", "hemodynamics": "Access hole guides the drill", "summary": "Maintains the prosthetic angulation unless the access hole is altered."},
            {"name": "Metal sleeve", "badge": "Highest Precision", "hemodynamics": "Rigid | Stainless steel sleeve", "summary": "The osteotomy has the same orientation as the hole in the cast."},
            {"name": "Set-up disks", "badge": "Spacing", "hemodynamics": "Even spacing | Edentulous areas", "summary": "Can be used instead of conventional diagnostic wax-ups."},
        ]
    },
    "rad_r36_objectives_phases": {
        "title": "Phases of Implant Imaging (DMR p898)",
        "types": [
            {"name": "Preprosthetic", "badge": "Phase 1", "hemodynamics": "Bone | Critical structures | Disease", "summary": "Quantity, quality and angulation of bone, critical structures and disease at the site."},
            {"name": "Surgical and interventional", "badge": "Phase 2", "hemodynamics": "Position | Orientation | Healing", "summary": "Evaluates the surgical sites, implant position, healing, abutment position and prosthesis fabrication."},
            {"name": "Post prosthetic", "badge": "Phase 3", "hemodynamics": "Fixation | Crestal bone", "summary": "Long-term maintenance of rigid fixation and crestal bone, as long as the implants remain."},
        ]
    },
})

SPOTTERS.extend([
    {"id": "spot_r36_failed_halo", "title": "Dark Line All Round an Implant", "clue": "A thin radiolucent area closely follows the entire outline of an endosseous implant.", "diagnosis": "Failure of the implant to integrate with the adjoining bone.", "viva_pearl": "A faint halo only near the mucosal border can be seen with an integrated implant (DMR p938-939)."},
    {"id": "spot_r36_ball_marker", "title": "Round Metal Shadow over an Edentulous Site", "clue": "A panoramic film shows round radiopaque balls over the edentulous areas.", "diagnosis": "5 mm ball bearings used to correct variable magnification at proposed implant sites.", "viva_pearl": "Panoramic magnification is about 10 percent vertically and 20 percent horizontally (DMR p905)."},
    {"id": "spot_r36_one_side_loss", "title": "Bone Lost on One Side of an Implant", "clue": "The alveolar bone has migrated apically along only one side of the implant.", "diagnosis": "Nonaxial loading resulting from improper angulation of the implant.", "viva_pearl": "Loss all round the coronal portion points to plaque, adverse loading or both (DMR p939)."},
    {"id": "spot_r36_sinus_dome", "title": "Dome Shadow in the Sinus with Intact Floor", "clue": "CT for implants shows a smooth dome in the maxillary sinus, air at its margins and an intact bony floor.", "diagnosis": "Retention cyst or polyp.", "viva_pearl": "Generally does not complicate implantation; a destroyed floor means a dental abscess that needs treatment first (DMR p920)."},
])

PAIRS.extend([
    {"id": "comp_r36_tomography_ct", "title": "Conventional Tomography versus Reformatted CT (DMR p907-911, p938)", "table": [["Tomography", "Single site, lower dose and cost", "No bone density"], ["Reformatted CT", "Multiple sites and arches", "Bone density, metal streaks, higher dose"]]},
    {"id": "comp_r36_success_failure", "title": "Integrated versus Failed Implant on CT (DMR p938-939)", "table": [["Integrated", "Intimate contact", "Faint halo only near the mucosal border"], ["Failed", "Loose in bone", "Halo along the entire length"]]},
    {"id": "comp_r36_bqi_mci", "title": "BQI versus MCI (DMR p933)", "table": [["BQI", "Lekholm and Zarb, types 1 to 4", "Cortical thickness and trabecular pattern"], ["MCI", "Klemetti et al, C1 to C3", "Lower border cortex on a panoramic film"]]},
])
