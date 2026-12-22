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


PRESETS.update({
    "om_m09_precancer_leukoplakia_etiology": {
        "title": "Clinical Types of Leukoplakia (TOM p193-194)",
        "types": [
            {"name": "Homogeneous", "badge": "Flat | Corrugated | Pumice | Wrinkled", "hemodynamics": "Leukoplakia Simplex", "summary": "Completely whitish lesion; 84 percent of cases."},
            {"name": "Nodular (speckled)", "badge": "Non-homogeneous", "hemodynamics": "High Malignant Potential", "summary": "White nodules on an erythematous base."},
            {"name": "Verrucous", "badge": "Non-homogeneous", "hemodynamics": "Florid Papillomatosis", "summary": "Papillary proliferations; PVL in non-tobacco females."},
            {"name": "Ulcerated", "badge": "Non-homogeneous", "hemodynamics": "13 Percent", "summary": "Red area with white patches at the periphery."},
            {"name": "Erythroleukoplakia", "badge": "Mixed", "hemodynamics": "Red Component", "summary": "Leukoplakia with erythroplakia; biopsy the red area."}
        ]
    },
    "om_m09_leukoplakia_clinical_staging": {
        "title": "Leukoplakia Stage Groups (TOM p199)",
        "types": [
            {"name": "Stage 1", "badge": "L S1 C1", "hemodynamics": "P1 or P2", "summary": "Homogeneous lesion outside floor of mouth and tongue, no or mild dysplasia."},
            {"name": "Stage 2", "badge": "S1 C2 or S2 C1", "hemodynamics": "P1 or P2", "summary": "Non-homogeneous elsewhere, or homogeneous in floor or tongue."},
            {"name": "Stage 3", "badge": "S2 C2", "hemodynamics": "P1 or P2", "summary": "Non-homogeneous lesion of floor of mouth or tongue."},
            {"name": "Stage 4", "badge": "Any L S C", "hemodynamics": "P3 or P4", "summary": "Moderate or severe dysplasia, whatever the size, site or type."}
        ]
    },
    "om_m09_erythroplakia_cis_actinic": {
        "title": "Forms of Erythroplakia (TOM p202)",
        "types": [
            {"name": "Homogeneous", "badge": "Velvety", "hemodynamics": "Under 1.5 cm", "summary": "Bright red, soft, well-demarcated margins."},
            {"name": "Granular or speckled", "badge": "Elevated", "hemodynamics": "Tiny White Plaques", "summary": "Soft red, irregular outline, finely nodular surface."},
            {"name": "Erythroleukoplakia", "badge": "Mixed", "hemodynamics": "Biopsy Red Areas", "summary": "Red areas likely to contain dysplastic cells."}
        ]
    },
    "om_m09_tobacco_associated_lesions": {
        "title": "Stomatitis Nicotina Grades (TOM p204)",
        "types": [
            {"name": "Mild", "badge": "Red Dots", "hemodynamics": "Blanched Area", "summary": "Red dot-like openings on a blanched area."},
            {"name": "Moderate", "badge": "Umbilication", "hemodynamics": "Central Dimple", "summary": "Well-defined elevation with central umbilication."},
            {"name": "Severe", "badge": "Papules 5 mm+", "hemodynamics": "2-3 mm Umbilication", "summary": "Large papules with umbilication; dried mud look."}
        ]
    },
    "om_m09_lichen_planus_etiology_clinical": {
        "title": "Oral Types of Lichen Planus (TOM p208-209)",
        "types": [
            {"name": "Reticular", "badge": "Commonest", "hemodynamics": "Wickham's Striae", "summary": "Bilateral lace-like white lines on buccal mucosa."},
            {"name": "Papular", "badge": "0.5-1 mm", "hemodynamics": "Pebbled", "summary": "Elevated papules, often at periphery of reticular pattern."},
            {"name": "Plaque", "badge": "Tongue", "hemodynamics": "Papillae Lost", "summary": "Pearly or grayish white slightly elevated plaque."},
            {"name": "Atrophic", "badge": "Red", "hemodynamics": "Desquamative Gingivitis", "summary": "Smooth red area, always symptomatic."},
            {"name": "Bullous", "badge": "Vesicles", "hemodynamics": "Painful Ulcers", "summary": "Short-lived bullae rupture to ulcers."},
            {"name": "Hypertrophic", "badge": "Leukoplakia-like", "hemodynamics": "Elevated White", "summary": "Well circumscribed elevated white lesion."},
            {"name": "Annular", "badge": "Ring", "hemodynamics": "Pink Center", "summary": "Round or ovoid white outline with pink center."}
        ]
    },
    "om_m09_oral_submucous_fibrosis_clinical": {
        "title": "Clinical Grades of OSMF (TOM p219)",
        "types": [
            {"name": "Grade I", "badge": "Incipient", "hemodynamics": "44 mm", "summary": "Burning, vesicles; no mucosal change, no fibrosis."},
            {"name": "Grade II", "badge": "Mild", "hemodynamics": "26-35 mm", "summary": "Blanched mucosa, loses elasticity, no clear bands."},
            {"name": "Grade III", "badge": "Moderate", "hemodynamics": "15-25 mm", "summary": "Leather-like mucosa; vertical bands; poor hygiene."},
            {"name": "Grade IV(a)", "badge": "Advanced", "hemodynamics": "2-15 mm", "summary": "Thick bands; restricted tongue; speech impaired."},
            {"name": "Grade V(b)", "badge": "Premalignant", "hemodynamics": "Leukoplakia | LP", "summary": "Classical signs with leukoplakia, lichen planus and malignant change."}
        ]
    },
    "om_m09_dyskeratosis_congenita_lupus": {
        "title": "Discoid versus Systemic Lupus (TOM p222-224)",
        "types": [
            {"name": "Discoid (DLE)", "badge": "Skin and Mucosa", "hemodynamics": "Female 5:1", "summary": "Carpet tack scale, butterfly distribution, radiating striae."},
            {"name": "Systemic (SLE)", "badge": "Multiorgan", "hemodynamics": "Female 8:1", "summary": "Wire loop kidney, endocarditis, acute bilateral skin lesions."}
        ]
    }
})


