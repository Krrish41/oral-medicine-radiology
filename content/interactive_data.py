# -*- coding: utf-8 -*-
"""Interactive classification presets, spotters, comparison pairs and exam rubric for Oral Medicine and Radiology Pro."""

CLASSIFICATION_PRESETS = {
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
    "rad_r03_luminescence_chemical_biological_uses": {
        "title": "Luminescent Materials (DMR p48-49)",
        "types": [
            {"name": "Phosphorescent", "badge": "After Glow", "hemodynamics": "Light Continues After Exposure", "summary": "Used in advertisement hoardings and lighting."},
            {"name": "Fluorescent", "badge": "Instantaneous", "hemodynamics": "Intensifying Screens | Photofluorography", "summary": "Light emission quickly completed after irradiation; band theory: trapped electrons fill holes in the filled band."},
            {"name": "Thermoluminescent", "badge": "Heated", "hemodynamics": "TLD Badges | Dosimetry", "summary": "Emit visible light only if heated to a few 100 degrees centigrade."}
        ]
    },
}

SPOTTER_HOTSPOTS = [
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
]

COMPARISON_PAIRS = [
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
