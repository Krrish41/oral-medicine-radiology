# -*- coding: utf-8 -*-
"""Interactive classification presets, spotters, comparison pairs and exam rubric for Oral Medicine and Radiology Pro."""

CLASSIFICATION_PRESETS = {
    "rad_r07_geometric_characteristics": {
        "title": "Five Types of Unsharpness (DMR p102-105)",
        "types": [
            {"name": "Geometric", "badge": "Focal Spot | OFD | Target Distance", "hemodynamics": "Ug = F x d / D", "summary": "Criss-crossing of rays at the object edge; small focal spot, small object film distance, large target object distance."},
            {"name": "Motion", "badge": "Patient | Tube | Film", "hemodynamics": "Short Exposure", "summary": "Any movement during exposure; reduced by shorter time and film holders."},
            {"name": "Film", "badge": "Grain | Double Emulsion | Thickness", "hemodynamics": "Faster = Coarser", "summary": "Bigger crystals and double coated films (parallax) reduce sharpness."},
            {"name": "Fog", "badge": "Scatter | Safe Light | Chemical", "hemodynamics": "Collimate, Filter, Grid", "summary": "Scatter, unsafe safe light (coin test) and chemical fog (restrainer)."},
            {"name": "Intensifying Screen", "badge": "Crystal Size | Contact | Mottle", "hemodynamics": "Fluorescence", "summary": "Poor film screen contact, screen mottle and quantum mottle."}
        ]
    },
    "rad_r09_film_classification_composition": {
        "title": "Film Speed Classes (DMR p127-128)",
        "types": [
            {"name": "Slow", "badge": "A | B | C", "hemodynamics": "Very Small Grain", "summary": "Better definition, more exposure; emulsion on one side; not used routinely."},
            {"name": "Fast", "badge": "D Ultra | E Ekta | F Ultra Ekta", "hemodynamics": "Larger Grain", "summary": "Emulsion both sides; only D and E used for intraoral radiography."},
            {"name": "Hyper Speed", "badge": "G", "hemodynamics": "800 Speed", "summary": "Can halve the patient exposure without blurring image quality."}
        ]
    },
    "rad_r09_grids_filtration_collimation": {
        "title": "Types of Grids (DMR p138-139)",
        "types": [
            {"name": "Linear", "badge": "Stationary", "hemodynamics": "Parallel Strips", "summary": "Primary cut off at the periphery; central beam parallel to the lines."},
            {"name": "Focused", "badge": "Stationary", "hemodynamics": "Angled Strips", "summary": "Interspaces point at the focal spot; prevents primary cut off."},
            {"name": "Pseudo-focused", "badge": "Stationary", "hemodynamics": "Height Reduced", "summary": "Strip height reduced from the centre, reducing grid ratio to the edge."},
            {"name": "Crossed", "badge": "Stationary", "hemodynamics": "Two Linear Grids", "summary": "Mutually at right angles; blocks even a small amount of scatter."},
            {"name": "Moving (Potter Bucky)", "badge": "Moving", "hemodynamics": "90 Degrees", "summary": "Moved sideways during exposure to blur the grid lines."}
        ]
    },
    "rad_r10_manual_processing_methods": {
        "title": "Methods of Film Processing (DMR p153)",
        "types": [
            {"name": "Time Temperature", "badge": "Manual", "hemodynamics": "68-70 F", "summary": "Standard development by Table 10.1; best for mass processing."},
            {"name": "Visual", "badge": "Manual", "hemodynamics": "Operator Discretion", "summary": "Inspected under the safe light; time consuming."},
            {"name": "Rapid", "badge": "Manual", "hemodynamics": "15 Seconds", "summary": "Higher hydroquinone, more alkaline; endodontics and emergencies."},
            {"name": "Automatic", "badge": "Machine", "hemodynamics": "4-7 Minutes", "summary": "Dunking or roller type; uniform, dry film, more grain."},
            {"name": "Monobath | Day Light | Digitized | Self Developing", "badge": "Other", "hemodynamics": "No Darkroom (Except CR)", "summary": "Combined solution; glove box with yellow film; CR and DR; sachet film."}
        ]
    },
    "rad_r01_discovery_and_pioneers": {
        "title": "Pioneers of Dental Radiology Explorer (DMR p18-28)",
        "types": [
            {"name": "W.C. Roentgen (1895)", "badge": "Discovery", "hemodynamics": "Crooke's Tube | Barium Platinocyanide", "summary": "Discovered X-rays; first radiograph of his wife's hand exposed 15 minutes; first Nobel Prize in Physics 1901."},
            {"name": "Otto Walkhoff (1896)", "badge": "First Dental Radiograph", "hemodynamics": "25 Minutes | Glass Plate in Rubber Dam", "summary": "Took the first dental radiograph within 14 days of the announcement; it was the first bite-wing image."},
            {"name": "C. Edmund Kells (1896)", "badge": "Father of Dental Radiology", "hemodynamics": "Live Patient | Right-Angle Technique", "summary": "First intraoral radiograph on a live person in the US; first advocate of paralleling; first to use radiographs in root canal therapy (1899)."},
            {"name": "W.H. Rollins (1896-1903)", "badge": "Father of Radiation Protection", "hemodynamics": "Collimator | Filtration | Three Precautions", "summary": "Guinea pig experiments (1901) proved X-rays themselves cause harm; leaded glasses, leaded housing, irradiate only area of interest."},
            {"name": "Price, Raper, McCormack, Fitzgerald", "badge": "Techniques", "hemodynamics": "Bisecting | Bite-wing | Paralleling | Long Cone", "summary": "Price 1904 bisecting angle; Raper first textbook and bite-wing; McCormack long distance paralleling 1920; Fitzgerald long cone 16-20 inch, 80-100 kVp."}
        ]
    },
    "rad_r01_equipment_evolution": {
        "title": "Evolution of the X-ray Tube (DMR p22-25)",
        "types": [
            {"name": "Gas Tube", "badge": "Incomplete Vacuum", "hemodynamics": "Residual Gas | 'Cranky' When Vacuum High", "summary": "Gas molecules supplied electrons; as vacuum rose no X-rays were produced; heated with an alcohol lamp."},
            {"name": "Regulator Tubes", "badge": "1896-1914", "hemodynamics": "Caustic Potash | Potassium Carbonate | Palladium", "summary": "Queen and Company accessory bulb (1896), Sayew (1897), asbestos (1914), osmosis regulator with palladium."},
            {"name": "Lilienfeld Tube (1911)", "badge": "Cold Cathode", "hemodynamics": "Field Current | Pointed Cathode", "summary": "Electrons extracted by high potential; Lilienfeld effect on a curved cathode; tube current limited."},
            {"name": "Coolidge Tube (1913)", "badge": "Hot Cathode", "hemodynamics": "Tungsten Filament | Copper-Backed Target", "summary": "Flexible quality and quantity, stability, smaller size, longer life, direct transformer operation."},
            {"name": "Victor CDX (1918-1919)", "badge": "Shockproof", "hemodynamics": "Oil Filled Grounded Housing", "summary": "Insulator, coolant and radiation shield in one; eliminated electrical and fire hazard."}
        ]
    },
    "rad_r02_electromagnetic_radiation_spectrum": {
        "title": "Classification of Ionizing Radiation (DMR p35)",
        "types": [
            {"name": "Electrons: Beta Particles", "badge": "Particulate", "hemodynamics": "From Nucleus of Radioactive Atoms", "summary": "Fast moving electrons emitted from the nucleus of radioactive atoms; differ from cathode rays in origin only."},
            {"name": "Electrons: Cathode Rays", "badge": "Particulate", "hemodynamics": "From the X-ray Tube", "summary": "Streams of high speed electrons that originate in an X-ray tube."},
            {"name": "Alpha Particles", "badge": "Particulate", "hemodynamics": "Two Protons + Neutrons", "summary": "Emitted from nuclei of heavy metals; no electrons."},
            {"name": "Protons and Neutrons", "badge": "Particulate", "hemodynamics": "Mass 1 | Charge +1 or 0", "summary": "Protons: accelerated hydrogen nuclei, mass 1, charge +1. Neutrons: mass 1, no charge."},
            {"name": "Electromagnetic Radiation", "badge": "No Mass", "hemodynamics": "Photons | 3 x 10^8 m/s", "summary": "Wave-like energy with oscillating electric and magnetic fields at right angles; arranged by energy in the electromagnetic spectrum."}
        ]
    },
    "rad_r03_interactions_with_matter": {
        "title": "Interactions of X-rays With Matter (DMR p46-48)",
        "types": [
            {"name": "Coherent (Elastic) Scattering", "badge": "No Energy Loss", "hemodynamics": "Low Energy Photons | Negligible Fog", "summary": "Bound electrons vibrate and re-emit a photon of the same energy at an angle; used in X-ray crystallography."},
            {"name": "Photoelectric Effect", "badge": "Total Absorption", "hemodynamics": "Inner Electron | ~30% of Dental Absorption", "summary": "Photon ceases; photoelectron ejected (KE = photon energy - binding energy); characteristic radiation; no scatter but higher patient dose."},
            {"name": "Compton (Inelastic) Scattering", "badge": "Partial Loss", "hemodynamics": "Outer Electron | Longer Wavelength", "summary": "Photon loses part of its energy to a recoil electron and scatters; escaping photons are the clinical scatter."},
            {"name": "Pair Production", "badge": "1.02 MeV or More", "hemodynamics": "Positron + Electron | Annihilation", "summary": "Photon near a nucleus becomes a positive and a negative electron; the positron annihilates producing annihilation radiation."}
        ]
    },
    "rad_r04_machine_tubehead_filtration": {
        "title": "Tube Head Components (DMR p52-55)",
        "types": [
            {"name": "Metal Housing and Insulating Oil", "badge": "Protect and Cool", "hemodynamics": "Grounds High Voltage | Absorbs Heat", "summary": "Oil insulates and cools; metal bellows allow expansion and trip a micro switch when the oil is too hot."},
            {"name": "Tube Head Seal", "badge": "Exit and Filter", "hemodynamics": "Aluminium or Leaded Glass", "summary": "Permits exit of X-rays, seals in the oil and filters the beam."},
            {"name": "Aluminium Disks", "badge": "Filtration", "hemodynamics": "0.5 mm Sheets | 1.5 or 2.5 mm Total", "summary": "Remove long wavelength X-rays; inherent 0.5-1 mm Al plus added filtration."},
            {"name": "Lead Collimator", "badge": "Collimation", "hemodynamics": "Fixed or Adjustable | Round or Rectangular", "summary": "Rectangular restricts the beam to slightly larger than a size 2 film; circular gives a 2.75 inch beam."},
            {"name": "Position Indicating Device", "badge": "Aim and Shape", "hemodynamics": "Conical | Round | Rectangular; 8 or 16 inch", "summary": "Lead lined long rectangular PID is most effective; conical plastic cone produces scatter."}
        ]
    },
    "rad_r05_somatic_genetic_radiosensitivity": {
        "title": "Casarett's Classification of Radiosensitivity (DMR p66)",
        "types": [
            {"name": "Vegetative Intermitotic", "badge": "Most Radiosensitive", "hemodynamics": "Divide Regularly | No Differentiation", "summary": "Early precursor stem cells of spermatogenic and erythroblastic series; basal cells of the oral mucous membrane."},
            {"name": "Differentiating Intermitotic", "badge": "Less Sensitive", "hemodynamics": "Divide Less Often | Some Differentiation", "summary": "Inner enamel epithelium of developing teeth; intermediate haematopoietic cells; spermatocytes and oocytes."},
            {"name": "Multipotential Connective Tissue", "badge": "Intermediate", "hemodynamics": "Divide Regularly | Limited Differentiation", "summary": "Vascular endothelial cells, fibroblasts, mesenchymal cells."},
            {"name": "Reverting Postmitotic", "badge": "Radioresistant", "hemodynamics": "Divide Infrequently | Long Life Span", "summary": "Acinar and ductal cells of salivary glands and pancreas; parenchyma of liver, kidney, thyroid."},
            {"name": "Fixed Postmitotic", "badge": "Most Radioresistant", "hemodynamics": "Never Divide", "summary": "Neurons, striated muscle, differentiated surface squamous cells of oral mucosa."}
        ]
    },
    "rad_r05_radiotherapy": {
        "title": "Tumours in Relation to Radiotherapy (DMR p71-72)",
        "types": [
            {"name": "Radiotherapy the Treatment of Choice", "badge": "Group 1", "hemodynamics": "Accessible Sites | Sensitive | Reticuloses", "summary": "Carcinoma of mouth, tongue, lip, skin, antrum, ethmoid, middle ear, intrinsic larynx; lymphosarcoma, reticulosarcoma, medulloblastoma; Hodgkin's disease and chronic leukaemias."},
            {"name": "Radiotherapy and Surgery Both of Value", "badge": "Group 2", "hemodynamics": "Predominantly Surgical | Alternatives", "summary": "Nodal secondaries, mixed tumour of parotid, brain tumours; uterus, vulva, penis, trunk skin."},
            {"name": "Indicated but of Limited Value", "badge": "Group 3", "hemodynamics": "Limited Cure", "summary": "Extrinsic larynx, pharynx, thyroid tumours, malignant salivary gland tumours."},
            {"name": "Usually Contraindicated", "badge": "Group 4", "hemodynamics": "Resistant | Not of Value", "summary": "Osteogenic sarcoma, fibrosarcoma, other resistant sarcomas, melanoma; gut, prostate, hypernephroma, liver or lung secondaries."}
        ]
    },
    "rad_r06_alara_dosimetry_units_limits": {
        "title": "Radiation Quantities and Units (DMR p77-80)",
        "types": [
            {"name": "Exposure", "badge": "Air Kerma / Roentgen", "hemodynamics": "Capacity to Ionize Air", "summary": "Kerma (Gy, 1 J/kg) replaced the roentgen, which is measured in air and unsuitable for tissues."},
            {"name": "Absorbed Dose", "badge": "Gray / Rad", "hemodynamics": "1 Gy = 100 rad", "summary": "Energy absorbed per unit mass; rad = 100 ergs per gram; gray introduced in 1975."},
            {"name": "Equivalent Dose", "badge": "Sievert / Rem", "hemodynamics": "HT = sum WR x DT", "summary": "Weights absorbed dose by radiation type: photons 1, 5 keV neutrons and high energy protons 5, alpha 20."},
            {"name": "Effective Dose", "badge": "Sievert", "hemodynamics": "E = sum HT x WT", "summary": "Estimates risk in humans by weighting each organ."},
            {"name": "Radioactivity", "badge": "Becquerel / Curie", "hemodynamics": "1 Ci = 3.7 x 10^10 Bq", "summary": "Decay rate; one becquerel is one disintegration per second."}
        ]
    },
    "rad_r06_monitoring_dosimeters": {
        "title": "Radiation Monitoring Devices (DMR p88-96)",
        "types": [
            {"name": "Electrical", "badge": "Ionization", "hemodynamics": "Ion Chamber | Thimble | Proportional | Geiger", "summary": "Ionization chambers are the most accurate with direct readout but no permanent record."},
            {"name": "Chemical", "badge": "Film | Chemical Dosimeter", "hemodynamics": "Film Badge: 6 Windows", "summary": "Film badge gives a permanent record; accuracy only 10 to 50 percent."},
            {"name": "Light", "badge": "Scintillation | Gerenkov", "hemodynamics": "Photomultiplier", "summary": "Phosphor light proportional to X-rays, amplified to impulses."},
            {"name": "Thermoluminescence", "badge": "TLD", "hemodynamics": "CaSO4 / LiF | 200-300 degrees C", "summary": "Trapped electrons released by heating emit light proportional to dose; tissue equivalent, reusable, readout destructive."},
            {"name": "Heat", "badge": "Calorimeter", "hemodynamics": "-", "summary": "Listed as the fifth class of monitoring device."}
        ]
    },
    "rad_r03_luminescence_chemical_biological_uses": {
        "title": "Luminescent Materials (DMR p48-49)",
        "types": [
            {"name": "Phosphorescent", "badge": "After Glow", "hemodynamics": "Light Continues After Exposure", "summary": "Used in advertisement hoardings and lighting."},
            {"name": "Fluorescent", "badge": "Instantaneous", "hemodynamics": "Intensifying Screens | Photofluorography", "summary": "Light emission quickly completed after irradiation; band theory: trapped electrons fill holes in the filled band."},
            {"name": "Thermoluminescent", "badge": "Heated", "hemodynamics": "TLD Badges | Dosimetry", "summary": "Emit visible light only if heated to a few 100 degrees centigrade."}
        ]
    },
    "rad_r11_occlusal_radiography": {
        "title": "Classification of Occlusal Views (DMR p209)",
        "types": [
            {"name": "Maxillary Cross-sectional", "badge": "+65 Degrees", "hemodynamics": "Bridge of the Nose", "summary": "Palate, nasolacrimal canals, antra, teeth second molar to second molar."},
            {"name": "Maxillary Topographic", "badge": "Anterior +45 | Lateral +60", "hemodynamics": "Tip of Nose | 2 cm Below Lateral Canthus", "summary": "Anterior: canine to canine and nasal floor. Lateral: lateral incisor to third molar, tuberosity."},
            {"name": "Mandibular Cross-sectional", "badge": "90 Degrees to Film", "hemodynamics": "3 cm Below the Chin", "summary": "Floor of the mouth, buccal and lingual plates, second molar to second molar."},
            {"name": "Mandibular Topographic", "badge": "Anterior -55 | Lateral Perpendicular", "hemodynamics": "Tip of Chin | 3 cm Posterior and Lateral", "summary": "Anterior: canine to canine and inferior border. Lateral: half the floor of the mouth and mandible."},
            {"name": "Pediatric", "badge": "Maxillary and Mandibular", "hemodynamics": "-", "summary": "Listed as the third class in both jaws."}
        ]
    },
    "rad_r11_localization_techniques": {
        "title": "Intraoral Localization Methods (DMR p219-222)",
        "types": [
            {"name": "Buccal Object Rule", "badge": "Clark's Rule | Tube Shift", "hemodynamics": "SLOB", "summary": "Same side lingual, opposite side buccal; horizontal shift for root canals, vertical shift for the mandibular canal."},
            {"name": "Right Angle Technique", "badge": "Periapical + Occlusal", "hemodynamics": "Three Dimensions", "summary": "Periapical gives superior-inferior and anteroposterior; occlusal gives buccolingual and anteroposterior."},
            {"name": "Stereoscopy", "badge": "Two Films", "hemodynamics": "Tube Shift 10% of FFD", "summary": "Twice the dose; viewed in a stereoscope; bony pockets, TMJ, third molar and canal, implants."}
        ]
    },
    "rad_r12_extraoral_principles": {
        "title": "Most Commonly Used Extraoral Views (DMR p226)",
        "types": [
            {"name": "Paranasal Sinuses", "badge": "Granger | Caldwell", "hemodynamics": "Posteroanterior", "summary": "Occipitofrontal projections; taken erect to show fluid."},
            {"name": "Maxillary Sinuses", "badge": "0 and 30 Degree OM | Bregma Menton | Water's", "hemodynamics": "Baseline 45 or 37 Degrees", "summary": "Middle third fractures, antral walls, orbits, zygomatic arches."},
            {"name": "Mandible", "badge": "PA | Rotated PA | Lateral Oblique", "hemodynamics": "Ramus, Body, Parotid", "summary": "Fractures, expansion of lesions, impacted teeth, parotid stones."},
            {"name": "Base of Skull and Zygomatic Arch", "badge": "SMV | Jug Handle", "hemodynamics": "Vertex Touches", "summary": "Axial view of the cranial base; symmetrical axial view of the arches."},
            {"name": "TMJ", "badge": "Transcranial | Transpharyngeal | Transorbital | Reverse Towne's", "hemodynamics": "Lateral | Medial | Anterior | Posterior", "summary": "Each view shows one aspect of the condyle; tomography shows all."},
            {"name": "Skull", "badge": "Lateral Ceph | True Lateral | PA Ceph | PA Skull | Towne's", "hemodynamics": "Ceph 60 Inches", "summary": "Growth and records, vault fractures, sella, occiput."}
        ]
    },
    "rad_r12_skull_base_tmj_projections": {
        "title": "Transcranial Points of Entry (DMR p241-242)",
        "types": [
            {"name": "Lindblom (Post Auricular)", "badge": "1/2 inch Behind, 2 inch Above", "hemodynamics": "+20 to +25 Caudally", "summary": "Ray from posteriorly along the long axis of the condyle."},
            {"name": "Grewcock", "badge": "2 inch Above", "hemodynamics": "+20 to +25 Caudally", "summary": "Entry 2 inch above the external auditory meatus."},
            {"name": "Gill", "badge": "1/2 inch Anterior, 2 inch Above", "hemodynamics": "+20 to +25 Caudally", "summary": "Entry in front of and above the meatus; exit through the TMJ of interest."}
        ]
    },
    "rad_r13_panoramic_principles": {
        "title": "Rotation Centers in Panoramic Machines (DMR p253-254)",
        "types": [
            {"name": "Stationary", "badge": "Split Image", "hemodynamics": "Patient Moved", "summary": "Center at one side projecting the other side, shifted symmetrically by moving the patient."},
            {"name": "Single Center", "badge": "Rotagraph", "hemodynamics": "Paatero", "summary": "Curved surface tomography related to circular tomography."},
            {"name": "Two Centers", "badge": "Panorex", "hemodynamics": "Double Rotation", "summary": "Center somewhat anterior to the third molar of the opposite side."},
            {"name": "Three Centers", "badge": "Orthopantomograph | Panoram | Panora", "hemodynamics": "Condyle to Condyle", "summary": "Two centers postero-medial to third molars, one behind the incisors; uninterrupted image."},
            {"name": "Moving Center", "badge": "Ellipso-pantomography", "hemodynamics": "Elliptical Path", "summary": "Continuously moving center so the image layer conforms to the arch."}
        ]
    },
    "rad_r13_panoramic_landmarks": {
        "title": "Panoramic Shadows (DMR p264-265)",
        "types": [
            {"name": "Real - Hard Tissue", "badge": "Teeth | Jaws | Palate", "hemodynamics": "In or Near the Trough", "summary": "Teeth, mandible, maxilla and antra, hard palate, zygomatic arches, styloid, hyoid, nasal septum, orbital rim, skull base."},
            {"name": "Real - Soft Tissue", "badge": "Ear Lobe | Soft Palate | Tongue", "hemodynamics": "Radiopaque", "summary": "Ear lobes, nasal cartilages, soft palate, dorsum of tongue, lips and cheeks, nasolabial folds."},
            {"name": "Real - Air", "badge": "Oral Opening | Oropharynx", "hemodynamics": "Radiolucent", "summary": "Palatoglossal, nasopharyngeal and glossopharyngeal air spaces."},
            {"name": "Ghost", "badge": "Artifactual", "hemodynamics": "Higher (8 Degree Beam)", "summary": "Cervical vertebrae, contralateral body, angle and ramus, palate."}
        ]
    },
}

