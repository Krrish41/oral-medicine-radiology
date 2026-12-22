# -*- coding: utf-8 -*-
"""Classification explorer presets for Part A (Oral Medicine, TOM Reference). Merged into interactive_data.CLASSIFICATION_PRESETS."""

PRESETS = {
    "om_m08_normal_variations_white_lesions": {
        "title": "Table 8.1: Groups of White Lesions (TOM p173)",
        "types": [
            {"name": "Normal variation", "badge": "No Treatment", "hemodynamics": "Leukoedema | Fordyce | Linea Alba", "summary": "Variants of normal mucosa; leukoedema disappears on stretching."},
            {"name": "Non-keratotic white lesions", "badge": "Pseudomembrane", "hemodynamics": "Biting | Burns | Radiation | Uremia", "summary": "Coagulated or necrotic surface that is white without keratin."},
            {"name": "Candidiasis", "badge": "Antifungal", "hemodynamics": "Thrush to Systemic", "summary": "Yeast infection from acute oral to systemic forms."},
            {"name": "Keratotic white lesions", "badge": "No Definite Precancer", "hemodynamics": "Trauma | Psoriasis | Heck", "summary": "Thickened keratin from irritant, immune or viral cause."},
            {"name": "Oral genodermatoses", "badge": "Genetic", "hemodynamics": "Eight Syndromes", "summary": "Genetically determined keratotic disorders without increased malignant potential."}
        ]
    },
    "om_m08_cheek_biting_burns": {
        "title": "Types of Oral Burns (TOM p175-177)",
        "types": [
            {"name": "Thermal", "badge": "Hot or Cold", "hemodynamics": "Pizza | Popsicle", "summary": "Anterior tongue and palate; hot food, snow or dry ice."},
            {"name": "Electrical", "badge": "Contact | Arc", "hemodynamics": "Up to 3000 C", "summary": "Children, commissure, painless; slough in 2 to 4 weeks; splint."},
            {"name": "Chemical", "badge": "Caustic Agents", "hemodynamics": "Peroxide Over 3 %", "summary": "Aspirin, silver nitrate, phenol drops, alcohol, etch acid; white wipe-off lesion."},
            {"name": "Radiation", "badge": "Therapy", "hemodynamics": "Mucositis", "summary": "Patients under oral cancer radiotherapy."}
        ]
    },
    "om_m08_candidiasis_classification_etiology": {
        "title": "Table 8.2: First Classification of Candidiasis (TOM p179)",
        "types": [
            {"name": "Acute oral", "badge": "Oral", "hemodynamics": "Thrush | Atrophic", "summary": "Acute pseudomembranous and acute atrophic (antibiotics sore mouth)."},
            {"name": "Chronic oral", "badge": "Oral", "hemodynamics": "Atrophic | Hyperplastic | Id", "summary": "Denture stomatitis, median rhomboid glossitis, angular cheilitis, id reaction, hyperplastic."},
            {"name": "Chronic mucocutaneous", "badge": "Immune", "hemodynamics": "Four Types", "summary": "Familial, localized, diffuse, candidiasis endocrinopathy syndrome."},
            {"name": "Extraoral", "badge": "Other Sites", "hemodynamics": "GI | Genital | Skin", "summary": "Gastrointestinal, vulvovaginitis, intertriginous, hypersensitivity syndrome."},
            {"name": "Systemic", "badge": "Visceral", "hemodynamics": "Eye | Kidney | Skin", "summary": "Mainly eye, kidney and skin."}
        ]
    },
    "om_m08_candidiasis_clinical_forms": {
        "title": "Clinical Forms of Oral Candidiasis (TOM p180-182)",
        "types": [
            {"name": "Thrush", "badge": "Acute", "hemodynamics": "Wipes Off", "summary": "Pearly white curd plaques; red or ulcer beneath; infants day 6 to 10."},
            {"name": "Acute atrophic", "badge": "Acute", "hemodynamics": "Antibiotics Sore Mouth", "summary": "Red, burning; steroids, antibiotics, AIDS, dentures."},
            {"name": "Chronic hyperplastic", "badge": "Chronic", "hemodynamics": "Does Not Wipe Off", "summary": "Candidal leukoplakia in middle-aged male smokers."},
            {"name": "Denture stomatitis", "badge": "Chronic", "hemodynamics": "Palate Under Denture", "summary": "Bright red granular palate sharply outlined to the denture."},
            {"name": "Id reaction", "badge": "Allergic", "hemodynamics": "Monolids", "summary": "Sterile vesicopapular rash to candida antigen."}
        ]
    },
    "om_m08_candidiasis_management_extraoral": {
        "title": "Chronic Mucocutaneous Candidiasis Types (TOM p183-184)",
        "types": [
            {"name": "Familial", "badge": "Autosomal Recessive", "hemodynamics": "Under 10 Years", "summary": "Mouth, nails, skin; hyperplastic oral lesion."},
            {"name": "Localized", "badge": "Infancy", "hemodynamics": "Face and Scalp", "summary": "Oral, skin and nail fold; horny masses; no defined immune defect."},
            {"name": "Endocrinopathy syndrome", "badge": "Genetic", "hemodynamics": "Hypoparathyroidism", "summary": "Hypoadrenocortism; dental hypoplasia and severe caries."},
            {"name": "Diffuse", "badge": "Late Onset", "hemodynamics": "Candida Granuloma", "summary": "Crusty sheets; pharynx and larynx."},
            {"name": "With thymoma", "badge": "Rare", "hemodynamics": "Oral and Skin", "summary": "Chronic mucocutaneous candidiasis with thymoma."}
        ]
    },
    "om_m08_keratotic_lesions_no_precancer": {
        "title": "Clinical Types of Psoriasis (TOM p186)",
        "types": [
            {"name": "Stable plaque", "badge": "Commonest", "hemodynamics": "Silvery Scale", "summary": "Red lesions with dry silvery-white scaling seen on scraping."},
            {"name": "Guttate", "badge": "Children", "hemodynamics": "After Strep Sore Throat", "summary": "Droplet-shaped small scaly lesions."},
            {"name": "Erythrodermic", "badge": "Generalized", "hemodynamics": "Red Skin", "summary": "Universally red and scaly, or red with little scale."},
            {"name": "Pustular", "badge": "Severe", "hemodynamics": "Minute Pustules", "summary": "Pustular eruption, nail shedding common."}
        ]
    },
    "om_m08_oral_genodermatoses": {
        "title": "Oral Genodermatoses by Eponym (TOM p187-191)",
        "types": [
            {"name": "White sponge nevus", "badge": "Cannon", "hemodynamics": "AD", "summary": "Folded spongy white mucosa not removed by stretching."},
            {"name": "Hereditary benign intraepithelial dyskeratosis", "badge": "Witkop-Von Sallmann", "hemodynamics": "AD", "summary": "Eye plaques plus white spongy oral lesions."},
            {"name": "Pachyonychia congenita", "badge": "Jadassohn-Lewandowsky", "hemodynamics": "AD", "summary": "Thick nails; natal teeth; aphthae."},
            {"name": "Porokeratosis", "badge": "Mibelli", "hemodynamics": "AD", "summary": "Opalescent rings on palate and upper lip."},
            {"name": "Keratosis follicularis", "badge": "Darier", "hemodynamics": "AD", "summary": "Corps ronds and grains; cobblestone palate."},
            {"name": "Warty dyskeratoma", "badge": "Isolated Darier", "hemodynamics": "Single Lesion", "summary": "Umbilicated nodule; focal acantholytic dyskeratosis."},
            {"name": "Pseudoxanthoma elasticum", "badge": "Elastin Defect", "hemodynamics": "AR", "summary": "Angioid streaks; hound dog appearance."},
            {"name": "Hyalinosis cutis et mucosa oris", "badge": "Urbach-Wiethe", "hemodynamics": "AR", "summary": "Hoarse voice; pea-sized plaques; hypodontia."}
        ]
    }
}