# ---------------------------------------------------------------- TOM Chapter 14
PRESETS.update({
    "om_m14_ulcer_definitions_classification": {
        "title": "Burket's Classification of Ulcers (TOM p381)",
        "types": [
            {"name": "Acute multiple", "badge": "Sudden", "hemodynamics": "Herpes | EM | Zoster", "summary": "Herpetic stomatitis, erythema multiforme, zoster, CMV, Coxsackie, NUG, allergic reaction."},
            {"name": "Chronic", "badge": "Autoimmune", "hemodynamics": "Pemphigus | Pemphigoid", "summary": "Pemphigus, pemphigoid, epidermolysis bullosa, linear IgA, paraneoplastic pemphigus."},
            {"name": "Recurrent", "badge": "Returns", "hemodynamics": "Aphthae | Behcet", "summary": "Recurrent aphthous stomatitis and Behcet's disease."},
            {"name": "Single", "badge": "One Ulcer", "hemodynamics": "Trauma | Mycosis", "summary": "Traumatic, eosinophilic, histoplasmosis, blastomycosis, mucormycosis."}
        ]
    },
    "om_m14_aphthous_stomatitis_clinical": {
        "title": "Types of Aphthous Ulcer (TOM p384-385)",
        "types": [
            {"name": "Minor", "badge": "Canker Sore", "hemodynamics": "0.3-1 cm | 10-14 Days", "summary": "Oval, non-keratinized mucosa, heals without scar."},
            {"name": "Major", "badge": "Sutton", "hemodynamics": "Over 1 cm | 10-40 Days", "summary": "Up to 5 cm, crater form, heals with scar."},
            {"name": "Herpetiform", "badge": "Up to 100", "hemodynamics": "Under 0.5 cm", "summary": "Pinhead erosions that coalesce; continuous for one to three years."},
            {"name": "Simple aphthosis", "badge": "Severity", "hemodynamics": "Ulcer-free Periods", "summary": "Majority of RAS cases."},
            {"name": "Complex aphthosis", "badge": "Severity", "hemodynamics": "Three or More Ulcers", "summary": "Primary idiopathic, or secondary to HIV, neutropenia, celiac disease, Behcet's."}
        ]
    },
    "om_m14_allergic_ulcers_angioedema": {
        "title": "Allergic Reactions of the Oral Mucosa (TOM p387-391)",
        "types": [
            {"name": "Drug allergy", "badge": "Medicamentosa", "hemodynamics": "Hapten | Mast Cell", "summary": "Erythema to extensive erosion; stop the drug."},
            {"name": "Contact allergy", "badge": "Venenata", "hemodynamics": "Delayed | Patch Test", "summary": "Lesion at the site of contact; 48 hour patch test."},
            {"name": "Plasma cell gingivitis", "badge": "Gingiva", "hemodynamics": "Contact Allergy", "summary": "Generalized erythema and edema of attached gingiva."},
            {"name": "Angioedema", "badge": "Quincke", "hemodynamics": "24-36 Hours", "summary": "Puffy lips; antihistamine, IM epinephrine if severe."}
        ]
    },
    "om_m14_erythema_multiforme": {
        "title": "Types of Erythema Multiforme (TOM p391)",
        "types": [
            {"name": "Minor", "badge": "Herpes Simplex", "hemodynamics": "One Mucosal Site", "summary": "Target lesions under 10 percent of skin; heals up to 3 weeks."},
            {"name": "Major", "badge": "Drugs", "hemodynamics": "Two or More Sites", "summary": "Symmetric targets under 10 percent; widespread oral lesions; up to 6 weeks."}
        ]
    },
    "om_m14_sjs_ten": {
        "title": "SJS and TEN by Body Surface (TOM p393)",
        "types": [
            {"name": "SJS", "badge": "Under 10 Percent", "hemodynamics": "Mortality 1-5 Percent", "summary": "Atypical flat targets or macules, multiple mucosal sites."},
            {"name": "Overlap", "badge": "10-30 Percent", "hemodynamics": "Flat Atypical Targets", "summary": "No typical target lesions."},
            {"name": "TEN", "badge": "Over 30 Percent", "hemodynamics": "Mortality 25-35 Percent", "summary": "Lyell's disease; large epidermal sheets."}
        ]
    },
    "om_m14_pemphigus_variants": {
        "title": "Types of Pemphigus (TOM p395-398)",
        "types": [
            {"name": "Vulgaris", "badge": "Over 95 Percent", "hemodynamics": "Dsg3", "summary": "Flaccid bullae, tombstone appearance, oral lesions first in 60 percent."},
            {"name": "Vegetans", "badge": "Benign Variant", "hemodynamics": "Neumann | Hallopeau", "summary": "Vegetations and eosinophil abscesses."},
            {"name": "Foliaceous", "badge": "Skin", "hemodynamics": "Dsg1", "summary": "Scales; Brazilian endemic form; erythematosus variant (Senear-Usher)."},
            {"name": "Paraneoplastic", "badge": "Tumor", "hemodynamics": "Desmoplakin", "summary": "Lymphoma, thymoma, CLL; palmar and plantar bullae."},
            {"name": "IgA", "badge": "IgA Antibody", "hemodynamics": "Dsg2", "summary": "Directed against desmoglein 2."},
            {"name": "Drug-induced", "badge": "Thiol | Phenol", "hemodynamics": "Captopril | Penicillamine", "summary": "May improve when the drug is stopped."}
        ]
    },
    "om_m14_pemphigoid": {
        "title": "Bullous versus Mucous Membrane Pemphigoid (TOM p400-403)",
        "types": [
            {"name": "Bullous pemphigoid", "badge": "Skin", "hemodynamics": "BP 230 | BP 180", "summary": "Over 60, pruritus, thick-walled bullae, self-limited."},
            {"name": "Mucous membrane pemphigoid", "badge": "Cicatricial", "hemodynamics": "Gingiva | Eye", "summary": "Over 50, female 2:1, desquamative gingivitis, eye scarring."}
        ]
    },
    "om_m14_epidermolysis_bullosa_abh": {
        "title": "Types of Epidermolysis Bullosa (TOM p404-406)",
        "types": [
            {"name": "Simplex", "badge": "Dominant", "hemodynamics": "No Scar", "summary": "Generalized, or localized Weber-Cockayne; good prognosis."},
            {"name": "Dystrophic dominant", "badge": "Infancy", "hemodynamics": "Scar | Milia", "summary": "Teeth unaffected; gingival recession."},
            {"name": "Dystrophic recessive", "badge": "Birth", "hemodynamics": "Mitten Deformity", "summary": "Obliterated sulci, esophageal strictures, dental defects."},
            {"name": "Junctional", "badge": "Herlitz", "hemodynamics": "Fatal", "summary": "No scar; enamel and dentin disturbance; death within three months."},
            {"name": "Acquired", "badge": "Adult", "hemodynamics": "Type VII Collagen", "summary": "Autoimmune; classic and inflammatory forms."}
        ]
    }
})