SPOTTER_HOTSPOTS = [
    {
        "id": "spot_r08_herring_bone",
        "title": "Light Foggy Film With a Diamond Tyre Track Pattern",
        "clue": "A periapical film that is light and foggy with a repeating embossed pattern superimposed over the teeth.",
        "diagnosis": "Film placed in the mouth reversed - lead foil towards the cone (herring bone or tyre track effect).",
        "viva_pearl": "Always place the pebbled or front side towards the cone; a black apical dot means the raised dot was placed towards the apex (DMR p113)."
    },
    {
        "id": "spot_r08_adumbration",
        "title": "Radiolucency at the Necks of Teeth on One Film",
        "clue": "A thin radiolucent band at the cervical region of several teeth, buccal and lingual segments appearing separated; repeat film with a different horizontal angle shows nothing.",
        "diagnosis": "Adumbration (cervical burn out), not cervical or root caries.",
        "viva_pearl": "Off horizontal angle; repeat with correct angulation and examine clinically (DMR p115)."
    },
    {
        "id": "spot_r08_naked_tree",
        "title": "Black Branching Tree-Like Lines on a Film",
        "clue": "Fine black branching lines on the emulsion in winter after the film was pulled quickly from its packet.",
        "diagnosis": "Static electricity discharge (naked tree or lightning marks).",
        "viva_pearl": "Humidify the darkroom to 50-75 percent, remove film gently, coat screens with antistatic solution (DMR p121)."
    },
    {
        "id": "spot_r10_penny_test",
        "title": "Coin Outline on a Developed Test Film",
        "clue": "A test film left unwrapped with a coin on it for about 5 minutes under the safe light shows the outline of the coin after development.",
        "diagnosis": "Positive coin (penny) test - the safe light conditions fog the film.",
        "viva_pearl": "Check the filter (Moralite not for screen films; Wratten 6B), bulb 7 1/2-15 W and distance 4 feet (DMR p151-152)."
    },
    {
        "id": "spot_r01_benoist",
        "title": "Silver Disk Ringed by an Aluminium Step Wedge",
        "clue": "A device with a central silver disk and a circular aluminium wedge 1 to 12 mm thick, radiographed to judge a tube.",
        "diagnosis": "Benoist radiochromatometer (penetrometer).",
        "viva_pearl": "First penetrometer; measured only the maximum penetrating power of the beam (DMR p23)."
    },
    {
        "id": "spot_r01_coolidge",
        "title": "Tube With a Heated Tungsten Coil",
        "clue": "High vacuum tube whose electrons come from a heated tungsten coil and whose target is tungsten backed by copper.",
        "diagnosis": "Coolidge hot cathode tube (1913).",
        "viva_pearl": "Ushered in the golden age of radiology (DMR p24)."
    },
    {
        "id": "spot_r04_line_focus",
        "title": "Target Tilted at 20 Degrees",
        "clue": "A tungsten target angled so that a 1 x 3 mm focal area appears as 1 x 1 mm when seen from the film.",
        "diagnosis": "Line focus principle (angle of truncation 20 degrees).",
        "viva_pearl": "Reducing the angle further is limited by the heel effect (DMR p57-58)."
    },
    {
        "id": "spot_r04_conical_pid",
        "title": "Closed Pointed Plastic Cone on the Tube Head",
        "clue": "An old style position indicating device through whose plastic tip the beam passes.",
        "diagnosis": "Conical PID - produces scattered radiation.",
        "viva_pearl": "Replaced by lead lined round or rectangular PIDs; long rectangular is best (DMR p55)."
    },
    {
        "id": "spot_r05_cervical_radiation_caries",
        "title": "Ring of Cervical Decay After Head and Neck Radiotherapy",
        "clue": "Rampant lesions in cementum and dentin at the cervical areas spreading round the tooth in a patient with xerostomia after radiotherapy.",
        "diagnosis": "Radiation caries, cervical type.",
        "viva_pearl": "Progresses round the circumference and may amputate the crown (DMR p69)."
    },
    {
        "id": "spot_r05_orn",
        "title": "Non-healing Irradiated Mandible Without Periosteal Reaction",
        "clue": "Exposed necrotic bone after an extraction in a mandible irradiated for oral cancer; radiograph shows no periosteal reaction.",
        "diagnosis": "Osteoradionecrosis.",
        "viva_pearl": "Mandible more than maxilla because of its single blood supply (DMR p69)."
    },
    {
        "id": "spot_r06_film_badge",
        "title": "Clip-on Holder With Six Filter Windows Over a Dental Film",
        "clue": "Open, aluminium, cadmium, cuprous, cupric and lead windows over a film packet, read by a densitometer.",
        "diagnosis": "Film badge (personal monitoring device).",
        "viva_pearl": "Permanent record but only 10 to 50 percent accurate; changed every 2 or 4 weeks (DMR p94)."
    },
    {
        "id": "spot_r06_thyroid_collar",
        "title": "Lead Collar Around the Neck for a Child's Cephalogram",
        "clue": "Leaded shield of 0.2 mm lead placed round the neck before a cephalometric exposure in a child.",
        "diagnosis": "Thyroid collar (leaded thyroid shield).",
        "viva_pearl": "Recommended because the young thyroid is more sensitive and lies in the primary beam in cephalometry (DMR p67, p86)."
    },
    {
        "id": "spot_r11_xcp",
        "title": "Bite Block, Indicator Rod and Aiming Ring",
        "clue": "A plastic bite block holding a film, a metal indicator rod and a ring that the long cone is lined up with.",
        "diagnosis": "Rinn XCP film holder (extension, cone, paralleling) for the paralleling technique.",
        "viva_pearl": "Aligning the cone with the locator ring automatically sets vertical and horizontal angles (DMR p163, p165)."
    },
    {
        "id": "spot_r11_short_film",
        "title": "Periapical Image Shorter Than the Tooth",
        "clue": "Bisecting angle film in which the teeth appear stubby and the apices are crowded towards the crowns.",
        "diagnosis": "Foreshortening from excessive vertical angulation.",
        "viva_pearl": "Too steep foreshortens, too flat elongates; aim perpendicular to the imaginary bisector (DMR p181)."
    },
    {
        "id": "spot_r11_bite_tab",
        "title": "Paper Loop Stuck to a Periapical Film",
        "clue": "A heavy paper board loop with adhesive attached to the white (tube) side of a film, bitten by the patient.",
        "diagnosis": "Bite wing tab (bite loop).",
        "viva_pearl": "Cheap, disposable, good in children, but angulations are operator dependent and not reproducible (DMR p204, p208)."
    },
    {
        "id": "spot_r12_waters",
        "title": "Chin on the Cassette, Nose Just Off It",
        "clue": "PA projection with the head extended so only the chin touches, canthomeatal line about 37 degrees and the petrous shadows just below the antral floors.",
        "diagnosis": "PA Water's (occipitomental) view of the maxillary sinuses.",
        "viva_pearl": "Open the mouth to project the sphenoid sinus onto the palate (DMR p232)."
    },
    {
        "id": "spot_r12_cephalostat",
        "title": "Ear Rods, Nasion Rest and a Five Foot Distance",
        "clue": "Head held by rods in both ears and a nasion positioner, cassette parallel to the midsagittal plane, source 60 inches away.",
        "diagnosis": "Cephalostat for a lateral cephalogram.",
        "viva_pearl": "Central ray through the porion; 84 kVp, 13 mAs, 1.6 s (DMR p245)."
    },
    {
        "id": "spot_r13_ghost_earring",
        "title": "Large Blurred Ring High on the Opposite Side of an OPG",
        "clue": "A patient wore hoop earrings; a second, larger, horizontally smeared ring appears higher on the other side of the film.",
        "diagnosis": "Ghost image of the earring.",
        "viva_pearl": "Ghosts are on the opposite side, larger, higher and reversed; the 8 degree upward beam places them higher (DMR p256, p265)."
    },
    {
        "id": "spot_r13_reverse_smile",
        "title": "Flat Occlusal Plane With Palate Over the Upper Roots",
        "clue": "OPG with a flattened 'reverse smile line', blurred magnified maxillary incisors and an hour glass loss of density in the middle.",
        "diagnosis": "Chin tipped up (Frankfort plane positioned upward).",
        "viva_pearl": "Chin down gives the opposite - an exaggerated smile line with the hyoid over the mandible (DMR p258-259)."
    },
]

