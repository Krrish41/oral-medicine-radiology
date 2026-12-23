# -*- coding: utf-8 -*-
"""Explorer presets, spotters and comparison pairs for Part B Radiology, DMR Reference Chapters 14 to 18. Merged at the end of interactive_data.py."""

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