COMPARISON_PAIRS = [
    {
        "id": "comp_r07_short_long_scale",
        "title": "Short Scale versus Long Scale Contrast (DMR p101)",
        "table": [
            ["Short scale", "Low kVp (40 kVp; 65-70 kVp)", "Black and white areas; high contrast"],
            ["Long scale", "High kVp (100 kVp; above 90 kVp)", "Many shades of gray; low contrast"]
        ]
    },
    {
        "id": "comp_r07_foreshortening_elongation",
        "title": "Foreshortening versus Elongation (DMR p106)",
        "table": [
            ["Foreshortening", "Ray perpendicular to film, object not parallel; vertical angle too steep", "Short image"],
            ["Elongation", "Ray perpendicular to object, not to film; vertical angle too flat", "Long image"]
        ]
    },
    {
        "id": "comp_r09_calcium_rare_earth",
        "title": "Calcium Tungstate versus Rare Earth Screens (DMR p136)",
        "table": [
            ["Calcium tungstate", "Blue light; X-Omatic Regular; blue sensitive film", "Baseline efficiency"],
            ["Rare earth", "Green light; Lanex Regular and Medium; green sensitive film", "Four times more efficient"]
        ]
    },
    {
        "id": "comp_r10_hydroquinone_metol",
        "title": "Hydroquinone versus Metol (DMR p147)",
        "table": [
            ["Hydroquinone", "High contrast; inactive in the cold", "Paradihydroxy benzene"],
            ["Metol (elon)", "Gray shades and detail; less temperature sensitive", "Mono methyl-para amine phenol sulphate"]
        ]
    },
    {
        "id": "comp_r10_manual_automatic",
        "title": "Manual versus Automatic Processing (DMR p153-157)",
        "table": [
            ["Manual", "Wet films, hangers, dryer; rinse step; higher quality", "Time temperature, visual or rapid"],
            ["Automatic", "4-7 minutes; dry film; more grain; costly", "Dunking or roller type; no rinse step"]
        ]
    },
    {
        "id": "comp_r01_make_break",
        "title": "Make Current versus Break Current (DMR p22-23)",
        "table": [
            ["Make current", "Induced while current builds in the primary coil", "Low voltage, wrong direction (inverse); not useful"],
            ["Break current", "Induced when the interrupter opens the primary circuit and the field collapses", "Very high voltage; used to excite the tube"]
        ]
    },
    {
        "id": "comp_r01_gas_coolidge",
        "title": "Gas Tube versus Coolidge Tube (DMR p24)",
        "table": [
            ["Gas tube", "Residual gas as electron source", "Unstable, 'cranky', tested before each use"],
            ["Coolidge tube", "Heated tungsten filament", "Stable, controllable, smaller, longer life"]
        ]
    },
    {
        "id": "comp_r02_ionization_excitation",
        "title": "Ionization versus Excitation (DMR p34-35)",
        "table": [
            ["Ionization", "Electron removed; ion pair formed", "Usually followed by X-radiation"],
            ["Excitation", "Electron raised to a higher level, not lost", "Followed by visible or UV radiation; cause of biological damage"]
        ]
    },
    {
        "id": "comp_r02_wave_quantum",
        "title": "Wave Theory versus Quantum Theory (DMR p36)",
        "table": [
            ["Wave theory", "Velocity, wavelength, frequency, amplitude; nu = c / lambda", "Explains refraction, reflection, diffraction, interference, polarization"],
            ["Quantum theory", "Photons or quanta; E = h nu = hc / lambda", "Energy inversely proportional to wavelength"]
        ]
    },
    {
        "id": "comp_r03_brems_characteristic",
        "title": "Bremsstrahlung versus Characteristic Radiation (DMR p43-44)",
        "table": [
            ["Bremsstrahlung", "Electron slowed and deflected near the nucleus", "Continuous spectrum; vast preponderance at 100 kVp"],
            ["Characteristic", "Inner shell electron displaced; electron jumps", "Line spectrum of specific energies"]
        ]
    },
    {
        "id": "comp_r03_photoelectric_compton",
        "title": "Photoelectric versus Compton (DMR p46-48)",
        "table": [
            ["Photoelectric", "Bound inner electron; photon ceases", "No scatter; more patient absorption; about 30 percent"],
            ["Compton", "Outer electron; photon scattered with longer wavelength", "Clinical scatter; recoil electrons damage tissue"]
        ]
    },
    {
        "id": "comp_r04_inherent_added",
        "title": "Inherent versus Added Filtration (DMR p54)",
        "table": [
            ["Inherent", "Glass window, insulating oil, tube head seal", "About 0.5 to 1 mm Al"],
            ["Added", "Aluminium disks between collimator and seal", "0.5 mm increments to legal total (1.5 or 2.5 mm Al)"]
        ]
    },
    {
        "id": "comp_r04_filament_hv",
        "title": "Filament Circuit versus High Voltage Circuit (DMR p58-59)",
        "table": [
            ["Filament circuit", "3-5 V via step down transformer", "mA - number of electrons"],
            ["High voltage circuit", "65,000-1,00,000 V via step up transformer", "kVp - accelerates electrons"]
        ]
    },
    {
        "id": "comp_r05_deterministic_stochastic",
        "title": "Deterministic versus Stochastic Effects (DMR p63)",
        "table": [
            ["Deterministic", "Severity proportional to dose; threshold present", "Oral changes after radiotherapy"],
            ["Stochastic", "Probability dose dependent; no threshold", "Radiation induced cancer"]
        ]
    },
    {
        "id": "comp_r05_orn_osteomyelitis",
        "title": "Osteoradionecrosis versus Osteomyelitis (DMR p69)",
        "table": [
            ["Osteoradionecrosis", "Hypovascular, hypocellular, hypomineralized bone", "No periosteal reaction"],
            ["Osteomyelitis", "Compared in this chapter only by its radiograph", "Periosteal reaction seen"]
        ]
    },
    {
        "id": "comp_r06_film_badge_tld",
        "title": "Film Badge versus TLD (DMR p93-96)",
        "table": [
            ["Film badge", "Dental film under 6 filter windows; 10-50 percent accuracy", "Permanent record; changed every 2 or 4 weeks"],
            ["TLD", "CaSO4 Teflon disks under open, Cu, Al; heated 200-300 degrees C", "Tissue equivalent, reusable; readout destroys record; every 2 months"]
        ]
    },
    {
        "id": "comp_r06_primary_secondary_barrier",
        "title": "Primary versus Secondary Barrier (DMR p87, p96)",
        "table": [
            ["Primary barrier", "Wherever the beam is fired (wall, floor, ceiling)", "35 cm brick"],
            ["Secondary barrier", "Against scatter and leakage", "Half the primary; 23 cm brick"]
        ]
    },
    {
        "id": "comp_r11_paralleling_bisecting",
        "title": "Paralleling versus Bisecting Angle Technique (DMR p163, p177, p202)",
        "table": [
            ["Paralleling (long cone)", "Film parallel to long axis; ray 90 degrees to tooth and film; 16 inch", "Accurate, reproducible; zygoma above molar apices; holder needed"],
            ["Bisecting (short cone)", "Film on lingual surface; ray 90 degrees to imaginary bisector; 8 inch", "Quick, no holder; distortion, zygoma over molar roots, not reproducible"]
        ]
    },
    {
        "id": "comp_r11_foreshortening_elongation",
        "title": "Foreshortening versus Elongation (DMR p181)",
        "table": [
            ["Foreshortening", "Excessive vertical angulation", "Ray perpendicular to the film"],
            ["Elongation", "Insufficient (flat) vertical angulation", "Ray perpendicular to the long axis"]
        ]
    },
    {
        "id": "comp_r11_buccal_lingual",
        "title": "Buccal versus Lingual Object on Tube Shift (DMR p219-221)",
        "table": [
            ["Lingual object", "Moves in the same direction as the PID shift", "Same side Lingual"],
            ["Buccal object", "Moves opposite to the PID shift", "Opposite side Buccal"]
        ]
    },
    {
        "id": "comp_r12_om_waters",
        "title": "Occipitomental versus PA Water's (DMR p229-232)",
        "table": [
            ["0 / 30 degree OM", "Nose and chin touch; baseline 45 degrees", "Ray horizontal (0) or 30 degrees down; middle third fractures"],
            ["PA Water's", "Only chin touches; canthomeatal 37 degrees", "Ray vertex to acanthion; sinuses, sphenoid with mouth open"]
        ]
    },
    {
        "id": "comp_r12_transcranial_transpharyngeal",
        "title": "Transcranial versus Transpharyngeal (DMR p241-243)",
        "table": [
            ["Transcranial", "Ray +20 to +25 caudally from above the ear", "Lateral aspect; arthritic change; three mouth positions"],
            ["Transpharyngeal", "Ray -5 to -10 cranially through opposite sigmoid notch", "Medial aspect; mouth open; inhale through nose"]
        ]
    },
    {
        "id": "comp_r12_lateral_ceph_true_lateral",
        "title": "Lateral Cephalogram versus True Lateral Skull (DMR p245-246)",
        "table": [
            ["Lateral cephalogram", "Ear rods, nasion positioner; ray through porion; 60 inches", "Standardized; growth and records; soft tissue filter"],
            ["True lateral", "Film against cheek; ray to external auditory meatus; 36-40 inches", "Survey; sella, sinuses, nasopharynx"]
        ]
    },
    {
        "id": "comp_r13_real_ghost",
        "title": "Real Image versus Ghost Image (DMR p256)",
        "table": [
            ["Real image", "Image of the object on its own side", "The counterpart whose morphology the ghost copies"],
            ["Ghost image", "Opposite side, higher, reversed", "Larger; horizontal component more blurred and magnified"]
        ]
    },
    {
        "id": "comp_r13_forward_back",
        "title": "Patient Too Far Forward versus Too Far Back (DMR p260-261)",
        "table": [
            ["Too far forward", "Anterior teeth skinny (narrow, blurred)", "Spine over rami; premolars overlapped"],
            ["Too far back", "Anterior teeth fat (wide, blurred)", "Excessive ghosting of mandible and spine"]
        ]
    },
]

EXAM_RUBRIC_CRITERIA = [
    {
        "section": "1. Definitions & Physics Principles",
        "weight": "2 Marks",
        "criteria": "Exact DMR Reference wording with page citation for definitions, units and laws."
    },
    {
        "section": "2. Classification & Equipment",
        "weight": "3 Marks",
        "criteria": "Every type named and described; tube, film and exposure parameters stated exactly (kVp, mA, time, distance)."
    },
    {
        "section": "3. Mechanism, Interactions & Biological Effects",
        "weight": "4 Marks",
        "criteria": "Stepwise mechanism with numbers; radiation biology and protection limits quoted with the page."
    },
    {
        "section": "4. Comparison Tables",
        "weight": "3 Marks",
        "criteria": "Differentiate-between tables such as gas versus Coolidge tube, direct versus indirect effect, stochastic versus deterministic."
    },
    {
        "section": "5. Diagrams & Viva Numbers",
        "weight": "3 Marks",
        "criteria": "Labelled must-draw diagrams (tube, spectrum, interactions, survival curve, barrier geometry) and exact numbers."
    },
]


# ---------------------------------------------------------------- Part A: Oral Medicine (TOM Reference)
from content.interactive_om import PRESETS as _OM_PRESETS, SPOTTERS as _OM_SPOTTERS, PAIRS as _OM_PAIRS
CLASSIFICATION_PRESETS.update(_OM_PRESETS)
SPOTTER_HOTSPOTS.extend(_OM_SPOTTERS)
COMPARISON_PAIRS.extend(_OM_PAIRS)

# Part B Radiology, DMR Reference Chapters 14 to 18
from content.interactive_rad import PRESETS as _RAD_PRESETS, SPOTTERS as _RAD_SPOTTERS, PAIRS as _RAD_PAIRS
CLASSIFICATION_PRESETS.update(_RAD_PRESETS)
SPOTTER_HOTSPOTS.extend(_RAD_SPOTTERS)
COMPARISON_PAIRS.extend(_RAD_PAIRS)
