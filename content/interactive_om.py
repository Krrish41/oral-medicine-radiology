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


# ---------------------------------------------------------------- TOM Chapter 10 with DMR Chapter 25
def _t10(name, badge, line, summary):
    return {"name": name, "badge": badge, "hemodynamics": line, "summary": summary}


PRESETS.update({
    "om_m10_definitions_general_features": {"title": "Cyst Shape on the Radiograph (DMR p512)", "types": [
        _t10("Round or oval", "Common", "Radicular | Dentigerous", "Well defined radiolucency with a sharp radiopaque margin."),
        _t10("Heart shaped", "Midline", "Incisive Canal Cyst", "Anterior nasal spine superimposed over the cavity."),
        _t10("Inverted pear", "Maxilla", "Globulomaxillary Cyst", "Between maxillary lateral incisor and canine."),
        _t10("Scalloped", "Mandible", "Traumatic Bone Cyst", "Extends up between vital roots.")]},
    "om_m10_enlargement_classification": {"title": "Harries' Theories of Enlargement (TOM p229)", "types": [
        _t10("Mural growth", "Lining", "Cell Division | Squames", "Keratocyst grows by accumulated mural squames (Kramer)."),
        _t10("Hydrostatic", "Fluid", "Secretion | Transudation | Dialysis", "Cyst fluid is 10 mosmoles above serum."),
        _t10("Bone resorbing factor", "Chemical", "PGE2 | PGE3", "Released by capsule and leukocytes.")]},
    "om_m10_primordial_keratocyst": {"title": "Radiological Types of Keratocyst (DMR p516)", "types": [
        _t10("Envelopmental", "Tooth Inside", "Unerupted Tooth", "Embraces an adjacent unerupted tooth."),
        _t10("Replacement", "Tooth Missing", "In Place of Tooth", "Forms in the place of normal teeth."),
        _t10("Extraneous", "Ramus", "Away From Teeth", "In the ascending ramus away from the teeth."),
        _t10("Collateral", "Beside Root", "Mimics LPC", "Indistinguishable radiologically from the lateral periodontal cyst.")]},
    "om_m10_gorlin_goltz_syndrome": {"title": "Systems in Gorlin-Goltz Syndrome (TOM p254)", "types": [
        _t10("Jaws", "Keratocysts", "Multiple Quadrants", "Multiple odontogenic keratocysts, mild prognathism."),
        _t10("Skin", "Basal Cell", "Palmar Pits", "Brownish papules, less aggressive than solitary carcinoma."),
        _t10("Skeleton", "Bifid Rib", "Short Metacarpals", "Kyphoscoliosis, vertebral fusion, polydactyly."),
        _t10("Skull and brain", "Calcified Falx", "Medulloblastoma", "Bossing, hydrocephalus, agenesis of corpus callosum."),
        _t10("Eye", "Hypertelorism", "Strabismus", "Dystopia canthorum, congenital blindness.")]},
    "om_m10_dentigerous_cyst": {"title": "Radiographic Types of Dentigerous Cyst (TOM p232-233)", "types": [
        _t10("Central", "Thoma", "Symmetrical", "Crown enveloped; tooth pushed away from its direction of eruption."),
        _t10("Lateral", "Thoma", "One Aspect", "Partially erupted mandibular molar."),
        _t10("Circumferential", "Thoma", "Whole Tooth", "Tooth may erupt through the cyst."),
        _t10("Class I", "Mourshed", "Completely Unerupted", "Lack of space, malposition of germ, or supernumerary tooth."),
        _t10("Class II", "Mourshed", "Partially Erupted", "Associated with partially erupted teeth.")]},
    "om_m10_eruption_newborn_cysts": {"title": "Cysts of Infants and Children (TOM p234, p238)", "types": [
        _t10("Eruption cyst", "Under 10 Years", "Soft Tissue", "Over an erupting tooth; excise the roof."),
        _t10("Epstein's pearls", "Newborn", "Midpalatine Raphe", "Keratin filled, from entrapped epithelium."),
        _t10("Bohn's nodules", "Newborn", "Palate Junction", "From palatal salivary gland structure."),
        _t10("Dental lamina cyst", "Under 3 Months", "Ridge Crest", "Whitish nodules that rupture by themselves.")]},
    "om_m10_lateral_periodontal_gingival": {"title": "Dental Lamina Rest Cysts of Adults (TOM p235-237)", "types": [
        _t10("Lateral periodontal", "Intraosseous", "Under 1 cm", "Vital mandibular canine and premolar region."),
        _t10("Botryoid", "Multilocular", "Recurs", "Cluster of lateral periodontal cysts."),
        _t10("Gingival of adult", "Extraosseous", "Dome | Bluish", "Faint shadow of superficial erosion or none.")]},
    "om_m10_ceoc_glandular_adenomatoid": {"title": "Praetorius' Types of CEOC (TOM p239)", "types": [
        _t10("Simple unicystic", "Type 1", "Cyst Only", "Simple unicystic type."),
        _t10("Odontome producing", "Type 2", "With Odontoma", "Unicystic odontome producing type."),
        _t10("Ameloblastomatous", "Type 3", "Proliferating", "Unicystic ameloblastomatous proliferating type.")]},
    "om_m10_radicular_cyst": {"title": "Periodontal Cyst Positions (TOM p230, p241; DMR p513, p529)", "types": [
        _t10("Apical", "Commonest", "Root Apex", "Non-vital tooth, border continuous with lamina dura."),
        _t10("Lateral", "Accessory Canal", "Mesial or Distal", "At the opening of an accessory canal."),
        _t10("Residual", "After Extraction", "Edentulous Ridge", "Remains when the tooth is removed.")]},
    "om_m10_residual_paradental_buccal": {"title": "Inflammatory Cysts Other Than Radicular (TOM p243-245)", "types": [
        _t10("Residual", "Average 52 Years", "5 to 10 mm", "History of extraction."),
        _t10("Paradental", "Craig 1976", "Third Molar", "Pericoronitis; vital tooth; intact ligament space."),
        _t10("Buccal bifurcation", "Child", "First Molar", "Apices tilt to the lingual cortex.")]},
    "om_m10_nasopalatine_median_cysts": {"title": "Midline Cysts (TOM p245-248; DMR p535-542)", "types": [
        _t10("Nasopalatine", "Commonest", "Heart Shape", "Incisive canal; males 3:1."),
        _t10("Palatine papilla", "Soft Tissue", "No Bone Change", "Anterior to the incisive foramen."),
        _t10("Median palatine", "Rare", "Behind Canal", "Premolar-molar region; vital teeth."),
        _t10("Anterior alveolar", "Labial", "Near Crowns", "Between the two incisors."),
        _t10("Median mandibular", "Rare", "Symphysis", "Inferior part; lamina dura intact.")]},
    "om_m10_globulomaxillary_nasolabial": {"title": "Lateral Maxillary Cysts (TOM p247; DMR p538-541)", "types": [
        _t10("Globulomaxillary", "Bone", "Inverted Pear", "Between lateral incisor and canine."),
        _t10("Nasolabial", "Soft Tissue", "Kidney Shape", "Klestadt's cyst; women 3:1.")]},
    "om_m10_simple_aneurysmal_bone_cyst": {"title": "Pseudocysts (DMR p513, p544-549)", "types": [
        _t10("Simple bone cyst", "Empty Cavity", "Scalloped", "Vital teeth, non-productive aspiration."),
        _t10("Aneurysmal bone cyst", "Hemorrhagic", "Soap Bubble", "Rapid painful ballooning, no bruit."),
        _t10("Static bone cyst", "Developmental", "Below Canal", "Listed as latent; Stafne defect lies below the mandibular canal.")]},
    "om_m10_epidermoid_dermoid_cysts": {"title": "Types of Dermoid Cyst (TOM p250)", "types": [
        _t10("Median supramylohyoid", "Intraoral", "Tongue Raised", "Interferes with breathing, speech and eating."),
        _t10("Median inframylohyoid", "Extraoral", "Double Chin", "Submental swelling."),
        _t10("Lateral supramylohyoid", "Lateral", "Above Mylohyoid", "Lateral variety above the muscle."),
        _t10("Lateral inframylohyoid", "Lateral", "Below Mylohyoid", "Lateral variety below the muscle.")]},
    "om_m10_neck_soft_tissue_cysts": {"title": "Cysts of the Neck and Oral Floor (TOM p251-252)", "types": [
        _t10("Thyroglossal", "Midline", "Moves With Tongue", "Sistrunk operation."),
        _t10("Branchial cleft", "Lateral", "Angle of Mandible", "Anterior to the sternocleidomastoid."),
        _t10("Cystic hygroma", "Birth", "Compressible", "Dilated lymphatics, endothelial lining."),
        _t10("Oral alimentary tract", "2 to 11 Years", "Gastric Mucosa", "Anterior tongue, floor of mouth."),
        _t10("Thymic", "Rare", "Neck to Sternal Notch", "Thymic tissue in the wall.")]},
    "om_m10_parasitic_cysts": {"title": "Four Radiographic Stages of Hydatid Disease (TOM p253)", "types": [
        _t10("Stage 1", "Cystic", "Grape Like", "Medulla expanded, sharply demarcated."),
        _t10("Stage 2", "Infected", "Osteitis", "New periosteal bone, coarse septa, possible fracture."),
        _t10("Stage 3", "Abscess", "Confluent", "Abscesses break into soft tissue."),
        _t10("Stage 4", "Destroyed", "Calcareous Bubbles", "Meaningless jumble of calcareous bubbles.")]},
    "om_m10_treatment_of_cysts": {"title": "Three Ways to Treat a Jaw Cyst (TOM p255-256)", "types": [
        _t10("Root canal filling", "Conservative", "Small Radicular", "Regression seen perhaps up to 1.5 cm."),
        _t10("Marsupialization", "Partsch", "Open and Packed", "Large cysts, children, vital structures nearby."),
        _t10("Enucleation", "Complete Removal", "Primary Closure", "Keratocyst and recurrent lesions.")]},
})

SPOTTERS = [
    {"id": "spot_m10_heart", "title": "Heart Shaped Radiolucency Between Upper Central Incisors", "clue": "Corticated midline radiolucency over the apices of vital central incisors, notched above by a white V, with diverging roots.",
     "diagnosis": "Nasopalatine duct (incisive canal) cyst.", "viva_pearl": "The notch is the anterior nasal spine; under 6 mm without symptoms is a normal incisive fossa (TOM p246-247)."},
    {"id": "spot_m10_scallop", "title": "Scalloped Radiolucency Between Vital Molar Roots", "clue": "Teenager, mandibular body, radiolucency arching up between the molar roots with lamina dura preserved; needle aspiration is dry.",
     "diagnosis": "Simple (traumatic, solitary) bone cyst.", "viva_pearl": "It has no epithelial lining; explore, then curette (TOM p248-249; DMR p545)."},
    {"id": "spot_m10_crown", "title": "Radiolucency Around the Crown of an Impacted Third Molar", "clue": "Unilocular corticated radiolucency attached at the cementoenamel junction of an unerupted, displaced third molar.",
     "diagnosis": "Dentigerous cyst, central variety.", "viva_pearl": "Normal follicle is 2 to 3 mm; over 5 mm is suspicious (TOM p232-234)."},
]

PAIRS = [
    {"id": "comp_m10_cyst_granuloma", "title": "Radicular Cyst versus Periapical Granuloma (TOM p242-243)", "table": [
        ["Radicular cyst", "Over 1.5 cm; thin hyperostotic border more likely", "Straw colored fluid; intense albumin pattern"],
        ["Periapical granuloma", "Under 1.5 cm", "Faint to moderate albumin pattern"]]},
    {"id": "comp_m10_marsup_enuc", "title": "Marsupialization versus Enucleation (TOM p255-256)", "table": [
        ["Marsupialization", "Opened and packed; deeper lining left", "Preserves teeth and nerve; long aftercare"],
        ["Enucleation", "Whole cyst removed; primary closure", "Rapid healing; may weaken the mandible"]]},
]


# TOM Chapter 11 with DMR Chapter 26 (odontogenic tumors)
PRESETS.update({
    "om_m11_general_classification": {"title": "WHO (2005) Classification of Odontogenic Tumors (TOM p259-260)", "types": [
        _t10("Epithelium only", "Benign", "No Ectomesenchyme", "Ameloblastoma, squamous odontogenic tumor, Pindborg's tumor."),
        _t10("Epithelium with ectomesenchyme", "Benign", "With or Without Hard Tissue", "Ameloblastic fibroma group, odontoameloblastoma, adenomatoid odontogenic tumor, odontomas."),
        _t10("Ectomesenchyme", "Benign", "With or Without Epithelium", "Odontogenic fibroma, myxoma, benign cementoblastoma."),
        _t10("Odontogenic carcinoma", "Malignant", "Epithelial", "Malignant ameloblastoma, primary intraosseous carcinoma, carcinoma in a cyst, clear cell tumor."),
        _t10("Odontogenic sarcoma", "Malignant", "Mesenchymal", "Ameloblastic fibrosarcoma and fibrodentinosarcoma.")]},
    "om_m11_ameloblastoma": {"title": "Biopsy Types of Ameloblastoma (TOM p269-270)", "types": [
        _t10("Follicular", "Islands", "Columnar Rim", "Small discrete islands with peripheral cuboidal and columnar cells."),
        _t10("Plexiform", "Network", "Strands", "Interconnecting strands with stellate reticulum-like cells between."),
        _t10("Acanthomatous", "Squamous", "Keratin", "Squamous metaplasia with keratin in the center of islands."),
        _t10("Granular", "Eosinophilic", "Coarse Granules", "Stellate reticulum cells become coarsely granular."),
        _t10("Basal", "Baseloid", "Dark Cells", "Baseloid pattern."),
        _t10("Unicystic", "Cystic", "Second to Third Decade", "Resembles a dentigerous cyst with ameloblastic changes.")]},
    "om_m11_types_of_ameloblastoma": {"title": "Types of Ameloblastoma by Site (TOM p267-271)", "types": [
        _t10("Peripheral", "Soft Tissue", "Gingiva", "Nodule 3 mm to 2 cm, saucer-shaped erosion, simple excision."),
        _t10("Mural", "Cyst Wall", "Dentigerous Cyst", "Unilocular radiolucency from the cyst lining."),
        _t10("Unicystic", "Young", "Ramus Expansion", "2nd and 3rd decades."),
        _t10("Desmoplastic", "Eversole 1984", "Anterior Maxilla", "Mixed density with minute flecks of bone."),
        _t10("Pituitary", "Under 25 Years", "Suprasellar", "Craniopharyngioma, diabetes insipidus."),
        _t10("Long bones", "Tibia", "Implanted Epithelium", "Sometimes aggressive and metastasizing.")]},
    "om_m11_ceot_pindborg": {"title": "Radiographic Appearances of CEOT (TOM p261-262; DMR p566-567)", "types": [
        _t10("Early", "Radiolucent", "Pericoronal", "Radiolucency around the crown of an unerupted tooth."),
        _t10("Trabeculated", "Honeycomb", "Multilocular", "Small irregular trabeculae cross in many directions."),
        _t10("Driven snow", "Mixed", "Foci Near Crown", "Scattered foci of varying size and density."),
        _t10("Dense", "Mostly Radiopaque", "Mineralized Product", "Mineralization of amorphous proteinaceous material.")]},
    "om_m11_aot_squamous": {"title": "Types of Adenomatoid Odontogenic Tumor (DMR p568)", "types": [
        _t10("Central follicular", "73 Percent", "Embedded Tooth", "Surrounds an unerupted tooth, most often a canine."),
        _t10("Central extrafollicular", "Central", "No Embedded Tooth", "Hard to separate from the calcifying odontogenic cyst."),
        _t10("Peripheral", "Very Uncommon", "Gingiva", "Extraosseous tumor on the gingiva.")]},
    "om_m11_ameloblastic_mixed_tumors": {"title": "Mixed Ameloblastic Tumors (TOM p260-282; DMR p583-585)", "types": [
        _t10("Ameloblastic fibroma", "Radiolucent", "No Hard Tissue", "Under 20 years; curettage, excise recurrence."),
        _t10("Ameloblastic fibro-odontoma", "Mixed", "Doughnut Opacities", "Mean 12 years; swelling and unerupted tooth."),
        _t10("Ameloblastic odontoma", "Mixed or Opaque", "Ameloblastoma Inside", "Cortex destroyed; treat like ameloblastoma.")]},
    "om_m11_odontoma": {"title": "Radiographic Types of Odontoma (TOM p264-265; DMR p590-592)", "types": [
        _t10("Compound", "Denticles", "Upper Canine", "Many tooth-like structures, each with its own dark line."),
        _t10("Complex", "Solid Mass", "Lower Molars", "Dense mass equal to or greater than tooth density."),
        _t10("Cystic complex", "Mass in a Cyst", "No Unerupted Tooth", "Solid mass in a corticated cystic cavity."),
        _t10("Cystic compound", "Denticles in a Cyst", "White Specks", "Numerous opacities within a corticated cavity."),
        _t10("Dilated", "Doughnut", "Single", "Calcified structure with a radiolucent center.")]},
    "om_m11_enameloma_dentinoma": {"title": "Odontomes of a Single Tissue (TOM p263)", "types": [
        _t10("Enameloma", "Ectodermal", "Enamel", "Pearl at the upper molar furcation."),
        _t10("Dentinoma", "Mesodermal", "Dentin", "Painful swelling at the crown of an impacted lower molar."),
        _t10("Cementoma", "Mesodermal", "Cementum", "Periapical, described as periapical cemental dysplasia.")]},
    "om_m11_odontogenic_myxoma": {"title": "Radiographic Patterns of Odontogenic Myxoma (TOM p272; DMR p586)", "types": [
        _t10("Tennis racket", "Classic", "Right Angles", "Small uniform locules with straight septa."),
        _t10("Step ladder", "DMR Term", "Thin Etched", "Straight thin septa crossing the lesion."),
        _t10("Soap bubble", "Exceptional", "Fine Septa", "Fine septa cross the radiolucent area."),
        _t10("Cyst-like", "Unilocular", "Pericoronal", "With an impacted tooth; crenated margin.")]},
    "om_m11_odontogenic_fibromas": {"title": "Odontogenic Fibromas (TOM p273-278; DMR p581-583)", "types": [
        _t10("Peripheral", "Gingiva", "Peak 13 Years", "Sessile or pedunculated, calcified foci, simple excision."),
        _t10("Central, simple", "Bone", "Sparse Rests", "Mature fibrous tissue with scattered epithelial rests."),
        _t10("Central, WHO type", "Bone", "More Cellular", "More rests and calcifications."),
        _t10("Granular cell", "Over 40", "Eosinophilic", "Painless mandibular radiolucency; no recurrence.")]},
    "om_m11_keratocystic_odontogenic_tumor": {"title": "Management of KCOT (TOM p277)", "types": [
        _t10("Enucleation", "Standard", "Vigorous Curettage", "Whole cyst removed, periodic examination."),
        _t10("Peripheral osteotomy", "Adjunct", "Bony Cavity", "Reduces chances of recurrence."),
        _t10("Chemical cauterization", "Adjunct", "Carnoy's Solution", "Frees the cyst from the bony wall."),
        _t10("Decompression", "Conservative", "Polyethylene Tube", "Drain kept in the bony cavity.")]},
    "om_m11_cemental_dysplasia": {"title": "Stages of Periapical Cemental Dysplasia (TOM p278-279; DMR p572)", "types": [
        _t10("Stage I", "Radiolucent", "Fibrous", "Circumscribed radiolucency at the apex of a vital tooth."),
        _t10("Stage II", "Mixed", "Cementoblastic", "Small radiopacities coalesce within the radiolucency."),
        _t10("Stage III", "Radiopaque", "Mature", "Complete opacification with a radiolucent capsule."),
        _t10("Florid", "Widespread", "Three or Four Quadrants", "Cotton wool masses above the inferior alveolar canal.")]},
    "om_m11_cementoblastoma_ossifying_fibroma": {"title": "Forms of Ossifying Fibroma (DMR p577)", "types": [
        _t10("Ossifying", "Form 1", "Bone", "Bone is the predominant calcified product."),
        _t10("Cementifying, psammomatoid", "Form 2", "Cementum", "Cementum is the predominant product; amorphous cementicles."),
        _t10("Aggressive juvenile", "Form 3", "First Two Decades", "Rapid growth and severe deformity."),
        _t10("Multiple", "Form 4", "Several", "Multiple ossifying fibromas."),
        _t10("Familial", "Form 5", "Gigantiform", "Familial gigantiform cementoma.")]},
    "om_m11_malignant_ameloblastoma_sarcomas": {"title": "Malignant Odontogenic Tumors Other Than Primary Intraosseous Carcinoma (TOM p282-286)", "types": [
        _t10("Malignant ameloblastoma", "Metastasis", "Same Histology", "Mandible, males, mean 28 to 32 years."),
        _t10("Ameloblastic carcinoma", "Malignant Cells", "Changed Histology", "Obvious malignant transformation."),
        _t10("Ameloblastic fibrosarcoma", "Mesenchyme", "Painful", "Radical resection; recurrence common."),
        _t10("Ameloblastic odontosarcoma", "Hard Tissue", "Dysplastic Dentin", "As fibrosarcoma with limited dentin and enamel."),
        _t10("Odontogenic fibrosarcoma", "Mesenchyme", "Fleshy Bulky", "Radical removal; poor prognosis."),
        _t10("Clear cell carcinoma", "Epithelial", "Women Over 60", "Extensive resection; nodes and lungs.")]},
    "om_m11_primary_intraosseous_carcinoma": {"title": "Types of Primary Intraosseous Carcinoma (TOM p284)", "types": [
        _t10("From a cyst", "Type 1", "Odontogenic Cyst", "Epithelial dysplasia in the cyst lining."),
        _t10("From ameloblastoma", "Type 2", "Well or Poorly Differentiated", "Malignant ameloblastoma or ameloblastic carcinoma."),
        _t10("De novo", "Type 3", "Epithelial Residues", "Keratinizing or non-keratinizing.")]},
})

SPOTTERS.extend([
    {"id": "spot_m11_soap", "title": "Soap Bubble Radiolucency at the Angle of the Mandible", "clue": "Adult with painless facial asymmetry; multilocular corticated lesion of the molar ramus area with resorbed roots and an egg-shell cortex.",
     "diagnosis": "Ameloblastoma.", "viva_pearl": "Its actual margin lies beyond the radiological margin, so curettage makes recurrence inevitable (TOM p268, p271)."},
    {"id": "spot_m11_racket", "title": "Tennis Racket Septa with a Missing Tooth", "clue": "Young woman, lesion running along the mandibular body with thin straight septa at right angles and a congenitally missing premolar.",
     "diagnosis": "Odontogenic myxoma.", "viva_pearl": "Loose consistency makes enucleation difficult; resect with surrounding bone (TOM p272-273)."},
    {"id": "spot_m11_snow", "title": "Driven Snow Around an Unerupted Lower Molar", "clue": "Mixed lesion with scattered radiopaque foci gathered close to the crown of an unerupted mandibular molar.",
     "diagnosis": "Calcifying epithelial odontogenic tumor (Pindborg's tumor).", "viva_pearl": "Biopsy shows Liesegang rings (TOM p262; DMR p567)."},
    {"id": "spot_m11_spoke", "title": "Round Opacity Fused to a Lower First Molar Root", "clue": "Painful vital tooth, wheel spoke radiopaque mass with a dark halo, root outline lost.",
     "diagnosis": "Benign cementoblastoma (true cementoma).", "viva_pearl": "A radiolucent halo rules out chronic focal sclerosing osteomyelitis (TOM p280-281)."},
])

PAIRS.extend([
    {"id": "comp_m11_amelo_kcot", "title": "Ameloblastoma versus Keratocystic Odontogenic Tumor (TOM p267-277)", "table": [
        ["Ameloblastoma", "Expands bone; egg-shell cortex; usually multilocular", "Resection or peripheral osteotomy"],
        ["Keratocystic odontogenic tumor", "Grows along the bone with little expansion; cloudy", "Enucleation, osteotomy, Carnoy's solution"]]},
    {"id": "comp_m11_compound_complex", "title": "Compound versus Complex Odontoma (TOM p264-266)", "table": [
        ["Compound", "Tooth-like denticles; anterior maxilla", "Twice as common"],
        ["Complex", "One disorganized mass; mandibular molars", "Mature tubular dentin on biopsy"]]},
    {"id": "comp_m11_of_fd", "title": "Ossifying Fibroma versus Fibrous Dysplasia (DMR p579-580)", "table": [
        ["Cemento-ossifying fibroma", "Capsule; concentric growth from an epicenter", "Teeth displaced and resorbed"],
        ["Fibrous dysplasia", "Ill-defined; blends with normal bone", "Root resorption rare; bone shape kept"]]},
])


# TOM Chapter 12 with DMR Chapter 26 (non-odontogenic tumors)
PRESETS.update({
    "om_m12_characteristics_classification": {"title": "Benign Tumors by Tissue of Origin (TOM p289)", "types": [
        _t10("Epithelial", "Surface", "Papilloma", "Papilloma, keratoacanthoma, squamous acanthoma, nevus."),
        _t10("Fibrous", "Connective", "Fibroma", "Fibroma, epulis, histiocytoma, desmoplastic fibroma, myxoma."),
        _t10("Bone and cartilage", "Hard Tissue", "Osteoma | Chondroma", "Osteoma, osteoid osteoma, osteoblastoma, tori, chondroma."),
        _t10("Vascular", "Vessels", "Hemangioma", "Hemangioma, lymphangioma, fistula, glomus tumor."),
        _t10("Neural and muscle", "Nerve | Muscle", "Neurofibroma", "Neurofibroma, neurolemmoma, leiomyoma, rhabdomyoma.")]},
    "om_m12_papilloma_keratoacanthoma": {"title": "Benign Epithelial Growths (TOM p289-291)", "types": [
        _t10("Squamous papilloma", "Oral", "Cauliflower", "Pedunculated, white or grayish pink."),
        _t10("Basal cell papilloma", "Skin", "Senile Wart", "Trunk, face, arms, armpits."),
        _t10("Verruciform xanthoma", "Foam Cells", "Gingiva", "Slightly elevated, verruciform, middle-aged women."),
        _t10("Keratoacanthoma", "Self-Healing", "Keratin Plug", "Dome-shaped lesion of sun exposed skin and lip.")]},
    "om_m12_melanocytic_nevus": {"title": "Types of Nevus (TOM p291-293)", "types": [
        _t10("Junctional", "Acquired", "Basal Layer", "Flat brown to black macule."),
        _t10("Compound", "Acquired", "Two Levels", "Slightly elevated soft papule."),
        _t10("Intradermal", "Acquired", "Dermis", "May lack pigment, hair from surface."),
        _t10("Congenital", "Birth", "Hypertrichosis", "Plaque from 1 cm to a garment nevus."),
        _t10("Blue", "Deep", "Jadassohn-Tieche", "Blue tint, unchanged for life."),
        _t10("Halo", "Immune", "Pale Ring", "Second decade, trunk."),
        _t10("Spitz", "Children", "Under 6 mm", "Dome-shaped, pink to reddish brown.")]},
    "om_m12_fibroma_epulis": {"title": "Reactive Fibrous Growths (TOM p293-297)", "types": [
        _t10("Fibroma", "Irritation", "Dome-Shaped", "Gingiva, tongue, cheek, palate."),
        _t10("Epulis fissuratum", "Denture", "Rolls and Groove", "Vestibule along the flange."),
        _t10("Leaf-like denture fibroma", "Denture", "Hard Palate", "Flattened pink mass."),
        _t10("Fibrous epulis", "Calculus", "Interdental Papilla", "Females 4:1."),
        _t10("Giant cell fibroma", "No Irritation", "Under 1 cm", "Multinucleated giant fibroblasts.")]},
    "om_m12_desmoplastic_other_fibrous": {"title": "Less Common Fibrous Lesions (TOM p295-298)", "types": [
        _t10("Desmoplastic fibroma", "Bone", "Aggressive", "Thick septa, perforated cortex."),
        _t10("Fibrous histiocytoma", "Dermis", "Cartwheel", "Locally aggressive, displaces teeth."),
        _t10("Myofibroma", "Rapid", "Spindle Cells", "Lips, cheeks, tongue."),
        _t10("Focal mucinosis", "Gingiva", "Hyaluronic Acid", "Sessile nodule of normal color."),
        _t10("Myxofibroma", "Softer", "Myxomatous", "Palate, lip, gingiva."),
        _t10("Myxoma", "Recurs", "Mucoid", "Tongue, buccal mucosa, retromolar.")]},
    "om_m12_cartilage_tumors": {"title": "Cartilage Tumors (TOM p298-304)", "types": [
        _t10("Enchondroma", "Central", "Mottled", "Deep in bone, commonest type."),
        _t10("Ecchondroma", "Surface", "Mandibular Notch", "Coronoid at a less steep angle."),
        _t10("Chondroblastoma", "Codman", "Epiphysis", "Painless, under 25 years, males 2:1."),
        _t10("Chondromyxoid fibroma", "Painful", "Metaphysis", "Central radiopacity, 1 to 6 cm."),
        _t10("Osteochondroma", "Choristoma", "Drumstick", "Coronoid, condyle, tongue.")]},
    "om_m12_lipoma": {"title": "Types of Lipoma (TOM p299-301)", "types": [
        _t10("Encapsulated", "Commonest", "Well-Defined", "Solitary, soft, yellow."),
        _t10("Diffuse", "Pseudolipoma", "Not Typical", "Lacks typical features."),
        _t10("Lipomatosis", "Multiple", "Dercum's Disease", "Neck masses in men, painful deposits in women."),
        _t10("Lipoblastomatosis", "Infants", "Fetal Fat", "Not a true neoplasm."),
        _t10("Hibernoma", "Brown Fat", "Multivacuolated", "Not reported in the mouth.")]},
    "om_m12_osteoma_gardner": {"title": "Osteoma by Structure and Origin (TOM p301; DMR p596)", "types": [
        _t10("Ivory", "Compact", "Homogeneous", "Males over 40; ramus and inferior border."),
        _t10("Cancellous", "Trabecular", "Alveolar Process", "Females; continuous with parent bone."),
        _t10("Combination", "Mixed", "Both", "Compact and cancellous bone."),
        _t10("Osteomatosis", "Multiple", "Gardner's", "Mandible, frontal and maxillary sinus.")]},
    "om_m12_osteoid_osteoma_osteoblastoma": {"title": "Osteoblastic Lesions (TOM p302-304)", "types": [
        _t10("Osteoid osteoma", "Under 2 cm", "Night Pain", "Nidus, sclerotic rim, relieved by aspirin."),
        _t10("Osteoblastoma", "Over 2 cm", "Not Aspirin", "Sun-ray or granular, vertebrae and sacrum."),
        _t10("Aggressive osteoblastoma", "Older", "Severe Pain", "Locally aggressive behavior.")]},
    "om_m12_tori_exostosis_enostosis": {"title": "Types of Torus Palatinus (TOM p305)", "types": [
        _t10("Flat", "Broad Base", "Smooth", "Even on both sides of the midline."),
        _t10("Spindle", "Midline Ridge", "Raphe", "Ridge along the palatal raphe."),
        _t10("Nodular", "Multiple", "Separate Bases", "Midline groove may form."),
        _t10("Lobular", "Single Base", "Lobulated", "Sessile or pedunculated.")]},
    "om_m12_hemangioma": {"title": "Types of Hemangioma (TOM p307-309)", "types": [
        _t10("Central", "Bone", "Pumping Tooth", "Throbbing pain, bruit, gingival bleeding."),
        _t10("Strawberry", "Capillary", "Involutes", "Dark red hemisphere, gone by 7 to 8 years."),
        _t10("Port-wine stain", "Capillary", "Blanches", "Purple-red macule of the face."),
        _t10("Salmon patch", "Capillary", "First Year", "Forehead, occiput, midline."),
        _t10("Cavernous", "Dilated Spaces", "Compressible", "Lips, tongue, buccal mucosa, palate."),
        _t10("Plexiform", "Arterial", "Earthworms", "Pulsatile, tortuous thick veins.")]},
    "om_m12_sturge_weber_telangiectasia": {"title": "Sturge-Weber: Roach Scale (TOM p312)", "types": [
        _t10("Type I", "Face and Brain", "Glaucoma", "Facial and leptomeningeal angioma."),
        _t10("Type II", "Face Only", "Some Glaucoma", "No CNS involvement."),
        _t10("Type III", "Brain Only", "No Glaucoma", "Isolated leptomeningeal angioma.")]},
    "om_m12_lymphangioma_av_fistula": {"title": "Lymphatic and Shunt Lesions (TOM p313-314)", "types": [
        _t10("Lymphangioma simplex", "Capillary", "Small Blisters", "Slightly elevated patches."),
        _t10("Cavernous lymphangioma", "Dilated", "Tongue", "Grape-like projections."),
        _t10("Cystic hygroma", "Cystic", "Neck", "Large, translucent."),
        _t10("Cirsoid aneurysm", "Shunt", "Tortuous Mass", "Small vessels between larger ones."),
        _t10("Varicose aneurysm", "Shunt", "Sac", "Endothelium-lined."),
        _t10("Aneurysmal varix", "Shunt", "Direct", "Artery opens into vein.")]},
    "om_m12_glomus_angiofibroma_neuroblastoma": {"title": "Rare Vascular and Nasal Tumors (TOM p315-317)", "types": [
        _t10("Glomus tumor", "Painful", "Under Nails", "Deep red to blue, under 1 cm."),
        _t10("Hemangiopericytoma", "Painless", "Pericytes", "Firm nodule, rapid growth."),
        _t10("Nasopharyngeal angiofibroma", "Boys", "Epistaxis", "Antral wall bowed forward."),
        _t10("Olfactory neuroblastoma", "Neural Crest", "Kadish A to C", "Bleeds profusely, bimodal age.")]},
    "om_m12_neurofibroma_neurofibromatosis": {"title": "Signs of Neurofibromatosis (TOM p318; DMR p607-608)", "types": [
        _t10("Cafe au lait spots", "Skin", "Smooth Edge", "Yellowish tan to dark brown macules."),
        _t10("Crowe's sign", "Axilla", "Freckling", "Brown spots in the armpit."),
        _t10("Lisch nodules", "Eye", "Iris", "Translucent brown pigmentation."),
        _t10("Neurofibromas", "Nodules", "Bags of Worms", "Sessile or pedunculated."),
        _t10("Jaw changes", "Mandible", "Coronoid Notch", "Enlarged notch, long condylar neck, thin ramus.")]},
    "om_m12_schwannoma_neuroma_mnti": {"title": "Neural Tumors (TOM p320-322)", "types": [
        _t10("Schwannoma", "Schwann Cells", "Antoni A and B", "Fusiform canal, non-productive aspirate."),
        _t10("Traumatic neuroma", "Reactive", "Severe Pain", "Mental foramen, history of injury."),
        _t10("Palisaded neuroma", "Reactive", "Hard Palate", "Dome shaped papule under 1 cm."),
        _t10("Ganglioneuroma", "Differentiated", "Nerve Bundles", "Slower than neuroblastoma."),
        _t10("Melanotic neuroectodermal tumor", "Infant", "Blue Black", "Anterior maxilla, raised VMA.")]},
    "om_m12_muscle_granular_teratoma": {"title": "Muscle Tumors and Teratoma (TOM p322-326)", "types": [
        _t10("Leiomyoma", "Smooth Muscle", "Pedunculated", "Small, superficial, normal color."),
        _t10("Rhabdomyoma", "Striated", "Males 2:1", "Floor of mouth, tongue, soft palate."),
        _t10("Granular cell tumor", "Tongue", "Abrikossoff", "Submucosal nodule, females."),
        _t10("Teratoma", "Three Layers", "Epignathus", "Present at birth, palate.")]},
    "om_m12_giant_cell_lesions": {"title": "Giant Cell Lesions (TOM p324-326; DMR p608-613)", "types": [
        _t10("Giant cell tumor", "Long Bones", "Egg Shell", "Women, 3rd and 4th decades."),
        _t10("Central granuloma", "Mandible", "Crosses Midline", "Wispy septa, not corticated."),
        _t10("Reparative granuloma", "Young", "May Regress", "Undulating, poorly defined margin."),
        _t10("Peripheral granuloma", "Gingiva", "Hourglass", "Cupping of edentulous bone."),
        _t10("Hyperparathyroidism", "Systemic", "Serum Calcium", "Generalized loss of lamina dura.")]},
    "om_m12_inflammatory_hyperplasias": {"title": "Inflammatory Hyperplasias (TOM p327-331)", "types": [
        _t10("Pyogenic granuloma", "Gingiva", "Bleeds", "Females 11 to 40, calculus, trauma."),
        _t10("Pregnancy tumor", "Third Month", "Regresses", "Endocrine alteration and minor trauma."),
        _t10("Parulis", "Sinus Opening", "Pus", "Maxillary labial and buccal mucosa."),
        _t10("Papillary hyperplasia", "Denture", "Cobblestone", "Palate, 3 to 4 percent of wearers."),
        _t10("Epulis granulomatosa", "Socket", "Bone Spicules", "Dark red, within 2 weeks."),
        _t10("Nodular fasciitis", "Pseudosarcoma", "Up to 4 cm", "4th and 5th decades.")]},
})

SPOTTERS.extend([
    {"id": "spot_m12_pump", "title": "Honeycomb Radiolucency with a Pumping Tooth", "clue": "Young woman with throbbing jaw pain, bleeding around the necks of the molars and a tooth that rebounds after being pressed into its socket.",
     "diagnosis": "Central hemangioma.", "viva_pearl": "Aspirate before any surgery; rash excision can cause fatal blood loss (TOM p307, p311)."},
    {"id": "spot_m12_target", "title": "Small Target-Like Lesion in the Mandibular Body", "clue": "Boy of 12 with severe night pain relieved by aspirin; 1 cm nidus with a calcified center, sclerotic rim and thickened cortex.",
     "diagnosis": "Osteoid osteoma.", "viva_pearl": "The tumor secretes prostaglandins; osteoblastoma pain is not relieved by aspirin (TOM p302-304)."},
    {"id": "spot_m12_drum", "title": "Drumstick Coronoid Process", "clue": "Woman of 30 with painful, difficult mouth opening and an enlarged coronoid that indents the maxilla.",
     "diagnosis": "Osteochondroma of the coronoid process.", "viva_pearl": "Most likely a choristoma, developmental in origin (TOM p304)."},
    {"id": "spot_m12_tram", "title": "Tram-Track Calcification of the Skull", "clue": "Port-wine stain in the trigeminal distribution, seizures and glaucoma.",
     "diagnosis": "Sturge-Weber syndrome (encephalotrigeminal angiomatosis).", "viva_pearl": "Plan for hemorrhage in dental treatment (TOM p312-313)."},
    {"id": "spot_m12_cgcg", "title": "Anterior Mandibular Lesion Crossing the Midline", "clue": "Adolescent with painless swelling, wispy septa, uneven bossing of the buccal cortex and vital mobile teeth.",
     "diagnosis": "Central giant cell granuloma.", "viva_pearl": "Exclude hyperparathyroidism with serum calcium (DMR p610-611)."},
])

PAIRS.extend([
    {"id": "comp_m12_torus", "title": "Torus Palatinus versus Torus Mandibularis (TOM p305-306)", "table": [
        ["Torus palatinus", "Midline of the hard palate; 20 percent; females twice as often", "Flat, spindle, nodular, lobular"],
        ["Torus mandibularis", "Lingual, above the mylohyoid line, premolars; 8 percent", "Usually bilateral; linked to bruxism"]]},
    {"id": "comp_m12_oo_ob", "title": "Osteoid Osteoma versus Osteoblastoma (TOM p302-304)", "table": [
        ["Osteoid osteoma", "Under 2 cm; severe night pain relieved by aspirin", "Complete excision"],
        ["Osteoblastoma", "Over 2 cm; less painful, not relieved by aspirin", "Curettage and conservative excision"]]},
    {"id": "comp_m12_neural_vascular", "title": "Neural versus Vascular Lesion of the Mandibular Canal (TOM p319-321)", "table": [
        ["Neural", "Localized, concentric, fusiform enlargement", "Schwannoma, neurofibroma"],
        ["Vascular", "Whole canal enlarged; serpiginous path", "Hemangioma, arteriovenous fistula"]]},
])


# ---------------------------------------------------------------- TOM Chapter 13 with DMR Chapter 27 (malignant tumors)

PRESETS.update({
    "om_m13_characteristics_classification": {"title": "Malignant Tumors by Tissue of Origin (TOM p334-335; DMR p615)", "types": [
        _t10("Epithelial", "Carcinoma", "Commonest", "Squamous cell carcinoma leads the group."),
        _t10("Connective tissue", "Sarcoma", "Posterior Jaw", "Bone, cartilage, fibrous, fat, muscle, vessel."),
        _t10("Lymphoid", "Lymphoma", "Leukemia", "Hodgkin's, non-Hodgkin's, Burkitt's."),
        _t10("Plasma cell", "Myeloma", "Marrow", "Multiple myeloma and plasmacytoma."),
        _t10("Metastatic", "Secondary", "Distant Primary", "Posterior mandible is favored.")]},
    "om_m13_etiology_risk_factors": {"title": "Risk Factors of Oral Cancer (TOM p335-336)", "types": [
        _t10("Tobacco", "Major", "Nitrosamine", "Direct contact or salivary pooling."),
        _t10("Alcohol", "Contributing", "Permeability", "Dehydrates the mucosa."),
        _t10("Sunlight", "Minor", "Lip", "Fair skinned outdoor workers."),
        _t10("Viruses", "Infective", "HSV, HPV, HIV", "Three viruses are linked."),
        _t10("Vitamin A lack", "Nutritional", "Mucosa", "Deficiency predisposes.")]},
    "om_m13_oscc_clinical": {"title": "Oral Squamous Cell Carcinoma by Site (TOM p336-339)", "types": [
        _t10("Tongue", "Commonest", "Lateral Border", "Posterior and lateral borders."),
        _t10("Floor of mouth", "Midline", "Slurred Speech", "Often spreads to the opposite nodes."),
        _t10("Buccal mucosa", "Quid Site", "Third Molar", "At or below the occlusal line."),
        _t10("Labial mucosa", "Khaini", "Lower Lip", "Where tobacco lime is held."),
        _t10("Palate", "Reverse Smoking", "Females", "May reach pillar, uvula and nasal cavity."),
        _t10("Oropharynx", "Dysphagia", "Ear Pain", "Usually large when found.")]},
    "om_m13_oscc_radiology_management": {"title": "Reading the Bone (TOM p340-341; DMR p623)", "types": [
        _t10("Erosion", "Smooth", "Saucer", "Bone worn from outside."),
        _t10("Invasion", "Ragged", "Bays", "Finger-like extensions and promontories."),
        _t10("Floating teeth", "No Support", "Lucent Mass", "Bone gone, teeth left hanging."),
        _t10("Canal change", "Nerve", "Cortex Lost", "Widens, then loses its boundary."),
        _t10("Periosteum", "No Reaction", "Key Point", "Separates it from osteomyelitis.")]},
    "om_m13_early_detection_aids": {"title": "Aids to Early Detection (DMR p626-629)", "types": [
        _t10("Toluidine blue", "Dye", "DNA", "Malignant tissue turns blue."),
        _t10("Lugol's iodine", "Dye", "Glycogen", "Malignant tissue stays pale."),
        _t10("Vizilite", "Light", "Acetic Acid", "Abnormal epithelium looks white."),
        _t10("Exfoliative cytology", "Smear", "Class I to V", "IV and V make biopsy mandatory."),
        _t10("Oral CDx", "Brush", "Computer", "Negative, positive or atypical.")]},
    "om_m13_odontogenic_central_carcinomas": {"title": "Carcinomas Inside the Jaw (DMR p620-622, p649)", "types": [
        _t10("Malignant ameloblastoma", "Metastasis", "Looks Benign", "Nodes, lungs, spine and others."),
        _t10("Primary intraosseous", "Rests", "Normal Mucosa", "Tooth bearing parts only."),
        _t10("Carcinoma in a cyst", "Dull Pain", "Cortex Lost", "Starts round and corticated."),
        _t10("Clear cell carcinoma", "Women", "Over 60", "Odontogenic origin."),
        _t10("Central mucoepidermoid", "Corticated", "Above Canal", "Soap bubble, looks benign.")]},
    "om_m13_metastatic_carcinoma": {"title": "Two Types of Jaw Metastasis (TOM p342-343; DMR p631)", "types": [
        _t10("Osteolytic", "Lucent", "Moth Eaten", "Most carcinomas."),
        _t10("Osteoblastic", "Mixed", "Salt and Pepper", "Prostate, breast; also thyroid.")]},
    "om_m13_basal_cell_carcinoma": {"title": "Clinical Types of Basal Cell Carcinoma (TOM p343-344)", "types": [
        _t10("Nodular", "Classic", "Rolled Edge", "Crusts, heals and breaks down again."),
        _t10("Pigmented", "Dark", "Color", "Pigmented form of the tumor."),
        _t10("Sclerosing", "Morpheaform", "Scar-Like", "Mohs surgery suits it."),
        _t10("Superficial", "Patch", "Psoriasis-Like", "May be mistaken for psoriasis."),
        _t10("Nevoid", "Syndrome", "Associated", "Occurs as part of a syndrome.")]},
    "om_m13_malignant_melanoma": {"title": "Four Types of Melanoma (TOM p345-346)", "types": [
        _t10("Superficial spreading", "Commonest", "Sun Exposed Skin", "Tan to black macule."),
        _t10("Nodular", "Men", "Head and Neck", "Delineated nodule."),
        _t10("Lentigo maligna", "Women", "Malar Area", "Ill-defined macule."),
        _t10("Acral lentiginous", "Mouth", "Palms, Soles", "Dark irregular macule.")]},
    "om_m13_verrucous_spindle_carcinoma": {"title": "Verrucous and Spindle Lesions (TOM p347-349)", "types": [
        _t10("Verrucous hyperplasia", "Above", "Not Invasive", "Folds stand above the mucosa."),
        _t10("Verrucous carcinoma", "Below", "Pushing Margin", "White pebbly folds with clefts."),
        _t10("Spindle cell carcinoma", "Lane Tumor", "Polypoid", "Often after radiotherapy.")]},
    "om_m13_adenoid_transitional_nasopharyngeal": {"title": "Less Common Carcinomas (TOM p344-345, p349)", "types": [
        _t10("Adenoid squamous", "Lower Lip", "Good Prognosis", "Adenoacanthoma."),
        _t10("Transitional cell", "Hidden Primary", "Mean 44 Years", "Tonsil, tongue base, nasopharynx."),
        _t10("Nasopharyngeal", "Epstein-Barr", "Neck Node", "Hearing loss; salt fish."),
        _t10("Multicentric", "Many Primaries", "10 Percent", "Alcoholics and heavy smokers.")]},
    "om_m13_fibrosarcoma_soft_tissue": {"title": "Soft Tissue Sarcomas (TOM p349-352)", "types": [
        _t10("Fibrosarcoma", "Collagen", "Marrow Spread", "Elongated, ragged lucency."),
        _t10("Malignant fibrous histiocytoma", "Storiform", "Six Types", "Pinwheel spindle cells."),
        _t10("Synovial sarcoma", "Biphasic", "Mean 19 Years", "Slit-like clefts."),
        _t10("Liposarcoma", "Lipoblasts", "Cheek", "Soft, normal or yellow in color.")]},
    "om_m13_chondrosarcoma": {"title": "Subtypes of Chondrosarcoma (TOM p352-354; DMR p634)", "types": [
        _t10("Primary", "Cartilage", "De Novo", "Arises directly from cartilage."),
        _t10("Secondary", "Benign Tumor", "Change", "Within a benign cartilaginous tumor."),
        _t10("Clear cell, myxoid, dedifferentiated", "Subtypes", "Craniofacial", "Listed by DMR."),
        _t10("Mesenchymal", "Aggressive", "10 to 30 Years", "Maxilla, poor prognosis.")]},
    "om_m13_osteosarcoma": {"title": "Radiographic Types of Osteosarcoma (TOM p354-355)", "types": [
        _t10("Osteolytic", "No Bone", "Moth Eaten", "Spiking root resorption."),
        _t10("Mixed", "Some Bone", "Honeycomb", "Strands of tumor bone."),
        _t10("Osteoblastic", "Excess Bone", "Dense", "Granular, sclerosing type."),
        _t10("Parosteal", "On the Cortex", "Slow", "Short stalk; periosteum not lifted."),
        _t10("Periosteal", "Within the Cortex", "Aggressive", "Periosteum lifted.")]},
    "om_m13_ewings_sarcoma": {"title": "Theories of Origin of Ewing's Sarcoma (TOM p356)", "types": [
        _t10("Endothelial", "Vessel", "Theory", "Origin from endothelium."),
        _t10("Neuroblastoma deposit", "Neural", "Theory", "Secondary from neuroblastoma."),
        _t10("Reticulum cell", "Marrow", "Theory", "Reticulum cell lining."),
        _t10("Metastatic", "Secondary", "Theory", "Spread from elsewhere.")]},
    "om_m13_vascular_neural_malignancies": {"title": "Vascular and Neural Malignancies (TOM p357-358)", "types": [
        _t10("Hemangioendothelioma", "Endothelium", "Dark Red", "Bleeds after slight trauma."),
        _t10("Angiosarcoma", "Vessel", "Scalp", "Bleeds spontaneously."),
        _t10("Neuroblastoma", "Under 5", "Spoke Wheel", "Adrenal; jaw usually metastatic."),
        _t10("Neurofibrosarcoma", "Nerve Sheath", "Dilated Canal", "Linked with neurofibromatosis.")]},
    "om_m13_muscle_alveolar_sarcomas": {"title": "Types of Rhabdomyosarcoma (TOM p359)", "types": [
        _t10("Pleomorphic", "Racquet Cells", "Strap, Ribbon", "Three cell shapes."),
        _t10("Alveolar", "Septa", "Dropping Off", "Cells float in the spaces."),
        _t10("Embryonal", "Four Cells", "Children", "Four cell types are seen."),
        _t10("Botryoid", "Polypoid", "Fourth Type", "Listed with the other three.")]},
    "om_m13_hodgkins_lymphoma": {"title": "Ann Arbor Staging (TOM p360)", "types": [
        _t10("Stage I", "One Region", "Radiotherapy", "A single node region."),
        _t10("Stage II", "Same Side", "Radiotherapy", "Two or more regions, one side of the diaphragm."),
        _t10("Stage III", "Both Sides", "Chemotherapy", "Regions on both sides of the diaphragm."),
        _t10("Stage IV", "Diffuse", "Chemotherapy", "Liver or bone marrow."),
        _t10("Suffix B", "Symptoms", "Systemic", "Weight loss, fever, night sweats.")]},
    "om_m13_non_hodgkins_mycosis": {"title": "Lymphomas other than Hodgkin's (TOM p361-363)", "types": [
        _t10("Non-Hodgkin's", "B-Cell", "Widespread", "Tonsils, bluish palatal mass."),
        _t10("Primary lymphoma of bone", "One Bone", "Loose Teeth", "Mucosa stays intact."),
        _t10("Mycosis fungoides", "T-Cell", "Skin", "Eczematous, plaque and tumor stages."),
        _t10("Sezary syndrome", "T-Cell", "Erythroderma", "Dermatopathic T cell leukemia.")]},
    "om_m13_burkitts_lymphoma": {"title": "Forms of Burkitt's Lymphoma (TOM p363)", "types": [
        _t10("African", "Jaw 75 Percent", "Epstein-Barr", "More than one quadrant; molar area."),
        _t10("American", "Abdomen", "One Quadrant", "Abdominal involvement is more common.")]},
    "om_m13_leukemia_acute": {"title": "Classes of Acute Leukemia (TOM p364; DMR p645)", "types": [
        _t10("L1", "Pediatric", "Small Cells", "Round nuclei."),
        _t10("L2", "Adult", "Varied Size", "Cleft nuclei."),
        _t10("L3", "Burkitt's", "Large Cells", "Prominent nucleoli."),
        _t10("M1 to M3", "Granulocytic", "Auer Rods", "Myeloblastic and promyelocytic; rods in M2 and M3."),
        _t10("M4, M5", "Monocytic", "Monocytosis", "Myelomonocytic and monocytic."),
        _t10("M6, M7", "Erythroid, Platelet", "Myelofibrosis in M7", "Erythroleukemia and megakaryocytic.")]},
    "om_m13_chronic_leukemia_dental": {"title": "Stages of Chronic Lymphatic Leukemia (TOM p367)", "types": [
        _t10("Stage A", "Under Three", "No Anemia", "Fewer than three lymphoid areas."),
        _t10("Stage B", "Over Three", "No Anemia", "More than three lymphoid areas."),
        _t10("Stage C", "Any Number", "Anemia", "Anemia or thrombocytopenia.")]},
    "om_m13_multiple_myeloma_plasmacytoma": {"title": "Plasma Cell Tumors (TOM p368-370)", "types": [
        _t10("Multiple myeloma", "Many Bones", "Paraprotein", "Punched-out lesions, renal failure."),
        _t10("Solitary myeloma", "One Bone", "Normal Blood", "No anemia, normal serum protein."),
        _t10("Plasmacytoma", "Unifocal", "4000 cGy", "Destructive or expansile form.")]},
    "om_m13_radiotherapy_equipment": {"title": "Teletherapy Units (TOM p371)", "types": [
        _t10("Superficial X-ray", "50-140 kV", "Photoelectric", "Skin lesions only."),
        _t10("Orthovoltage", "250-350 kV", "Skin Maximum", "Palliative therapy."),
        _t10("Cobalt 60", "1.17-1.33 MeV", "5.27 Years", "Large penumbra."),
        _t10("Linear accelerator", "4-8 MeV", "Compton", "Skin sparing, narrow penumbra.")]},
    "om_m13_radiotherapy_planning": {"title": "Fractionation Schedules (TOM p374)", "types": [
        _t10("Hypofractionation", "Fewer", "10 of 600 Rads", "Palliation; injures late reacting tissue."),
        _t10("Hyperfractionation", "More", "5-6 Hours Apart", "Same total dose."),
        _t10("Accelerated", "Several a Day", "5-6 Hours Apart", "Fraction size unchanged."),
        _t10("Combined", "Mixed", "Under Study", "Permutations of the three.")]},
    "om_m13_surgery_new_therapies": {"title": "Operations for Oral Cancer (TOM p375)", "types": [
        _t10("En bloc resection", "One Specimen", "No Nodes", "Tumor with normal margins."),
        _t10("Radical neck resection", "Nodes", "Neck", "Lymphatics, muscles, veins, nerve, glands."),
        _t10("Commando operation", "Bone and Neck", "Composite", "Primary, bone and neck dissection."),
        _t10("Palliative", "Debulking", "Relief", "Pain, infection, airway obstruction.")]},
})

SPOTTERS.extend([
    {"id": "spot_m13_float", "title": "Teeth Floating in a Ragged Radiolucency", "clue": "Man of 60, quid chewer, with an indurated ulcer of the gingiva; the alveolar bone is lost with bays and finger-like extensions and no periosteal reaction.",
     "diagnosis": "Squamous cell carcinoma invading bone.", "viva_pearl": "No periosteal reaction, which separates it from osteomyelitis (TOM p340-341)."},
    {"id": "spot_m13_pdl", "title": "Symmetrical Widening of One Periodontal Ligament Space", "clue": "Man of 33 with a fast painful swelling and a numb lip; the ligament space is evenly widened and spicules stand out from the cortex.",
     "diagnosis": "Osteosarcoma.", "viva_pearl": "The ligament change is the earliest sign; serum alkaline phosphatase is raised (TOM p354-356)."},
    {"id": "spot_m13_punch", "title": "Punched-Out Lesions of the Skull", "clue": "Man of 60 with back pain, anemia and an enlarged tongue with garnet-colored nodules.",
     "diagnosis": "Multiple myeloma.", "viva_pearl": "Bence Jones protein in the urine; renal failure is the common cause of death (TOM p368-369)."},
    {"id": "spot_m13_balloon", "title": "Ballooned Jaw in a Child", "clue": "Child of 7 with a jaw swelling that grows rapidly, loose teeth, displaced tooth buds and lost lamina dura.",
     "diagnosis": "Burkitt's lymphoma.", "viva_pearl": "Starry sky histology; doubles in less than 24 hours (TOM p363-364)."},
    {"id": "spot_m13_onion", "title": "Onion Skin Layers with Fever", "clue": "Boy of 14 with attacks of jaw pain, fever and leukocytosis; ill-defined lucency with layered periosteal bone and no sequestra.",
     "diagnosis": "Ewing's sarcoma.", "viva_pearl": "Osteomyelitis would show sequestra (TOM p356-357)."},
    {"id": "spot_m13_gum", "title": "Boggy Bleeding Gingival Enlargement", "clue": "Young adult with sudden fever, pallor, petechiae, deep red swollen gingiva and toothache in sound teeth.",
     "diagnosis": "Acute leukemia.", "viva_pearl": "Toothache comes from leukemic infiltration of the pulp (TOM p365)."},
    {"id": "spot_m13_rodent", "title": "Facial Ulcer with a Rolled Edge", "clue": "Outdoor worker with an ulcer beside the nose that crusts, heals and breaks down again.",
     "diagnosis": "Basal cell carcinoma (rodent ulcer).", "viva_pearl": "Never arises in the mouth unless it invades from skin (TOM p343-344)."},
])

PAIRS.extend([
    {"id": "comp_m13_scc_osteo", "title": "Squamous Cell Carcinoma versus Osteomyelitis (TOM p341)", "table": [
        ["Squamous cell carcinoma", "Ragged margin, no periosteal reaction", "Indurated ulcer with rolled margin"],
        ["Osteomyelitis", "Periosteal reaction usually produced", "Signs of infection"]]},
    {"id": "comp_m13_hl_nhl", "title": "Hodgkin's versus Non-Hodgkin's Lymphoma (TOM p359-362)", "table": [
        ["Hodgkin's", "Reed-Sternberg cell; starts in one node group", "Radiotherapy, MOPP or ABVD"],
        ["Non-Hodgkin's", "B-lymphocyte; widespread at diagnosis", "Chemotherapy"]]},
    {"id": "comp_m13_cml_cll", "title": "Chronic Myeloid versus Chronic Lymphatic Leukemia (TOM p366-367)", "table": [
        ["Chronic myeloid", "35 to 60 years; splenomegaly, nodes normal", "Busulfan"],
        ["Chronic lymphatic", "Males over 45; rubbery nodes", "Chlorambucil"]]},
    {"id": "comp_m13_ortho_mega", "title": "Orthovoltage versus Megavoltage (TOM p371-372)", "table": [
        ["Orthovoltage", "Maximum at the skin; bone absorbs more", "More osteoradionecrosis"],
        ["Megavoltage", "Skin sparing; same dose to bone and soft tissue", "Less osteoradionecrosis"]]},
    {"id": "comp_m13_mets", "title": "Osteolytic versus Osteoblastic Metastasis (TOM p342-343)", "table": [
        ["Osteolytic", "Moth eaten radiolucency", "Most carcinomas"],
        ["Osteoblastic", "Salt and pepper, patchy sclerosis", "Prostate, breast; also thyroid"]]},
])


# ---------------------------------------------------------------- TOM Chapter 15 (orofacial pain)
PRESETS.update({
    "om_m15_definitions_types": {
        "title": "Types of Pain by Temporal Relationship (TOM p409)",
        "types": [
            {"name": "Intermittent", "badge": "Short", "hemodynamics": "Pain-Free Gaps", "summary": "Short pain separated by wholly pain-free periods."},
            {"name": "Protracted", "badge": "Days", "hemodynamics": "One Long Episode", "summary": "A painful episode that lasts for several days."},
            {"name": "Periodic", "badge": "Regular", "hemodynamics": "Recurring", "summary": "Regularly recurring episodes."},
            {"name": "Intractable", "badge": "Resistant", "hemodynamics": "No Response", "summary": "Does not respond to therapy."}
        ]
    },
    "om_m15_classification_acute_chronic": {
        "title": "Classification of Orofacial Pain (TOM p414-415)",
        "types": [
            {"name": "Neuropathic, paroxysmal", "badge": "V | VII | IX", "hemodynamics": "Trigger Zones", "summary": "Trigeminal, geniculate and glossopharyngeal neuralgia."},
            {"name": "Neuropathic, non-paroxysmal", "badge": "Lesion", "hemodynamics": "Trauma | Virus | Tumor", "summary": "Pain after nerve trauma, viral infection or neoplasm."},
            {"name": "Central origin", "badge": "CNS", "hemodynamics": "Phantom | Thalamic", "summary": "Neuronal damage, phantom limb, brain tumor, multiple sclerosis."},
            {"name": "Extraneural origin", "badge": "Commonest", "hemodynamics": "Dental | Muscle | Vessel", "summary": "Dental, alveolar, musculoskeletal, vascular and referred pain."},
            {"name": "Unknown nature", "badge": "Secondary", "hemodynamics": "Outside the Nerve", "summary": "Nerves and receptors affected only secondarily."}
        ]
    },
    "om_m15_musculoskeletal_tmj": {
        "title": "Types of Muscle Pain (TOM p417-418)",
        "types": [
            {"name": "Local soreness", "badge": "Local Cause", "hemodynamics": "Primary Hyperalgesia", "summary": "Strain, injury, infection; trismus if elevators are involved."},
            {"name": "Splinting", "badge": "Protective", "hemodynamics": "Active Movement Hurts", "summary": "Rigidity to avoid pain; little pain on passive movement."},
            {"name": "Myofascial", "badge": "Trigger Areas", "hemodynamics": "Referred", "summary": "No spasm; pain felt at a distance from the trigger."},
            {"name": "Spasm", "badge": "Sustained", "hemodynamics": "Even At Rest", "summary": "Contraction continues when the muscle is at rest."}
        ]
    },
    "om_m15_arteritis_tension_cph": {
        "title": "Headaches with Facial Pain (TOM p418-421)",
        "types": [
            {"name": "Migraine", "badge": "Female 4:1", "hemodynamics": "Throbbing", "summary": "Unilateral with nausea; propranolol prophylaxis."},
            {"name": "Cluster", "badge": "Male", "hemodynamics": "Periorbital", "summary": "15 minutes to 3 hours; oxygen 9 L/min."},
            {"name": "Tension", "badge": "Commonest", "hemodynamics": "Bilateral Pressing", "summary": "No nausea; activity does not worsen it."},
            {"name": "Temporal arteritis", "badge": "Over 50", "hemodynamics": "Tender Artery", "summary": "Risk of blindness; corticosteroids."},
            {"name": "Paroxysmal hemicrania", "badge": "Female", "hemodynamics": "Short and Frequent", "summary": "Indomethacin is absolutely effective."}
        ]
    },
    "om_m15_eagle_symptomatic": {
        "title": "Types of Eagle's Syndrome (TOM p425)",
        "types": [
            {"name": "Classic", "badge": "Tonsillectomy", "hemodynamics": "Scar on Nerve", "summary": "Pain while swallowing after tonsillectomy."},
            {"name": "Carotid artery", "badge": "Calcified Ligament", "hemodynamics": "Vascular Pain", "summary": "Elongated process encroaches on the carotid vessels."},
            {"name": "Traumatic", "badge": "Fracture", "hemodynamics": "Mineralized Ligament", "summary": "Follows fracture of a mineralized stylohyoid ligament."}
        ]
    },
})

SPOTTERS.extend([
    {"id": "spot_m15_tn", "title": "The Unshaven Half of the Face", "clue": "Woman of 55 with electric shocks of a few seconds in the right lower face on touching the lip; three sound molars already removed.",
     "diagnosis": "Trigeminal neuralgia.", "viva_pearl": "Carbamazepine 100 mg twice daily, never above 1200 mg a day (TOM p423)."},
    {"id": "spot_m15_eagle", "title": "Long Radiopaque Spur Behind the Ramus", "clue": "Adult with throat pain on swallowing and on turning the head, some months after tonsillectomy.",
     "diagnosis": "Eagle's syndrome.", "viva_pearl": "Topical anesthetic fails; infiltration around the styloid relieves (TOM p426)."},
    {"id": "spot_m15_temporal", "title": "Tender Cord on the Temple", "clue": "Woman of 68 with throbbing temple pain, pain on chewing, stiff shoulders and blurred sight.",
     "diagnosis": "Temporal arteritis.", "viva_pearl": "Corticosteroids at once, or blindness may follow (TOM p420)."},
    {"id": "spot_m15_crack", "title": "Sharp Pain on Letting Go of the Bite", "clue": "Tooth with no caries; pain when a wooden stick is released from one cusp.",
     "diagnosis": "Cracked tooth syndrome.", "viva_pearl": "Fluid moves in the dentinal tubules (TOM p417)."},
])

PAIRS.extend([
    {"id": "comp_m15_tn_afp", "title": "Trigeminal Neuralgia versus Atypical Facial Pain (TOM p421-423)", "table": [
        ["Trigeminal neuralgia", "Paroxysms of seconds, trigger zone, one division", "Carbamazepine"],
        ["Atypical facial pain", "Constant, vague, not anatomical", "Amitriptyline or nortriptyline"]]},
    {"id": "comp_m15_mig_cluster", "title": "Migraine versus Cluster Headache (TOM p418-419)", "table": [
        ["Migraine", "Women 4:1, throbbing, nausea, aura", "Propranolol, sumatriptan"],
        ["Cluster headache", "Men, periorbital, lacrimation, same hour", "Oxygen 9 L/min, sumatriptan"]]},
    {"id": "comp_m15_eagle_ix", "title": "Eagle's Syndrome versus Glossopharyngeal Neuralgia (TOM p424-426)", "table": [
        ["Eagle's syndrome", "Topical anesthetic does not relieve", "Resection of the styloid"],
        ["Glossopharyngeal neuralgia", "Topical anesthetic relieves", "Carbamazepine"]]},
    {"id": "comp_m15_sup_deep", "title": "Superficial versus Deep Pain (TOM p415-416)", "table": [
        ["Superficial", "Bright, exact, proportional", "Site and origin identical"],
        ["Deep", "Dull, diffuse, not proportional", "Referred pain and secondary hyperalgesia"]]},
])

# ---- TOM Chapter 16 with DMR Chapter 24 (infections of oral cavity)
PRESETS.update({
    "om_m16_spread_anatomy": {"title": "Which Space Will the Tooth Infect?", "types": [
        {"name": "Upper molar", "badge": "Buccinator", "hemodynamics": "Apex above the attachment", "summary": "Buccal space; below the attachment the pus points in the vestibule (TOM p435-436)."},
        {"name": "Upper canine", "badge": "Levator anguli oris", "hemodynamics": "Apex above the attachment", "summary": "Canine space infection (TOM p435)."},
        {"name": "Lower second molar", "badge": "Mylohyoid and buccinator", "hemodynamics": "Four possible exits", "summary": "Sublingual, submandibular, vestibular or buccal (TOM p436)."},
        {"name": "Lower third molar", "badge": "Position decides", "hemodynamics": "Vertical or horizontal", "summary": "Vertical: submandibular space. Horizontal: pterygomandibular space (TOM p436)."},
    ]},
    "om_m16_periapical_abscess": {"title": "Abscess at the Root Tip", "types": [
        {"name": "Acute", "badge": "Severe throbbing pain", "hemodynamics": "Pus confined in bone", "summary": "Ice relieves, heat intensifies; ligament space widened only (TOM p439-440)."},
        {"name": "Sinus formed", "badge": "Pain falls suddenly", "hemodynamics": "Pus has an exit", "summary": "Parulis at the opening of the sinus (TOM p440)."},
        {"name": "Phoenix", "badge": "Acute on chronic", "hemodynamics": "Old lesion flares", "summary": "No response to vitality tests; radiograph looks chronic (TOM p443)."},
    ]},
    "om_m16_osteomyelitis_pathogenesis": {"title": "Stages of Osteomyelitis", "types": [
        {"name": "Acute, late", "badge": "Lip paresthesia", "hemodynamics": "Pressure rises, vessels collapse", "summary": "Compromised blood supply is the critical factor (TOM p453-454)."},
        {"name": "Osteonecrotic", "badge": "Pain diminished", "hemodynamics": "Bone has died", "summary": "Pus escapes and sequestra form (TOM p454)."},
        {"name": "Repair", "badge": "Involucrum", "hemodynamics": "New bone round dead bone", "summary": "Pus leaves by cloacae in the involucrum (TOM p453)."},
    ]},
    "om_m16_sclerosing_osteomyelitis": {"title": "Dense Bone Near a Root", "types": [
        {"name": "Condensing osteitis", "badge": "Non-vital first molar", "hemodynamics": "Low toxicity, long standing", "summary": "Before 20 years; endodontic treatment or extraction (TOM p459-460)."},
        {"name": "Diffuse sclerosing", "badge": "Edentulous older woman", "hemodynamics": "Reaction to low grade infection", "summary": "Mosaic pattern of bone on biopsy (TOM p459)."},
        {"name": "Osteosclerosis", "badge": "Healthy vital teeth", "hemodynamics": "No infection", "summary": "2 mm to 2 cm, no symptoms (DMR p495)."},
    ]},
    "om_m16_spaces_masticator_pharyngeal": {"title": "Trismus: Which Space?", "types": [
        {"name": "Submasseteric", "badge": "Half a centimeter opening", "hemodynamics": "Masseter irritated", "summary": "Lateral pharyngeal wall behind the tonsil is not swollen (TOM p467)."},
        {"name": "Pterygomandibular", "badge": "No external swelling", "hemodynamics": "Between ramus and medial pterygoid", "summary": "Half of the soft palate bulges (TOM p468)."},
        {"name": "Lateral pharyngeal", "badge": "Septicemia, bleeding", "hemodynamics": "Cone from skull to hyoid", "summary": "Jugular thrombosis and internal carotid erosion (TOM p468)."},
        {"name": "Retropharyngeal", "badge": "Child under 5", "hemodynamics": "Danger space", "summary": "Unilateral bulge, widened space on the radiograph (TOM p469)."},
    ]},
})

SPOTTERS.extend([
    {"id": "spot_m16_ludwig", "title": "Tongue Against the Palate", "clue": "Adult with a carious lower third molar, board-like swelling under both sides of the jaw, open mouth and difficult breathing.", "diagnosis": "Ludwig's angina.", "viva_pearl": "Secure the airway first (TOM p448)."},
    {"id": "spot_m16_garre", "title": "Onion Skin at the Lower Border", "clue": "Child with a painless bony hard swelling below a carious lower first molar; layers of new bone on the occlusal film.", "diagnosis": "Garre's osteomyelitis.", "viva_pearl": "Endodontic therapy or extraction of the tooth (TOM p460-461)."},
    {"id": "spot_m16_sequestrum", "title": "White Island in a Moth Eaten Jaw", "clue": "Long standing discharging fistula; a dense opaque fragment lies in a radiolucent area.", "diagnosis": "Chronic suppurative osteomyelitis with sequestrum.", "viva_pearl": "CT is best for sequestra (TOM p456)."},
    {"id": "spot_m16_cst", "title": "Proptosis After an Upper Tooth Infection", "clue": "Spiking fever, chemosis and paralysis of eye movements; the second eye is now swelling.", "diagnosis": "Cavernous sinus thrombosis.", "viva_pearl": "The other eye is reached through the intercavernous sinus (TOM p471)."},
    {"id": "spot_m16_actino", "title": "Lumpy Jaw With Yellow Grains", "clue": "Purplish indurated swelling near the angle with several sinuses discharging granules.", "diagnosis": "Actinomycosis.", "viva_pearl": "Penicillin 10 to 20 million units for 3 to 4 months (DMR p505)."},
])

PAIRS.extend([
    {"id": "comp_m16_gran_cyst", "title": "Periapical Granuloma versus Periapical Cyst (TOM p451-452; DMR p491-494)", "table": [["Periapical granuloma", "Less than 1.5 cm", "Root canal therapy"], ["Periapical cyst", "1.5 to 3 cm, border joins lamina dura", "Root canal, or extraction with enucleation"]]},
    {"id": "comp_m16_cell_absc", "title": "Cellulitis versus Abscess (TOM p436-446)", "table": [["Cellulitis", "Firm to hard, diffuse, no pus localized", "Antibiotics"], ["Abscess", "Localized pus, fluctuant", "Incision and drainage"]]},
    {"id": "comp_m16_seq_inv", "title": "Sequestrum versus Involucrum (TOM p453, p458)", "table": [["Sequestrum", "Dead avascular bone, harbors organisms", "Remove it"], ["Involucrum", "New bone around dead bone", "If inadequate, resection is considered"]]},
    {"id": "comp_m16_garre_ewing", "title": "Garre's Osteomyelitis versus Ewing's Sarcoma (TOM p460-461)", "table": [["Garre's osteomyelitis", "Carious molar, onion skin", "Endodontics or extraction"], ["Ewing's sarcoma", "Rapid growth, sun ray, lip paresthesia", "Refer for biopsy (extra, not in the source)"]]},
])

# ---- TOM Chapter 17 (oral pigmentation)
PRESETS.update({
    "om_m17_definitions_classification": {"title": "Oral Pigmentation by Color (Table 17.1, TOM p481)", "types": [
        {"name": "Blue or purple", "badge": "Hemoglobin", "hemodynamics": "Focal | Diffuse | Multifocal", "summary": "Varix and hemangioma; Kaposi's sarcoma and hereditary telangiectasia when multifocal."},
        {"name": "Brown", "badge": "Melanin or hemosiderin", "hemodynamics": "Focal | Diffuse | Multifocal", "summary": "Macule, nevus, melanoma; ecchymosis, drugs; physiologic, Addison's, Peutz-Jegher's."},
        {"name": "Gray black", "badge": "Metal", "hemodynamics": "Focal | Diffuse | Multifocal", "summary": "Amalgam and graphite tattoo, hairy tongue; metal ingestion when multifocal."},
    ]},
    "om_m17_kaposi_sarcoma": {"title": "Four Presentations of Kaposi's Sarcoma (TOM p484)", "types": [
        {"name": "Classic", "badge": "Elderly men", "hemodynamics": "Skin of the legs", "summary": "Italian, Jewish or Slavic ancestry; about 90 percent in men."},
        {"name": "Endemic", "badge": "Africa", "hemodynamics": "Four subtypes", "summary": "Benign nodular, aggressive, florid and lymphadenopathic."},
        {"name": "Iatrogenic", "badge": "Transplant", "hemodynamics": "Immunosuppression", "summary": "0.4 percent of renal transplant patients, months to a few years later."},
        {"name": "AIDS related", "badge": "Head and neck", "hemodynamics": "CD4 decides treatment", "summary": "Palate, gingiva, dorsum of tongue, tip of the nose."},
    ]},
    "om_m17_nevi": {"title": "Types of Oral Nevi (TOM p484-486)", "types": [
        {"name": "Junctional", "badge": "Watch in adults", "hemodynamics": "Epithelium junction", "summary": "May evolve into malignant melanoma, so all nevi are excised."},
        {"name": "Compound", "badge": "Two levels", "hemodynamics": "Junction and submucosa", "summary": "One of the four types listed for the oral cavity."},
        {"name": "Intramucosal", "badge": "Deep", "hemodynamics": "Submucosa", "summary": "One of the four oral types; the intradermal nevus is in the Chapter 12 topic."},
        {"name": "Blue", "badge": "Tyndall effect", "hemodynamics": "Dermal melanocytes", "summary": "Common and cellular variants; simple excision."},
    ]},
    "om_m17_melanoma": {"title": "Clinicopathologic Types of Melanoma (TOM p488-489)", "types": [
        {"name": "Superficial spreading", "badge": "65-70 percent", "hemodynamics": "Radial growth", "summary": "Commonest cutaneous type; sharply outlined, slightly elevated patch."},
        {"name": "Nodular", "badge": "13-15 percent", "hemodynamics": "Vertical growth", "summary": "Invasive from the start, may be amelanotic, poor prognosis."},
        {"name": "Lentigo-maligna", "badge": "5-10 percent", "hemodynamics": "Radial up to 25 years", "summary": "Sun exposed skin of the elderly; a nodule signals invasion."},
        {"name": "Acral lentiginous", "badge": "Commonest oral", "hemodynamics": "Radial, then nodular", "summary": "Palms, soles, subungual area and mucous membrane."},
    ]},
    "om_m17_amalgam_tattoo": {"title": "Exogenous Pigmentation (TOM p496)", "types": [
        {"name": "Accidental", "badge": "Implantation", "hemodynamics": "Road dust | Charcoal | Graphite", "summary": "Pencil point in the palate; history gives the diagnosis."},
        {"name": "Iatrogenic", "badge": "Dental procedure", "hemodynamics": "Amalgam tattoo", "summary": "Blue black macule near a filling; metal on the radiograph."},
        {"name": "Heavy metal", "badge": "Ingestion", "hemodynamics": "Lead | Bismuth | Mercury | Silver", "summary": "Systemic poisoning with a colored gingival line."},
    ]},
    "om_m17_silver_arsenic_gold": {"title": "Metals and Their Colors (TOM p499-500)", "types": [
        {"name": "Silver", "badge": "Slate blue line", "hemodynamics": "Argyria", "summary": "Slate gray skin and pigmented nail-beds."},
        {"name": "Arsenic", "badge": "Deep red tissue", "hemodynamics": "Arsenism", "summary": "Arsenical keratosis is premalignant."},
        {"name": "Gold", "badge": "Slate blue skin", "hemodynamics": "Chrysiasis", "summary": "Dermatitis and auric stomatitis."},
        {"name": "Copper", "badge": "Bluish green", "hemodynamics": "Clapton line", "summary": "Permanent tooth discoloration from etched enamel."},
        {"name": "Chromium", "badge": "Deep orange", "hemodynamics": "Chrome platers", "summary": "Etched teeth and nasal septum perforation."},
        {"name": "Zinc", "badge": "Bluish gray", "hemodynamics": "Brass and arc workers", "summary": "Chills, fever and suppurating gingiva."},
    ]},
})

SPOTTERS.extend([
    {"id": "spot_m17_amalgam", "title": "Blue Black Spot Beside a Filling", "clue": "Flat blue black macule on the mandibular gingiva near a restored molar; radiopaque flecks on the film.", "diagnosis": "Amalgam tattoo (localized argyrosis).", "viva_pearl": "Lesions visible on a radiograph are usually not biopsied (TOM p497)."},
    {"id": "spot_m17_pj", "title": "Spots on the Lower Lip of a Child", "clue": "Dark macules around the mouth and on the lower lip, with recurrent abdominal pain and anemia.", "diagnosis": "Peutz-Jegher's syndrome.", "viva_pearl": "Refer to a gastroenterologist; polyps favor the jejunum (TOM p492-493)."},
    {"id": "spot_m17_addison", "title": "Tan on a Very Ill Person", "clue": "Weakness, weight loss, dark palm creases and a chocolate brown patch on the cheek mucosa.", "diagnosis": "Addison's disease.", "viva_pearl": "Urinary 17-ketosteroids are decreased (TOM p492)."},
    {"id": "spot_m17_lead", "title": "Gray Black Gingival Line", "clue": "Diffuse gray black line along the gingival margin, ashen face, wrist drop and swollen parotids.", "diagnosis": "Plumbism with a Burtonian line.", "viva_pearl": "DMSA and DMPS are the current chelating agents (TOM p498)."},
    {"id": "spot_m17_mercury", "title": "Teeth on the Pillow", "clue": "Pink, sweating, irritable infant with dribbling saliva, photophobia and sound teeth falling out.", "diagnosis": "Mercurialism (acrodynia).", "viva_pearl": "Skin looks like raw beef (TOM p498)."},
    {"id": "spot_m17_kaposi", "title": "Purple Patches That Do Not Blanch", "clue": "HIV positive man with several red purple macules and nodules of the palate and one on the tip of the nose.", "diagnosis": "Kaposi's sarcoma.", "viva_pearl": "Under a CD4 count of 200, use systemic chemotherapy with antiretroviral treatment (TOM p484)."},
])

PAIRS.extend([
    {"id": "comp_m17_hem_varix", "title": "Hemangioma versus Varix (TOM p482-483)", "table": [["Hemangioma", "Congenital, may regress, blanches", "Sclerosing agent, cryosurgery"], ["Varix", "Older patient, trauma, does not regress", "Excision or 1 percent sodium tetradecyl sulfate"]]},
    {"id": "comp_m17_bis_lead", "title": "Bismuth Line versus Lead Line (TOM p497-498)", "table": [["Bismuth line", "Blue black, sharp, on the papillae", "Stop bismuth, clean the mouth"], ["Lead line", "Gray black, diffuse, along the margin", "Chelating agents"]]},
    {"id": "comp_m17_acanth_melanoma", "title": "Melanoacanthoma versus Melanoma (TOM p486-489)", "table": [["Melanoacanthoma", "Young black female, buccal mucosa, reactive", "Incisional biopsy; may resolve"], ["Melanoma", "Men 40 to 70 years, palate, ABCD signs", "Surgical excision"]]},
    {"id": "comp_m17_addison_pj", "title": "Addison's Disease versus Peutz-Jegher's Syndrome (TOM p492-493)", "table": [["Addison's disease", "Diffuse tan, cheek, systemic weakness", "Cortisone 25 to 40 mg daily"], ["Peutz-Jegher's syndrome", "Small macules, lower lip, polyps", "Refer to a gastroenterologist"]]},
])

# ---- TOM Chapter 18 with DMR Chapter 21 (dental caries)
PRESETS.update({
    "om_m18_classification": {"title": "Mount's Size Classes of Caries, 1997 (TOM p508)", "types": [
        {"name": "Size 1", "badge": "Mild", "hemodynamics": "Just beyond remineralization", "summary": "The smallest lesion that no longer repairs itself."},
        {"name": "Size 2", "badge": "Moderate", "hemodynamics": "Adequate tooth left", "summary": "Larger lesion; the tooth can still support the restoration."},
        {"name": "Size 3", "badge": "Enlarged", "hemodynamics": "Fracture risk", "summary": "Tooth structure and restoration are susceptible to fracture."},
        {"name": "Size 4", "badge": "Severe", "hemodynamics": "Major loss", "summary": "A major portion of the tooth structure has been destroyed."},
    ]},
    "om_m18_other_aids": {"title": "Caries Meter Lights (TOM p509; DMR p423)", "types": [
        {"name": "Green", "badge": "No caries", "hemodynamics": "Limited or no conductivity", "summary": "Sound surface."},
        {"name": "Yellow", "badge": "Enamel", "hemodynamics": "Conductivity rising", "summary": "Enamel caries."},
        {"name": "Orange", "badge": "Dentin", "hemodynamics": "Conductivity higher", "summary": "Dentin caries."},
        {"name": "Red", "badge": "Pulp", "hemodynamics": "Highest reading", "summary": "Pulpal involvement."},
    ]},
    "om_m18_interproximal": {"title": "Stages of Interproximal Caries (TOM p512-513; DMR p423)", "types": [
        {"name": "Incipient", "badge": "Enamel", "hemodynamics": "Up to half of the enamel", "summary": "Notch, dot, band, thin line or triangle; use a magnifying glass."},
        {"name": "Moderate", "badge": "Enamel", "hemodynamics": "Over half, not into the DEJ", "summary": "Triangle 67 percent, diffuse 16, both 17."},
        {"name": "Advanced", "badge": "Dentin", "hemodynamics": "DEJ invaded", "summary": "Second triangle with its base at the DEJ."},
        {"name": "Severe", "badge": "Near the pulp", "hemodynamics": "Over half of the dentin", "summary": "Narrow path in enamel, wide lesion in dentin; enamel may collapse."},
    ]},
    "om_m18_occlusal_cervical": {"title": "Stages of Occlusal Caries (TOM p515-516; DMR p424)", "types": [
        {"name": "Incipient", "badge": "Hard to see", "hemodynamics": "Gray shadow under the DEJ", "summary": "Not detected until dentin is reached."},
        {"name": "Moderate", "badge": "Classic", "hemodynamics": "Broad based thin zone", "summary": "Opaque band of calcification between the lesion and the pulp."},
        {"name": "Severe", "badge": "Cavity", "hemodynamics": "Large hole in the crown", "summary": "Exposure of the pulp is decided clinically."},
    ]},
    "om_m18_nursing_radiation_rampant": {"title": "Fast Forms of Caries (TOM p518-520; DMR p426-427)", "types": [
        {"name": "Nursing bottle", "badge": "Infant", "hemodynamics": "Upper anteriors | First molars | Lower canines", "summary": "Sweet liquid pools during sleep; stop the bottle at 12 to 15 months."},
        {"name": "Radiation", "badge": "Xerostomia", "hemodynamics": "Cervical region", "summary": "Superficial, circumferential and pigmented types."},
        {"name": "Rampant", "badge": "10 or more a year", "hemodynamics": "Even lower anteriors", "summary": "Sudden, widespread, early involvement of the pulp."},
    ]},
    "om_m18_radiographic_dd_burnout": {"title": "Shadows That Mimic Caries (TOM p520-521; DMR p427-428)", "types": [
        {"name": "Cervical burnout", "badge": "All teeth", "hemodynamics": "Triangular | Edge intact", "summary": "Between the enamel cap and the bone level."},
        {"name": "Erosion", "badge": "Clinical check", "hemodynamics": "Saucer | Sloping margins", "summary": "Ruled out by clinical examination."},
        {"name": "Non-opaque filling", "badge": "Prepared cavity", "hemodynamics": "Sharp uniform margin", "summary": "Surgically prepared outline."},
        {"name": "Internal resorption", "badge": "Pink tinge", "hemodynamics": "Pulp outline effaced", "summary": "Sharply defined margins."},
        {"name": "External resorption", "badge": "Cervical", "hemodynamics": "Sharp demarcation", "summary": "No decalcification beyond the site."},
        {"name": "Hypoplasia", "badge": "Multiple", "hemodynamics": "Several small dark spots", "summary": "Visual inspection settles it."},
    ]},
})

SPOTTERS.extend([
    {"id": "spot_m18_burnout", "title": "Dark Necks on Every Premolar", "clue": "Bitewing with triangular radiolucencies at the necks of nearly all teeth; the root edges are intact.", "diagnosis": "Cervical burnout.", "viva_pearl": "At the neck the beam crosses only dentin (DMR p428)."},
    {"id": "spot_m18_nursing", "title": "Root Stumps in a Toddler", "clue": "Child who sleeps with a milk bottle; upper anterior teeth are reduced to stumps while the lower incisors look sound.", "diagnosis": "Nursing bottle caries.", "viva_pearl": "First permanent molars and mandibular canines are the other listed sites (TOM p519)."},
    {"id": "spot_m18_radiation", "title": "Crowns Lost at the Neck", "clue": "Dry mouth after radiotherapy; brown lesions encircle the cervical region of many teeth.", "diagnosis": "Radiation caries, circumferential type.", "viva_pearl": "Xerostomia is the causative factor (DMR p427)."},
    {"id": "spot_m18_mach", "title": "Thin Line Under Sound Enamel", "clue": "A narrow dark line at the enamel and dentin junction of a molar, also seen on its unaffected neighbors.", "diagnosis": "Mach band effect.", "viva_pearl": "An optical illusion at boundaries of sharp contrast (DMR p424)."},
    {"id": "spot_m18_zone", "title": "White S Under a Filling", "clue": "Old amalgam with an S-shaped opaque zone in the dentin beneath it and darker dentin on either side.", "diagnosis": "Radiopaque zone from tin and zinc ions, simulating recurrent caries.", "viva_pearl": "The dark dentin beside it is normal, by contrast (TOM p517; DMR p430)."},
    {"id": "spot_m18_arrested", "title": "Hard Brown Saucer", "clue": "Large open occlusal cavity with a hard, brown, polished floor that holds no food and gives no pain.", "diagnosis": "Arrested caries with eburnation of dentin.", "viva_pearl": "A sclerotic line may lie under the radiolucency (TOM p520). Absence of pain is an added clue, not in the source."},
])

PAIRS.extend([
    {"id": "comp_m18_burn_caries", "title": "Cervical Burnout versus Cervical Caries (TOM p521)", "table": [["Cervical burnout", "Triangular, all teeth, intact outline", "No treatment (extra)"], ["Cervical caries", "Saucer-shaped, localized, cavitated", "Confirm clinically and restore"]]},
    {"id": "comp_m18_acute_chronic", "title": "Acute versus Chronic Caries (TOM p520)", "table": [["Acute caries", "Small opening, constant pain, young adults", "Early pulp involvement"], ["Chronic caries", "Large opening, brown dentin, little pain", "Late pulp involvement"]]},
    {"id": "comp_m18_occ_buccal", "title": "Occlusal versus Buccal Caries on the Film (DMR p425)", "table": [["Occlusal caries", "Extensive, poorly defined", "Under the DEJ"], ["Buccal caries", "Small, round, sharp border", "Ring of sound enamel"]]},
])

# ---- TOM Chapter 21 with DMR Chapter 22 (gingival and periodontal diseases)
PRESETS.update({
    "om_m21_gingivitis": {"title": "Stages of Gingivitis (TOM p566)", "types": [
        {"name": "Stage I, initial", "badge": "2-4 days", "hemodynamics": "Capillaries dilate", "summary": "No clinical signs."},
        {"name": "Stage II, early", "badge": "4-7 days", "hemodynamics": "Capillaries proliferate", "summary": "Erythema; bleeding on probing may appear."},
        {"name": "Stage III, established", "badge": "14-21 days", "hemodynamics": "Congestion, sluggish flow", "summary": "Moderate to severe inflammation."},
        {"name": "Stage IV, advanced", "badge": "Bone", "hemodynamics": "Extends into alveolar bone", "summary": "Phase of periodontal destruction."},
    ]},
    "om_m21_drug_enlargement": {"title": "Drugs That Enlarge the Gingiva (TOM p570-571)", "types": [
        {"name": "Dilantin sodium", "badge": "Anticonvulsant", "hemodynamics": "From two weeks | Anterior", "summary": "Bead like, then warty; replace with sodium valproate."},
        {"name": "Cyclosporine", "badge": "Immunosuppressive", "hemodynamics": "Papillae first | Pink", "summary": "Transplant patients; replace with tacrolimus."},
        {"name": "Nifedipine", "badge": "Calcium channel blocker", "hemodynamics": "20 percent", "summary": "Same picture as dilantin; use another antihypertensive."},
    ]},
    "om_m21_nug": {"title": "Membranes Compared (Table 21.4, TOM p575)", "types": [
        {"name": "ANUG", "badge": "Peels easily", "hemodynamics": "Marginal gingiva | Painful", "summary": "Fusospirochetes; serology normal."},
        {"name": "Diphtheria", "badge": "Difficult to remove", "hemodynamics": "Throat, fauces, tonsil", "summary": "Corynebacterium diphtheriae; contagious."},
        {"name": "Secondary syphilis", "badge": "Not detachable", "hemodynamics": "Any oral site | Minimal pain", "summary": "Treponema pallidum; serology abnormal."},
    ]},
    "om_m21_recession_trauma": {"title": "Miller's Classes of Recession (TOM p576)", "types": [
        {"name": "Class I", "badge": "Complete coverage", "hemodynamics": "Short of the junction", "summary": "No interdental loss."},
        {"name": "Class II", "badge": "Complete coverage", "hemodynamics": "To or beyond the junction", "summary": "No interdental loss."},
        {"name": "Class III", "badge": "Partial or none", "hemodynamics": "Interdental loss or malposition", "summary": "Bone and/or soft tissue lost between the teeth."},
        {"name": "Class IV", "badge": "Partial or none", "hemodynamics": "Severe interdental loss", "summary": "Severe loss and/or severe malposition."},
    ]},
    "om_m21_pocket": {"title": "Types of Pocket (TOM p578-579)", "types": [
        {"name": "Gingival", "badge": "False", "hemodynamics": "Gingiva enlarged", "summary": "Supporting tissue is intact."},
        {"name": "Suprabony", "badge": "True", "hemodynamics": "Base coronal to bone", "summary": "Also supracrestal or supra-alveolar."},
        {"name": "Infrabony", "badge": "True", "hemodynamics": "Base apical to bone", "summary": "Also intrabony, subcrestal or intra-alveolar."},
    ]},
    "om_m21_bone_loss_patterns": {"title": "Osseous Defects (TOM p587; DMR p441-444)", "types": [
        {"name": "Interproximal crater", "badge": "Commonest", "hemodynamics": "Buccal and lingual walls", "summary": "Trough in the septal crest, visible at 1 mm or more."},
        {"name": "Proximal intrabony", "badge": "Three walls", "hemodynamics": "V-shaped beside the root", "summary": "Hemiseptum with both cortical plates."},
        {"name": "Two walled", "badge": "Two walls", "hemodynamics": "One plate and the hemiseptum", "summary": "Hard to tell from the intrabony defect."},
        {"name": "Hemiseptum", "badge": "One wall", "hemodynamics": "Better demarcated", "summary": "Part of the septum left on the adjacent tooth."},
        {"name": "Furcation", "badge": "Multirooted", "hemodynamics": "Widened space first", "summary": "Triangular shadow in maxillary molars."},
    ]},
})

SPOTTERS.extend([
    {"id": "spot_m21_fibromatosis", "title": "Pale Pebbled Gums Over the Teeth", "clue": "Child with firm, pale, pebbled gingiva covering the crowns, hypertrichosis and epilepsy; the gingiva does not bleed.", "diagnosis": "Hereditary gingival fibromatosis.", "viva_pearl": "Mostly autosomal dominant; recurrence after surgery is common (TOM p563-565)."},
    {"id": "spot_m21_nug", "title": "Punched Out Papillae", "clue": "Stressed smoker of 22 years with sudden painful gums, metallic taste, fetid odor and a gray slough on blunted papillae.", "diagnosis": "Necrotizing ulcerative gingivitis.", "viva_pearl": "Fusiform bacilli and spirochetes (TOM p573)."},
    {"id": "spot_m21_pregnancy", "title": "Mushroom Between the Teeth", "clue": "Woman in the fifth month of pregnancy with a flattened magenta mass from the interproximal gingiva that bleeds easily.", "diagnosis": "Pregnancy tumor.", "viva_pearl": "Usually subsides one month postpartum (TOM p572)."},
    {"id": "spot_m21_plasma", "title": "Bright Red Attached Gingiva", "clue": "Young woman with a burning mouth and angular cheilitis after changing her chewing gum; whole attached gingiva is red and granular.", "diagnosis": "Plasma cell gingivitis.", "viva_pearl": "Allergic; stop the allergen (TOM p568)."},
    {"id": "spot_m21_papillon", "title": "Rough Palms, No Milk Teeth", "clue": "Child of five who has lost the primary teeth and has scaly palms and soles.", "diagnosis": "Papillon-Lefevre syndrome.", "viva_pearl": "Look for calcification of the dura (TOM p585)."},
    {"id": "spot_m21_lap", "title": "Mirror-image Molar Defects", "clue": "Boy of 14 with little plaque; saucer-shaped vertical bone loss at all first molars and a gap between the incisors.", "diagnosis": "Localized aggressive periodontitis.", "viva_pearl": "Strong left-right symmetry (DMR p445)."},
    {"id": "spot_m21_lch", "title": "Scoop at the Midroot", "clue": "Radiolucent scoops centered on the middle of the roots while the alveolar crest is intact.", "diagnosis": "Langerhans' cell histiocytosis.", "viva_pearl": "Periodontitis begins at the crest instead (DMR p439, p447)."},
])

PAIRS.extend([
    {"id": "comp_m21_anug_herpes", "title": "ANUG versus Herpetic Gingivostomatitis (TOM p574)", "table": [["ANUG", "Punched out papilla, slough; rare in children", "Debridement, peroxide, metronidazole"], ["Herpetic gingivostomatitis", "Vesicles and round ulcers; mostly children", "Plaque removal; acyclovir if severe"]]},
    {"id": "comp_m21_chronic_aggr", "title": "Chronic versus Aggressive Periodontitis (TOM p580-583)", "table": [["Chronic", "Adults, slow, plaque driven", "Scaling, flap surgery"], ["Aggressive", "Under 30, rapid, familial, little plaque", "Scaling with tetracycline"]]},
    {"id": "comp_m21_perio_ca", "title": "Periodontitis versus Carcinoma of the Gingiva (TOM p577)", "table": [["Periodontitis", "Smooth sclerotic margin, no fragments", "Usually generalized"], ["Carcinoma", "Ill-defined, bony fragments, no sclerosis", "Localized; biopsy"]]},
    {"id": "comp_m21_abscess", "title": "Gingival versus Periodontal Abscess (TOM p568, p579)", "table": [["Gingival abscess", "Foreign body; margin or papilla", "Incise and rinse"], ["Periodontal abscess", "Occluded pocket of 5 to 8 mm", "Drain; debride or extract"]]},
])

# ---- TOM Chapter 19 (diseases of tongue)
PRESETS.update({
    "om_m19_development_anatomy": {"title": "Papillae of the Tongue (TOM p526)", "types": [
        {"name": "Circumvallate", "badge": "Largest", "hemodynamics": "8 to 12 | 1 to 3 mm", "summary": "Row in front of the sulcus terminalis; taste buds on the sides."},
        {"name": "Fungiform", "badge": "Bright red", "hemodynamics": "100/cm2 at the tip", "summary": "Mushroom-shaped; carry taste buds."},
        {"name": "Filiform", "badge": "Smallest", "hemodynamics": "About 500/cm2", "summary": "Conical, keratinized, whitish; most numerous."},
        {"name": "Foliate", "badge": "Margins", "hemodynamics": "Vertical folds", "summary": "Just anterior to the palatoglossal arch."},
    ]},
    "om_m19_macroglossia": {"title": "Types of Macroglossia (TOM p529)", "types": [
        {"name": "Congenital", "badge": "True", "hemodynamics": "Bulk increased", "summary": "Hemangioma, lymphangioma, lingual thyroid, cretinism, Down syndrome."},
        {"name": "Acquired", "badge": "True", "hemodynamics": "Hypertrophic, inflammatory, neoplastic", "summary": "Muscle hypertrophy, syphilis, Ludwig's angina, tumors."},
        {"name": "Relative", "badge": "Normal bulk", "hemodynamics": "Small oral cavity", "summary": "A normal-sized tongue looks large."},
        {"name": "Apparent", "badge": "Normal bulk", "hemodynamics": "Poor muscular control", "summary": "Looks large without increased tissue."},
    ]},
    "om_m19_geographic_tongue": {"title": "Types of Benign Migratory Glossitis (TOM p536)", "types": [
        {"name": "Type I", "badge": "Tongue only", "hemodynamics": "Active and remission phases", "summary": "No lesion elsewhere in the mouth."},
        {"name": "Type II", "badge": "Tongue and mouth", "hemodynamics": "Similar lesions elsewhere", "summary": "As type I with other oral lesions."},
        {"name": "Type III", "badge": "Atypical", "hemodynamics": "Fixed or abortive", "summary": "Fixed: same place. Abortive: yellow-white patches that vanish early."},
        {"name": "Type IV", "badge": "No tongue lesion", "hemodynamics": "Elsewhere in the mouth", "summary": "Geographic areas only on other mucosa."},
    ]},
    "om_m19_leukoplakia_tongue": {"title": "Stages of Leukoplakia of the Tongue (TOM p542)", "types": [
        {"name": "Stage I", "badge": "Film", "hemodynamics": "Thin gray, transparent", "summary": "May be widespread."},
        {"name": "Stage II", "badge": "White", "hemodynamics": "Opaque", "summary": "Soft first, then cracks and fissures."},
        {"name": "Stage III", "badge": "Warty", "hemodynamics": "Nodules and desquamation", "summary": "Smooth red shiny areas appear."},
        {"name": "Stage IV", "badge": "Carcinoma", "hemodynamics": "Usually in a fissure", "summary": "Thickening, bleeding and pain."},
    ]},
    "om_m19_carcinoma_pigmentation": {"title": "Varieties of Carcinoma of the Tongue (TOM p543)", "types": [
        {"name": "Ulcerative", "badge": "Near the edge", "hemodynamics": "Everted edge", "summary": "Yellowish gray slough, indurated base."},
        {"name": "Warty", "badge": "Exophytic", "hemodynamics": "Broad indurated base", "summary": "Rarely cauliflower-like."},
        {"name": "Indurated plaque or mass", "badge": "Submucous", "hemodynamics": "Felt on palpation", "summary": "Little surface change."},
        {"name": "Fissure", "badge": "Chronic", "hemodynamics": "Does not heal", "summary": "Crack that persists."},
    ]},
})

SPOTTERS.extend([
    {"id": "spot_m19_geographic", "title": "Red Islands That Move", "clue": "Woman with burning on citrus food; red bald areas with a whitish-yellow rim, in new places since last week.", "diagnosis": "Benign migratory glossitis.", "viva_pearl": "Monro's abscess on biopsy (TOM p536)."},
    {"id": "spot_m19_rhomboid", "title": "Red Diamond in the Midline", "clue": "Diabetic man with a smooth dusky red patch just in front of the circumvallate papillae and matching palatal erythema.", "diagnosis": "Median rhomboid glossitis with a kissing lesion.", "viva_pearl": "Look for Candida (TOM p535)."},
    {"id": "spot_m19_tie", "title": "V-shaped Notch at the Tip", "clue": "Child who lisps; the tip notches when the tongue is put out and there is a lower midline diastema.", "diagnosis": "Ankyloglossia.", "viva_pearl": "Short or anteriorly placed frenum (TOM p531)."},
    {"id": "spot_m19_thyroid", "title": "Mass Near the Foramen Cecum", "clue": "Girl of 15 with dysphagia and a smooth nodular mass with prominent vessels at the base of the tongue.", "diagnosis": "Lingual thyroid nodule.", "viva_pearl": "Scintigraphy before any surgery; thyroxin for 6 months (TOM p532-533)."},
    {"id": "spot_m19_hairy", "title": "Black Hair on the Tongue", "clue": "Smoker on penicillin who gags; long brown-black papillae on the posterior dorsum lift with a probe.", "diagnosis": "Hairy tongue.", "viva_pearl": "Overgrown filiform papillae, up to 2 cm (TOM p537)."},
    {"id": "spot_m19_palsy", "title": "Tongue Points to the Left", "clue": "Tongue deviates to the left when protruded and the left half is small and curved.", "diagnosis": "Left hypoglossal paralysis with atrophy.", "viva_pearl": "It points to the paralyzed side (TOM p541)."},
])

PAIRS.extend([
    {"id": "comp_m19_mrg_geo", "title": "Median Rhomboid Glossitis versus Geographic Tongue (TOM p535-536)", "table": [["Median rhomboid glossitis", "Midline, fixed, males, Candida", "Antifungal"], ["Geographic tongue", "Multiple, migrates, white-yellow rim, females", "Reassurance, topical anesthetic"]]},
    {"id": "comp_m19_thyroid_cyst", "title": "Lingual Thyroid versus Thyroglossal Duct Cyst (TOM p532-533)", "table": [["Lingual thyroid", "Tongue base, females 7:1", "Thyroxin, then excision"], ["Thyroglossal duct cyst", "Midline of the neck, yellow fluid", "Excision or enucleation"]]},
    {"id": "comp_m19_ulcer_ca", "title": "Traumatic Ulcer versus Carcinoma of the Tongue (TOM p538, p543)", "table": [["Traumatic ulcer", "Soft, well circumscribed, painful", "Remove the sharp edge"], ["Carcinoma", "Indurated, everted, painless at first", "Biopsy, surgery or radiotherapy"]]},
])

# ---- TOM Chapter 20 (diseases of lip)
PRESETS.update({
    "om_m20_cleft_classification": {"title": "Veau's Classes (TOM p550)", "types": [
        {"name": "Class I", "badge": "Lip: vermilion notch", "hemodynamics": "Palate: soft palate only", "summary": "Smallest extent in both schemes."},
        {"name": "Class II", "badge": "Lip: into the lip", "hemodynamics": "Palate: soft and hard", "summary": "Nasal floor and alveolus are not involved."},
        {"name": "Class III", "badge": "Lip: nasal floor", "hemodynamics": "Palate: alveolus of one side", "summary": "Unilateral complete picture."},
        {"name": "Class IV", "badge": "Lip: bilateral", "hemodynamics": "Palate: alveolus on both sides", "summary": "Both sides of the premaxilla."},
    ]},
    "om_m20_glandular_cheilitis": {"title": "Types of Glandular Cheilitis (TOM p553)", "types": [
        {"name": "Simple", "badge": "Painless", "hemodynamics": "Pinhead lesions", "summary": "Central depression and dilated canals."},
        {"name": "Superficial suppurative", "badge": "Baelz's disease", "hemodynamics": "Crust and ulcer", "summary": "Painless swelling and induration."},
        {"name": "Deep suppurative", "badge": "Myxadenitis labialis", "hemodynamics": "Abscess and fistula", "summary": "Ends in a scar."},
        {"name": "Volkmann's cheilitis", "badge": "Severe", "hemodynamics": "Permanent enlargement", "summary": "Episodes of pain and tenderness under crusts."},
    ]},
    "om_m20_contact_cheilitis": {"title": "Sources of Contact Cheilitis (TOM p555)", "types": [
        {"name": "Lipstick", "badge": "Cosmetic", "hemodynamics": "Lanolin, azo dyes, eosin", "summary": "Usually starts at the vermilion border."},
        {"name": "Dentifrice", "badge": "Hygiene", "hemodynamics": "Peppermint, cinnamon, propolis", "summary": "Essential oils and bactericidal agents."},
        {"name": "Dental material", "badge": "Clinic", "hemodynamics": "Mercury, eugenol, epimine", "summary": "Cheilitis even without stomatitis."},
        {"name": "Food", "badge": "Diet", "hemodynamics": "Orange, mango, artichoke", "summary": "Also dermatitis around the lips."},
    ]},
    "om_m20_chapping_artery": {"title": "Forms of Actinic Elastosis (TOM p559)", "types": [
        {"name": "Cutis rhomboidalis", "badge": "Furrows", "hemodynamics": "Thickened skin", "summary": "Rhomboidal network."},
        {"name": "Dubreuilh's elastoma", "badge": "Plaque", "hemodynamics": "Diffuse", "summary": "Plaque-like lesions."},
        {"name": "Nodular elastoidosis", "badge": "Nodule", "hemodynamics": "Localized", "summary": "Nodular lesion."},
    ]},
})

SPOTTERS.extend([
    {"id": "spot_m20_pits", "title": "Two Dimples on the Lower Lip", "clue": "Girl with two pits beside the midline of the lower lip that yield mucus, and a repaired cleft palate.", "diagnosis": "Van der Woude's syndrome.", "viva_pearl": "Autosomal dominant lip pits with clefts (TOM p548)."},
    {"id": "spot_m20_double", "title": "Second Lip on Smiling", "clue": "Fold of tissue under the upper lip on smiling, droopy upper lids and a painless thyroid swelling.", "diagnosis": "Ascher's syndrome.", "viva_pearl": "Cupid bow appearance (TOM p549)."},
    {"id": "spot_m20_actinic", "title": "Farmer's Blurred Lip", "clue": "Farmer with a dry scaly lower lip; scales bleed in tiny points and the vermilion line is lost.", "diagnosis": "Actinic cheilitis.", "viva_pearl": "Premalignant; 5 percent fluorouracil for mild cases (TOM p556)."},
    {"id": "spot_m20_artery", "title": "Ulcer With a Pulse", "clue": "Chronic lower lip ulcer over a linear ridge that pulsates sideways.", "diagnosis": "Caliber persistent artery.", "viva_pearl": "Mimics squamous cell carcinoma (TOM p560)."},
    {"id": "spot_m20_granulomatous", "title": "Rubbery Lip, Fissured Tongue", "clue": "Woman with a firm non-pitting lower lip, fissured tongue and facial palsy.", "diagnosis": "Melkersson-Rosenthal syndrome with cheilitis granulomatosa.", "viva_pearl": "Triamcinolone injections weekly for 7 to 10 weeks (TOM p554)."},
])

PAIRS.extend([
    {"id": "comp_m20_pits", "title": "Congenital Lip Pit versus Commissural Pit (TOM p548-549)", "table": [["Congenital lip pit", "Paramedian lower lip, females, clefts", "Excision for cosmetics"], ["Commissural pit", "Corner of the mouth, males, no clefts", "Excision only if severe"]]},
    {"id": "comp_m20_gland_gran", "title": "Glandular versus Granulomatous Cheilitis (TOM p553-554)", "table": [["Glandular", "Mucus from red duct openings; premalignant", "Vermilionectomy"], ["Granulomatous", "Non-pitting diffuse swelling", "Triamcinolone injection"]]},
    {"id": "comp_m20_actinic_exfol", "title": "Actinic versus Exfoliative Cheilitis (TOM p556-557)", "table": [["Actinic", "Sun, outdoor worker, blurred margin", "Fluorouracil, vermilionectomy"], ["Exfoliative", "Lip biting, young girls, flakes", "Reassurance, hydrocortisone"]]},
])
# ---- TOM Chapter 22 with DMR Chapter 30 (TMJ disorders)
PRESETS.update({
    "om_m22_internal_derangement": {"title": "Stages of Disc Displacement (TOM p612-614)", "types": [
        {"name": "With reduction", "badge": "Reciprocal click", "hemodynamics": "Disc returns on opening", "summary": "Jaw deviates to the click, then to the midline."},
        {"name": "Without reduction", "badge": "Closed lock", "hemodynamics": "Disc blocks translation", "summary": "Limited opening; terminal stretching hurts."},
        {"name": "Perforation", "badge": "Grinding", "hemodynamics": "Bone meets bone", "summary": "Crepitus; ends in osteoarthritis."},
        {"name": "Posterior", "badge": "Bite lost", "hemodynamics": "Condyle over the anterior rim", "summary": "Teeth cannot meet; opening is free."},
    ]},
    "om_m22_rheumatoid_arthritis": {"title": "Radiological Stages of Rheumatoid Arthritis (TOM p601)", "types": [
        {"name": "Stage I", "badge": "Osteoporosis", "hemodynamics": "Periarticular", "summary": "Bone near the joint loses density."},
        {"name": "Stage II", "badge": "Cartilage", "hemodynamics": "Pannus", "summary": "Loss of articular cartilage."},
        {"name": "Stage III", "badge": "Erosion", "hemodynamics": "Sharpened pencil", "summary": "Bone surface eaten at the synovial attachment."},
        {"name": "Stage IV", "badge": "End stage", "hemodynamics": "Subluxation", "summary": "Subluxation and ankylosis."},
    ]},
    "om_m22_dislocation": {"title": "Types of TMJ Dislocation (TOM p611)", "types": [
        {"name": "Anterior", "badge": "Commonest", "hemodynamics": "In front of the eminence", "summary": "Open bite, drooling, empty fossa."},
        {"name": "Posterior", "badge": "Rare", "hemodynamics": "Tympanic plate", "summary": "Elderly; upward and backward thrust."},
        {"name": "Central", "badge": "Severe", "hemodynamics": "Middle cranial fossa", "summary": "Contusion, facial palsy, deafness."},
        {"name": "Medial or lateral", "badge": "Very rare", "hemodynamics": "With neck fracture", "summary": "Injury to the condylar neck."},
    ]},
    "om_m22_mpds_features": {"title": "Muscle by Muscle in MPDS (TOM p619)", "types": [
        {"name": "Temporalis", "badge": "Temple, upper teeth", "hemodynamics": "Ipsilateral deviation", "summary": "Restricted opening."},
        {"name": "Masseter", "badge": "Mandible, upper molar, ear", "hemodynamics": "Ipsilateral deviation", "summary": "Restricted opening."},
        {"name": "External pterygoid", "badge": "TMJ", "hemodynamics": "Contralateral deviation", "summary": "Condyle protrudes; acute malocclusion."},
        {"name": "Internal pterygoid", "badge": "TMJ, retromandibular, tongue", "hemodynamics": "Contralateral deviation", "summary": "Restricted movements."},
    ]},
    "om_m22_imaging": {"title": "Condylar Position on the Film (DMR p720)", "types": [
        {"name": "Inferior", "badge": "Wide space", "hemodynamics": "Fluid or blood", "summary": "Effusion or hemorrhage."},
        {"name": "Superior", "badge": "Narrow space", "hemodynamics": "Soft tissue lost", "summary": "Loss, displacement or perforation."},
        {"name": "Posterior", "badge": "Set back", "hemodynamics": "Disc forward", "summary": "Disc displacement."},
        {"name": "Anterior", "badge": "Set forward", "hemodynamics": "Erosion", "summary": "Juvenile rheumatoid arthritis."},
    ]},
})

SPOTTERS.extend([
    {"id": "spot_m22_bird", "title": "Child With a Bird Face", "clue": "Eight-year-old with a small receding chin, protrusive incisors and no mouth opening since a fall in infancy. Forced opening is painless.", "diagnosis": "Bilateral bony ankylosis of the TMJ.", "viva_pearl": "Fibrous hurts, bony does not (TOM p608)."},
    {"id": "spot_m22_parade", "title": "Soldier Who Fainted", "clue": "Cut under the chin, molars gag, blood in both ear canals.", "diagnosis": "Bilateral condylar fracture (parade ground fracture).", "viva_pearl": "The thin neck breaks first and saves the middle cranial fossa (TOM p605)."},
    {"id": "spot_m22_pencil", "title": "Sharpened Pencil", "clue": "Woman of 40 with spindle fingers and a slowly opening front bite; condyle is a thin spike.", "diagnosis": "Rheumatoid arthritis of the TMJ.", "viva_pearl": "Also called mouth piece of flute appearance (TOM p601)."},
    {"id": "spot_m22_yawn", "title": "Stuck After a Yawn", "clue": "Mouth fixed open after yawning, drooling, hollow in front of the ear, chin turned to the right.", "diagnosis": "Anterior dislocation of the left TMJ.", "viva_pearl": "The chin points to the normal side (TOM p611)."},
    {"id": "spot_m22_mice", "title": "Creaking Joint at Dusk", "clue": "Woman over 50 with evening pain; condyle flat and dense, beak in front, small holes under the surface.", "diagnosis": "Osteoarthritis with beaking and Ely's cysts.", "viva_pearl": "First erosion about 6 months after pain begins (TOM p599)."},
    {"id": "spot_m22_scissors", "title": "Half-open Scissors", "clue": "Child with a small mandible born by forceps delivery; panoramic film shows crossed blades instead of a condyle.", "diagnosis": "Neonatal condylar fracture.", "viva_pearl": "Medially displaced carrot-shaped condyle over the neck remnant (DMR p747)."},
    {"id": "spot_m22_toadstool", "title": "Mushroom Condyle", "clue": "Symptom-free girl of 14 with a flat, wide condyle on a short neck tilted backwards.", "diagnosis": "Juvenile arthrosis (Boering's arthrosis).", "viva_pearl": "The condyle was once normal (DMR p732)."},
])

PAIRS.extend([
    {"id": "comp_m22_hypo_hyper", "title": "Condylar Hypoplasia versus Hyperplasia (TOM p594-597)", "table": [["Hypoplasia", "Chin to the affected side, class II", "Costochondral graft"], ["Hyperplasia", "Chin to the unaffected side, cross bite", "Condylectomy"]]},
    {"id": "comp_m22_oa_ra", "title": "Osteoarthritis versus Rheumatoid Arthritis (TOM p598-602)", "table": [["Osteoarthritis", "Unilateral, evening pain, osteophytes", "Splint, NSAID, lavage"], ["Rheumatoid", "Bilateral, pannus, sharpened pencil", "NSAID, steroid injection, synovectomy"]]},
    {"id": "comp_m22_sub_disloc", "title": "Subluxation versus Dislocation (TOM p611-612)", "table": [["Subluxation", "Returns by itself with a jump", "Sclerosing agent"], ["Dislocation", "Locked open", "Manual reduction"]]},
    {"id": "comp_m22_mpds_disc", "title": "MPDS versus Internal Derangement (TOM p613-619)", "table": [["MPDS", "Muscle tender, joint not tender, film normal", "Education, exercise, heat, splint"], ["Internal derangement", "Joint tender, reciprocal click, disc displaced on MRI", "Bite plane; surgery if it fails"]]},
    {"id": "comp_m22_gout_pseudo", "title": "Gout versus Pseudogout (DMR p743-744)", "table": [["Gout", "Urate; punched out bone", "Colchicine, diet"], ["Pseudogout", "Calcium pyrophosphate; fine even specks", "Remove deposits, colchicine"]]},
])
# ---- TOM Chapter 23 with DMR Chapter 35 (salivary gland disorders)
PRESETS.update({
    "om_m23_sialographic_signs": {"title": "Pathological Sialograms (DMR p874-876)", "types": [
        {"name": "Stone", "badge": "Filling defect", "hemodynamics": "Duct wide behind it", "summary": "Contrast is held on the emptying film."},
        {"name": "Sialodochitis", "badge": "Sausage link", "hemodynamics": "Strictures and dilatations", "summary": "Main duct is affected; acini are normal."},
        {"name": "Sjogren's syndrome", "badge": "Snowstorm", "hemodynamics": "Dye leaks from weak ducts", "summary": "Even dots, retention, thin few ducts."},
        {"name": "Tumor", "badge": "Ball in hand", "hemodynamics": "Ducts displaced", "summary": "Underfilling where the mass sits."},
    ]},
    "om_m23_classification_tests": {"title": "Choose the Salivary Gland Test (DMR p871-881)", "types": [
        {"name": "Sialography", "badge": "Ducts", "hemodynamics": "Contrast into the duct", "summary": "Not in acute infection or contrast allergy."},
        {"name": "Scintigraphy", "badge": "Function", "hemodynamics": "Tc 99m pertechnetate", "summary": "Warthin's tumor and oncocytoma are hot."},
        {"name": "Ultrasound", "badge": "Solid or cystic", "hemodynamics": "No radiation", "summary": "Stone gives an acoustic shadow."},
        {"name": "CT", "badge": "Bone and stones", "hemodynamics": "Ionizing", "summary": "Also inflammatory disease."},
        {"name": "MRI", "badge": "Soft tissue", "hemodynamics": "Before tumor surgery", "summary": "Not with a pacemaker or metal clips."},
    ]},
    "om_m23_xerostomia_management": {"title": "Drugs for a Dry Mouth (TOM p633)", "types": [
        {"name": "Pilocarpine", "badge": "5 mg TDS", "hemodynamics": "Acts for 3 hours", "summary": "Not in asthma."},
        {"name": "Bromhexine", "badge": "8 mg TDS", "hemodynamics": "Stimulant", "summary": "Needs gland tissue that still works (extra)."},
        {"name": "Anethole trithione", "badge": "25 mg", "hemodynamics": "1 to 2 tablets TDS", "summary": "Stimulant."},
        {"name": "Substitute", "badge": "Cellulose base", "hemodynamics": "Replaces lost saliva", "summary": "Viscous, costly, no protection."},
    ]},
    "om_m23_tumor_classification": {"title": "Malignant Share by Gland (DMR p893)", "types": [
        {"name": "Parotid", "badge": "20 percent", "hemodynamics": "Largest gland", "summary": "Most tumors, lowest malignant share."},
        {"name": "Submandibular", "badge": "50 to 60 percent", "hemodynamics": "Middle", "summary": "About half are malignant."},
        {"name": "Minor glands", "badge": "60 to 75 percent", "hemodynamics": "Palate first", "summary": "Biopsy a firm palatal lump."},
        {"name": "Sublingual", "badge": "90 percent", "hemodynamics": "Smallest major gland", "summary": "Rare, but nearly always malignant."},
    ]},
})

SPOTTERS.extend([
    {"id": "spot_m23_meal", "title": "Lunch-hour Lump", "clue": "Man with a painful lump under the jaw that rises at lunch and settles by evening; one swab stays dry after lemon.", "diagnosis": "Sialolith in Wharton's duct.", "viva_pearl": "Submandibular gland has 83 percent of stones (TOM p634)."},
    {"id": "spot_m23_stafne", "title": "Hole Below the Canal", "clue": "Panoramic film taken for a wisdom tooth shows a dense-bordered oval, 2 cm, below the canal near the angle. No symptoms.", "diagnosis": "Stafne's defect.", "viva_pearl": "No treatment (TOM p631)."},
    {"id": "spot_m23_ranula", "title": "Frog Under the Tongue", "clue": "Blue, fluctuant dome on one side of the frenum that glows under a torch.", "diagnosis": "Ranula.", "viva_pearl": "Sublingual dermoid is midline and does not glow (TOM p640)."},
    {"id": "spot_m23_snow", "title": "Snowstorm", "clue": "Woman with sandy eyes, burning mouth and cervical caries; the sialogram shows even dots round a normal main duct.", "diagnosis": "Sjogren's syndrome.", "viva_pearl": "Confirm with a lower lip biopsy (TOM p647)."},
    {"id": "spot_m23_hot", "title": "Glowing Lump", "clue": "Man in his sixth decade with soft lumps at the lower pole of both parotids that stay hot after lemon.", "diagnosis": "Warthin's tumor.", "viva_pearl": "Oncocytoma is also hot (DMR p878)."},
    {"id": "spot_m23_heerfordt", "title": "Red Eyes, Full Cheeks", "clue": "Patient of 30 with uveitis, then firm swelling of both parotids and facial palsy.", "diagnosis": "Heerfordt's syndrome (uveoparotid fever).", "viva_pearl": "A form of sarcoidosis (TOM p648)."},
    {"id": "spot_m23_crater", "title": "Scary Hole That Heals", "clue": "Man of 45 with a deep 2 cm palatal crater under an old denture and hardly any pain.", "diagnosis": "Necrotizing sialometaplasia.", "viva_pearl": "Heals in six to twelve weeks (TOM p659)."},
])

PAIRS.extend([
    {"id": "comp_m23_ducts", "title": "Stensen's Duct versus Wharton's Duct (TOM p625-626, DMR p873)", "table": [["Stensen's", "Thick wall; upper second molar", "Tree in winter, 1 to 2 mm"], ["Wharton's", "Thin wall; sublingual papilla", "Bush in winter, 3 to 4 mm"]]},
    {"id": "comp_m23_mucocele", "title": "Mucocele versus Salivary Duct Cyst (TOM p638-641)", "table": [["Mucocele", "Torn duct, no lining, young, lower lip", "Excise with feeding glands"], ["Duct cyst", "Blocked duct, epithelial lining, older", "Conservative excision"]]},
    {"id": "comp_m23_mumps_bact", "title": "Mumps versus Acute Bacterial Sialadenitis (TOM p642-644)", "table": [["Mumps", "Child, both sides, clear saliva", "Symptomatic care"], ["Bacterial", "Adult, one side, pus", "Antibiotics, fluids, drainage"]]},
    {"id": "comp_m23_pleo_warthin", "title": "Pleomorphic Adenoma versus Warthin's Tumor (TOM p650-653, DMR p889-891)", "table": [["Pleomorphic", "Women, one side, firm, cold scan", "Remove lobe with tumor"], ["Warthin", "Men, often both sides, doughy, hot scan", "Superficial parotidectomy"]]},
    {"id": "comp_m23_phleb_sialo", "title": "Phlebolith versus Sialolith (DMR p883, p893)", "table": [["Phlebolith", "Radiolucent center, often multiple", "Hemangioma"], ["Sialolith", "Layered or homogeneous, usually one", "Swelling at meals"]]},
])
# ---- TOM Chapter 24 with DMR Chapter 31 (maxillary sinus disorders)
PRESETS.update({
    "om_m24_sinusitis_features": {"title": "Types of Maxillary Sinusitis (TOM p666-667, DMR p773-774)", "types": [
        {"name": "Acute", "badge": "Under 2 weeks", "hemodynamics": "Severe pain, fever", "summary": "Worse on stooping; teeth tender."},
        {"name": "Subacute", "badge": "2 weeks to 3 months", "hemodynamics": "No pain or toxemia", "summary": "Purulent discharge, cough, sore throat."},
        {"name": "Chronic", "badge": "Over 3 months", "hemodynamics": "Low grade fever", "summary": "Tired, stuffy face; thick sclerotic wall."},
    ]},
    "om_m24_sinusitis_radiology": {"title": "Patterns of Sinus Opacity (TOM p667, DMR p774)", "types": [
        {"name": "Floor only", "badge": "Localized", "hemodynamics": "Often dental", "summary": "Thick lining at the base of the sinus."},
        {"name": "All round", "badge": "Generalized", "hemodynamics": "Whole wall", "summary": "Mucosa thick along every wall."},
        {"name": "All but the ostium", "badge": "Nearly full", "hemodynamics": "Air at the medial wall", "summary": "Only the region of the ostium is clear."},
        {"name": "Complete", "badge": "Full", "hemodynamics": "No air", "summary": "Completely radiopaque sinus."},
    ]},
    "om_m24_carcinoma_features": {"title": "Antral Carcinoma by the Wall Involved (TOM p672, DMR p779-780)", "types": [
        {"name": "Medial", "badge": "Nose", "hemodynamics": "Obstruction, bleeding", "summary": "Epiphora if the lacrimal duct is blocked."},
        {"name": "Floor", "badge": "Mouth", "hemodynamics": "Loose, numb teeth", "summary": "Swollen palate; denture does not fit."},
        {"name": "Roof", "badge": "Orbit", "hemodynamics": "Diplopia, proptosis", "summary": "Pain over the cheek and upper teeth."},
        {"name": "Lateral", "badge": "Cheek", "hemodynamics": "Swelling", "summary": "Hyperesthesia of maxillary teeth."},
        {"name": "Posterior", "badge": "Pterygoid region", "hemodynamics": "Trismus", "summary": "Stuffy ear and referred pain."},
    ]},
    "om_m24_oaf_management": {"title": "Oroantral Opening: What to Do (TOM p677)", "types": [
        {"name": "Test", "badge": "Air blow", "hemodynamics": "Pinched nose, open mouth", "summary": "Bubbles in the socket."},
        {"name": "Small", "badge": "Protect the clot", "hemodynamics": "No rinsing or nose blowing", "summary": "Most heal normally."},
        {"name": "Large", "badge": "Flap closure", "hemodynamics": "Buccal and palatal flaps", "summary": "Relaxing incision away from the palatine artery."},
        {"name": "Old fistula", "badge": "Drain first", "hemodynamics": "Cauterize polyps", "summary": "Warm salt water 3 or 4 times daily."},
    ]},
})

SPOTTERS.extend([
    {"id": "spot_m24_drop", "title": "Hanging Drop", "clue": "Player struck on the eye sees double on looking up; a tear-drop shadow hangs in the upper antrum.", "diagnosis": "Blow-out fracture of the orbital floor.", "viva_pearl": "Inferior rectus is trapped (TOM p675)."},
    {"id": "spot_m24_dome", "title": "Dome Without a Border", "clue": "Man of 25, no symptoms; smooth dome on the sinus floor with no white margin and an intact floor line.", "diagnosis": "Antral pseudocyst.", "viva_pearl": "DMR advises no treatment (DMR p776)."},
    {"id": "spot_m24_nose_water", "title": "Water Down the Nose", "clue": "After extraction of an upper first molar, water comes out of the nose on rinsing and the patient cannot smoke.", "diagnosis": "Oroantral opening.", "viva_pearl": "Bubbles on the air blow test (TOM p677)."},
    {"id": "spot_m24_denture", "title": "Denture That No Longer Fits", "clue": "Shoe worker of 60 with numb loose upper teeth, one-sided nosebleed and a palatal ulcer.", "diagnosis": "Squamous cell carcinoma of the maxillary sinus.", "viva_pearl": "Loss of the lateral wall line is a sensitive sign (TOM p673)."},
    {"id": "spot_m24_saint", "title": "Aspirin and a Blocked Nose", "clue": "Young asthmatic who reacts to aspirin has soft masses in the nose and both antra.", "diagnosis": "Antral polyposis with Saint's triad.", "viva_pearl": "Polyp through the ostium is antrochoanal (TOM p671)."},
    {"id": "spot_m24_ground", "title": "Shrinking Sinus", "clue": "Girl of 13 with painless fullness of the posterior maxilla; the film shows ground glass bone in a small sinus.", "diagnosis": "Craniofacial fibrous dysplasia.", "viva_pearl": "Roots are displaced but not resorbed (DMR p785)."},
])

PAIRS.extend([
    {"id": "comp_m24_pseudo_odonto", "title": "Antral Pseudocyst versus Odontogenic Cyst (TOM p669, DMR p776, p783)", "table": [["Pseudocyst", "Dome, no cortex, floor intact", "None, or Caldwell-Luc if large"], ["Odontogenic cyst", "Cortical line, floor raised, related tooth", "Treat the tooth and cyst (extra)"]]},
    {"id": "comp_m24_mucocele_ca", "title": "Sinus Mucocele versus Carcinoma (TOM p669-674)", "table": [["Mucocele", "Round sinus, thin expanded wall", "Caldwell-Luc or endoscopic antrostomy"], ["Carcinoma", "Ragged destruction, loose teeth", "Radiotherapy, surgery"]]},
    {"id": "comp_m24_contusion", "title": "Sinus Contusion versus Sinusitis (TOM p675)", "table": [["Contusion", "Blow, bloody discharge", "Resolves rapidly"], ["Sinusitis", "Cold or tooth, purulent discharge", "Antibiotic, drainage"]]},
    {"id": "comp_m24_root_lith", "title": "Root Fragment versus Antrolith (TOM p678, DMR p786)", "table": [["Root", "Pulp canal, moves on tilting", "Socket or Caldwell-Luc removal"], ["Antrolith", "Layers, fixed to the wall", "Remove if symptomatic"]]},
    {"id": "comp_m24_opening", "title": "Oroantral Opening versus Fistula (TOM p676-677)", "table": [["Opening", "Fresh, no pathological lining", "Protect the clot or close at once"], ["Fistula", "Dimple, foul taste, polyp", "Drainage, then closure"]]},
])


# ---- TOM Chapter 25 with DMR Chapter 33 (traumatic injuries)
PRESETS.update({
    "om_m25_tooth_classification": {"title": "Ellis and Davey's Classes (TOM p683)", "types": [
        {"name": "Class I", "badge": "Enamel", "hemodynamics": "Simple crown fracture", "summary": "Only enamel is involved."},
        {"name": "Class II", "badge": "Dentin", "hemodynamics": "Pulp closed", "summary": "Considerable dentin, no pulp exposure."},
        {"name": "Class III", "badge": "Pulp", "hemodynamics": "Pulp open", "summary": "Considerable dentin with pulp exposure."},
        {"name": "Class IV", "badge": "Nonvital", "hemodynamics": "With or without crown loss", "summary": "The traumatized tooth loses its vitality."},
        {"name": "Class V", "badge": "Lost", "hemodynamics": "Empty socket", "summary": "Tooth lost due to trauma."},
        {"name": "Class VI", "badge": "Root", "hemodynamics": "With or without crown loss", "summary": "Fracture of the root."},
        {"name": "Class VII", "badge": "Displaced", "hemodynamics": "No fracture", "summary": "Displacement of the tooth only."},
        {"name": "Class VIII", "badge": "Whole crown", "hemodynamics": "Printed 'crown and mass'", "summary": "Fracture of the crown en masse (wording extra)."},
        {"name": "Class IX", "badge": "Deciduous", "hemodynamics": "Milk teeth", "summary": "Fracture of deciduous teeth."},
    ]},
    "om_m25_luxation": {"title": "Luxation and Splinting (TOM p684-685)", "types": [
        {"name": "Subluxation", "badge": "7 to 10 days", "hemodynamics": "Loose, in place", "summary": "Splint if several teeth are involved."},
        {"name": "Extrusive", "badge": "2 to 3 weeks", "hemodynamics": "Partly out", "summary": "Push back, splint, review monthly."},
        {"name": "Lateral", "badge": "14 days or more", "hemodynamics": "Apex locked in labial bone", "summary": "Free the apex, then press it home."},
        {"name": "Intrusive", "badge": "Wait and watch", "hemodynamics": "Driven into bone", "summary": "Root canal therapy in almost all."},
    ]},
    "om_m25_mandible_classification": {"title": "Kruger's General Classification (DMR p829)", "types": [
        {"name": "Simple", "badge": "Closed", "hemodynamics": "Condyle, coronoid, ramus, edentulous body", "summary": "Linear fracture with no opening to the mouth or skin."},
        {"name": "Compound", "badge": "Open", "hemodynamics": "Tooth-bearing area", "summary": "Opens through the periodontal membrane."},
        {"name": "Complicated", "badge": "Vital structures", "hemodynamics": "Vessels or nerves (extra)", "summary": "Treatment and prognosis are affected."},
        {"name": "Comminuted", "badge": "Many pieces", "hemodynamics": "Sharp objects, missiles", "summary": "Usually compound, with tissue loss."},
        {"name": "Pathological", "badge": "Weak bone", "hemodynamics": "Osteomyelitis, neoplasm", "summary": "Breaks on minimum trauma."},
        {"name": "Greenstick", "badge": "Children", "hemodynamics": "One cortex", "summary": "Rare variant of simple fracture."},
    ]},
    "om_m25_midface_classification": {"title": "Le Fort Fractures (TOM p695-698)", "types": [
        {"name": "Le Fort I", "badge": "Horizontal", "hemodynamics": "Palate floats", "summary": "Above the nasal floor; lower third of the pterygoid lamina."},
        {"name": "Le Fort II", "badge": "Pyramidal", "hemodynamics": "Nose and palate move", "summary": "Through the infraorbital margins; moon face."},
        {"name": "Le Fort III", "badge": "Suprazygomatic", "hemodynamics": "Whole face moves", "summary": "Craniofacial disjunction with hooding of the eyes."},
    ]},
    "om_m25_zmc": {"title": "Zygomaticomaxillary Complex Fractures (TOM p698)", "types": [
        {"name": "Class I", "badge": "Undisplaced", "hemodynamics": "Minimum or none", "summary": "Often needs no treatment."},
        {"name": "Class II", "badge": "Rotated", "hemodynamics": "Vertical (A) or longitudinal (B) axis", "summary": "Orbital ring inverted or everted, or frontal process displaced."},
        {"name": "Class III", "badge": "En bloc", "hemodynamics": "Medial, inferior, lateral", "summary": "The bone moves as one piece."},
        {"name": "Class IV", "badge": "Comminuted", "hemodynamics": "Many fragments", "summary": "Open reduction is indicated."},
        {"name": "Class V", "badge": "Arch alone", "hemodynamics": "Zygoma in place", "summary": "Submentovertex view shows it."},
    ]},
})

SPOTTERS.extend([
    {"id": "spot_m25_hooding", "title": "Hooded Eyes", "clue": "Road accident; long flat face, clear fluid from the nose, one eye lower with its lid hanging, and the cheekbones move with the palate.", "diagnosis": "Le Fort III fracture.", "viva_pearl": "The line passes above Whitnall's tubercle (TOM p697)."},
    {"id": "spot_m25_guardsman", "title": "Soldier on Parade", "clue": "Fainted and fell on the chin; cut chin, anterior open bite, pain in front of both ears.", "diagnosis": "Guardsman fracture: symphysis and both condyles.", "viva_pearl": "It is a multiple fracture by direct and indirect violence (TOM p692)."},
    {"id": "spot_m25_crackle", "title": "Crackling Cheek", "clue": "Cheek and neck swell within minutes of using an air rotor; the skin crackles on palpation.", "diagnosis": "Cervicofacial emphysema.", "viva_pearl": "It usually resolves in 2 to 5 days (TOM p682)."},
    {"id": "spot_m25_twolines", "title": "Two Dark Lines", "clue": "Panoramic film shows two dark lines in the body of the mandible that meet at the lower border.", "diagnosis": "One oblique fracture through both cortices.", "viva_pearl": "Confirm with a right-angled view (DMR p837)."},
    {"id": "spot_m25_cracked", "title": "Old Root Filling, New Ache", "clue": "Lower molar with a post, dull pain on biting for months and bone loss that starts at the crest.", "diagnosis": "Vertical root fracture.", "viva_pearl": "Denta scan shows it best (DMR p814)."},
    {"id": "spot_m25_socket", "title": "Pain on Day Three", "clue": "Severe pain and foul smell after removal of an impacted lower third molar; bare bone, no pus.", "diagnosis": "Dry socket.", "viva_pearl": "Pack with an obtundent such as zinc oxide eugenol (TOM p701)."},
    {"id": "spot_m25_arch", "title": "Cannot Open After a Punch", "clue": "Blow to the side of the face, dimple over the cheekbone and limited opening.", "diagnosis": "Zygomatic arch fracture.", "viva_pearl": "Submentovertex view shows three fracture sites (DMR p825)."},
])

PAIRS.extend([
    {"id": "comp_m25_macule", "title": "Erythematous Macule versus Ecchymosis (TOM p681-682)", "table": [["Erythematous macule", "May blanch on pressure", "Remove the irritant"], ["Ecchymosis", "Does not blanch", "No treatment"]]},
    {"id": "comp_m25_sub_conc", "title": "Concussion versus Subluxation (TOM p683-684)", "table": [["Concussion", "Tender, not loose", "Relieve the bite"], ["Subluxation", "Loose, not displaced", "Splint 7 to 10 days"]]},
    {"id": "comp_m25_lf23", "title": "Le Fort II versus Le Fort III (TOM p696-698)", "table": [["Le Fort II", "Nose and palate move, zygoma firm", "Reduction, intermaxillary fixation"], ["Le Fort III", "Whole face moves, hooding", "Airway first, external immobilization"]]},
    {"id": "comp_m25_favorable", "title": "Favorable versus Unfavorable Fracture (TOM p692)", "table": [["Favorable", "Muscles hold the pieces together", "Little displacement"], ["Unfavorable", "Muscles pull the pieces apart", "Marked displacement"]]},
    {"id": "comp_m25_line_suture", "title": "Fracture Line versus Suture (TOM p700)", "table": [["Fracture", "No white borders", "Often one side"], ["Suture", "White line on each side", "Usually both sides"]]},
    {"id": "comp_m25_union", "title": "Non-union versus Fibrous Union (TOM p700)", "table": [["Non-union", "Rounded sclerosed ends", "Infection, poor immobilization"], ["Fibrous union", "Fibrous tissue between ends", "Pseudoarthrosis"]]},
])


# ---- TOM Chapter 26 with DMR Chapter 32 (soft tissue calcifications)
PRESETS.update({
    "om_m26_classification": {"title": "Groups of Soft Tissue Calcification (TOM p703-708, DMR p790-800)", "types": [
        {"name": "Dystrophic", "badge": "Damaged tissue", "hemodynamics": "Serum calcium normal", "summary": "Lymph nodes, tonsil, cysticercosis and arteries."},
        {"name": "Idiopathic", "badge": "Normal tissue", "hemodynamics": "Serum calcium normal", "summary": "Sialolith, phlebolith, laryngeal cartilage, rhinolith and antrolith."},
        {"name": "Metastatic", "badge": "Normal tissue", "hemodynamics": "Serum calcium or phosphate raised", "summary": "Both books list stylohyoid ossification, osteoma cutis and myositis ossificans here."},
    ]},
    "om_m26_arterial": {"title": "Arterial Calcification (DMR p794-795)", "types": [
        {"name": "Monckeberg's", "badge": "Media", "hemodynamics": "Peripheral vascular disease", "summary": "Pipe stem or tram track; ring in cross section."},
        {"name": "Atherosclerotic plaque", "badge": "Intima", "hemodynamics": "Cerebral emboli", "summary": "Irregular vertical opacities beside C3-C4."},
    ]},
    "om_m26_stylohyoid": {"title": "Eagle's and Stylohyoid Syndromes (DMR p801)", "types": [
        {"name": "Eagle's syndrome", "badge": "Neck trauma", "hemodynamics": "Glossopharyngeal nerve", "summary": "Pharyngeal pain after an event such as tonsillectomy."},
        {"name": "Stylohyoid syndrome", "badge": "No trauma", "hemodynamics": "Sympathetic tissue of the carotid wall", "summary": "Carotidynia, vertigo and syncope; more prevalent."},
    ]},
    "om_m26_myositis_localized": {"title": "Myositis Ossificans (TOM p710-711, DMR p802-804)", "types": [
        {"name": "Localized", "badge": "Trauma", "hemodynamics": "One muscle, often the masseter", "summary": "Rest, then excision when stationary."},
        {"name": "Progressive", "badge": "Child under 6", "hemodynamics": "Neck and back, then limbs", "summary": "Petrified man; no effective treatment."},
    ]},
})

SPOTTERS.extend([
    {"id": "spot_m26_coral", "title": "Coral Below the Angle", "clue": "Symptomless mobile hard lump in the neck; film shows an irregular cauliflower opacity below the angle of the mandible.", "diagnosis": "Calcified lymph node.", "viva_pearl": "Tuberculosis is the classic cause (TOM p704)."},
    {"id": "spot_m26_ramus", "title": "Speckled Ramus", "clue": "Panoramic film with small dots over the middle of the ramus where the tongue shadow crosses; bad breath and repeated sore throats.", "diagnosis": "Tonsilloliths.", "viva_pearl": "A PA or open Towne's view puts them medial to the ramus (TOM p705)."},
    {"id": "spot_m26_rice", "title": "Rice in the Muscles", "clue": "Seizures; many small elliptical opacities in the muscles of the face and neck.", "diagnosis": "Cysticercosis.", "viva_pearl": "The living larva is not visible on a film (DMR p794)."},
    {"id": "spot_m26_target", "title": "Targets in the Cheek", "clue": "Bluish cheek swelling that blanches on pressure; film shows several rings with dark centers.", "diagnosis": "Phleboliths in a hemangioma.", "viva_pearl": "In the head and neck they always indicate a hemangioma (DMR p798)."},
    {"id": "spot_m26_c4", "title": "Ragged Line Beside C3-C4", "clue": "Diabetic patient; vertical irregular opacities beside the greater cornu of the hyoid on a panoramic film.", "diagnosis": "Calcified carotid plaque.", "viva_pearl": "Refer for cerebrovascular and cardiovascular workup (DMR p795)."},
    {"id": "spot_m26_yawn", "title": "Pain on Yawning", "clue": "Throat pain on yawning years after tonsillectomy; a hard point is felt over the tonsil.", "diagnosis": "Eagle's syndrome.", "viva_pearl": "Glossopharyngeal nerve is impinged (DMR p801)."},
    {"id": "spot_m26_washer", "title": "Washers Over the Roots", "clue": "Old acne scars; tiny ring opacities over the roots that move off the bone when the cheek is blown out.", "diagnosis": "Osteoma cutis.", "viva_pearl": "The dark center is fatty marrow (TOM p709)."},
])

PAIRS.extend([
    {"id": "comp_m26_groups", "title": "Dystrophic versus Metastatic Calcification (DMR p790, p800)", "table": [["Dystrophic", "Dead or damaged tissue", "Serum calcium normal"], ["Metastatic", "Normal tissue", "Serum calcium or phosphate raised"]]},
    {"id": "comp_m26_node_stone", "title": "Calcified Node versus Sialolith (TOM p704, DMR p792)", "table": [["Calcified node", "Irregular, cauliflower", "No pain"], ["Sialolith", "Smooth outline", "Painful"]]},
    {"id": "comp_m26_trit_plaque", "title": "Triticeous Cartilage versus Carotid Plaque (DMR p795, p799)", "table": [["Triticeous cartilage", "Single, uniform", "No treatment"], ["Plaque", "Multiple, irregular", "Refer"]]},
    {"id": "comp_m26_rhinoliths", "title": "True versus False Rhinolith (TOM p707)", "table": [["True", "Endogenous nidus", "Clot, mucus, bacteria"], ["False", "Exogenous nidus", "Bead, pebble, food"]]},
    {"id": "comp_m26_mo_sarcoma", "title": "Myositis Ossificans versus Osteogenic Sarcoma (DMR p803-804)", "table": [["Myositis ossificans", "Dark band from the bone", "Pseudotrabeculae"], ["Osteogenic sarcoma", "Joined to the bone", "Bone destruction"]]},
])


# ---- TOM Chapter 27 (bacterial infections)
PRESETS.update({
    "om_m27_syphilis_overview": {"title": "Stages of Syphilis (TOM p715-717)", "types": [
        {"name": "Primary", "badge": "3 to 90 days", "hemodynamics": "Chancre | Regional nodes", "summary": "Painless indurated ulcer with rolled raised edges."},
        {"name": "Secondary", "badge": "4 to 10 weeks later", "hemodynamics": "Blood spread | Generalized nodes", "summary": "Rash, mucus patches, snail track ulcers, split papule and condyloma latum."},
        {"name": "Latent", "badge": "Silent", "hemodynamics": "Serology positive", "summary": "No signs or symptoms."},
        {"name": "Tertiary", "badge": "From the third year", "hemodynamics": "Gumma | Aorta | Nervous system", "summary": "Locally destructive and non-infectious."},
        {"name": "Congenital", "badge": "Placenta", "hemodynamics": "Teeth | Ear | Eye", "summary": "Hutchinson's triad."},
    ]},
    "om_m27_nonvenereal_treponematoses": {"title": "Non-venereal Treponematoses (TOM p719-720)", "types": [
        {"name": "Endemic syphilis", "badge": "Bejel", "hemodynamics": "Shared drinking bowls", "summary": "Mucus patches, sabre tibia and rhinopharyngitis mutilans."},
        {"name": "Pinta", "badge": "T. carateum", "hemodynamics": "Skin only", "summary": "Pintides that lose their pigment."},
        {"name": "Yaws", "badge": "T. pertenue", "hemodynamics": "Skin and bone", "summary": "Papilloma, goundou and gangosa."},
    ]},
    "om_m27_leprosy_types": {"title": "Types of Leprosy (TOM p722)", "types": [
        {"name": "Tuberculoid", "badge": "Paucibacillary", "hemodynamics": "Good immunity", "summary": "Few sharp anesthetic patches."},
        {"name": "Borderline", "badge": "Between the poles", "hemodynamics": "Unstable immunity", "summary": "Tuberculoid or lepromatous borderline."},
        {"name": "Lepromatous", "badge": "Multibacillary", "hemodynamics": "Deficient immunity", "summary": "Many ill-defined nodules; face and mouth involved."},
        {"name": "Others", "badge": "Listed forms", "hemodynamics": "Polyneuritic | Indeterminate | ENL", "summary": "Many nerves, no specific lesion, and the severe nodular reaction."},
    ]},
    "om_m27_tb_general": {"title": "International Classes of Tuberculosis (TOM p725)", "types": [
        {"name": "Class 0 and 1", "badge": "No infection", "hemodynamics": "Mantoux under 5 mm", "summary": "Class 0 never exposed; class 1 exposed."},
        {"name": "Class 2", "badge": "Infected, no disease", "hemodynamics": "Over 5 mm; over 10 mm in HIV", "summary": "Figures as printed."},
        {"name": "Class 3", "badge": "Current disease", "hemodynamics": "Clinical and radiological evidence", "summary": "Active tuberculosis."},
        {"name": "Class 4", "badge": "Past disease", "hemodynamics": "Bacteriology negative", "summary": "Old radiographic findings only."},
        {"name": "Class 5", "badge": "Suspect", "hemodynamics": "Results pending", "summary": "Not for more than 3 months."},
    ]},
    "om_m27_actinomycosis": {"title": "Forms of Actinomycosis (TOM p727)", "types": [
        {"name": "Cervicofacial", "badge": "Commonest", "hemodynamics": "Submandibular", "summary": "Painless indurated mass with sinuses and sulfur granules."},
        {"name": "Abdominal", "badge": "Most serious", "hemodynamics": "Surgery, fish or chicken bone", "summary": "Fever, vomiting and a palpable mass."},
        {"name": "Pulmonary", "badge": "Pleura", "hemodynamics": "Cough, pleural pain", "summary": "Empyema and sinus."},
        {"name": "Cutaneous", "badge": "Human bite", "hemodynamics": "Subcutaneous", "summary": "Swelling that softens and ruptures."},
    ]},
    "om_m27_tetanus": {"title": "Forms of Tetanus (TOM p732)", "types": [
        {"name": "Local", "badge": "Under 1 percent mortality", "hemodynamics": "Near the wound", "summary": "Spasm at the site of entry."},
        {"name": "Generalized", "badge": "Whole body", "hemodynamics": "Opisthotonos", "summary": "Reflex spasms and respiratory failure."},
        {"name": "Cephalic", "badge": "Head and neck wound", "hemodynamics": "7th nerve", "summary": "Cranial nerve palsy."},
        {"name": "Neonatal", "badge": "3 to 10 days", "hemodynamics": "Umbilical cord", "summary": "Poor suckling and crying; high fatality."},
        {"name": "Chronic", "badge": "Years", "hemodynamics": "Persisting focus", "summary": "Intermittent spasm of single muscles."},
    ]},
})

SPOTTERS.extend([
    {"id": "spot_m27_chancre", "title": "Hard Sore on the Lower Lip", "clue": "Round indurated ulcer with a raised copper colored border; rubbery painless nodes.", "diagnosis": "Chancre of primary syphilis.", "viva_pearl": "Heals by itself in 3 to 8 weeks (TOM p716)."},
    {"id": "spot_m27_perforation", "title": "Hole in the Palate", "clue": "Painless punched out midline perforation in an adult; positive serology.", "diagnosis": "Gumma of tertiary syphilis.", "viva_pearl": "A hypersensitivity reaction to the treponeme (TOM p717)."},
    {"id": "spot_m27_notch", "title": "Notched Incisors", "clue": "Screwdriver shaped notched incisors, bud shaped first molars, deafness.", "diagnosis": "Congenital syphilis.", "viva_pearl": "Look for interstitial keratitis to complete the triad (TOM p718)."},
    {"id": "spot_m27_lion", "title": "Folded Forehead", "clue": "Corrugated thick facial skin, long earlobes, saddle nose, pink upper incisors.", "diagnosis": "Lepromatous leprosy.", "viva_pearl": "Lepromin test is negative (TOM p724)."},
    {"id": "spot_m27_undermined", "title": "Undermined Tongue Ulcer", "clue": "Slow painful ulcer with undermined edges, yellowish granular base and tiny nodules around it.", "diagnosis": "Tuberculous ulcer.", "viva_pearl": "The nodules are sentinel tubercles (TOM p726)."},
    {"id": "spot_m27_grains", "title": "Yellow Grains Below the Jaw", "clue": "Hard purplish submandibular skin with several sinuses; yellow grains in the pus.", "diagnosis": "Cervicofacial actinomycosis.", "viva_pearl": "Surgery and long penicillin are both needed (TOM p728)."},
    {"id": "spot_m27_straw", "title": "White Tongue With Red Knobs", "clue": "Feverish child in winter, rough scarlet rash, pale ring around the mouth.", "diagnosis": "Scarlet fever.", "viva_pearl": "The coat is lost later and the tongue is then called raspberry (TOM p729)."},
    {"id": "spot_m27_lockjaw", "title": "Grin and Lock Jaw", "clue": "Young man with a splinter wound cannot open the mouth; corners of the mouth are drawn back.", "diagnosis": "Tetanus.", "viva_pearl": "Rigidity of the muscles of mastication is usually the first sign (TOM p732)."},
    {"id": "spot_m27_pulse", "title": "Gingiva That Moves", "clue": "Granulomatous swelling with an opening that pulsates in a mouth-breather with cerebral palsy.", "diagnosis": "Oral myiasis.", "viva_pearl": "Hydrogen peroxide brings the larvae out (TOM p734)."},
])

PAIRS.extend([
    {"id": "comp_m27_edges", "title": "Edges of Three Ulcers (TOM p716-717, p726)", "table": [["Chancre", "Rolled, raised", "Indurated"], ["Gumma", "Punched out", "Midline palate"], ["Tuberculous", "Undermined", "Minimum induration"]]},
    {"id": "comp_m27_leprosy", "title": "Tuberculoid versus Lepromatous Leprosy (TOM p722-724)", "table": [["Tuberculoid", "Few, sharp, numb", "Lepromin positive"], ["Lepromatous", "Many, ill-defined", "Lepromin negative"]]},
    {"id": "comp_m27_lepromin", "title": "Fernandez versus Mitsuda (TOM p724)", "table": [["Fernandez", "24 to 48 hours", "Erythema, induration"], ["Mitsuda", "Peak at 4 weeks", "Nodule, may ulcerate"]]},
    {"id": "comp_m27_tongues", "title": "Strawberry versus Raspberry Tongue (TOM p729)", "table": [["Strawberry", "White coat, red knobs", "First"], ["Raspberry", "Bare, deep red, glistening", "Later"]]},
    {"id": "comp_m27_groin", "title": "Granuloma Inguinale versus LGV (TOM p733-734)", "table": [["Granuloma inguinale", "Donovan bodies", "Pseudobubo"], ["LGV", "Chlamydia trachomatis", "Groove sign"]]},
    {"id": "comp_m27_throat", "title": "Streptococcal Throat versus Diphtheria (TOM p721, p730)", "table": [["Streptococcal", "Yellowish exudate", "Petechiae"], ["Diphtheria", "Adherent gray membrane", "Bull neck"]]},
])


# ---- TOM Chapter 28 (viral infections)
PRESETS.update({
    "om_m28_classification": {"title": "Human Herpes Viruses (TOM p737-738)", "types": [
        {"name": "HHV 1 and 2", "badge": "Herpes simplex", "hemodynamics": "Mouth and lips | Genital", "summary": "Herpes stomatitis, herpes labialis and genital lesions."},
        {"name": "HHV 3", "badge": "Varicella zoster", "hemodynamics": "Sensory ganglia", "summary": "Chickenpox first, shingles later."},
        {"name": "HHV 4", "badge": "Epstein-Barr", "hemodynamics": "B-lymphocytes", "summary": "Mononucleosis, hairy leukoplakia and nasopharyngeal carcinoma."},
        {"name": "HHV 5", "badge": "Cytomegalovirus", "hemodynamics": "Salivary gland cells", "summary": "Owl's eye inclusions and deep ulcers."},
        {"name": "HHV 6 and 7", "badge": "Roseola infantum", "hemodynamics": "Childhood", "summary": "HHV 6 also causes otitis media and encephalitis."},
        {"name": "HHV 8", "badge": "Kaposi's sarcoma", "hemodynamics": "Febrile exanthema", "summary": "Also listed under infectious mononucleosis."},
    ]},
    "om_m28_hsv_general": {"title": "Extraoral Forms of Herpes Simplex (TOM p738)", "types": [
        {"name": "Whitlow", "badge": "Finger", "hemodynamics": "Dentist at risk", "summary": "From mouth lesions or saliva."},
        {"name": "Gladiatorum", "badge": "Scrumpox", "hemodynamics": "Wrestling", "summary": "Skin infection by contact sport."},
        {"name": "Herpetic eczema", "badge": "Kaposi", "hemodynamics": "Old eczema", "summary": "Umbilicated vesicles with high fever."},
        {"name": "Newborn", "badge": "Birth canal", "hemodynamics": "Disseminated", "summary": "Most die on the ninth or twelfth day."},
        {"name": "Conjunctivitis", "badge": "Eye", "hemodynamics": "Corneal scar", "summary": "Recurrent lesions may blind."},
    ]},
    "om_m28_herpes_zoster": {"title": "Trigeminal Zoster by Division (TOM p743-744)", "types": [
        {"name": "First division", "badge": "Eye and scalp", "hemodynamics": "Corneal scar", "summary": "Blindness is the danger."},
        {"name": "Second division", "badge": "Midface", "hemodynamics": "Upper lip | Palate", "summary": "Ulcers on one side of the palate."},
        {"name": "Third division", "badge": "Lower face", "hemodynamics": "Lower lip | Gingiva | Tongue", "summary": "Mandibular gingiva and tongue."},
        {"name": "Sine herpete", "badge": "No rash", "hemodynamics": "Pain", "summary": "Zoster without the dermatomal lesion."},
    ]},
    "om_m28_herpangina": {"title": "Oral Coxsackie Diseases (TOM p748-749)", "types": [
        {"name": "Herpangina", "badge": "A4", "hemodynamics": "3 to 10 years", "summary": "Small ulcers at the back of the mouth."},
        {"name": "Hand, foot and mouth", "badge": "A16", "hemodynamics": "6 months to 5 years", "summary": "Palate, tongue and cheek with hands and feet."},
        {"name": "Lymphonodular pharyngitis", "badge": "A10", "hemodynamics": "5 days incubation", "summary": "Solid yellow-white papules that never ulcerate."},
    ]},
})

SPOTTERS.extend([
    {"id": "spot_m28_primary", "title": "Feverish Child With Red Gingiva", "clue": "Swollen red marginal gingiva all round, clustered small ulcers on palate and tongue, cervical nodes.", "diagnosis": "Primary herpetic gingivostomatitis.", "viva_pearl": "Acyclovir works best in the first 3 days (TOM p742)."},
    {"id": "spot_m28_whitlow", "title": "Vesicles on a Dentist's Finger", "clue": "Painful vesicular finger in a dentist.", "diagnosis": "Herpetic whitlow.", "viva_pearl": "The patient's saliva may carry virus without any lesion (TOM p738)."},
    {"id": "spot_m28_dewdrop", "title": "Drop on a Pink Petal", "clue": "Child with vesicles, papules and crusts together on the trunk.", "diagnosis": "Chickenpox.", "viva_pearl": "Aspirin is contraindicated (TOM p743)."},
    {"id": "spot_m28_zoster", "title": "Ulcers That Stop at the Midline", "clue": "Burning pain, then vesicles on one side of the palate and face.", "diagnosis": "Herpes zoster of the trigeminal nerve.", "viva_pearl": "Start antivirals within 72 hours (TOM p745)."},
    {"id": "spot_m28_ear", "title": "Facial Palsy With Ear Vesicles", "clue": "Facial paralysis, ear pain, vesicles on the pinna and in the mouth, vertigo.", "diagnosis": "James Ramsay Hunt syndrome.", "viva_pearl": "Zoster of the geniculate ganglion (TOM p746)."},
    {"id": "spot_m28_salt", "title": "Grains of Salt on the Cheek", "clue": "Bluish white specks with red margins on the buccal mucosa of a child with cough and red eyes.", "diagnosis": "Koplik's spots of measles.", "viva_pearl": "They come 2 to 3 days before the rash (TOM p747)."},
    {"id": "spot_m28_owl", "title": "Owl's Eye Cell", "clue": "Biopsy of a deep tongue ulcer in AIDS shows large cells with haloed inclusions.", "diagnosis": "Cytomegalovirus infection.", "viva_pearl": "Intravenous ganciclovir heals most ulcers (TOM p750)."},
    {"id": "spot_m28_palate", "title": "Red Dots on the Soft Palate", "clue": "Young adult with sore throat, posterior cervical nodes, large coated tonsils and palatal petechiae.", "diagnosis": "Infectious mononucleosis.", "viva_pearl": "Forbid sport: the spleen may rupture (TOM p752)."},
    {"id": "spot_m28_dimple", "title": "Dimpled Papules", "clue": "Several 5 mm domes with a central depression.", "diagnosis": "Molluscum contagiosum.", "viva_pearl": "Henderson-Paterson bodies in the cytoplasm (TOM p751)."},
])

PAIRS.extend([
    {"id": "comp_m28_herpang", "title": "Herpangina versus Primary Herpes (TOM p748)", "table": [["Herpangina", "Posterior mouth", "No gingivitis"], ["Primary herpes", "Anterior mouth", "Marginal gingivitis"]]},
    {"id": "comp_m28_zoster", "title": "Herpes Zoster versus Recurrent Herpes Simplex (TOM p746)", "table": [["Zoster", "One dermatome, one side", "Severe pain"], ["Simplex", "Clusters, no dermatome", "Moderate pain"]]},
    {"id": "comp_m28_spots", "title": "Koplik's Spots versus Forschheimer's Sign (TOM p747)", "table": [["Koplik's", "Buccal mucosa", "Measles"], ["Forschheimer's", "Soft palate", "Rubella"]]},
    {"id": "comp_m28_rash", "title": "Chickenpox versus Smallpox (TOM p742, p747)", "table": [["Chickenpox", "Crops, all stages", "Low fever"], ["Smallpox", "Monoform", "High fever"]]},
    {"id": "comp_m28_bodies", "title": "Herpes versus Molluscum Inclusions (TOM p741-742, p751)", "table": [["Herpes simplex", "Lipschutz bodies", "Nucleus"], ["Molluscum", "Henderson-Paterson bodies", "Cytoplasm"]]},
])


# ---- TOM Chapter 29 (fungal and protozoal infections)
PRESETS.update({
    "om_m29_histoplasmosis": {"title": "Types of Histoplasmosis (TOM p755)", "types": [
        {"name": "Acute primary", "badge": "Mild", "hemodynamics": "Lung | Self-limited", "summary": "Heals with fibrosis and calcification."},
        {"name": "Progressive disseminated", "badge": "Children and elders", "hemodynamics": "Liver | Spleen | Marrow", "summary": "The form with oral ulcers."},
        {"name": "Chronic cavitary", "badge": "Like tuberculosis", "hemodynamics": "Bilateral upper lung", "summary": "Cough, dyspnea and weight loss."},
    ]},
    "om_m29_blastomycosis": {"title": "Types of Blastomycosis (TOM p757)", "types": [
        {"name": "Primary pulmonary", "badge": "Lung", "hemodynamics": "Middle-aged men", "summary": "High-grade fever, mild cough and later blood-tinged sputum."},
        {"name": "Cutaneous", "badge": "Hands and face", "hemodynamics": "Lymphatic spread", "summary": "Verrucous crusted lesion with a serpiginous border."},
        {"name": "Disseminated", "badge": "Bone and brain", "hemodynamics": "From the lung", "summary": "Bones in many cases; cerebral abscess."},
    ]},
    "om_m29_mucormycosis": {"title": "Types of Mucormycosis (TOM p757)", "types": [
        {"name": "Superficial", "badge": "Outer surfaces", "hemodynamics": "Ear | Nails | Skin", "summary": "External ear, fingernails and skin."},
        {"name": "Pulmonary", "badge": "Visceral", "hemodynamics": "Lung", "summary": "Visceral form."},
        {"name": "Gastrointestinal", "badge": "Visceral", "hemodynamics": "Gut", "summary": "Visceral form."},
        {"name": "Rhinomaxillary", "badge": "Dental importance", "hemodynamics": "Nose | Sinus | Palate | Brain", "summary": "Black necrotic palate with arterial spread."},
    ]},
    "om_m29_aspergillosis": {"title": "Forms of Aspergillosis (TOM p761)", "types": [
        {"name": "Nasal", "badge": "Necrosis", "hemodynamics": "Turbinates | Septum", "summary": "Swelling, ulceration and crusting."},
        {"name": "Allergic fungal sinusitis", "badge": "Allergy", "hemodynamics": "Sinus", "summary": "Allergic picture in the sinus."},
        {"name": "Aspergilloma", "badge": "Fungus ball", "hemodynamics": "Maxillary sinus", "summary": "Mass of hyphae."},
        {"name": "Disseminated", "badge": "Poor prognosis", "hemodynamics": "Low immunity", "summary": "Chest pain, cough and fever."},
    ]},
})

SPOTTERS.extend([
    {"id": "spot_m29_black", "title": "Black Palate in a Diabetic", "clue": "Deep black ulcer with bare bone, swollen cheek, proptosis and numb face.", "diagnosis": "Rhinomaxillary mucormycosis.", "viva_pearl": "Non-septate hyphae branching at obtuse angles (TOM p758)."},
    {"id": "spot_m29_mac", "title": "Dots Inside a Macrophage", "clue": "Indurated oral ulcer with large liver and spleen; tiny oval yeasts in phagocytic cells.", "diagnosis": "Histoplasmosis.", "viva_pearl": "Also called Darling's disease (TOM p755-756)."},
    {"id": "spot_m29_farm", "title": "Farmer With a Warty Ulcer", "clue": "Painless verrucous ulcer with indurated border, cough, enlarged nodes.", "diagnosis": "Blastomycosis.", "viva_pearl": "Pseudoepitheliomatous hyperplasia imitates carcinoma (TOM p757)."},
    {"id": "spot_m29_capsule", "title": "Yeast in a Halo", "clue": "HIV patient with headache, brown papules, palatal ulcer and a coin lesion in the chest.", "diagnosis": "Cryptococcosis.", "viva_pearl": "Thick gelatinous capsule (TOM p758-759)."},
    {"id": "spot_m29_mulberry", "title": "Mulberry on the Gingiva", "clue": "South American farmer with knobbed red gingival ulcers and large nodes.", "diagnosis": "Paracoccidioidomycosis.", "viva_pearl": "Sulfonamide treats mild to moderate cases (TOM p760)."},
    {"id": "spot_m29_thorn", "title": "Nodule After a Thorn Prick", "clue": "Red to purple nodule on the hand that ulcerates, with draining nodes.", "diagnosis": "Sporotrichosis.", "viva_pearl": "Potassium iodide by mouth (TOM p761)."},
    {"id": "spot_m29_polyp", "title": "Bleeding Polyp Behind the Soft Palate", "clue": "Soft reddish pink polyp with mucoid discharge; sporangia full of endospores.", "diagnosis": "Rhinosporidiosis.", "viva_pearl": "Surgical removal with cautery (TOM p761)."},
    {"id": "spot_m29_pork", "title": "Trismus and Puffy Eyes", "clue": "Muscle pain, periorbital edema, eosinophilia and petechiae after eating pork.", "diagnosis": "Trichinosis.", "viva_pearl": "The tongue is the commonest oral site (TOM p762)."},
])

PAIRS.extend([
    {"id": "comp_m29_names", "title": "Eponyms of the Deep Mycoses (TOM p755-759)", "table": [["Darling", "Histoplasmosis", "H. capsulatum"], ["Gilchrist", "Blastomycosis", "B. dermatitidis"], ["Lutz", "Paracoccidioidomycosis", "P. brasiliensis"]]},
    {"id": "comp_m29_sinus", "title": "Mucormycosis versus Aspergillosis (TOM p757-758, p761)", "table": [["Mucormycosis", "Arterial invasion", "Black deep ulcer"], ["Aspergillosis", "Fungus ball, antrolith", "Ulcer with black ring"]]},
    {"id": "comp_m29_rhino", "title": "Rhinosporidiosis versus Rhinoscleroma (TOM p732, p761)", "table": [["Rhinosporidiosis", "Soft vascular polyp", "Surgery"], ["Rhinoscleroma", "Hebra nose", "Antibiotics"]]},
    {"id": "comp_m29_leish", "title": "Visceral versus Mucocutaneous Leishmaniasis (TOM p762)", "table": [["Visceral", "L. donovani", "Massive spleen"], ["Mucocutaneous", "L. braziliensis", "Nose and lip destroyed"]]},
])


# ---- TOM Chapter 31 (diseases of bone, with DMR Chapter 28)
PRESETS.update({
    "om_m31_fd_overview": {"title": "Types of Fibrous Dysplasia (TOM p812; DMR p652)", "types": [
        {"name": "Monostotic", "badge": "One bone", "hemodynamics": "70 percent | Maxilla", "summary": "Postnatal mutation. Painless unilateral swelling."},
        {"name": "Jaffe type", "badge": "Several bones", "hemodynamics": "Bones | Skin", "summary": "Variable number of bones with cafe-au-lait spots."},
        {"name": "McCune-Albright", "badge": "Endocrine", "hemodynamics": "Bones | Skin | Glands", "summary": "Precocious puberty, usually in girls."},
        {"name": "Craniofacial", "badge": "Skull and face", "hemodynamics": "Sinus | Orbit | Skull base", "summary": "Anosmia, deafness, blindness and proptosis."},
    ]},
    "om_m31_cherubism": {"title": "Grades of Cherubism (TOM p817; DMR p660)", "types": [
        {"name": "Grade I", "badge": "Ramus", "hemodynamics": "Bilateral | Symmetrical", "summary": "Mainly the ramus of the mandible."},
        {"name": "Grade II", "badge": "Ramus and body", "hemodynamics": "Tuberosity | Missing molars", "summary": "Third and sometimes second molars absent."},
        {"name": "Grade III", "badge": "Both jaws", "hemodynamics": "Whole mandible | Whole maxilla", "summary": "Considerable facial deformity."},
    ]},
    "om_m31_paget_radiographic": {"title": "Stages of Paget's Disease (TOM p822; DMR p664-666)", "types": [
        {"name": "Radiolucent", "badge": "Resorption", "hemodynamics": "Laminated cortex | Linear trabeculae", "summary": "Osteoporosis circumscripta in the skull."},
        {"name": "Granular", "badge": "Ground glass", "hemodynamics": "Dense patches", "summary": "Rounded patches without visible bone structure."},
        {"name": "Dense", "badge": "Cotton wool", "hemodynamics": "Hypercementosis | Ankylosis", "summary": "Bone up to four times its normal thickness."},
    ]},
    "om_m31_osteopetrosis": {"title": "Types of Osteopetrosis (TOM p831)", "types": [
        {"name": "Infantile", "badge": "Malignant", "hemodynamics": "Autosomal recessive", "summary": "Rarely lives beyond 2 years."},
        {"name": "Intermediate", "badge": "Less severe", "hemodynamics": "Autosomal recessive", "summary": "Fracture at the end of the first decade."},
        {"name": "Transient", "badge": "Resolves", "hemodynamics": "Autosomal recessive", "summary": "Diffuse sclerosis that clears without therapy."},
        {"name": "Adult", "badge": "Benign", "hemodynamics": "Autosomal dominant", "summary": "Skeletal signs with little or no defect."},
    ]},
})

SPOTTERS.extend([
    {"id": "spot_m31_glass", "title": "Ground Glass Maxilla", "clue": "Child with a painless unilateral maxillary swelling; granular bone that fades into normal bone.", "diagnosis": "Fibrous dysplasia.", "viva_pearl": "C-shaped, Chinese character trabeculae (TOM p815)."},
    {"id": "spot_m31_cherub", "title": "Eyes Raised to Heaven", "clue": "Chubby child with bilateral multilocular lucencies at the angles and teeth hanging in air.", "diagnosis": "Cherubism.", "viva_pearl": "Regresses after puberty, so delay surgery (TOM p817-818)."},
    {"id": "spot_m31_midline", "title": "Lucency Across the Midline", "clue": "Teenager, anterior mandible, scalloped lucency with wispy septa crossing the symphysis.", "diagnosis": "Central giant cell granuloma.", "viva_pearl": "Recurrence 37 percent over 2 cm (TOM p820)."},
    {"id": "spot_m31_hat", "title": "The Hat Is Too Small", "clue": "Patient over 40 with deafness, bowed legs, tight denture and cotton wool bone.", "diagnosis": "Paget's disease.", "viva_pearl": "Alkaline phosphatase raised, calcium normal (TOM p821-823)."},
    {"id": "spot_m31_quadrants", "title": "Opacities in Four Quadrants", "clue": "Middle aged woman, vital teeth, capsulated opacities above the inferior alveolar canal.", "diagnosis": "Florid osseous dysplasia.", "viva_pearl": "Poor healing after tooth loss (TOM p824)."},
    {"id": "spot_m31_layers", "title": "Layered Lower Border in a Baby", "clue": "Feverish infant under 6 months with bilateral jaw swelling and laminated inferior cortex.", "diagnosis": "Infantile cortical hyperostosis.", "viva_pearl": "Also called Caffey's disease (TOM p830-831)."},
    {"id": "spot_m31_marble", "title": "Marble Bone", "clue": "Uniformly dense skeleton, hidden roots, anemia and facial palsy.", "diagnosis": "Osteopetrosis.", "viva_pearl": "Extraction risks osteomyelitis and jaw fracture (TOM p831-833)."},
    {"id": "spot_m31_blue", "title": "Blue Sclera", "clue": "Repeated fractures, blue sclera, deafness and globular pink teeth.", "diagnosis": "Osteogenesis imperfecta.", "viva_pearl": "Wormian bones in the sutures (TOM p833-834)."},
    {"id": "spot_m31_wide", "title": "Wide Space, Firm Teeth", "clue": "Tight facial skin, doubled ligament space, normal lamina dura, eroded mandibular angles.", "diagnosis": "Progressive systemic sclerosis.", "viva_pearl": "Take periodic films for fracture risk (DMR p675)."},
    {"id": "spot_m31_vanish", "title": "Mandible That Vanishes", "clue": "Rapid loss of the mandible with floating teeth and no ulcer.", "diagnosis": "Massive osteolysis.", "viva_pearl": "Gorham syndrome (TOM p839; DMR p679)."},
])

PAIRS.extend([
    {"id": "comp_m31_fd_of", "title": "Fibrous Dysplasia versus Ossifying Fibroma (TOM p816; DMR p658)", "table": [["Fibrous dysplasia", "Fusiform, fading margin", "Maxilla slightly more"], ["Ossifying fibroma", "Dome-shaped, sharp margin", "Mandible 70 percent"]]},
    {"id": "comp_m31_giant", "title": "Giant Cell Tumor versus Granuloma (TOM p821)", "table": [["Giant cell tumor", "Long bones, 3rd to 4th decade", "Even giant cells, no new bone"], ["Giant cell granuloma", "Mandible, young", "Uneven giant cells, osteoid"]]},
    {"id": "comp_m31_paget_hpt", "title": "Paget's Disease versus Hyperparathyroidism (TOM p823; DMR p666)", "table": [["Paget's disease", "Alkaline phosphatase raised", "Calcium normal"], ["Hyperparathyroidism", "Alkaline phosphatase raised", "Calcium raised, phosphate low"]]},
    {"id": "comp_m31_buchem", "title": "Van Buchem versus Caffey's Disease (TOM p830-839)", "table": [["Van Buchem", "Endosteal bone", "Whole skeleton"], ["Caffey's", "Subperiosteal bone", "Few bones, under 6 months"]]},
    {"id": "comp_m31_marfan", "title": "Marfan's Syndrome versus Achondroplasia (TOM p834-837)", "table": [["Marfan's", "Long fingers, lax joints", "Long narrow skull"], ["Achondroplasia", "Stubby fingers, stiff joints", "Short broad skull"]]},
])


# ---- TOM Chapter 30 (specific system disorders)
PRESETS.update({
    "om_m30_hypertension": {"title": "Stages of Hypertension (TOM p770)", "types": [
        {"name": "Stage I, mild", "badge": "Diastolic 90 to 99", "hemodynamics": "Systolic 140 to 160", "summary": "Measure at every visit."},
        {"name": "Stage II, moderate", "badge": "Diastolic 100 to 109", "hemodynamics": "Systolic 160 to 170", "summary": "Refer; limit epinephrine."},
        {"name": "Stage III, severe", "badge": "Diastolic 110 to 119", "hemodynamics": "Systolic 170 to 190", "summary": "Refer when the pressure is high."},
        {"name": "Stage IV, malignant", "badge": "Diastolic over 120", "hemodynamics": "Systolic 190", "summary": "Danger to heart, brain and kidney."},
    ]},
    "om_m30_angina_pectoris": {"title": "Types of Angina (TOM p767)", "types": [
        {"name": "Stable", "badge": "Known effort", "hemodynamics": "Rest and nitrates relieve", "summary": "Worse with cold, smoking and emotion."},
        {"name": "Nocturnal", "badge": "Middle of the night", "hemodynamics": "Left ventricular failure", "summary": "Dreams may set it off."},
        {"name": "Unstable", "badge": "20 percent infarct in 4 months", "hemodynamics": "Rest pain or worsening pain", "summary": "Also called peri-infarction angina."},
        {"name": "Prinzmetal", "badge": "Early morning", "hemodynamics": "Coronary spasm | ST elevation", "summary": "Nifedipine and nitrates help."},
        {"name": "Postinfarction", "badge": "2 days to 8 weeks", "hemodynamics": "After an infarct", "summary": "Comes after the infarct."},
    ]},
    "om_m30_jaundice": {"title": "Types of Jaundice (TOM p781)", "types": [
        {"name": "Hemolytic", "badge": "Before the liver", "hemodynamics": "Red cell destruction", "summary": "Too much bilirubin is made."},
        {"name": "Hepatocellular", "badge": "In the liver", "hemodynamics": "Hepatitis | Cirrhosis", "summary": "The liver cannot handle it."},
        {"name": "Obstructive", "badge": "After the liver", "hemodynamics": "Gallstone", "summary": "Bile cannot leave."},
    ]},
    "om_m30_epilepsy": {"title": "Seizures (TOM p787)", "types": [
        {"name": "Grand mal", "badge": "Commonest", "hemodynamics": "Aura | Tonic | Clonic | Postictal", "summary": "Phenytoin; gingival enlargement."},
        {"name": "Petit mal", "badge": "Children", "hemodynamics": "No aura | Stare", "summary": "Normal activity at once afterwards."},
        {"name": "Simple partial", "badge": "Awake", "hemodynamics": "Consciousness kept", "summary": "A focal seizure."},
        {"name": "Complex partial", "badge": "Psychomotor", "hemodynamics": "Consciousness impaired", "summary": "The child or adult is not fully aware."},
    ]},
    "om_m30_primary_immunodeficiency": {"title": "Primary Immune Deficiency (TOM p804-805)", "types": [
        {"name": "Sex-linked agammaglobulinemia", "badge": "6 months", "hemodynamics": "B cell | Bacteria", "summary": "Small nodes and tonsils."},
        {"name": "Primary adult deficiency", "badge": "Adult", "hemodynamics": "One or two Ig classes", "summary": "Respiratory infection."},
        {"name": "Thymic hypoplasia", "badge": "DiGeorge's, Nezelof's", "hemodynamics": "T cell | Virus and fungus", "summary": "Low calcium and tetany."},
        {"name": "Severe combined", "badge": "First weeks", "hemodynamics": "T and B cell", "summary": "Death in the first year without marrow transplant."},
        {"name": "Ataxia telangiectasia", "badge": "Child begins to walk", "hemodynamics": "T and B cell", "summary": "Eye and ear telangiectasia at 3 years."},
    ]},
})

SPOTTERS.extend([
    {"id": "spot_m30_jaw", "title": "Toothache on the Stairs", "clue": "Jaw pain starts on climbing and stops within minutes of rest; the teeth are sound.", "diagnosis": "Angina pectoris.", "viva_pearl": "Known angina: sublingual isosorbide dinitrate before treatment (TOM p768)."},
    {"id": "spot_m30_funnel", "title": "Funnel Pulps", "clue": "Young patient, high pressure, funnel-shaped pulps of the maxillary incisors.", "diagnosis": "Coarctation of the aorta.", "viva_pearl": "Extraction may cause arterial bleeding (TOM p774)."},
    {"id": "spot_m30_cobble", "title": "Cobblestone Cheek", "clue": "Teenager with abdominal cramps, linear vestibular ulcers and a swollen lip.", "diagnosis": "Crohn's disease.", "viva_pearl": "The mouth may be the first site (TOM p780)."},
    {"id": "spot_m30_sweat", "title": "Sweating While Eating", "clue": "Flushing and sweating in front of the ear after parotid surgery.", "diagnosis": "Frey's syndrome.", "viva_pearl": "Minor starch iodine test turns bluish black (TOM p783)."},
    {"id": "spot_m30_straw", "title": "Strawberry Gingiva", "clue": "Granular red papillae, bloody nose, cough.", "diagnosis": "Wegener's granulomatosis.", "viva_pearl": "Check the kidney and lung (TOM p788)."},
    {"id": "spot_m30_heer", "title": "Parotid, Eye, Face", "clue": "Bilateral parotid swelling, uveitis, facial palsy and fever.", "diagnosis": "Heerfordt's syndrome of sarcoidosis.", "viva_pearl": "Kveim-Siltzbach test (TOM p789)."},
    {"id": "spot_m30_pdl", "title": "Wide Ligament Space", "clue": "All ligament spaces 2 to 4 times wide, lamina dura intact, both mandibular angles resorbed.", "diagnosis": "Scleroderma.", "viva_pearl": "Raynaud's phenomenon is the first sign (TOM p791-792)."},
    {"id": "spot_m30_cherry", "title": "Cherry Lips and Fever", "clue": "Child, fever for 5 days, strawberry tongue, red palms, cervical node.", "diagnosis": "Kawasaki disease.", "viva_pearl": "Look for a coronary aneurysm (TOM p793)."},
    {"id": "spot_m30_nose", "title": "Tongue Touches the Nose", "clue": "Stretchy skin, loose joints, thin papery scars.", "diagnosis": "Ehlers-Danlos syndrome.", "viva_pearl": "Gorlin sign (TOM p795)."},
    {"id": "spot_m30_ptosis", "title": "Lids Droop, Jaw Tires", "clue": "Middle-aged woman with double vision and a jaw that drops while chewing.", "diagnosis": "Myasthenia gravis.", "viva_pearl": "Antibody coats the acetylcholine receptor (TOM p800)."},
    {"id": "spot_m30_lilac", "title": "Lilac Lids", "clue": "Violet eyelids, weak shoulders, obliterated pulp chambers.", "diagnosis": "Dermatomyositis.", "viva_pearl": "Creatinuria is constant (TOM p801)."},
])

PAIRS.extend([
    {"id": "comp_m30_mi", "title": "Angina versus Infarction (TOM p767-769)", "table": [["Angina", "3 to 5 minutes", "Nitrate relieves"], ["Infarction", "Over 30 minutes", "Not relieved; ST elevation"]]},
    {"id": "comp_m30_jones", "title": "Jones versus Duke (TOM p769, p771)", "table": [["Rheumatic fever", "Jones criteria", "Child"], ["Infective endocarditis", "Duke criteria", "Damaged valve"]]},
    {"id": "comp_m30_copd", "title": "Pink Puffer versus Blue Bloater (TOM p775)", "table": [["Pink puffer", "Emphysema", "Near normal gas"], ["Blue bloater", "Chronic bronchitis", "Cyanosis, ankle edema"]]},
    {"id": "comp_m30_facial", "title": "Cortical versus Nerve Lesion (TOM p783)", "table": [["Cortical", "Opposite lower face", "Forehead spared"], ["Nerve", "Same side, whole half", "Forehead paralyzed"]]},
    {"id": "comp_m30_sarc", "title": "Heerfordt's versus Lofgren's (TOM p789)", "table": [["Heerfordt's", "Parotid, uveitis, facial palsy"], ["Lofgren's", "Hilar nodes, erythema nodosum, arthralgia"]]},
    {"id": "comp_m30_bt", "title": "B Cell versus T Cell Defect (TOM p804-805)", "table": [["B cell", "Bacteria", "Gammaglobulin"], ["T cell", "Virus and fungus", "Candidiasis, herpes"]]},
    {"id": "comp_m30_faint", "title": "Syncope versus Shock (TOM p806-807)", "table": [["Syncope", "Transient", "Legs up"], ["Shock", "Persists", "Fluid, steroid, adrenaline"]]},
])


# ---- TOM Chapter 32 (acquired immunodeficiency syndrome)
PRESETS.update({
    "om_m32_hiv_cdc_classification": {"title": "CDC 1993 Categories (TOM p844-845)", "types": [{"name": "Category A", "badge": "No symptoms", "hemodynamics": "Asymptomatic | PGL | Acute infection", "summary": "The mildest letter."}, {"name": "Category B", "badge": "Symptoms, not AIDS", "hemodynamics": "Thrush | Hairy leukoplakia | Zoster | ITP", "summary": "Takes precedence over A."}, {"name": "Category C", "badge": "AIDS indicator", "hemodynamics": "Esophageal candidiasis | Kaposi | Pneumocystis", "summary": "Defines AIDS."}]},
    "om_m32_hiv_who_staging": {"title": "WHO Clinical Stages (TOM p845)", "types": [{"name": "Stage 1", "badge": "No symptoms", "hemodynamics": "Asymptomatic | PGL", "summary": "Nodes only."}, {"name": "Stage 2", "badge": "Weight loss under 10 percent", "hemodynamics": "Zoster | Angular cheilitis | Oral ulcers", "summary": "Minor signs."}, {"name": "Stage 3", "badge": "Weight loss over 10 percent", "hemodynamics": "Thrush | Hairy leukoplakia | Necrotizing gingivitis", "summary": "The stage a dentist can recognize."}, {"name": "Stage 4", "badge": "AIDS", "hemodynamics": "Wasting | Pneumocystis | Kaposi", "summary": "Severe disease."}]},
    "om_m32_hiv_candidiasis": {"title": "Candidiasis in HIV (TOM p848)", "types": [{"name": "Pseudomembranous", "badge": "Wipes off", "hemodynamics": "Creamy white plaque", "summary": "Red mucosa below."}, {"name": "Erythematous", "badge": "Easily missed", "hemodynamics": "Flat red patch", "summary": "Palate and dorsum of tongue."}, {"name": "Hyperplastic", "badge": "Does not scrape", "hemodynamics": "Firm white plaque", "summary": "Looks like leukoplakia."}, {"name": "Angular cheilitis", "badge": "Corner of the mouth", "hemodynamics": "Redness | Fissure", "summary": "One or both sides."}]},
    "om_m32_kaposi_sarcoma": {"title": "Types of Kaposi's Sarcoma (TOM p850-851)", "types": [{"name": "Classic", "badge": "Older men", "hemodynamics": "Lower limb | Slow", "summary": "Blue-black macule."}, {"name": "African", "badge": "Endemic", "hemodynamics": "Children or adults", "summary": "Cutaneous, nodular, florid, lymphadenopathic."}, {"name": "With AIDS", "badge": "Male 20:1", "hemodynamics": "Skin | Palate | Viscera", "summary": "May be the first sign."}, {"name": "Iatrogenic", "badge": "Transplant", "hemodynamics": "Loss of cellular immunity", "summary": "Follows immunosuppression."}]},
    "om_m32_hiv_management": {"title": "Antiretroviral Classes (TOM p854)", "types": [{"name": "NRTI", "badge": "Zidovudine", "hemodynamics": "Competes with nucleoside", "summary": "Faulty proviral DNA."}, {"name": "NNRTI", "badge": "Nevirapine", "hemodynamics": "Non-competitive block", "summary": "Same enzyme, another way."}, {"name": "Protease inhibitor", "badge": "Indinavir", "hemodynamics": "Non-infective virus", "summary": "Immune system can clear it."}, {"name": "Fusion inhibitor", "badge": "Enfuvirtide", "hemodynamics": "Fourth class of Table 32.3", "summary": "The newest class in the book."}]},
})

SPOTTERS.extend([
    {"id": "spot_m32_band", "title": "Red Band in a Clean Mouth", "clue": "Bright red line along the gingival margin with almost no plaque.", "diagnosis": "Linear gingival erythema.", "viva_pearl": "Also called HIV-related gingivitis (TOM p848-849)."},
    {"id": "spot_m32_hairy", "title": "White Folds on the Tongue Border", "clue": "Corrugated white lesion on both lateral borders that does not rub off.", "diagnosis": "Hairy leukoplakia.", "viva_pearl": "Epstein-Barr virus; arrange an HIV evaluation (TOM p849-850)."},
    {"id": "spot_m32_purple", "title": "Purple Patch on the Palate", "clue": "Young man with a flat purple palatal lesion and a similar one on the tip of the nose.", "diagnosis": "Kaposi's sarcoma.", "viva_pearl": "Human herpes virus 8 (TOM p850-851)."},
    {"id": "spot_m32_missing", "title": "Bone Exposed Without a Pocket", "clue": "Severe pain, bone and gingiva lost together in days.", "diagnosis": "Necrotizing ulcerative periodontitis.", "viva_pearl": "No pocket forms (TOM p849)."},
    {"id": "spot_m32_blot", "title": "Three Bands on a Strip", "clue": "env, pol and gag bands on a nitrocellulose strip.", "diagnosis": "Positive Western blot.", "viva_pearl": "Confirms a positive ELISA (TOM p853)."},
])

PAIRS.extend([
    {"id": "comp_m32_tests", "title": "ELISA versus Western Blot (TOM p852-853)", "table": [["ELISA", "Sensitive", "Screening"], ["Western blot", "Specific", "Confirmation"]]},
    {"id": "comp_m32_white", "title": "Thrush versus Hairy Leukoplakia (TOM p848-850)", "table": [["Thrush", "Candida", "Rubs off"], ["Hairy leukoplakia", "Epstein-Barr virus", "Does not rub off"]]},
    {"id": "comp_m32_cand", "title": "Mouth versus Esophagus (TOM p844-845)", "table": [["Oral candidiasis", "CDC category B"], ["Esophageal candidiasis", "CDC category C"]]},
    {"id": "comp_m32_time", "title": "Two Limits after a Prick (TOM p855)", "table": [["2 hours", "Start PEP"], ["72 hours", "Too late for PEP"]]},
])


# ---- TOM Chapter 33 (endocrine disorders)
PRESETS.update({
    "om_m33_hyperparathyroidism": {"title": "Types of Hyperparathyroidism (TOM p864-865)", "types": [{"name": "Primary", "badge": "Calcium high", "hemodynamics": "Gland makes PTH on its own", "summary": "Phosphorus low | Surgery."}, {"name": "Secondary", "badge": "Calcium low", "hemodynamics": "Answer to hypocalcemia", "summary": "Phosphorus high | Vitamin D."}, {"name": "Tertiary", "badge": "Calcium high", "hemodynamics": "Tumor after long secondary disease", "summary": "Gland no longer listens."}, {"name": "Ectopic", "badge": "Malignant disease", "hemodynamics": "PTH from elsewhere", "summary": "Look for the tumor."}]},
    "om_m33_pseudohypoparathyroidism": {"title": "Types of Pseudohypoparathyroidism (TOM p867)", "types": [{"name": "Type Ia", "badge": "Binding protein", "hemodynamics": "No cyclic AMP", "summary": "Autosomal dominant."}, {"name": "Type Ib", "badge": "Receptor", "hemodynamics": "Surface of the cell", "summary": "Autosomal dominant."}, {"name": "Type Ic", "badge": "Adenylate cyclase", "hemodynamics": "Enzyme defect", "summary": "No cyclic AMP."}, {"name": "Type II", "badge": "After cyclic AMP", "hemodynamics": "cAMP forms", "summary": "Cell does not respond."}]},
    "om_m33_diabetes_types_pathogenesis": {"title": "Types of Diabetes (TOM p868; DMR p694)", "types": [{"name": "Type I", "badge": "No insulin", "hemodynamics": "Autoimmune | Virus", "summary": "Ketoacidosis."}, {"name": "Type II", "badge": "Resistance", "hemodynamics": "Obese | Elderly | MODY", "summary": "Mild symptoms."}, {"name": "Gestational", "badge": "Pregnancy", "hemodynamics": "First seen in pregnancy", "summary": "May become permanent."}, {"name": "Secondary", "badge": "Another cause", "hemodynamics": "Pancreas | Endocrine | Drugs | Syndromes", "summary": "Treat the cause."}]},
    "om_m33_hypothyroidism": {"title": "Hypothyroidism by Age (TOM p863)", "types": [{"name": "Cretinism", "badge": "Infancy", "hemodynamics": "Hoarse cry | Umbilical hernia", "summary": "Late teeth, open bite."}, {"name": "Juvenile myxedema", "badge": "Childhood", "hemodynamics": "Large tongue | Retained teeth", "summary": "Growth slows."}, {"name": "Myxedema", "badge": "After puberty", "hemodynamics": "Non-pitting edema | Cold intolerance", "summary": "Periodontal loss."}]},
    "om_m33_cushings_syndrome": {"title": "Cushing's Syndrome by ACTH (TOM p873)", "types": [{"name": "ACTH dependent", "badge": "ACTH high", "hemodynamics": "Pituitary or ectopic", "summary": "Adrenal hyperplasia."}, {"name": "ACTH independent", "badge": "ACTH low", "hemodynamics": "Adrenal neoplasm or nodules", "summary": "Cortisol suppresses ACTH."}, {"name": "Cushing's disease", "badge": "Pituitary adenoma", "hemodynamics": "Basophilic adenoma", "summary": "One cause of the syndrome."}]},
    "om_m33_endocrine_overview": {"title": "Endocrine Control (TOM p857)", "types": [{"name": "Feedback", "badge": "Most glands", "hemodynamics": "Target hormone is the brake", "summary": "Thyroid is the example."}, {"name": "Nerve", "badge": "Adrenal medulla | Posterior pituitary", "hemodynamics": "Electrical stimuli", "summary": "Autonomic link."}]},
})

SPOTTERS.extend([
    {"id": "spot_m33_hat", "title": "The Hat No Longer Fits", "clue": "Man in his thirties, new gaps between the teeth, lower jaw moving forward, ballooned sella turcica.", "diagnosis": "Acromegaly.", "viva_pearl": "Growth hormone after the epiphyses close (TOM p859)."},
    {"id": "spot_m33_lamina", "title": "Teeth Without Lamina Dura", "clue": "Woman of 50 with kidney stones, generalized loss of lamina dura and a radiolucency in the mandible.", "diagnosis": "Hyperparathyroidism with brown tumor.", "viva_pearl": "Check serum calcium, phosphorus and alkaline phosphatase (TOM p865)."},
    {"id": "spot_m33_tap", "title": "Twitch at the Corner of the Mouth", "clue": "After thyroid surgery a tap in front of the ear makes the lip twitch.", "diagnosis": "Hypoparathyroidism, Chvostek sign.", "viva_pearl": "Serum calcium is usually below 7 mg/dL (TOM p866)."},
    {"id": "spot_m33_dagger", "title": "Dagger in the Pulp", "clue": "Short stocky child, round face, short fourth finger, pointed calcification in the pulp chambers.", "diagnosis": "Pseudohypoparathyroidism.", "viva_pearl": "PTH is high but the cells do not answer (TOM p867-868)."},
    {"id": "spot_m33_bronze", "title": "Brown Cheek and Bronze Skin", "clue": "Weak, dizzy man with chocolate patches from the angle of the mouth over the buccal mucosa.", "diagnosis": "Addison's disease.", "viva_pearl": "Potassium high, sodium low (TOM p872)."},
    {"id": "spot_m33_moon", "title": "Round Face, Purple Lines", "clue": "Moon face, hump at the base of the neck, purple abdominal striae and a vertebral fracture.", "diagnosis": "Cushing's syndrome.", "viva_pearl": "Cortisol does not fall after dexamethasone (TOM p873)."},
    {"id": "spot_m33_abscess", "title": "Many Periodontal Abscesses", "clue": "Thirsty patient with several abscesses, mobile teeth and painless bilateral parotid swelling.", "diagnosis": "Uncontrolled diabetes mellitus.", "viva_pearl": "Defer complicated surgery until glucose is stable (TOM p869-872)."},
])

PAIRS.extend([
    {"id": "comp_m33_thy", "title": "Hyperthyroidism versus Hypothyroidism (TOM p862-863)", "table": [["Hyperthyroidism", "TSH low", "Early eruption"], ["Hypothyroidism", "TSH high", "Late eruption"]]},
    {"id": "comp_m33_para", "title": "Primary versus Secondary Hyperparathyroidism (TOM p865)", "table": [["Primary", "Calcium high", "Phosphorus low"], ["Secondary", "Calcium low", "Phosphorus high"]]},
    {"id": "comp_m33_adr", "title": "Addison's versus Cushing's (TOM p872-873)", "table": [["Addison's", "Low cortisol", "Bronze skin"], ["Cushing's", "High cortisol", "Moon face"]]},
    {"id": "comp_m33_dia", "title": "Mellitus versus Insipidus (TOM p868-871)", "table": [["Mellitus", "Insulin", "Glucose in urine"], ["Insipidus", "Vasopressin", "Dilute urine"]]},
    {"id": "comp_m33_gh", "title": "Gigantism versus Acromegaly (TOM p859)", "table": [["Gigantism", "Epiphyses open"], ["Acromegaly", "Epiphyses closed"]]},
])


# ---- TOM Chapter 34 (blood disorders)
PRESETS.update({
    "om_m34_anemia_classification": {"title": "Anemia by Cell Size (TOM p881)", "types": [{"name": "Macrocytic", "badge": "MCV high", "hemodynamics": "Lack of maturing factors", "summary": "B12, folic acid."}, {"name": "Normocytic", "badge": "MCV normal", "hemodynamics": "Hemorrhage | Hemolysis", "summary": "Only the number falls."}, {"name": "Simple microcytic", "badge": "MCV low", "hemodynamics": "Infection | Inflammation", "summary": "Small cells."}, {"name": "Hypochromic microcytic", "badge": "MCHC low", "hemodynamics": "Iron deficiency", "summary": "Small pale cells."}]},
    "om_m34_thalassemia_features": {"title": "Types of Thalassemia (TOM p887)", "types": [{"name": "Major", "badge": "Homozygous", "hemodynamics": "Cooley anemia", "summary": "Severe, early death."}, {"name": "Hemoglobin H", "badge": "Very mild", "hemodynamics": "Near-normal life", "summary": "Listed under major."}, {"name": "Hemoglobin Bart", "badge": "Fatal", "hemodynamics": "Stillborn", "summary": "Dies at or after birth."}, {"name": "Intermedia", "badge": "Middle", "hemodynamics": "Between major and minor", "summary": "Variable."}, {"name": "Minor", "badge": "Heterozygous", "hemodynamics": "One defective gene", "summary": "Trait."}]},
    "om_m34_polycythemia": {"title": "Types of Polycythemia (TOM p893-894)", "types": [{"name": "Vera", "badge": "Stem cells", "hemodynamics": "Hemoglobin above 18 g/dL", "summary": "White cells and platelets rise too."}, {"name": "Relative", "badge": "Plasma lost", "hemodynamics": "Vomiting | Diarrhea", "summary": "Red cell mass normal."}, {"name": "Secondary", "badge": "Hypoxia", "hemodynamics": "Altitude | Lung | Heart | Tumor", "summary": "Erythropoietin drives it."}]},
    "om_m34_agranulocytosis": {"title": "Grades of Neutropenia (TOM p894)", "types": [{"name": "Mild", "badge": "1000 to 2000", "hemodynamics": "Per cubic mm", "summary": "Lightest grade."}, {"name": "Moderate", "badge": "500 to 1000", "hemodynamics": "Per cubic mm", "summary": "Middle grade."}, {"name": "Severe", "badge": "Below 500", "hemodynamics": "Per cubic mm", "summary": "High risk of infection."}, {"name": "Agranulocytosis", "badge": "None in smear", "hemodynamics": "Ulcers | Fever", "summary": "Stop the drug."}]},
    "om_m34_hemophilia": {"title": "Hemophilia A, B and C (TOM p903, p906)", "types": [{"name": "Hemophilia A", "badge": "Factor VIII", "hemodynamics": "X-linked recessive", "summary": "10 times commoner than B."}, {"name": "Hemophilia B", "badge": "Factor IX", "hemodynamics": "X-linked recessive", "summary": "Christmas disease."}, {"name": "Hemophilia C", "badge": "Factor XI", "hemodynamics": "Autosomal dominant", "summary": "Erratic bleeding."}]},
    "om_m34_iron_deficiency_anemia": {"title": "Stages of Iron Deficiency (TOM p882)", "types": [{"name": "Prelatent", "badge": "Stores fall", "hemodynamics": "Serum iron normal", "summary": "Hemoglobin normal."}, {"name": "Latent", "badge": "Stores empty", "hemodynamics": "Serum iron low", "summary": "Hemoglobin normal."}, {"name": "Early anemia", "badge": "Hemoglobin falls", "hemodynamics": "Serum iron low", "summary": "Anemia begins."}, {"name": "Marked anemia", "badge": "Below 10 g", "hemodynamics": "Serum iron low", "summary": "Cells change shape."}]},
})

SPOTTERS.extend([
    {"id": "spot_m34_spoon", "title": "Spoon Nails and Food That Sticks", "clue": "Woman of 45, smooth sore tongue, cracked lip corners, spoon nails and difficulty in swallowing.", "diagnosis": "Plummer-Vinson syndrome.", "viva_pearl": "Iron supplements; dilate the web if dysphagia is severe (TOM p883)."},
    {"id": "spot_m34_green", "title": "Green Teeth, Ring on the Crown", "clue": "Child with green-blue deciduous teeth, a ring-like enamel defect and jaundice at birth.", "diagnosis": "Erythroblastosis fetalis.", "viva_pearl": "Rh-negative mother, Rh-positive child; D antigen (TOM p884)."},
    {"id": "spot_m34_ladder", "title": "Ladder Between the Roots", "clue": "Horizontal trabeculae between the roots, prominent lamina dura and a hair-on-end skull.", "diagnosis": "Sickle cell anemia.", "viva_pearl": "Infarction may numb the mental nerve (TOM p886)."},
    {"id": "spot_m34_chip", "title": "Child With No Antrum", "clue": "Saddle nose, retracted upper lip, spaced teeth, lemon-yellow palate; antra not visible.", "diagnosis": "Thalassemia major.", "viva_pearl": "Hemoglobin production fails and marrow expands (TOM p887-888)."},
    {"id": "spot_m34_noborder", "title": "Ulcer Without a Red Border", "clue": "High fever and sore throat after a drug; gray-black necrotic ulcers of the palate without inflamed margin.", "diagnosis": "Agranulocytosis.", "viva_pearl": "Stop the drug; granulocytes are below 100 per cubic mm (TOM p895)."},
    {"id": "spot_m34_knee", "title": "Boy With a Swollen Knee", "clue": "Repeated warm swollen knee, bleeding for days after a tooth is shed, long clotting time and normal bleeding time.", "diagnosis": "Hemophilia.", "viva_pearl": "Factor VIII or IX (TOM p903)."},
    {"id": "spot_m34_spider", "title": "Spiders on the Lip", "clue": "Cherry-red spots of lip and tongue that blanch on pressure, with nosebleeds since puberty.", "diagnosis": "Hereditary hemorrhagic telangiectasia.", "viva_pearl": "A touch with cotton may cause a gush of blood (TOM p905)."},
])

PAIRS.extend([
    {"id": "comp_m34_hem", "title": "Purpura versus Hemophilia (TOM p899, p903)", "table": [["Purpura", "Bleeding time long", "Petechiae"], ["Hemophilia", "Clotting time long", "Hemarthrosis"]]},
    {"id": "comp_m34_vwd", "title": "Von Willebrand versus Hemophilia A (TOM p901, p903)", "table": [["Von Willebrand", "Autosomal dominant", "Long bleeding time"], ["Hemophilia A", "X-linked recessive", "Normal bleeding time"]]},
    {"id": "comp_m34_sic", "title": "Sickle Cell versus Thalassemia (TOM p885-888)", "table": [["Sickle cell", "Abnormal chain", "Step-ladder trabeculae"], ["Thalassemia", "Missing chain", "Antrum lost"]]},
    {"id": "comp_m34_per", "title": "Iron Deficiency versus Pernicious Anemia (TOM p882, p890-891)", "table": [["Iron deficiency", "Small cells", "Spoon nails"], ["Pernicious", "Large cells", "Numb extremities"]]},
    {"id": "comp_m34_ant", "title": "Heparin versus Coumarin (TOM p906)", "table": [["Heparin", "Protamine"], ["Coumarin", "Vitamin K1"]]},
])


# ---- TOM Chapter 35 (vitamins)
PRESETS.update({
    "om_m35_vitamins_overview": {"title": "Fat and Water Soluble Vitamins (TOM p908, p917)", "types": [{"name": "Water soluble", "badge": "B group and C", "hemodynamics": "Not stored, except B12", "summary": "Leave by the kidney."}, {"name": "Fat soluble", "badge": "A, D, E, K", "hemodynamics": "Stored in the liver", "summary": "Need bile salts."}]},
    "om_m35_beriberi": {"title": "Types of Beriberi (TOM p909-910)", "types": [{"name": "Wet", "badge": "Heart", "hemodynamics": "Edema | Tachycardia | Warm skin", "summary": "High output failure."}, {"name": "Dry", "badge": "Nerves", "hemodynamics": "Neuropathy | Wasting", "summary": "Loss of myelin."}, {"name": "Infantile", "badge": "Breast-fed infant", "hemodynamics": "Mother lacks thiamine", "summary": "Treat through mother milk."}]},
    "om_m35_vitamin_d": {"title": "Rickets and Relatives (TOM p919-921)", "types": [{"name": "Rickets", "badge": "Child", "hemodynamics": "Epiphysis wide and frayed", "summary": "Vitamin D with calcium."}, {"name": "Resistant rickets", "badge": "X-linked", "hemodynamics": "Phosphate lost in urine", "summary": "Phosphate with calcitriol."}, {"name": "Osteomalacia", "badge": "Adult", "hemodynamics": "Looser zone", "summary": "Large dose if malabsorption."}]},
    "om_m35_hypervitaminosis_a": {"title": "Vitamin A Excess (TOM p918)", "types": [{"name": "Acute", "badge": "One massive dose", "hemodynamics": "Vomiting | Headache | Dizziness", "summary": "Short illness."}, {"name": "Chronic", "badge": "Months of high dose", "hemodynamics": "Joint pain | Hair loss | Fissured lips", "summary": "Bone changes."}, {"name": "Carotenemia", "badge": "Carotene", "hemodynamics": "Yellow skin and mucosa", "summary": "Restrict diet."}]},
    "om_m35_cyanocobalamin_b12": {"title": "Tongue by Vitamin (TOM p911-915)", "types": [{"name": "Riboflavin", "badge": "Magenta", "hemodynamics": "Mushroom papillae", "summary": "Lateral margins first."}, {"name": "Niacin", "badge": "Fiery, beefy", "hemodynamics": "Tooth marks", "summary": "Three Ds."}, {"name": "Folic acid", "badge": "Fiery red", "hemodynamics": "Smooth and thick", "summary": "Pregnancy."}, {"name": "B12", "badge": "Beefy red", "hemodynamics": "Shallow ulcers", "summary": "Numb extremities."}]},
})

SPOTTERS.extend([
    {"id": "spot_m35_mag", "title": "Magenta Tongue", "clue": "Sore lateral borders, large mushroom-like papillae, cracked lip corners, greasy scales beside the nose.", "diagnosis": "Riboflavin deficiency.", "viva_pearl": "Vitamin B2 forms flavin coenzymes (TOM p910-911)."},
    {"id": "spot_m35_collar", "title": "Sunburn Round the Neck", "clue": "Alcoholic with diarrhea, confusion, a brown sharp-edged rash of the neck and a swollen beefy tongue.", "diagnosis": "Pellagra.", "viva_pearl": "Glossitis precedes the skin lesion (TOM p912)."},
    {"id": "spot_m35_bud", "title": "Purple Swollen Papillae", "clue": "Old man living on tea and bread; shiny violaceous gingiva that bleeds, spots round the hairs of the leg.", "diagnosis": "Scurvy.", "viva_pearl": "Proline is not hydroxylated (TOM p916)."},
    {"id": "spot_m35_air", "title": "Teeth Hanging in Air", "clue": "Child with square head, beaded ribs and bowed legs; lamina dura and jaw cortex hardly visible.", "diagnosis": "Rickets.", "viva_pearl": "Earliest film sign is the frayed epiphysis (TOM p920)."},
    {"id": "spot_m35_fist", "title": "Fistulas Over Sound Teeth", "clue": "Short boy with bowed legs and several gingival fistulas; teeth are caries free with very large pulps.", "diagnosis": "Vitamin D resistant rickets.", "viva_pearl": "Pulp horns reach the dentinoenamel junction (TOM p920)."},
    {"id": "spot_m35_ribbon", "title": "Ribbon Across the Bone", "clue": "Woman after menopause with bone pain, waddling gait and a lucent band at right angles to the cortex.", "diagnosis": "Osteomalacia.", "viva_pearl": "Looser's zone (TOM p921)."},
])

PAIRS.extend([
    {"id": "comp_m35_ric", "title": "Rickets versus Osteomalacia (TOM p919-921)", "table": [["Rickets", "Child", "Teeth affected"], ["Osteomalacia", "Adult", "Teeth normal"]]},
    {"id": "comp_m35_ber", "title": "Wet versus Dry Beriberi (TOM p909-910)", "table": [["Wet", "Edema and heart"], ["Dry", "Neuropathy and wasting"]]},
    {"id": "comp_m35_bk", "title": "Vitamin C versus Vitamin K Bleeding (TOM p916, p922)", "table": [["Vitamin C", "Weak vessels"], ["Vitamin K", "Clotting factors lacking"]]},
    {"id": "comp_m35_ton", "title": "Riboflavin versus Niacin Tongue (TOM p911-912)", "table": [["Riboflavin", "Magenta"], ["Niacin", "Fiery red with tooth marks"]]},
    {"id": "comp_m35_dd", "title": "D2 versus D3 (TOM p919)", "table": [["D2", "Ergocalciferol"], ["D3", "Cholecalciferol"]]},
])


# ---- TOM Chapter 36 (metabolic disorders)
PRESETS.update({
    "om_m36_lch_clinical": {"title": "Langerhans Cell Histiocytosis (TOM p927-928)", "types": [{"name": "Hand-Schuller-Christian", "badge": "Chronic disseminated", "hemodynamics": "Child | Boys 2:1", "summary": "Skull, eye, thirst."}, {"name": "Letterer-Siwe", "badge": "Acute disseminated", "hemodynamics": "Infant | Rash | Fever", "summary": "Fatal."}, {"name": "Eosinophilic granuloma", "badge": "Localized", "hemodynamics": "Young adult | Male 2:1", "summary": "One or many round bone lesions."}]},
    "om_m36_protein_energy_malnutrition": {"title": "Protein Energy Malnutrition (TOM p924-925)", "types": [{"name": "Marasmus", "badge": "Near starvation", "hemodynamics": "Emaciation | Sparse hair", "summary": "No edema."}, {"name": "Kwashiorkor", "badge": "Protein lack", "hemodynamics": "Edema | Flaky skin | Striped hair", "summary": "Less wasting."}, {"name": "Marasmic kwashiorkor", "badge": "Combined", "hemodynamics": "Signs of both", "summary": "Between the extremes."}]},
    "om_m36_porphyria": {"title": "Porphyria by Site (TOM p926)", "types": [{"name": "Erythropoietic", "badge": "Marrow", "hemodynamics": "Uroporphyria | Protoporphyria", "summary": "Skin and teeth."}, {"name": "Hepatic", "badge": "Liver", "hemodynamics": "Acute intermittent | Variegate | Cutanea tarda | Coproporphyria", "summary": "Abdomen and nerves."}]},
    "om_m36_hypophosphatasia": {"title": "Types of Hypophosphatasia (TOM p932)", "types": [{"name": "Perinatal", "badge": "At birth", "hemodynamics": "Respiratory failure", "summary": "Death in hours."}, {"name": "Infantile", "badge": "By 6 months", "hemodynamics": "Hypocalcemia", "summary": "Mostly lethal."}, {"name": "Juvenile", "badge": "Childhood", "hemodynamics": "Rachitic deformity | Infection", "summary": "Wide range."}, {"name": "Adult", "badge": "Late", "hemodynamics": "Metatarsal stress fracture", "summary": "Mild."}]},
    "om_m36_gaucher_disease": {"title": "Lipid Storage Diseases (TOM p929-930)", "types": [{"name": "Gaucher", "badge": "Glucocerebrosidase", "hemodynamics": "Crumpled silk cell", "summary": "Worm-eaten jaw."}, {"name": "Niemann-Pick", "badge": "Sphingomyelinase", "hemodynamics": "Foam cell", "summary": "Death within 3 years."}, {"name": "Tay-Sachs", "badge": "Hexosaminidase A", "hemodynamics": "Ganglioside in neurons", "summary": "Death at 3 to 5 years."}]},
})

SPOTTERS.extend([
    {"id": "spot_m36_float", "title": "Teeth in Space", "clue": "Child of 4 with bulging eyes, constant thirst, loose molars and round holes in the skull film.", "diagnosis": "Hand-Schuller-Christian disease.", "viva_pearl": "Classic triad; biopsy shows Birbeck granules (TOM p927-929)."},
    {"id": "spot_m36_garnet", "title": "Tongue Too Big for the Mouth", "clue": "Man of 60 with fatigue, purpura, waxy eyelids and a firm large tongue with yellow border nodules.", "diagnosis": "Amyloidosis.", "viva_pearl": "Congo red; look for multiple myeloma (TOM p925-926)."},
    {"id": "spot_m36_silk", "title": "Worm-Eaten Premolar Bone", "clue": "Adult with a large spleen, bleeding gums, brown conjunctival patches and porous jaws.", "diagnosis": "Gaucher's disease.", "viva_pearl": "Glucocerebrosidase is lacking (TOM p929)."},
    {"id": "spot_m36_copper", "title": "Incisors Lost at Two Years", "clue": "Lower deciduous incisors shed with full roots, no gingival inflammation, beaten copper skull.", "diagnosis": "Hypophosphatasia.", "viva_pearl": "Serum alkaline phosphatase is low (TOM p933; DMR p704)."},
    {"id": "spot_m36_claw", "title": "Open Mouth and Clawed Hands", "clue": "Child of 3, coarse face, cloudy corneas, spaced small teeth and lucencies round unerupted molars.", "diagnosis": "Hurler's syndrome.", "viva_pearl": "Urine holds mucopolysaccharide (TOM p930-931)."},
    {"id": "spot_m36_zinc", "title": "Rash After Weaning", "clue": "Infant with weeping patches round the mouth, fingers and buttocks, hair loss and diarrhea.", "diagnosis": "Acrodermatitis enteropathica.", "viva_pearl": "Zinc sulfate 220 mg daily (TOM p932)."},
])

PAIRS.extend([
    {"id": "comp_m36_pem", "title": "Marasmus versus Kwashiorkor (TOM p924-925)", "table": [["Marasmus", "All food lacking", "Wasting"], ["Kwashiorkor", "Protein lacking", "Edema"]]},
    {"id": "comp_m36_liph", "title": "Gaucher versus Niemann-Pick (TOM p929-930)", "table": [["Gaucher", "Crumpled silk cell"], ["Niemann-Pick", "Foam cell"]]},
    {"id": "comp_m36_hpr", "title": "Hypophosphatasia versus Rickets (TOM p920, p933)", "table": [["Hypophosphatasia", "Teeth lost early"], ["Rickets", "Teeth erupt late"]]},
    {"id": "comp_m36_pot", "title": "Low versus High Potassium (TOM p934)", "table": [["Low", "Reflexes absent"], ["High", "Tingling of extremities"]]},
    {"id": "comp_m36_lcp", "title": "Histiocytosis versus Periodontitis (DMR p701)", "table": [["Histiocytosis", "Starts at mid root"], ["Periodontitis", "Starts at the crest"]]},
])


# ---- TOM Chapter 1 (introduction)
PRESETS.update({
    "om_m01_definition_history_goals": {"title": "Goal of Oral Medicine (TOM p28)", "types": [{"name": "Education", "badge": "Three levels", "hemodynamics": "Predoctoral | Postdoctoral | Continuing", "summary": "Training of the healthcare professional."}, {"name": "Research", "badge": "Biology", "hemodynamics": "Oral disease", "summary": "Activities in biology as related to oral disease."}, {"name": "Service", "badge": "Society", "hemodynamics": "Current | Future care", "summary": "To society and healthcare professionals."}]},
    "om_m01_scope_hospital_dentistry": {"title": "Reasons for More Compromised Patients (TOM p29)", "types": [{"name": "Ageing", "badge": "First", "hemodynamics": "Multiple conditions", "summary": "The population continues to age."}, {"name": "Ambulatory care", "badge": "Second", "hemodynamics": "Cost | Community", "summary": "Treated outside hospital, they seek dental care."}, {"name": "Longer life", "badge": "Third", "hemodynamics": "Sophisticated treatment", "summary": "Medical treatment prolongs life."}, {"name": "Better access", "badge": "Fourth", "hemodynamics": "Dental care", "summary": "More patients want treatment regardless of medical status."}]},
})

SPOTTERS.extend([
    {"id": "spot_m01_gies", "title": "A Name and a Year", "clue": "In 1926 this man of Columbia University asked that oral medicine be taught in the dental curriculum.", "diagnosis": "William Gies.", "viva_pearl": "Definition accepted 1933; American Academy of Oral Medicine 1945 (TOM p28)."},
])

PAIRS.extend([
    {"id": "comp_m01_dx", "title": "Diagnosis versus Oral Diagnosis (TOM p28)", "table": [["Diagnosis", "Process and opinion"], ["Oral diagnosis", "Art of identifying oral disease"]]},
])


# ---- TOM Chapter 2 (neoplasm)
PRESETS.update({
    "om_m02_chemical_carcinogenesis": {"title": "Groups of Carcinogens (TOM p32-33)", "types": [{"name": "Chemical", "badge": "Initiator or promoter", "hemodynamics": "Direct | Indirect | Promoter", "summary": "Alkylating agents, hydrocarbons, amines, aflatoxin."}, {"name": "Physical", "badge": "Radiation", "hemodynamics": "UV | Ionizing | Injury", "summary": "Leukemia, thyroid, skin, breast, lung, salivary glands."}, {"name": "Hormonal", "badge": "Estrogen", "hemodynamics": "Endometrium | Breast | Liver", "summary": "Organs that proliferate under excess hormone."}, {"name": "Biologic", "badge": "Virus", "hemodynamics": "RNA | DNA", "summary": "About 20 percent of all cancers."}]},
    "om_m02_viral_oxidative_carcinogenesis": {"title": "DNA Oncogenic Viruses (TOM p33)", "types": [{"name": "Papovavirus", "badge": "HPV", "hemodynamics": "Papilloma | Polyoma | SV-40", "summary": "Human papilloma virus group."}, {"name": "Herpes virus", "badge": "EBV", "hemodynamics": "EBV | HHV | CMV", "summary": "Also Lucke's frog and Marek's disease virus."}, {"name": "Adenovirus", "badge": "Not in man", "hemodynamics": "Pharyngitis", "summary": "Sarcoma in hamsters only."}, {"name": "Poxvirus", "badge": "Skin", "hemodynamics": "Molluscum contagiosum", "summary": "Myxomatosis in rabbits."}, {"name": "Hepadnavirus", "badge": "HBV", "hemodynamics": "Hepatitis | Cirrhosis", "summary": "Hepatocellular carcinoma."}]},
    "om_m02_grading_of_tumors": {"title": "Broder's Classification (TOM p37)", "types": [{"name": "Grade I", "badge": "Below 25 percent", "hemodynamics": "Keratin pearls", "summary": "Well differentiated."}, {"name": "Grade II", "badge": "25 to 50 percent", "hemodynamics": "Occasional keratin", "summary": "Moderately differentiated."}, {"name": "Grade III", "badge": "50 to 75 percent", "hemodynamics": "No keratinization", "summary": "Disorderly, poorly differentiated cells."}, {"name": "Grade IV", "badge": "Over 75 percent", "hemodynamics": "Origin not identifiable", "summary": "Poorly differentiated."}]},
    "om_m02_staging_of_tumors": {"title": "AJC Stage Grouping (TOM p38)", "types": [{"name": "Stage 1", "badge": "T1 N0", "hemodynamics": "Up to 2 cm", "summary": "No node."}, {"name": "Stage 2", "badge": "T2 N0", "hemodynamics": "2 to 4 cm", "summary": "No node."}, {"name": "Stage 3", "badge": "T3 or N1", "hemodynamics": "Over 4 cm, or one small node", "summary": "T3 N0; T1 to T3 with N1."}, {"name": "Stage 4", "badge": "A, B, C", "hemodynamics": "T4 or N2 | N3 | M1", "summary": "4A, 4B and 4C."}]},
})

SPOTTERS.extend([
    {"id": "spot_m02_pearl", "title": "Pink Onion Rings", "clue": "Biopsy of a tongue ulcer: sheets of mature squamous cells with round layered pink bodies and few odd nuclei.", "diagnosis": "Broder's grade I squamous cell carcinoma.", "viva_pearl": "Less than 25 percent anaplastic cells, keratin pearls (TOM p37)."},
    {"id": "spot_m02_stage", "title": "Stage This Patient", "clue": "Tumor of 3 cm on the tongue, one mobile node of 2 cm on the same side, no distant spread.", "diagnosis": "T2 N1 M0: stage 3.", "viva_pearl": "N1 is a single ipsilateral node under 3 cm (TOM p38)."},
    {"id": "spot_m02_pyrr", "title": "Cured, Then Ill Again", "clue": "Years after cyclophosphamide for one cancer the patient has leukemia.", "diagnosis": "Alkylating agent carcinogenesis: Pyrrhic victory.", "viva_pearl": "Direct-acting carcinogen, no activation needed (TOM p32)."},
])

PAIRS.extend([
    {"id": "comp_m02_bm", "title": "Benign versus Malignant (TOM p31)", "table": [["Benign", "Capsule", "No metastasis"], ["Malignant", "No capsule", "Metastasis"]]},
    {"id": "comp_m02_ip", "title": "Initiation versus Promotion (TOM p32)", "table": [["Initiation", "DNA mutated"], ["Promotion", "DNA not damaged"]]},
    {"id": "comp_m02_gs", "title": "Grading versus Staging (TOM p37)", "table": [["Grading", "Differentiation under the microscope"], ["Staging", "Extent of spread in the patient"]]},
    {"id": "comp_m02_ge", "title": "Genetic versus Epigenetic (TOM p35)", "table": [["Genetic", "Change in DNA"], ["Epigenetic", "Change in activators or suppressors"]]},
])


# ---- TOM Chapter 3 (infection control)
PRESETS.update({
    "om_m03_standard_precautions_surfaces": {"title": "Classification of Surfaces (TOM p41)", "types": [{"name": "Critical", "badge": "Sterilize", "hemodynamics": "Tissue | Blood", "summary": "Scalpel blades, burs, forceps, probes, files, implants."}, {"name": "Semicritical", "badge": "High level", "hemodynamics": "Mucosa", "summary": "Mirror, handpiece, impression tray, condenser."}, {"name": "Noncritical", "badge": "Intermediate", "hemodynamics": "Intact skin", "summary": "Light handle, tray, chair control."}, {"name": "Environmental", "badge": "Sanitize", "hemodynamics": "No contact", "summary": "Floor and door handles."}]},
    "om_m03_sterilization_methods": {"title": "Methods of Sterilization (TOM p44)", "types": [{"name": "Autoclave", "badge": "Moist heat", "hemodynamics": "121 C | 20 minutes", "summary": "Latent heat, best penetration."}, {"name": "Hot air oven", "badge": "Dry heat", "hemodynamics": "160 C | 1 hour", "summary": "Glass, oils, greases, powders."}, {"name": "Glass bead", "badge": "Chairside", "hemodynamics": "210 to 230 C", "summary": "Handle is not sterilized."}, {"name": "Ethylene oxide", "badge": "Gas", "hemodynamics": "Dry pack | 24 hours aeration", "summary": "Heat-sensitive equipment."}, {"name": "Glutaraldehyde", "badge": "2 percent", "hemodynamics": "Alkaline | 6 hours", "summary": "Shorter contact leaves spores."}]},
    "om_m03_waste_sharps": {"title": "Color Coding of Waste (TOM p44-45)", "types": [{"name": "Red", "badge": "Recycle", "hemodynamics": "Disinfect first", "summary": "Waste that can be disinfected and recycled."}, {"name": "Yellow", "badge": "Incinerate", "hemodynamics": "Infectious", "summary": "All infectious waste for incineration."}, {"name": "Blue", "badge": "Puncture proof", "hemodynamics": "Sharps", "summary": "Needles, blades, burs, files."}, {"name": "Black", "badge": "Domestic", "hemodynamics": "Non-hazardous", "summary": "Domestic waste, drugs and medicines."}]},
})

SPOTTERS.extend([
    {"id": "spot_m03_bead", "title": "Pot of Hot Beads", "clue": "Small chairside pot holding glass beads at 210 to 230 C with a file standing in it.", "diagnosis": "Glass bead sterilizer.", "viva_pearl": "The handle stays unsterile (TOM p44)."},
    {"id": "spot_m03_blue", "title": "Which Bag", "clue": "Used needle, bur and acid etch tip lie on the tray after treatment.", "diagnosis": "Blue puncture proof bag.", "viva_pearl": "The person who used the sharp disposes of it (TOM p44-45)."},
    {"id": "spot_m03_mask", "title": "Mask Round the Neck", "clue": "Between patients the dentist walks to reception with the mask hanging loosely below the chin.", "diagnosis": "Breach of mask rules.", "viva_pearl": "Remove by the strings and discard as soon as practicable (TOM p42)."},
])

PAIRS.extend([
    {"id": "comp_m03_us", "title": "Universal versus Standard Precautions (TOM p41)", "table": [["Universal", "Blood-borne only"], ["Standard", "All body fluids"]]},
    {"id": "comp_m03_ds", "title": "Disinfection versus Sterilization (TOM p44)", "table": [["Disinfection", "Spores survive"], ["Sterilization", "Spores killed"]]},
    {"id": "comp_m03_md", "title": "Moist versus Dry Heat (TOM p44)", "table": [["Moist", "121 C, 20 minutes"], ["Dry", "160 C, 1 hour"]]},
])


# ---- TOM Chapter 4 (case history)
PRESETS.update({
    "om_m04_examination_steps_build_pulse": {"title": "Character of Pulse (TOM p58-59)", "types": [{"name": "Water hammer", "badge": "Aortic regurgitation", "hemodynamics": "Wide pressure", "summary": "Wide pulse pressure also in pregnancy and anemia."}, {"name": "Paradoxical", "badge": "Effusion", "hemodynamics": "Pericardial", "summary": "Pulsus paradoxus: pericardial effusion."}, {"name": "Anacrotic", "badge": "Aortic stenosis", "hemodynamics": "Slow rise | both in systole", "summary": "Felt in the carotid."}, {"name": "Bisferiens", "badge": "Subaortic stenosis", "hemodynamics": "Rapid rise | both in systole", "summary": "Idiopathic hypertrophied subaortic stenosis."}, {"name": "Dicrotic", "badge": "Typhoid", "hemodynamics": "Systole | diastole", "summary": "Also cardiac failure and tamponade."}]},
    "om_m04_bp_temperature_respiration": {"title": "Types of Fever (TOM p59-60)", "types": [{"name": "Continuous", "badge": "Always up", "hemodynamics": "Swing not over 1 degree", "summary": "Lobar pneumonia, typhoid, endocarditis."}, {"name": "Remittent", "badge": "Always up", "hemodynamics": "Swing over 1 degree", "summary": "Typhoid."}, {"name": "Intermittent", "badge": "Touches normal", "hemodynamics": "Hours of fever", "summary": "Malaria, kala azar, pyemia."}, {"name": "Low grade", "badge": "Evening", "hemodynamics": "Not over 37.8 C", "summary": "Tuberculosis."}]},
    "om_m04_ulcer_examination": {"title": "Edges of an Ulcer (TOM p77-78)", "types": [{"name": "Undermined", "badge": "Tuberculosis", "hemodynamics": "Reddish blue overhang", "summary": "Spreads faster below than in the skin."}, {"name": "Punched out", "badge": "Gumma", "hemodynamics": "Right angle", "summary": "Also deep trophic ulcer."}, {"name": "Sloping", "badge": "Healing", "hemodynamics": "Reddish purple", "summary": "Traumatic or venous ulcer."}, {"name": "Beaded", "badge": "Rodent ulcer", "hemodynamics": "Pearly white", "summary": "Upper face near the inner canthus."}, {"name": "Rolled", "badge": "Carcinoma", "hemodynamics": "Heaped, everted", "summary": "Squamous cell carcinoma."}]},
    "om_m04_swelling_palpation_aspiration": {"title": "Aspirate and Lesion (TOM p77)", "types": [{"name": "Straw colored", "badge": "Odontogenic cyst", "hemodynamics": "Cholesterol crystals", "summary": "Also fissural cyst."}, {"name": "Yellowish white", "badge": "Keratocyst", "hemodynamics": "Thick, granular", "summary": "Also epidermoid cyst."}, {"name": "Dark amber", "badge": "Thyroglossal", "hemodynamics": "Fluid", "summary": "Thyroglossal duct cyst."}, {"name": "Bright red blood", "badge": "Danger", "hemodynamics": "Arterial", "summary": "Aneurysm, arteriovenous fistula."}, {"name": "Sulfur granules", "badge": "Actinomycosis", "hemodynamics": "Pus", "summary": "Yellow granules in pus."}]},
    "om_m04_arch_occlusion_furcation": {"title": "Angle's Classes (TOM p71)", "types": [{"name": "Class I", "badge": "Normal molar", "hemodynamics": "Mesiobuccal cusp in groove", "summary": "Five types by Dewey."}, {"name": "Class II div 1", "badge": "Distal lower arch", "hemodynamics": "Proclined incisors", "summary": "Abnormal muscular activity."}, {"name": "Class II div 2", "badge": "Distal lower arch", "hemodynamics": "Centrals lingual", "summary": "Laterals overlap the centrals."}, {"name": "Class III", "badge": "Mesial lower arch", "hemodynamics": "Cusp between first and second molars", "summary": "Subdivision when one side is Class I."}]},
    "om_m04_diagnosis_asa_prescription": {"title": "ASA Physical Status (TOM p82)", "types": [{"name": "PS1", "badge": "Healthy", "hemodynamics": "Routine", "summary": "No systemic disturbance."}, {"name": "PS2", "badge": "Mild", "hemodynamics": "Consult first", "summary": "Controlled disease, pregnancy, smoker."}, {"name": "PS3", "badge": "Severe", "hemodynamics": "Some limitation", "summary": "Stable angina, controlled heart failure."}, {"name": "PS4", "badge": "Threat to life", "hemodynamics": "Emergency only", "summary": "Unstable angina, hepatorenal failure."}, {"name": "PS5", "badge": "Moribund", "hemodynamics": "24 hours", "summary": "Dental treatment not advisable."}]},
})

SPOTTERS.extend([
    {"id": "spot_m04_undermined", "title": "Overhanging Edge", "clue": "Oval ulcer with thin, reddish blue, friable edges that overhang the floor.", "diagnosis": "Tuberculous ulcer.", "viva_pearl": "It spreads in the subcutaneous tissue faster than in the skin (TOM p77)."},
    {"id": "spot_m04_pearly", "title": "Pearly Beads Near the Eye", "clue": "Ulcer near the inner canthus with a raised, pearly white, beaded border.", "diagnosis": "Rodent ulcer.", "viva_pearl": "Lies above the line from mouth angle to ear lobule (TOM p77-78)."},
    {"id": "spot_m04_ranula", "title": "Blue Dome Under the Tongue", "clue": "Bluish, translucent, fluctuant swelling on one side of the floor of the mouth.", "diagnosis": "Ranula.", "viva_pearl": "A dermoid is midline and not translucent (TOM p67)."},
    {"id": "spot_m04_sandblaster", "title": "Dissolved Enamel at Work", "clue": "A sandblaster with erosion of the teeth and shortness of breath.", "diagnosis": "Occupational erosion, possible silicosis.", "viva_pearl": "Refer for pulmonary examination (TOM p51)."},
    {"id": "spot_m04_sweet", "title": "One Sweet Stays Dry", "clue": "Sweets lie on both Wharton's orifices; two minutes after lemon juice the left one is dry.", "diagnosis": "Stone in the left submandibular duct.", "viva_pearl": "The test needs only a dry sweet and lemon juice (TOM p68)."},
    {"id": "spot_m04_central", "title": "Blue Tongue", "clue": "Bluish nailbeds, tip of nose and tongue.", "diagnosis": "Central cyanosis.", "viva_pearl": "The tongue is spared in the peripheral type (TOM p61)."},
    {"id": "spot_m04_thyroglossal", "title": "Lump That Follows the Tongue", "clue": "Midline neck swelling rises on swallowing and on putting out the tongue.", "diagnosis": "Thyroglossal cyst.", "viva_pearl": "A thyroid swelling moves only on swallowing (TOM p74, p77)."},
])

PAIRS.extend([
    {"id": "comp_m04_floor", "title": "Floor versus Base of Ulcer (TOM p78-79)", "table": [["Floor", "Seen: exposed surface"], ["Base", "Felt: tissue on which it rests"]]},
    {"id": "comp_m04_red", "title": "Reducible versus Compressible (TOM p76)", "table": [["Reducible", "Hernia: needs cough or gravity to return"], ["Compressible", "Hemangioma: returns at once"]]},
    {"id": "comp_m04_ran", "title": "Ranula versus Dermoid (TOM p67)", "table": [["Ranula", "One side, translucent"], ["Dermoid", "Midline, opaque"]]},
    {"id": "comp_m04_cy", "title": "Central versus Peripheral Cyanosis (TOM p61)", "table": [["Central", "Tongue blue"], ["Peripheral", "Tongue spared"]]},
    {"id": "comp_m04_perc", "title": "Vertical versus Horizontal Percussion (TOM p69)", "table": [["Vertical", "Periapical"], ["Horizontal", "Periodontal"]]},
    {"id": "comp_m04_sf", "title": "Sinus versus Fistula (TOM p79)", "table": [["Sinus", "Blind track"], ["Fistula", "Joins two epithelial surfaces"]]},
])


# ---- TOM Chapter 5 (investigations)
PRESETS.update({
    "om_m05_biopsy_types": {"title": "Types of Biopsy (TOM p88-89)", "types": [{"name": "Excisional", "badge": "Whole lesion", "hemodynamics": "Under 1 cm", "summary": "Diagnosis and treatment together."}, {"name": "Incisional", "badge": "Wedge", "hemodynamics": "Large, diffuse", "summary": "Away from necrosis, with normal tissue."}, {"name": "Punch", "badge": "Hollow tube", "hemodynamics": "Small defect", "summary": "No suture; rarely needed in the mouth."}, {"name": "Intraosseous", "badge": "Bone window", "hemodynamics": "Curette", "summary": "Large radiological changes."}, {"name": "Frozen section", "badge": "Immediate", "hemodynamics": "Margins", "summary": "Slides cannot be preserved."}]},
    "om_m05_exfoliative_cytology": {"title": "Classes of a Smear (TOM p91)", "types": [{"name": "Class I", "badge": "Normal", "hemodynamics": "No atypia", "summary": "Only normal cells."}, {"name": "Class II", "badge": "Atypical", "hemodynamics": "Minor atypia", "summary": "No evidence of malignant change."}, {"name": "Class III", "badge": "Indeterminate", "hemodynamics": "Biopsy recommended", "summary": "Precancer or carcinoma in situ possible."}, {"name": "Class IV", "badge": "Suggestive", "hemodynamics": "Biopsy mandatory", "summary": "Few malignant or many borderline cells."}, {"name": "Class V", "badge": "Positive", "hemodynamics": "Biopsy mandatory", "summary": "Obviously malignant cells."}]},
    "om_m05_molecular_immunofluorescence": {"title": "Immunofluorescence (TOM p92)", "types": [{"name": "Direct", "badge": "One layer", "hemodynamics": "Labeled antibody", "summary": "Applied to a thin unfixed smear or section."}, {"name": "Indirect", "badge": "Two layers", "hemodynamics": "FITC anti-globulin", "summary": "Brighter, cheaper, more than one stain."}, {"name": "Sandwich", "badge": "Antigen between", "hemodynamics": "Same antibody twice", "summary": "Finds antibody in the section."}]},
    "om_m05_caries_tests_culture_acid": {"title": "Snyder's Test (TOM p93)", "types": [{"name": "24 hours", "badge": "High", "hemodynamics": "Yellow", "summary": "High caries activity."}, {"name": "48 hours", "badge": "Medium", "hemodynamics": "Yellow", "summary": "Medium activity."}, {"name": "72 hours", "badge": "Slight", "hemodynamics": "Yellow", "summary": "Slight activity."}, {"name": "No change", "badge": "Immune", "hemodynamics": "Blue-green", "summary": "Patient is immune to caries."}]},
    "om_m05_red_cell_investigations": {"title": "Indices in Anemia (TOM p96)", "types": [{"name": "Microcytic hypochromic", "badge": "All low", "hemodynamics": "MCV | MCH | MCHC", "summary": "All three indices decreased."}, {"name": "Macrocytic normochromic", "badge": "MCV, MCH high", "hemodynamics": "MCHC normal", "summary": "Large cells, normal concentration."}, {"name": "Normocytic normochromic", "badge": "Normal", "hemodynamics": "All normal", "summary": "Number falls, cells look normal."}]},
    "om_m05_blood_chemistry": {"title": "Bone Disease in the Blood (TOM p102)", "types": [{"name": "Hyperparathyroidism", "badge": "Calcium high", "hemodynamics": "P low | ALP 2 to 50 times", "summary": "Marked rise in calcium."}, {"name": "Rickets", "badge": "P low", "hemodynamics": "Ca usually normal | ALP 20 to 40 times", "summary": "Calcium falls in tetany."}, {"name": "Osteomalacia", "badge": "Both low", "hemodynamics": "ALP little change", "summary": "Calcium and phosphorus decreased."}, {"name": "Solitary bone cyst", "badge": "Normal", "hemodynamics": "All normal", "summary": "Blood does not help."}, {"name": "Tetany", "badge": "Ca 7 or less", "hemodynamics": "P normal or raised", "summary": "Chvostek's sign positive."}]},
})

SPOTTERS.extend([
    {"id": "spot_m05_tb", "title": "Blue Patch That Stays", "clue": "After dye and a one minute acetic acid rinse a red patch of the tongue border stays blue, again two weeks later.", "diagnosis": "Positive toluidine blue test: biopsy.", "viva_pearl": "Two successive positive visits call for biopsy (TOM p86)."},
    {"id": "spot_m05_vizi", "title": "White Glow", "clue": "Under a light stick, after a vinegar-like rinse, one patch looks white on dark mucosa.", "diagnosis": "ViziLite positive dysplastic mucosa.", "viva_pearl": "Large nuclei reflect the light (TOM p87)."},
    {"id": "spot_m05_green", "title": "Apple Green Line", "clue": "A section under ultraviolet light shows bright apple green deposits.", "diagnosis": "Immunofluorescence with FITC.", "viva_pearl": "The indirect method is brighter than the direct (TOM p92)."},
    {"id": "spot_m05_yellow", "title": "Tube Turned Yellow Overnight", "clue": "A blue-green agar tube with saliva is yellow after 24 hours at 37 C.", "diagnosis": "Snyder's test: high caries activity.", "viva_pearl": "Bromocresol green turns at pH 5.4 to 3.8 (TOM p93)."},
    {"id": "spot_m05_petech", "title": "Red Dots Below the Cuff", "clue": "Many fine red dots on the forearm after a cuff was left on for five minutes.", "diagnosis": "Positive Rumpel Leede test.", "viva_pearl": "One or two doubtful spots count as negative (TOM p99)."},
    {"id": "spot_m05_schill", "title": "Little Label in the Urine", "clue": "Less than 5 percent of an oral labeled vitamin appears in 24 hour urine after an injection.", "diagnosis": "Schilling test in pernicious anemia.", "viva_pearl": "Normal is 8 to 25 percent (TOM p100)."},
])

PAIRS.extend([
    {"id": "comp_m05_stain", "title": "Toluidine Blue versus Lugol's Iodine (TOM p86)", "table": [["Toluidine blue", "Stains DNA of abnormal cells; sensitive"], ["Lugol's iodine", "Stains glycogen of normal cells; specific"]]},
    {"id": "comp_m05_ei", "title": "Excisional versus Incisional Biopsy (TOM p88-89)", "table": [["Excisional", "Whole lesion under 1 cm"], ["Incisional", "Wedge of a large lesion"]]},
    {"id": "comp_m05_sa", "title": "Snyder versus Alban (TOM p93-94)", "table": [["Snyder", "Hour at which color changes"], ["Alban", "Depth of color change"]]},
    {"id": "comp_m05_bc", "title": "Bleeding Time versus Clotting Time (TOM p97-99)", "table": [["Bleeding time", "Capillaries and platelets"], ["Clotting time", "Clotting factors"]]},
    {"id": "comp_m05_ur", "title": "False Positive versus False Negative Urine Sugar (TOM p101)", "table": [["False positive", "Renal glycosuria"], ["False negative", "Raised renal threshold"]]},
])

# TOM Chapter 6 with DMR Chapter 23 (teeth anomalies)
PRESETS.update({
    "om_m06_classification": {"title": "Developmental or Acquired (DMR p449)", "types": [{"name": "Number", "badge": "Developmental", "hemodynamics": "Too few, too many", "summary": "Missing and supernumerary teeth."}, {"name": "Size and shape", "badge": "Developmental", "hemodynamics": "Morphology", "summary": "Microdontia, fusion, dens in dente, taurodontism."}, {"name": "Eruption", "badge": "Developmental", "hemodynamics": "Place and time", "summary": "Impaction, transposition, ankylosis."}, {"name": "Structure", "badge": "Developmental", "hemodynamics": "Enamel, dentin", "summary": "Amelogenesis and dentinogenesis imperfecta."}, {"name": "Acquired", "badge": "After formation", "hemodynamics": "Wear, resorption", "summary": "Attrition, abrasion, erosion, resorption, pulp stones."}]},
    "om_m06_taurodontism": {"title": "Degrees of Taurodontism (TOM p115)", "types": [{"name": "Hypotaurodont", "badge": "Mild", "hemodynamics": "Floor slightly low", "summary": "Least enlargement of the chamber."}, {"name": "Mesotaurodont", "badge": "Moderate", "hemodynamics": "Middle", "summary": "Intermediate form."}, {"name": "Hypertaurodont", "badge": "Severe", "hemodynamics": "Near the apex", "summary": "Roots divide close to the apex."}]},
    "om_m06_missing_teeth": {"title": "How Many Are Missing (TOM p118-119)", "types": [{"name": "Hypodontia", "badge": "One or a few", "hemodynamics": "Common", "summary": "Third molar, second premolar, upper lateral incisor."}, {"name": "Oligodontia", "badge": "Six or more", "hemodynamics": "Numerous (DMR)", "summary": "Look for a syndrome."}, {"name": "Anodontia", "badge": "All", "hemodynamics": "Rare", "summary": "Hereditary ectodermal dysplasia."}, {"name": "Pseudoanodontia", "badge": "Unerupted", "hemodynamics": "On the film", "summary": "Teeth are present in the jaw."}, {"name": "False anodontia", "badge": "Extracted", "hemodynamics": "History", "summary": "Teeth were removed."}]},
    "om_m06_supernumerary": {"title": "Name by Place (TOM p120)", "types": [{"name": "Mesiodens", "badge": "Midline", "hemodynamics": "Between upper centrals", "summary": "Usually small and conical."}, {"name": "Paramolar", "badge": "Beside a molar", "hemodynamics": "Buccal or lingual", "summary": "In the molar region."}, {"name": "Distomolar", "badge": "Behind", "hemodynamics": "Distal to the third molar", "summary": "Fourth molar."}, {"name": "Peridens", "badge": "Outside the arch", "hemodynamics": "Buccal or lingual", "summary": "Ectopic extra tooth."}]},
    "om_m06_amelogenesis_imperfecta": {"title": "Three Forms (TOM p123-125)", "types": [{"name": "Hypoplastic", "badge": "Matrix", "hemodynamics": "Thin, hard", "summary": "Pits or grooves; enamel does not reach normal thickness."}, {"name": "Hypocalcified", "badge": "Mineralization", "hemodynamics": "Soft, cheesy", "summary": "Normal thickness at eruption, then lost."}, {"name": "Hypomaturation", "badge": "Crystals", "hemodynamics": "Mottled, chips", "summary": "Density close to dentin."}, {"name": "Snow-capped", "badge": "Hypomaturation", "hemodynamics": "White incisal part", "summary": "As if dipped in white paint."}]},
    "om_m06_dentinogenesis_imperfecta": {"title": "Shields Types (TOM p125)", "types": [{"name": "Type I", "badge": "With osteogenesis imperfecta", "hemodynamics": "Bone disease", "summary": "Opalescent dentin and brittle bones."}, {"name": "Type II", "badge": "Teeth only", "hemodynamics": "Hereditary opalescent dentin", "summary": "No bone disease."}, {"name": "Type III", "badge": "Brandywine", "hemodynamics": "Shell teeth", "summary": "Very thin dentin and huge pulp."}]},
    "om_m06_dentin_dysplasia": {"title": "Two Types (TOM p127, DMR p470)", "types": [{"name": "Type I radicular", "badge": "Rootless teeth", "hemodynamics": "Pulp filled before eruption", "summary": "Normal crowns, short roots, chevron pulp, radiolucencies."}, {"name": "Type II coronal", "badge": "Thistle tube", "hemodynamics": "Pulp filled at 5 to 6 years", "summary": "Roots normal; pulp stones."}]},
    "om_m06_impacted_teeth": {"title": "Winter's Classification (TOM p132-133)", "types": [{"name": "Mesioangular", "badge": "Forward", "hemodynamics": "Toward the second molar", "summary": "Crown tips mesially."}, {"name": "Distoangular", "badge": "Backward", "hemodynamics": "Toward the ramus", "summary": "Crown tips distally."}, {"name": "Vertical", "badge": "Upright", "hemodynamics": "Long axis parallel", "summary": "Upright but unerupted."}, {"name": "Horizontal", "badge": "Flat", "hemodynamics": "Long axis at a right angle", "summary": "Lies on its side."}]},
    "om_m06_abfraction": {"title": "Cause of Tooth Wear (TOM p136-140)", "types": [{"name": "Attrition", "badge": "Tooth to tooth", "hemodynamics": "Occlusal, incisal", "summary": "Flat polished facets."}, {"name": "Abrasion", "badge": "Foreign object", "hemodynamics": "Cervical", "summary": "Sharp V or wedge."}, {"name": "Erosion", "badge": "Acid, no bacteria", "hemodynamics": "Labial or lingual", "summary": "Smooth scooped depression."}, {"name": "Abfraction", "badge": "Flexure", "hemodynamics": "Cervical, single tooth", "summary": "Deep narrow V."}]},
    "om_m06_tetracycline": {"title": "Drug and Color (TOM p143)", "types": [{"name": "Chlortetracycline", "badge": "Gray-brown", "hemodynamics": "Ordinary light", "summary": "Darkens with sunlight."}, {"name": "Oxytetracycline", "badge": "Yellow", "hemodynamics": "Ordinary light", "summary": "Yellow band."}, {"name": "Demeclocycline", "badge": "Yellow", "hemodynamics": "Ordinary light", "summary": "Yellow band."}, {"name": "Doxycycline", "badge": "None", "hemodynamics": "No change", "summary": "No change in color."}]},
})

SPOTTERS.extend([
    {"id": "spot_m06_bull", "title": "Bull's Eye at the Apex", "clue": "A round opacity with a dark center sits at the end of a normal-looking root.", "diagnosis": "Dilaceration toward the film or tube.", "viva_pearl": "The dark center is the canal, the halo the ligament space (DMR p458)."},
    {"id": "spot_m06_umb", "title": "Inverted Open Umbrella", "clue": "A maxillary lateral incisor root is wide and holds an enamel-like outline opening apically.", "diagnosis": "Radicular dens in dente.", "viva_pearl": "The fold is lined by cementum (TOM p113-114)."},
    {"id": "spot_m06_ghost", "title": "Ghosts in One Quadrant", "clue": "The teeth of one quadrant are faint shells with wide pulps; the others are normal.", "diagnosis": "Regional odontodysplasia.", "viva_pearl": "There is no family history (DMR p472)."},
    {"id": "spot_m06_snow", "title": "Dipped in White Paint", "clue": "The incisal parts of all the teeth are opaque white.", "diagnosis": "Snow-capped amelogenesis imperfecta.", "viva_pearl": "It is a hypomaturation defect (TOM p124)."},
    {"id": "spot_m06_bulb", "title": "Amber Bulbs Without Pulps", "clue": "Translucent amber teeth have bulbous crowns, narrow necks and no visible pulp.", "diagnosis": "Dentinogenesis imperfecta.", "viva_pearl": "Ask about fractures and look at the sclera (TOM p125-126, DMR p467-469)."},
    {"id": "spot_m06_turn", "title": "One Brown Premolar", "clue": "A single lower premolar is pitted and brown. Its deciduous molar had an abscess.", "diagnosis": "Turner's hypoplasia.", "viva_pearl": "One tooth, one local cause (TOM p129, DMR p472)."},
    {"id": "spot_m06_hut", "title": "Notched Screwdriver", "clue": "Upper central incisors narrow to a notched edge and the first molars look like berries.", "diagnosis": "Congenital syphilis.", "viva_pearl": "Seen on films 4 to 5 years before eruption (DMR p472-473)."},
    {"id": "spot_m06_pink", "title": "Pink Spot in a Quiet Tooth", "clue": "A symptomless incisor has a pink crown; the film shows an oval lucency continuous with the pulp.", "diagnosis": "Internal resorption, pink tooth of Mummery.", "viva_pearl": "Remove the pulp and it stops (TOM p141-142)."},
    {"id": "spot_m06_sub", "title": "Molar Below the Line", "clue": "A deciduous molar lies below the occlusal plane, does not move and sounds solid.", "diagnosis": "Ankylosis, submerged tooth.", "viva_pearl": "The ligament space is broken on the film (TOM p134)."},
])

PAIRS.extend([
    {"id": "comp_m06_gf", "title": "Gemination versus Fusion (TOM p108-109)", "table": [["Gemination", "One germ; normal count; one root"], ["Fusion", "Two germs; one tooth less; joined at dentin"]]},
    {"id": "comp_m06_fc", "title": "Fusion versus Concrescence (TOM p109-110)", "table": [["Fusion", "Joined by dentin"], ["Concrescence", "Joined by cementum only"]]},
    {"id": "comp_m06_in", "title": "Dens Invaginatus versus Evaginatus (TOM p113-115)", "table": [["Invaginatus", "Fold goes in; upper lateral incisor"], ["Evaginatus", "Tubercle comes out; premolar"]]},
    {"id": "comp_m06_add", "title": "Amelogenesis versus Dentinogenesis Imperfecta (TOM p123-126)", "table": [["Amelogenesis", "Square crown, thin cap, normal pulp"], ["Dentinogenesis", "Bulbous crown, narrow neck, no pulp"]]},
    {"id": "comp_m06_ei", "title": "Embedded versus Impacted (TOM p132)", "table": [["Embedded", "No eruptive force"], ["Impacted", "Physical barrier in the path"]]},
    {"id": "comp_m06_re", "title": "Internal versus External Resorption (TOM p140-141, DMR p476-479)", "table": [["Internal", "Canal balloons, sharp outline"], ["External", "Canal keeps its course through the defect"]]},
    {"id": "comp_m06_sp", "title": "Pulp Stone versus Enamel Pearl (DMR p462, p480)", "table": [["Pulp stone", "Inside the chamber"], ["Enamel pearl", "On the root at the furcation"]]},
])

# TOM Chapter 7 with DMR Chapter 34 (developmental defects of the face and jaws)
PRESETS.update({
    "om_m07_genetics": {"title": "Patterns of Inheritance (TOM p148-149)", "types": [{"name": "Autosomal dominant", "badge": "No skipping", "hemodynamics": "Both sexes", "summary": "At least one parent is affected."}, {"name": "Autosomal recessive", "badge": "One-fourth", "hemodynamics": "Both sexes", "summary": "Seen in siblings only."}, {"name": "X-linked dominant", "badge": "Half", "hemodynamics": "Females more", "summary": "Affected female passes the gene to half of her offspring."}, {"name": "X-linked recessive", "badge": "Carrier daughters", "hemodynamics": "Males more", "summary": "Never from father to son."}]},
    "om_m07_micrognathia": {"title": "Types of Micrognathia (TOM p149)", "types": [{"name": "Apparent", "badge": "Position", "hemodynamics": "Jaw size normal", "summary": "Illusion from abnormal relation of the jaws."}, {"name": "True congenital", "badge": "At birth", "hemodynamics": "Pierre Robin", "summary": "Cleft palate, small jaw, glossoptosis."}, {"name": "True acquired", "badge": "After birth", "hemodynamics": "Ankylosis", "summary": "Disturbance of the TMJ."}]},
    "om_m07_hemihypertrophy": {"title": "Terminology (TOM p150-151)", "types": [{"name": "Complex hemihyperplasia", "badge": "Whole side", "hemodynamics": "Body", "summary": "One whole side of the body."}, {"name": "Simple hemihyperplasia", "badge": "One limb", "hemodynamics": "Body", "summary": "Limited to one limb."}, {"name": "Hemifacial hyperplasia", "badge": "Face", "hemodynamics": "One side", "summary": "Large teeth, bone and half of the tongue."}]},
    "om_m07_crouzon": {"title": "Shape of the Head (TOM p155)", "types": [{"name": "Brachycephaly", "badge": "Short", "hemodynamics": "Coronal suture", "summary": "Short head."}, {"name": "Scaphocephaly", "badge": "Boat", "hemodynamics": "Long and narrow", "summary": "Boat-shaped head."}, {"name": "Trigonocephaly", "badge": "Triangle", "hemodynamics": "Pointed forehead", "summary": "Triangle-shaped head."}, {"name": "Clover leaf", "badge": "Extreme", "hemodynamics": "Kleeblattschadel", "summary": "Clover leaf skull."}]},
    "om_m07_lingual_depression": {"title": "Three Variants (DMR p863)", "types": [{"name": "Lingual posterior", "badge": "Submandibular gland", "hemodynamics": "Below the canal", "summary": "In front of the angle, 1 to 3 cm."}, {"name": "Lingual anterior", "badge": "Sublingual gland", "hemodynamics": "Premolar apices", "summary": "May mimic an odontogenic lesion."}, {"name": "Medial ramus", "badge": "Parotid gland", "hemodynamics": "Very rare", "summary": "Medial surface of the ramus."}]},
})

SPOTTERS.extend([
    {"id": "spot_m07_shoulder", "title": "Shoulders That Meet", "clue": "A short young adult folds the shoulders until they touch and has many unerupted teeth.", "diagnosis": "Cleidocranial dysplasia.", "viva_pearl": "The clavicles are absent or small (TOM p153)."},
    {"id": "spot_m07_silver", "title": "Beaten Silver", "clue": "Skull film with many thumb-like depressions in a child with protruding eyes and normal hands.", "diagnosis": "Crouzon syndrome.", "viva_pearl": "Raised intracranial pressure from early closure of the sutures (TOM p155)."},
    {"id": "spot_m07_mitten", "title": "Mitten Hand", "clue": "Tower skull and fusion of the second, third and fourth digits.", "diagnosis": "Apert syndrome.", "viva_pearl": "Hands separate it from Crouzon (TOM p163, DMR p856)."},
    {"id": "spot_m07_bird", "title": "Eyes That Slant Down", "clue": "Flat cheeks, notch in the lower lids, small ears and a wide mouth.", "diagnosis": "Treacher Collins syndrome.", "viva_pearl": "Deafness is conductive (TOM p156)."},
    {"id": "spot_m07_sabre", "title": "Scar Without a Wound", "clue": "A line near the midline of the forehead and slow wasting of the left half of the face.", "diagnosis": "Parry-Romberg syndrome with coup de sabre.", "viva_pearl": "It stops after 3 to 5 years (TOM p152)."},
    {"id": "spot_m07_six", "title": "Six Fingers", "clue": "Extra finger beside the fifth, upper lip bound to the gum, heart murmur.", "diagnosis": "Ellis-van Creveld syndrome.", "viva_pearl": "Teeth may be present at birth (TOM p158)."},
    {"id": "spot_m07_prow", "title": "Prow of a Boat", "clue": "Close-set eyes, flat nose, pointed forehead and a median cleft.", "diagnosis": "Arhinencephaly.", "viva_pearl": "The metopic suture fused early (TOM p159)."},
    {"id": "spot_m07_colon", "title": "Lump at the Angle", "clue": "Bony lump at the angle of the jaw with several unerupted extra teeth.", "diagnosis": "Gardner's syndrome.", "viva_pearl": "Examine the colon for polyps (TOM p162)."},
    {"id": "spot_m07_below", "title": "Dark Oval Below the Canal", "clue": "Symptomless well-defined radiolucency below the inferior alveolar canal, in front of the angle.", "diagnosis": "Lingual mandibular bone depression.", "viva_pearl": "Not a cyst; no treatment (DMR p863-865)."},
])

PAIRS.extend([
    {"id": "comp_m07_ca", "title": "Crouzon versus Apert (TOM p155, p163)", "table": [["Crouzon", "Normal hands"], ["Apert", "Second to fourth digits fused"]]},
    {"id": "comp_m07_hh", "title": "Hemihypertrophy versus Hemiatrophy (TOM p150-152)", "table": [["Hemihypertrophy", "Large half, large early teeth"], ["Hemiatrophy", "Wasted half, delayed teeth"]]},
    {"id": "comp_m07_rm", "title": "Parry-Romberg versus Hemifacial Microsomia (DMR p853)", "table": [["Parry-Romberg", "Comes later, progressive"], ["Microsomia", "Present at birth, small ear"]]},
    {"id": "comp_m07_tele", "title": "Hypotelorism versus Hypertelorism (TOM p155, p159)", "table": [["Hypotelorism", "Arhinencephaly"], ["Hypertelorism", "Crouzon, Apert"]]},
    {"id": "comp_m07_th", "title": "Treacher Collins versus Hallermann-Streiff (TOM p156, p166)", "table": [["Treacher Collins", "Coloboma, deafness, large mouth"], ["Hallermann-Streiff", "Small eyes, cataract, small mouth"]]},
    {"id": "comp_m07_cg", "title": "Cleidocranial Dysplasia versus Gardner (TOM p154, p162)", "table": [["Cleidocranial", "Absent clavicles"], ["Gardner", "Osteomas and polyps"]]},
])


# ---- BEGIN TOM Chapter 37
PRESETS.update({
    'om_m37_classification': {'title': 'Five Targets of Antibiotics (TOM p939)', 'types': [{'name': 'Cell wall', 'badge': 'Cidal', 'hemodynamics': 'Penicillin | Cephalosporin', 'summary': 'Bacitracin, vancomycin and cycloserine act here too.'}, {'name': 'Membrane', 'badge': 'Toxic', 'hemodynamics': 'Polymyxin | Polyene', 'summary': 'Not selective, so toxic to the host.'}, {'name': 'Ribosome', 'badge': 'Mostly static', 'hemodynamics': 'Tetracycline | Macrolide', 'summary': 'Aminoglycosides are the bactericidal exception.'}, {'name': 'Nucleic acid', 'badge': 'Selective', 'hemodynamics': 'Quinolone | Metronidazole', 'summary': 'Rifampin and ethambutol are listed here.'}, {'name': 'Metabolism', 'badge': 'Antimetabolite', 'hemodynamics': 'Sulfonamide | Trimethoprim', 'summary': 'PAS and sulfones too.'}]},
    'om_m37_administration': {'title': 'Mechanisms of Resistance (TOM p942)', 'types': [{'name': 'Less entry', 'badge': 'Permeability', 'hemodynamics': 'Ampicillin', 'summary': 'The membrane lets less drug in.'}, {'name': 'Enzyme', 'badge': 'Beta-lactamase', 'hemodynamics': 'Penicillins', 'summary': 'The drug is destroyed.'}, {'name': 'Changed receptor', 'badge': 'Ribosome', 'hemodynamics': 'Erythromycin', 'summary': 'The drug no longer fits.'}, {'name': 'New pathway', 'badge': 'Bypass', 'hemodynamics': 'Sulfonamide', 'summary': 'The blocked step is not needed.'}, {'name': 'Pumped out', 'badge': 'Efflux', 'hemodynamics': 'Fluoroquinolone', 'summary': 'The drug is expelled from the cell.'}]},
    'om_m37_penicillins': {'title': 'Classification of Penicillins (TOM p943)', 'types': [{'name': 'Natural', 'badge': 'Injection', 'hemodynamics': 'G | Procaine | Benzathine', 'summary': 'Narrow spectrum.'}, {'name': 'Acid resistant', 'badge': 'Oral', 'hemodynamics': 'Penicillin V', 'summary': 'Phenethicillin is the other one.'}, {'name': 'Penicillinase resistant', 'badge': 'Staphylococcus', 'hemodynamics': 'Cloxacillin | Methicillin', 'summary': 'Flucloxacillin is acid resistant as well.'}, {'name': 'Gram-positive and negative', 'badge': 'Dental choice', 'hemodynamics': 'Ampicillin | Amoxicillin', 'summary': 'Amoxicillin gives twice the blood level.'}, {'name': 'Extended', 'badge': 'Pseudomonas', 'hemodynamics': 'Ticarcillin | Piperacillin', 'summary': 'Not absorbed orally.'}]},
    'om_m37_cephalosporins': {'title': 'Generations of Cephalosporins (TOM p945)', 'types': [{'name': 'First', 'badge': 'Gram-positive', 'hemodynamics': 'Cephalexin | Cefazolin', 'summary': 'Minor gram-positive infection.'}, {'name': 'Second', 'badge': 'Gram-negative', 'hemodynamics': 'Beta-lactamase producers', 'summary': 'Less on wound pathogens.'}, {'name': 'Third', 'badge': 'Gram-negative bacilli', 'hemodynamics': 'Ceftriaxone', 'summary': 'Once a day.'}, {'name': 'Fourth', 'badge': 'CNS', 'hemodynamics': 'Cefepime', 'summary': '2 g IV twice daily.'}, {'name': 'Fifth', 'badge': 'Severe infection', 'hemodynamics': 'Ceftobiprole', 'summary': '500 mg IV every 8 hours.'}]},
})
SPOTTERS.extend([
    {'id': 'spot_m37_stain', 'title': 'Banded Brown Teeth', 'clue': 'A child has discolored teeth with hypoplastic enamel after repeated courses of an antibiotic.', 'diagnosis': 'Tetracycline effect.', 'viva_pearl': 'Avoid in pregnancy and below 8 years (TOM p947).'},
    {'id': 'spot_m37_aac', 'title': 'Watery Stools After Clindamycin', 'clue': 'Cramps, fever and profuse watery diarrhea during antibiotic therapy.', 'diagnosis': 'Antibiotic associated colitis, Clostridium difficile.', 'viva_pearl': 'Stop the drug, give vancomycin (TOM p943).'},
    {'id': 'spot_m37_etoh', 'title': 'Flushed After a Drink', 'clue': 'A patient on treatment for ANUG drinks alcohol and has flushing, vomiting and headache.', 'diagnosis': 'Antabuse-like reaction to metronidazole.', 'viva_pearl': 'Acetaldehyde piles up; avoid alcohol until a day after (TOM p946).'},
    {'id': 'spot_m37_curd', 'title': 'White Curd During Amoxicillin', 'clue': 'White wipeable plaques appear in the mouth in the second week of penicillin.', 'diagnosis': 'Superinfection with candida.', 'viva_pearl': 'Normal flora was the defense (TOM p943).'},
])
PAIRS.extend([
    {'id': 'comp_m37_cs', 'title': 'Bactericidal versus Bacteriostatic (TOM p939)', 'table': [['Bactericidal', 'Penicillin, cephalosporin'], ['Bacteriostatic', 'Tetracycline, erythromycin']]},
    {'id': 'comp_m37_cg', 'title': 'Cellulitis versus Abscess Flora (TOM p940)', 'table': [['Cellulitis', 'Streptococcus'], ['Abscess', 'Anaerobes']]},
    {'id': 'comp_m37_mc', 'title': 'Metronidazole versus Ciprofloxacin (TOM p945-946)', 'table': [['Metronidazole', 'Anaerobes only'], ['Ciprofloxacin', 'Gram-negatives, Pseudomonas; few anaerobes']]},
    {'id': 'comp_m37_pc', 'title': 'Penicillin versus Cephalosporin Nucleus (TOM p943-944)', 'table': [['Penicillin', '6-APA'], ['Cephalosporin', '7-ACA']]},
])
# ---- END TOM Chapter 37


# ---- BEGIN TOM Chapter 38
PRESETS.update({
    'om_m38_classification': {'title': 'Analgesic Groups (TOM p950-951, p954)', 'types': [{'name': 'Non-selective COX', 'badge': 'Conventional', 'hemodynamics': 'Aspirin | Ibuprofen | Diclofenac', 'summary': 'Block both COX-1 and COX-2.'}, {'name': 'Preferential COX-2', 'badge': 'Middle', 'hemodynamics': 'Nimesulide | Meloxicam', 'summary': 'Greater affinity for COX-2.'}, {'name': 'Selective COX-2', 'badge': 'Stomach spared', 'hemodynamics': 'Celecoxib | Etoricoxib', 'summary': 'Little effect on gastric mucosa.'}, {'name': 'Poor anti-inflammatory', 'badge': 'Pain and fever', 'hemodynamics': 'Paracetamol | Nefopam', 'summary': 'Works on COX in the brain.'}, {'name': 'Opioid', 'badge': 'Central', 'hemodynamics': 'Morphine | Codeine', 'summary': 'Severe pain; depresses respiration.'}]},
    'om_m38_prescribing': {'title': 'WHO Three-Step Ladder (TOM p955)', 'types': [{'name': 'Step 1', 'badge': 'Mild', 'hemodynamics': 'NSAID | Paracetamol', 'summary': 'Start here.'}, {'name': 'Step 2', 'badge': 'Moderate', 'hemodynamics': 'Codeine | Oxycodone', 'summary': 'Weak opioid with a non-opioid.'}, {'name': 'Step 3', 'badge': 'Severe', 'hemodynamics': 'Morphine | Methadone', 'summary': 'Long-acting opioid, by the clock.'}]},
})
SPOTTERS.extend([
    {'id': 'spot_m38_ring', 'title': 'Ringing Ears', 'clue': 'A patient on large doses for joint pain has tinnitus, headache and giddiness.', 'diagnosis': 'Salicylism.', 'viva_pearl': 'Seen at 3 to 5 g a day (TOM p952).'},
    {'id': 'spot_m38_reye', 'title': 'Vomiting After Chickenpox', 'clue': 'A 7-year-old given a fever tablet during chickenpox becomes lethargic and delirious.', 'diagnosis': "Reye's syndrome from aspirin.", 'viva_pearl': 'Not below 12 years with influenza or chickenpox (TOM p952).'},
    {'id': 'spot_m38_pin', 'title': 'Pinpoint Pupils', 'clue': 'A drowsy patient breathes slowly and the pupils are tiny.', 'diagnosis': 'Opioid overdose.', 'viva_pearl': 'Miosis is the sign to look for (TOM p955).'},
    {'id': 'spot_m38_liver', 'title': 'Quiet Day, Then Jaundice', 'clue': 'A handful of fever tablets, vomiting, then liver failure after half a day.', 'diagnosis': 'Paracetamol poisoning.', 'viva_pearl': 'Centrilobular necrosis after 12 to 18 hours (TOM p954).'},
])
PAIRS.extend([
    {'id': 'comp_m38_c12', 'title': 'COX-1 versus COX-2 (TOM p951)', 'table': [['COX-1', 'Always present, protects the stomach'], ['COX-2', 'Induced by inflammation']]},
    {'id': 'comp_m38_ap', 'title': 'Aspirin versus Paracetamol (TOM p952, p954)', 'table': [['Aspirin', 'Anti-inflammatory; ulcer and bleeding'], ['Paracetamol', 'No anti-inflammatory action; liver']]},
    {'id': 'comp_m38_ac', 'title': 'A Delta versus C Fibers (TOM p950)', 'table': [['A delta', 'Fast, acute'], ['C', 'Slow, chronic']]},
])
# ---- END TOM Chapter 38


# ---- BEGIN TOM Chapter 39
PRESETS.update({
    'om_m39_lists': {'title': 'Globally Banned Drugs in India (TOM p960)', 'types': [{'name': 'Analgin', 'badge': 'Marrow', 'hemodynamics': 'Painkiller', 'summary': 'Bone marrow depression.'}, {'name': 'Nimesulide', 'badge': 'Liver', 'hemodynamics': 'Pain | Fever', 'summary': 'Liver damage.'}, {'name': 'Phenylpropanolamine', 'badge': 'Brain', 'hemodynamics': 'Cold remedy brands', 'summary': 'Brain hemorrhage.'}, {'name': 'Droperidol', 'badge': 'Heart', 'hemodynamics': 'Droperol', 'summary': 'Irregular heart beat.'}, {'name': 'Placenta extract', 'badge': 'Infection', 'hemodynamics': 'Vitiligo', 'summary': 'Infection from the placenta.'}]},
})
SPOTTERS.extend([
    {'id': 'spot_m39_marrow', 'title': 'Falling Blood Count', 'clue': 'A patient taking a painkiller sold as Novalgin has marrow depression.', 'diagnosis': 'Analgin toxicity.', 'viva_pearl': 'Globally banned for this reason (TOM p960).'},
])
PAIRS.extend([
    {'id': 'comp_m39_an', 'title': 'Analgin versus Nimesulide (TOM p960)', 'table': [['Analgin', 'Bone marrow depression'], ['Nimesulide', 'Liver damage']]},
])
# ---- END TOM Chapter 39


# ---- BEGIN TOM Chapter 40
PRESETS.update({
    'om_m40_principles': {'title': 'Uses of Anticancer Drugs (TOM p962, p966)', 'types': [{'name': 'Curative', 'badge': 'Remission', 'hemodynamics': 'Leukemia | Wilms | Burkitt', 'summary': 'Prolonged remission is now possible.'}, {'name': 'Palliative', 'badge': 'Comfort', 'hemodynamics': 'Breast | Prostate', 'summary': 'Shrinks tumor and relieves symptoms.'}, {'name': 'Adjuvant', 'badge': 'After', 'hemodynamics': 'Surgery | Radiotherapy', 'summary': 'Mops up residual cells.'}, {'name': 'Neoadjuvant', 'badge': 'Before', 'hemodynamics': 'Reduces bulk', 'summary': 'Permits more radical local therapy.'}]},
    'om_m40_alkylating': {'title': 'Alkylating Agents (TOM p962-963)', 'types': [{'name': 'Alkyl sulfonate', 'badge': 'Myeloid', 'hemodynamics': 'Busulfan', 'summary': 'Chronic myeloid leukemia.'}, {'name': 'Nitrogen mustard', 'badge': 'Crosslink', 'hemodynamics': 'Cyclophosphamide | Melphalan', 'summary': 'Two chloroethyl arms.'}, {'name': 'Nitrosourea', 'badge': 'Brain', 'hemodynamics': 'BCNU | CCNU', 'summary': 'Lipid soluble.'}, {'name': 'Triazine', 'badge': 'Melanoma', 'hemodynamics': 'Dacarbazine', 'summary': 'Blocks RNA and protein.'}, {'name': 'Platinum', 'badge': 'Head and neck', 'hemodynamics': 'Cisplatin | Carboplatin', 'summary': 'Crosslinks guanine.'}]},
    'om_m40_treatment_toxicity': {'title': 'Drug and the Organ It Harms (TOM p966)', 'types': [{'name': 'Heart', 'badge': 'Arrhythmia', 'hemodynamics': 'Daunorubicin', 'summary': 'Cardiomyopathy too.'}, {'name': 'Lung', 'badge': 'Fibrosis', 'hemodynamics': 'Bleomycin | Busulfan', 'summary': 'Also methotrexate, cyclophosphamide.'}, {'name': 'Kidney', 'badge': 'Low magnesium', 'hemodynamics': 'Cisplatin', 'summary': 'High-dose methotrexate too.'}, {'name': 'Nerve', 'badge': 'Neuropathy', 'hemodynamics': 'Vincristine', 'summary': 'Reflexes go first.'}, {'name': 'Marrow', 'badge': 'Day 10 to 14', 'hemodynamics': 'Most drugs', 'summary': 'Mitomycin at 4 to 5 weeks.'}]},
})
SPOTTERS.extend([
    {'id': 'spot_m40_mtx', 'title': 'Ulcers on Treatment', 'clue': 'A patient treated for leukemia with a folate antagonist has diarrhea and painful mouth ulcers.', 'diagnosis': 'Methotrexate toxicity.', 'viva_pearl': 'Reversed by folic acid in the book (TOM p963).'},
    {'id': 'spot_m40_vcr', 'title': 'Tingling Fingers', 'clue': 'During treatment of childhood leukemia the tendon reflexes disappear and fingers tingle.', 'diagnosis': 'Vincristine neuropathy.', 'viva_pearl': 'Reduce the dose (TOM p966).'},
    {'id': 'spot_m40_bleo', 'title': 'Breathless and Pigmented', 'clue': 'Dark streaks of the skin and lung infiltrates after an antibiotic for head and neck cancer.', 'diagnosis': 'Bleomycin toxicity.', 'viva_pearl': 'It may go on to fibrosis (TOM p964, p966).'},
    {'id': 'spot_m40_cis', 'title': 'Ringing Ears, Low Magnesium', 'clue': 'Severe vomiting, then deafness and failing kidneys during treatment of a head and neck tumor.', 'diagnosis': 'Cisplatin toxicity.', 'viva_pearl': 'Carboplatin spares the kidney but lowers platelets (TOM p965).'},
])
PAIRS.extend([
    {'id': 'comp_m40_vt', 'title': 'Vinca versus Taxane (TOM p964)', 'table': [['Vinca', 'Tubulin does not assemble'], ['Taxane', 'Microtubules do not break down']]},
    {'id': 'comp_m40_cc', 'title': 'Cisplatin versus Carboplatin (TOM p965)', 'table': [['Cisplatin', 'Kidney and ear'], ['Carboplatin', 'Platelets']]},
    {'id': 'comp_m40_na', 'title': 'Neoadjuvant versus Adjuvant (TOM p962, p966)', 'table': [['Neoadjuvant', 'Before the main treatment'], ['Adjuvant', 'After the main treatment']]},
])
# ---- END TOM Chapter 40


# ---- BEGIN TOM Chapter 41
PRESETS.update({
    'om_m41_principles': {'title': 'Block One Step (TOM p968-969)', 'types': [{'name': 'Entry', 'badge': 'HIV', 'hemodynamics': 'Enfuvirtide | Maraviroc', 'summary': 'Fusion protein and co-receptor.'}, {'name': 'Uncoating', 'badge': 'Influenza', 'hemodynamics': 'Amantadine | Rimantadine', 'summary': 'Virus cannot open its shell.'}, {'name': 'Polymerase', 'badge': 'Herpes, HBV', 'hemodynamics': 'Acyclovir | Lamivudine', 'summary': 'Nucleic acid is not copied.'}, {'name': 'Protease', 'badge': 'HIV', 'hemodynamics': 'Ritonavir | Atazanavir', 'summary': 'Virions do not mature.'}, {'name': 'Release', 'badge': 'Influenza', 'hemodynamics': 'Oseltamivir | Zanamivir', 'summary': 'Neuraminidase is blocked.'}]},
    'om_m41_acyclovir': {'title': 'Acyclovir by Use (TOM p969)', 'types': [{'name': 'Primary HSV', 'badge': 'Five times a day', 'hemodynamics': '200 mg', 'summary': 'Child 15 mg/kg.'}, {'name': 'Herpes labialis', 'badge': '5 days', 'hemodynamics': '400 mg four times a day', 'summary': 'Topical 5 percent also.'}, {'name': 'Zoster', 'badge': '7 to 14 days', 'hemodynamics': '800 mg every 4 hours', 'summary': 'Highest oral dose.'}, {'name': 'Prophylaxis', 'badge': 'HSV', 'hemodynamics': '200 mg x 3 | 400 mg x 2', 'summary': 'Prevents recurrence.'}]},
    'om_m41_art_principles': {'title': 'Classes of Anti-HIV Drug (TOM p969, p971)', 'types': [{'name': 'NRTI', 'badge': 'Chain ends', 'hemodynamics': 'Zidovudine | Lamivudine', 'summary': 'False nucleoside.'}, {'name': 'NNRTI', 'badge': 'Allosteric', 'hemodynamics': 'Efavirenz | Nevirapine', 'summary': 'No phosphorylation.'}, {'name': 'PI', 'badge': 'Maturation', 'hemodynamics': 'Ritonavir | Nelfinavir', 'summary': 'Protease blocked.'}, {'name': 'Entry', 'badge': 'gp41, CCR5', 'hemodynamics': 'Enfuvirtide | Maraviroc', 'summary': 'Virus stays outside.'}, {'name': 'Integrase', 'badge': 'Viral DNA', 'hemodynamics': 'Raltegravir | Elvitegravir', 'summary': 'Not joined to host DNA.'}]},
})
SPOTTERS.extend([
    {'id': 'spot_m41_zosk', 'title': 'Failing Kidneys on Treatment', 'clue': 'A dehydrated patient on an intravenous antiviral for severe herpes passes little urine.', 'diagnosis': 'Acyclovir nephrotoxicity.', 'viva_pearl': 'Hydration prevents it (TOM p969).'},
    {'id': 'spot_m41_azt', 'title': 'Pale Patient on Therapy', 'clue': 'An HIV patient on combination treatment becomes pale, with low neutrophils and platelets.', 'diagnosis': 'Zidovudine marrow suppression.', 'viva_pearl': 'Paracetamol adds to the toxicity (TOM p972).'},
    {'id': 'spot_m41_aba', 'title': 'Fever and Rash in the First Weeks', 'clue': 'Fever, rash and gut upset soon after starting a guanosine analog; HLA B-5701 positive.', 'diagnosis': 'Abacavir hypersensitivity.', 'viva_pearl': 'Stop and never restart (TOM p972).'},
    {'id': 'spot_m41_needle', 'title': 'Pricked by a Used Needle', 'clue': 'A dentist is pricked during treatment of an HIV positive patient two hours ago.', 'diagnosis': 'Post-exposure prophylaxis is indicated.', 'viva_pearl': 'AZT with 3TC within 48 hours, for 4 weeks (TOM p972).'},
])
PAIRS.extend([
    {'id': 'comp_m41_vf', 'title': 'Two Prodrugs (TOM p970)', 'table': [['Valacyclovir', 'Becomes acyclovir'], ['Famciclovir', 'Becomes penciclovir']]},
    {'id': 'comp_m41_gf', 'title': 'Ganciclovir versus Foscarnet (TOM p970)', 'table': [['Ganciclovir', 'CMV; marrow'], ['Foscarnet', 'Resistant HSV; kidney']]},
    {'id': 'comp_m41_nn', 'title': 'NRTI versus NNRTI (TOM p971-972)', 'table': [['NRTI', 'Competes at the active site'], ['NNRTI', 'Binds an allosteric site']]},
])
# ---- END TOM Chapter 41


# ---- BEGIN TOM Chapter 42
PRESETS.update({
    'om_m42_regulation': {'title': 'Glucocorticoids by Duration (TOM p976)', 'types': [{'name': 'Short', 'badge': '8-12 h', 'hemodynamics': 'Hydrocortisone | Cortisone', 'summary': 'Potency 1 and 0.8.'}, {'name': 'Intermediate', 'badge': '12-36 h', 'hemodynamics': 'Prednisolone | Triamcinolone', 'summary': 'Prednisolone 4 times.'}, {'name': 'Long', 'badge': '36-72 h', 'hemodynamics': 'Dexamethasone | Betamethasone', 'summary': 'Dexamethasone 25 times, no salt effect.'}, {'name': 'Mineralocorticoid', 'badge': 'Salt', 'hemodynamics': 'Fludrocortisone', 'summary': '125 times hydrocortisone.'}]},
    'om_m42_long_topical': {'title': 'Steroid for the Mucosa (TOM p978-981)', 'types': [{'name': 'Triamcinolone paste', 'badge': '0.1 percent', 'hemodynamics': '2 to 3 times a day', 'summary': 'Lichen planus, aphthae.'}, {'name': 'Triamcinolone injection', 'badge': '10-20 mg/mL', 'hemodynamics': '0.5 to 1 mL', 'summary': 'OSMF, resistant lesions.'}, {'name': 'Hydrocortisone', 'badge': '1 percent', 'hemodynamics': 'Twice a day', 'summary': 'In Orabase.'}, {'name': 'Betamethasone', 'badge': '0.12 percent', 'hemodynamics': '3 to 4 times a day', 'summary': 'Betnovate.'}, {'name': 'Clobetasol', 'badge': '0.05 percent', 'hemodynamics': '2 to 4 times a day', 'summary': 'Skin lesions.'}]},
    'om_m42_dental': {'title': 'Cover by Stress (TOM p981)', 'types': [{'name': 'Minor', 'badge': 'No change', 'hemodynamics': 'Scaling | Restoration', 'summary': 'Keep stress low.'}, {'name': 'Moderate', 'badge': 'Double', 'hemodynamics': 'Impaction | Drainage', 'summary': '8 hours before, then taper.'}, {'name': 'Major', 'badge': 'Injection', 'hemodynamics': 'General anesthesia', 'summary': '100 mg IM, then 300 mg IV.'}]},
})
SPOTTERS.extend([
    {'id': 'spot_m42_cush', 'title': 'Round Face, Thin Limbs', 'clue': 'A patient on tablets for pemphigus for months has a round face, a hump on the neck and thin arms.', 'diagnosis': 'Iatrogenic Cushing syndrome.', 'viva_pearl': 'Do not stop the drug suddenly (TOM p978, p980).'},
    {'id': 'spot_m42_crisis', 'title': 'Collapse During Extraction', 'clue': 'A patient who took prednisolone for a year collapses with low blood pressure and vomiting.', 'diagnosis': 'Acute adrenal insufficiency.', 'viva_pearl': 'Hydrocortisone and hospital (TOM p981, p995).'},
    {'id': 'spot_m42_herp', 'title': 'Ulcers That Spread', 'clue': 'Clustered lip ulcers become larger after a week of steroid cream.', 'diagnosis': 'Herpes simplex worsened by steroid.', 'viva_pearl': 'Viral infection is a contraindication (TOM p980-981).'},
    {'id': 'spot_m42_eye', 'title': 'Cloudy Vision', 'clue': 'Long steroid therapy, now haloes round lights and a cloudy lens.', 'diagnosis': 'Subcapsular cataract and glaucoma.', 'viva_pearl': 'Common ocular effects (TOM p980).'},
])
PAIRS.extend([
    {'id': 'comp_m42_gm', 'title': 'Glucocorticoid versus Mineralocorticoid (TOM p975-976)', 'table': [['Glucocorticoid', 'Sugar and inflammation'], ['Mineralocorticoid', 'Salt and water']]},
    {'id': 'comp_m42_ac', 'title': 'Addison versus Cushing (TOM p976)', 'table': [['Addison', 'Too little steroid'], ['Cushing', 'Too much steroid']]},
    {'id': 'comp_m42_hd', 'title': 'Hydrocortisone versus Dexamethasone (TOM p976)', 'table': [['Hydrocortisone', 'Short, potency 1'], ['Dexamethasone', 'Long, potency 25']]},
])
# ---- END TOM Chapter 42


# ---- BEGIN TOM Chapter 43
PRESETS.update({
    'om_m43_overview': {'title': 'Immunosuppressant Groups (TOM p984)', 'types': [{'name': 'Calcineurin inhibitor', 'badge': 'T cell signal', 'hemodynamics': 'Cyclosporine | Tacrolimus', 'summary': 'No interleukin-2.'}, {'name': 'Glucocorticoid', 'badge': 'Broad', 'hemodynamics': 'Prednisolone', 'summary': 'MHC and T cells.'}, {'name': 'Cytotoxic', 'badge': 'Cell division', 'hemodynamics': 'Azathioprine | Methotrexate | Mycophenolate', 'summary': 'Watch the blood count.'}, {'name': 'Antibody', 'badge': 'Targeted', 'hemodynamics': 'Muromonab | Basiliximab', 'summary': 'T cells or CD25.'}]},
    'om_m43_stimulants': {'title': 'Immunostimulants by Effect (TOM p984)', 'types': [{'name': 'Humoral', 'badge': 'Antibody', 'hemodynamics': 'BCG | Amantadine', 'summary': 'More antibody.'}, {'name': 'Macrophage', 'badge': 'Phagocytosis', 'hemodynamics': 'Interferon | Interleukin-2', 'summary': 'Recombinant cytokines.'}, {'name': 'Cell mediated', 'badge': 'T cells', 'hemodynamics': 'Levamisole | Thalidomide', 'summary': 'Used in aphthae and lichen planus.'}]},
})
SPOTTERS.extend([
    {'id': 'spot_m43_gum', 'title': 'Swollen Gums After a Transplant', 'clue': 'Kidney transplant patient with overgrown gums, more facial hair and raised blood pressure.', 'diagnosis': 'Cyclosporine effect.', 'viva_pearl': 'The kidney is also at risk (TOM p983).'},
    {'id': 'spot_m43_thal', 'title': 'Numb Fingers, Healed Ulcers', 'clue': 'Major aphthae have healed on a bedtime tablet, but fingers and toes are now numb.', 'diagnosis': 'Thalidomide neuropathy.', 'viva_pearl': 'Also teratogenic and thrombogenic (TOM p986).'},
    {'id': 'spot_m43_leva', 'title': 'Sore Throat, No Neutrophils', 'clue': 'Patient on an anthelmintic for recurrent aphthae develops fever and new mouth sores.', 'diagnosis': 'Levamisole agranulocytosis.', 'viva_pearl': 'Stop and check the count (effect TOM p986).'},
    {'id': 'spot_m43_aza', 'title': 'Falling Blood Count', 'clue': 'Steroid-sparing tablet for pemphigus vulgaris; white cells and platelets fall.', 'diagnosis': 'Azathioprine myelosuppression.', 'viva_pearl': 'Active form is 6-mercaptopurine (TOM p985).'},
])
PAIRS.extend([
    {'id': 'comp_m43_ct', 'title': 'Cyclosporine versus Tacrolimus (TOM p983, p985)', 'table': [['Cyclosporine', 'Gum and hair overgrowth'], ['Tacrolimus', '100 times more potent']]},
    {'id': 'comp_m43_tl', 'title': 'Thalidomide versus Levamisole (TOM p986)', 'table': [['Thalidomide', 'TNF-alpha down'], ['Levamisole', 'T cells up']]},
    {'id': 'comp_m43_am', 'title': 'Azathioprine versus Mycophenolate (TOM p985)', 'table': [['Azathioprine', 'Becomes 6-mercaptopurine'], ['Mycophenolate', 'Becomes mycophenolic acid']]},
])
# ---- END TOM Chapter 43


# ---- BEGIN TOM Chapter 44
PRESETS.update({
    'om_m44_teratogenicity': {'title': 'Three Trimesters (TOM p988-989)', 'types': [{'name': 'First', 'badge': 'Danger', 'hemodynamics': 'Week 3-8 organs form', 'summary': 'No X-rays, no elective work.'}, {'name': 'Second', 'badge': 'Best', 'hemodynamics': 'Dental work | Prophylaxis', 'summary': 'Comfortable for mother.'}, {'name': 'Third', 'badge': 'Care', 'hemodynamics': 'Supine hypotension | Labor', 'summary': 'Sit upright, short visits.'}]},
    'om_m44_fda': {'title': 'FDA Categories (TOM p989)', 'types': [{'name': 'A', 'badge': 'Safest', 'hemodynamics': 'Vitamins | Folic acid', 'summary': 'Human studies show no risk.'}, {'name': 'B', 'badge': 'Usual', 'hemodynamics': 'Penicillin | Paracetamol', 'summary': 'No proven human risk.'}, {'name': 'C', 'badge': 'Caution', 'hemodynamics': 'Gentamicin | Antifungals', 'summary': 'Harm in animals.'}, {'name': 'D', 'badge': 'Risk', 'hemodynamics': 'Tetracycline | Streptomycin', 'summary': 'Only if benefit outweighs.'}, {'name': 'X', 'badge': 'Never', 'hemodynamics': 'Contraindicated', 'summary': 'Proven defects.'}]},
    'om_m44_recommended': {'title': 'Choose in Pregnancy (TOM p990)', 'types': [{'name': 'Anesthetic', 'badge': 'Yes', 'hemodynamics': 'Lidocaine', 'summary': 'Not bupivacaine.'}, {'name': 'Analgesic', 'badge': 'Yes', 'hemodynamics': 'Paracetamol', 'summary': 'Not aspirin.'}, {'name': 'Antibiotic', 'badge': 'Yes', 'hemodynamics': 'Penicillin', 'summary': 'Not tetracycline.'}, {'name': 'Antifungal', 'badge': 'Yes', 'hemodynamics': 'Nystatin', 'summary': 'Not ketoconazole.'}, {'name': 'Sedative', 'badge': 'Later', 'hemodynamics': 'Nitrous oxide', 'summary': 'No benzodiazepine.'}]},
})
SPOTTERS.extend([
    {'id': 'spot_m44_svc', 'title': 'Faint in the Dental Chair', 'clue': 'Eighth month of pregnancy, lying flat for 30 minutes, now pale, sweating, low blood pressure.', 'diagnosis': 'Supine hypotension.', 'viva_pearl': 'Turn to the left side and give oxygen (TOM p988-989).'},
    {'id': 'spot_m44_tet', 'title': "Brown Bands on a Child's Teeth", 'clue': "The child's teeth are discolored; the mother took an antibiotic in pregnancy.", 'diagnosis': 'Tetracycline staining.', 'viva_pearl': 'Bone growth is retarded too (TOM p989).'},
    {'id': 'spot_m44_pho', 'title': 'Hands Joined to the Shoulders', 'clue': 'Newborn with very short limbs after a drug taken by the mother.', 'diagnosis': 'Phocomelia from thalidomide.', 'viva_pearl': 'A classical teratogen (TOM p989).'},
    {'id': 'spot_m44_flop', 'title': 'Limp Newborn', 'clue': 'Newborn with poor tone; mother was on a sedative.', 'diagnosis': 'Floppy infant syndrome from benzodiazepine.', 'viva_pearl': 'Avoid the group in pregnancy and lactation (TOM p989-990).'},
])
PAIRS.extend([
    {'id': 'comp_m44_dx', 'title': 'Category D versus X (TOM p989)', 'table': [['D', 'Benefit may outweigh risk'], ['X', 'Contraindicated']]},
    {'id': 'comp_m44_lb', 'title': 'Lidocaine versus Bupivacaine (TOM p990)', 'table': [['Lidocaine', 'First choice'], ['Bupivacaine', 'Not used']]},
    {'id': 'comp_m44_pa', 'title': 'Paracetamol versus Aspirin (TOM p990)', 'table': [['Paracetamol', 'Any trimester'], ['Aspirin', 'Avoid in all']]},
])
# ---- END TOM Chapter 44


# ---- BEGIN TOM Chapter 45
PRESETS.update({
    'om_m45_principles_kit': {'title': 'Which Drug for Which Emergency (TOM p993-999)', 'types': [{'name': 'Anaphylaxis', 'badge': 'Adrenaline', 'hemodynamics': '1:1000 IM', 'summary': 'Then antihistamine and steroid.'}, {'name': 'Angina', 'badge': 'Nitroglycerin', 'hemodynamics': '0.4 mg spray', 'summary': 'Sit up, oxygen.'}, {'name': 'Infarction', 'badge': 'Aspirin', 'hemodynamics': '162 mg or more', 'summary': 'With pain relief.'}, {'name': 'Asthma', 'badge': 'Salbutamol', 'hemodynamics': 'Inhaled', 'summary': 'Adrenaline if severe.'}, {'name': 'Hypoglycemia', 'badge': 'Glucose', 'hemodynamics': 'Glucagon 1 mg IM', 'summary': 'By mouth only if awake.'}, {'name': 'Seizure', 'badge': 'Midazolam | Diazepam', 'hemodynamics': '5-10 mg', 'summary': 'Watch the breathing.'}]},
    'om_m45_oxygen_adrenaline': {'title': 'Adrenaline 1:1000 by Age (TOM p993)', 'types': [{'name': '2 years', 'badge': '0.2 mL', 'hemodynamics': '200 mcg', 'summary': 'Intramuscular.'}, {'name': '3-4 years', 'badge': '0.3 mL', 'hemodynamics': '300 mcg', 'summary': 'Intramuscular.'}, {'name': '5 years', 'badge': '0.4 mL', 'hemodynamics': '400 mcg', 'summary': 'Intramuscular.'}, {'name': '6-12 years', 'badge': '0.5 mL', 'hemodynamics': '500 mcg', 'summary': 'Intramuscular.'}, {'name': 'Adult', 'badge': '0.5-1.0 mL', 'hemodynamics': '500-1000 mcg', 'summary': 'Intramuscular.'}]},
    'om_m45_acls_antidotes': {'title': 'Antidotes (TOM p996-997)', 'types': [{'name': 'Opioid', 'badge': 'Slow breathing', 'hemodynamics': 'Naloxone', 'summary': '2 minutes, lasts 30.'}, {'name': 'Benzodiazepine', 'badge': 'Deep sedation', 'hemodynamics': 'Flumazenil', 'summary': 'Not after oral use.'}, {'name': 'Emergence delirium', 'badge': 'No contact', 'hemodynamics': 'Physostigmine', 'summary': 'Atropine at hand.'}, {'name': 'Vasospasm', 'badge': 'Pale limb', 'hemodynamics': 'Procaine', 'summary': 'Test for allergy.'}]},
})
SPOTTERS.extend([
    {'id': 'spot_m45_ana', 'title': 'Swollen Lips After Penicillin', 'clue': 'Minutes after an injection: wheeze, swollen lips, falling blood pressure.', 'diagnosis': 'Anaphylactic shock.', 'viva_pearl': 'Adrenaline 0.5 to 1 mL of 1:1000 IM, with oxygen (TOM p993). Current guidelines: 0.5 mL (extra).'},
    {'id': 'spot_m45_mi', 'title': 'Chest Pain Not Relieved', 'clue': 'Chest pain during extraction; two sprays of nitroglycerin have not helped in 10 minutes.', 'diagnosis': 'Suspected myocardial infarction.', 'viva_pearl': 'Aspirin at least 162 mg at once (TOM p994).'},
    {'id': 'spot_m45_hypo', 'title': 'Unconscious Diabetic', 'clue': 'Took insulin, missed breakfast, now cannot be roused; no vein can be found.', 'diagnosis': 'Hypoglycemia.', 'viva_pearl': 'Glucagon 1 mg IM; nothing by mouth (TOM p995).'},
    {'id': 'spot_m45_opi', 'title': 'Pinpoint Pupils, Six Breaths a Minute', 'clue': 'Breathing slows after intravenous opioid sedation.', 'diagnosis': 'Opioid respiratory depression.', 'viva_pearl': 'Naloxone; repeat IM because it lasts 30 minutes (TOM p997).'},
])
PAIRS.extend([
    {'id': 'comp_m45_am', 'title': 'Angina versus Infarction (TOM p994)', 'table': [['Angina', 'Nitrate relieves in 3 minutes'], ['Infarction', 'No relief at 10 minutes']]},
    {'id': 'comp_m45_nf', 'title': 'Naloxone versus Flumazenil (TOM p997)', 'table': [['Naloxone', 'Opioid'], ['Flumazenil', 'Benzodiazepine']]},
    {'id': 'comp_m45_ad', 'title': 'Adrenaline Strengths (TOM p993)', 'table': [['1:1000', 'IM and SC'], ['1:10 000', 'IV only']]},
])
# ---- END TOM Chapter 45


# ---- BEGIN TOM Chapter 46
PRESETS.update({
    'om_m46_overview': {'title': 'Antifungal Classes and Targets (TOM p1000-1003)', 'types': [{'name': 'Polyene', 'badge': 'Pores', 'hemodynamics': 'Nystatin | Amphotericin B', 'summary': 'Binds ergosterol.'}, {'name': 'Azole', 'badge': '14-demethylase', 'hemodynamics': 'Clotrimazole | Fluconazole', 'summary': 'Ergosterol is not made.'}, {'name': 'Allylamine', 'badge': 'Squalene epoxidase', 'hemodynamics': 'Terbinafine', 'summary': 'Skin and nails.'}, {'name': 'Echinocandin', 'badge': 'Cell wall', 'hemodynamics': 'Caspofungin | Micafungin', 'summary': 'Glucan is not made.'}, {'name': 'Pyrimidine', 'badge': 'DNA, RNA', 'hemodynamics': 'Flucytosine', 'summary': 'Combine to avoid resistance.'}]},
    'om_m46_imidazoles': {'title': 'Topical Drugs for Oral Candidiasis (TOM p1001-1002)', 'types': [{'name': 'Nystatin', 'badge': '4 times a day', 'hemodynamics': '1 lakh units', 'summary': 'Hold 2 minutes and swallow.'}, {'name': 'Clotrimazole', 'badge': '5 times a day', 'hemodynamics': '10 mg troche', 'summary': '15 to 20 minutes.'}, {'name': 'Miconazole', 'badge': 'Once a day', 'hemodynamics': '50 mg buccal tablet', 'summary': 'Canine fossa, 7 to 14 days.'}, {'name': 'Ketoconazole', 'badge': 'Cream', 'hemodynamics': '2 percent', 'summary': 'Angular cheilitis.'}]},
    'om_m46_hiv_refractory': {'title': 'Refractory Candidiasis (TOM p1004)', 'types': [{'name': 'Posaconazole', 'badge': 'Oral', 'hemodynamics': '400 mg x 2', 'summary': 'Suspension with food.'}, {'name': 'Fluconazole', 'badge': 'High dose', 'hemodynamics': '800-1600 mg/day', 'summary': 'Oral.'}, {'name': 'Itraconazole', 'badge': 'Solution', 'hemodynamics': '200 mg/day', 'summary': 'Oral.'}, {'name': 'Echinocandin', 'badge': 'IV', 'hemodynamics': 'Caspofungin 50 mg | Micafungin 150 mg', 'summary': 'Anidulafungin 100 mg.'}]},
})
SPOTTERS.extend([
    {'id': 'spot_m46_den', 'title': 'Red Palate Under a Denture', 'clue': 'Red mucosa exactly under an upper denture worn day and night.', 'diagnosis': 'Denture-related candidiasis.', 'viva_pearl': 'Remove the denture; nystatin on tissue and denture (use TOM p1001).'},
    {'id': 'spot_m46_liver', 'title': 'Yellow Eyes on Antifungal', 'clue': 'Jaundice after five weeks of an oral imidazole.', 'diagnosis': 'Ketoconazole hepatotoxicity.', 'viva_pearl': 'Liver tests are needed beyond 30 days (TOM p1002).'},
    {'id': 'spot_m46_chill', 'title': 'Shaking During the Drip', 'clue': 'Fever, chills and rigors while an antifungal is infused for deep mycosis.', 'diagnosis': 'Amphotericin B infusion reaction.', 'viva_pearl': 'Later watch the kidney (TOM p1001).'},
    {'id': 'spot_m46_vis', 'title': 'Blurred Vision', 'clue': 'Patient treated for invasive aspergillosis is troubled by bright light.', 'diagnosis': 'Voriconazole visual effect.', 'viva_pearl': 'First line for invasive aspergillosis (TOM p1002).'},
])
PAIRS.extend([
    {'id': 'comp_m46_na', 'title': 'Nystatin versus Amphotericin B (TOM p1001)', 'table': [['Nystatin', 'Topical only'], ['Amphotericin B', 'Deep infection, kidney risk']]},
    {'id': 'comp_m46_pa', 'title': 'Polyene versus Azole (TOM p1000-1001)', 'table': [['Polyene', 'Punches holes'], ['Azole', 'Stops ergosterol synthesis']]},
    {'id': 'comp_m46_te', 'title': 'Terbinafine versus Echinocandin (TOM p1003)', 'table': [['Terbinafine', 'Skin and nail'], ['Echinocandin', 'IV, cell wall']]},
])
# ---- END TOM Chapter 46


# ---- BEGIN TOM Chapter 47
PRESETS.update({
    'om_m47_dh_theories': {'title': 'Three Theories (TOM p1007-1008)', 'types': [{'name': 'Direct innervation', 'badge': 'Weak', 'hemodynamics': 'Nerve in dentin', 'summary': 'Outer dentin has no proven nerve.'}, {'name': 'Odontoblast receptor', 'badge': 'Weak', 'hemodynamics': 'Cell as receptor', 'summary': 'No synapse.'}, {'name': 'Hydrodynamic', 'badge': 'Accepted', 'hemodynamics': 'Fluid moves | A-delta fibers', 'summary': 'Brannstrom 1964.'}]},
    'om_m47_desens_agents': {'title': 'How Agents Stop the Pain (TOM p1010-1011)', 'types': [{'name': 'Nerve', 'badge': 'Potassium', 'hemodynamics': 'Potassium nitrate', 'summary': 'Blocks axonic action.'}, {'name': 'Crystal', 'badge': 'Salt', 'hemodynamics': 'Fluoride | Oxalate', 'summary': 'Tubule is plugged.'}, {'name': 'Protein', 'badge': 'Coagulate', 'hemodynamics': 'Glutaraldehyde | Formalin', 'summary': 'Protein plug.'}, {'name': 'Seal', 'badge': 'Resin', 'hemodynamics': 'Adhesive | HEMA', 'summary': 'Hybrid layer, tags.'}, {'name': 'Mineral', 'badge': 'Apatite', 'hemodynamics': 'Bioglass | CPP-ACP', 'summary': 'Remineralizes.'}]},
    'om_m47_mouthwashes': {'title': 'Choosing a Mouthwash (TOM p1012-1014)', 'types': [{'name': 'Best antiplaque', 'badge': 'Bisbiguanide', 'hemodynamics': 'Chlorhexidine 0.2 percent', 'summary': 'Stains.'}, {'name': 'ANUG', 'badge': 'Oxygen', 'hemodynamics': 'Hydrogen peroxide', 'summary': 'Kills anaerobes.'}, {'name': 'Aphthous ulcer', 'badge': 'Triclosan', 'hemodynamics': 'With zinc', 'summary': 'Shorter healing.'}, {'name': 'Caries risk', 'badge': 'Fluoride', 'hemodynamics': 'Sodium fluoride', 'summary': 'Dry mouth, orthodontics.'}]},
})
SPOTTERS.extend([
    {'id': 'spot_m47_stain', 'title': 'Brown Teeth After a Rinse', 'clue': 'Brown stain on teeth and tongue after three weeks of a mouthwash; the patient drinks much tea.', 'diagnosis': 'Chlorhexidine staining.', 'viva_pearl': 'Avoid tea, coffee and red wine (TOM p1014).'},
    {'id': 'spot_m47_palat', 'title': 'Smooth Palatal Surfaces', 'clue': 'Upper front teeth eroded on the palatal side, with sensitivity to cold.', 'diagnosis': 'Erosion from reflux or an eating disorder.', 'viva_pearl': 'Refer; occlusal splint (TOM p1010).'},
    {'id': 'spot_m47_cerv', 'title': 'Sharp Pain at the Neck of a Canine', 'clue': 'Recession on the left canine of a vigorous brusher; an air jet causes a brief sharp pain.', 'diagnosis': 'Dentinal hypersensitivity.', 'viva_pearl': 'Correct brushing, then a home agent (TOM p1007-1011).'},
    {'id': 'spot_m47_yea', 'title': 'Probe With a Dial', 'clue': 'Handpiece with an explorer tip whose force is set in grams.', 'diagnosis': 'Yeaple probe.', 'viva_pearl': '10 to 70 g at 90 degrees (TOM p1008).'},
])
PAIRS.extend([
    {'id': 'comp_m47_kn', 'title': 'Potassium versus Fluoride (TOM p1010-1011)', 'table': [['Potassium', 'Quiets the nerve'], ['Fluoride', 'Plugs the tubule']]},
    {'id': 'comp_m47_vs', 'title': 'VRS versus VAS (TOM p1009)', 'table': [['VRS', 'Fixed words'], ['VAS', 'Mark on a line']]},
    {'id': 'comp_m47_gm', 'title': 'Gum Paint versus Mouthwash (TOM p1012-1015)', 'table': [['Gum paint', 'Massaged, astringent'], ['Mouthwash', 'Rinsed, antiseptic']]},
])
# ---- END TOM Chapter 47


# ---- BEGIN TOM Chapter 48
PRESETS.update({
    'om_m48_identification': {'title': 'Reading the Socket (TOM p1019)', 'types': [{'name': 'Clot', 'badge': '1-3 days', 'hemodynamics': 'Bleeding stops', 'summary': 'Tooth lost in life.'}, {'name': 'Fibrous tissue', 'badge': '14 days', 'hemodynamics': 'Rim smooth', 'summary': 'Clot replaced.'}, {'name': 'New bone', 'badge': '5-6 months', 'hemodynamics': 'Outline on X-ray', 'summary': 'Still visible.'}, {'name': 'Remodeled', 'badge': '6-12 months', 'hemodynamics': 'Slight dip', 'summary': 'Outline gone.'}, {'name': 'Clean socket', 'badge': 'After death', 'hemodynamics': 'No clot | Sharp rim', 'summary': 'Postmortem loss.'}]},
    'om_m48_age_young': {'title': 'Methods in the Young (DMR p955-963)', 'types': [{'name': 'Schour, Massler', 'badge': 'Atlas', 'hemodynamics': 'Life size chart', 'summary': 'Match and read.'}, {'name': 'Moorrees', 'badge': '14 stages', 'hemodynamics': 'Mean and 2 SD', 'summary': 'Emergence at root 3/4.'}, {'name': 'Nolla', 'badge': 'Add stages', 'hemodynamics': '140 for 14 teeth', 'summary': 'Table for boys and girls.'}, {'name': 'Demirjian', 'badge': 'A to H', 'hemodynamics': '7 lower teeth', 'summary': 'Score out of 100.'}]},
    'om_m48_sex_race': {'title': 'How Sure Is the Sex? (DMR p969)', 'types': [{'name': 'Skeleton', 'badge': '98 percent', 'hemodynamics': 'All bones', 'summary': 'Best.'}, {'name': 'Sciatic notch', 'badge': '95 percent', 'hemodynamics': 'Pelvis', 'summary': 'Very good.'}, {'name': 'Skull', 'badge': '90 percent', 'hemodynamics': 'Ridge | Forehead', 'summary': 'Good.'}, {'name': 'Long bones', 'badge': '80 percent', 'hemodynamics': 'Femur | Humerus', 'summary': 'Fair.'}, {'name': 'Lower canine', 'badge': '74.3 percent', 'hemodynamics': 'Width alone', 'summary': 'When bones are missing.'}]},
    'om_m48_bite_marks': {'title': 'Bite Mark Drill (TOM p1023-1024)', 'types': [{'name': 'Photograph', 'badge': '1', 'hemodynamics': 'Right angle | Scale', 'summary': 'At once.'}, {'name': 'Swab', 'badge': '2', 'hemodynamics': 'Saliva', 'summary': 'Deep freeze.'}, {'name': 'Impression', 'badge': '3', 'hemodynamics': 'Silicone', 'summary': 'Then cast.'}, {'name': 'Suspect', 'badge': '4', 'hemodynamics': 'Consent', 'summary': 'Refusal ends it.'}, {'name': 'Overlay', 'badge': '5', 'hemodynamics': 'Transparent sheet', 'summary': 'Compare.'}]},
})
SPOTTERS.extend([
    {'id': 'spot_m48_bow', 'title': 'Two Bows on the Skin', 'clue': 'Two curved lines of bruises face each other with a gap at each end; a scale lies beside them.', 'diagnosis': 'Human bite mark.', 'viva_pearl': 'Photograph, swab, impression (TOM p1023).'},
    {'id': 'spot_m48_sock', 'title': 'Empty Socket Without Clot', 'clue': 'A clean socket with sharp, feathered rim in a skeleton.', 'diagnosis': 'Postmortem tooth loss.', 'viva_pearl': 'A clot means loss in life (TOM p1019).'},
    {'id': 'spot_m48_sinus', 'title': 'Two Matching Sinus Films', 'clue': 'The scalloped outline of the frontal sinus is the same on two skull films.', 'diagnosis': 'Positive identification by frontal sinus.', 'viva_pearl': 'No two are alike (DMR p952).'},
    {'id': 'spot_m48_angle', 'title': 'Rough, Everted Jaw Angle', 'clue': 'Dry mandible with ridged angle turned outward.', 'diagnosis': 'Male mandible.', 'viva_pearl': 'Masseter attachment (DMR p969).'},
    {'id': 'spot_m48_holes', 'title': 'Nine Holes in an Implant', 'clue': 'Hollow threaded fixture with three rows of round holes.', 'diagnosis': 'Bonefit hollow screw fixture.', 'viva_pearl': 'Three levels of three (DMR p975).'},
])
PAIRS.extend([
    {'id': 'comp_m48_ap', 'title': 'Antemortem versus Postmortem Loss (TOM p1019)', 'table': [['Antemortem', 'Clot, later healing'], ['Postmortem', 'Clean, sharp rim']]},
    {'id': 'comp_m48_mf', 'title': 'Male versus Female Skull (DMR p969)', 'table': [['Male', 'Prominent ridge, square orbit'], ['Female', 'Vertical forehead, smooth']]},
    {'id': 'comp_m48_nd', 'title': 'Nolla versus Demirjian (DMR p956-963)', 'table': [['Nolla', 'Upper and lower, sum'], ['Demirjian', 'Seven lower teeth, A to H']]},
])
# ---- END TOM Chapter 48


# ---- BEGIN TOM Chapter 49
PRESETS.update({
    'om_m49_systemic_causes': {'title': 'Name the Smell (TOM p1029)', 'types': [{'name': 'Acetone', 'badge': 'Pancreas', 'hemodynamics': 'Diabetes mellitus', 'summary': 'Ketones.'}, {'name': 'Ammonia', 'badge': 'Kidney', 'hemodynamics': 'Uremia', 'summary': 'Urea.'}, {'name': 'Mousy', 'badge': 'Liver', 'hemodynamics': 'Cirrhosis', 'summary': 'Dead rat smell.'}, {'name': 'Sour', 'badge': 'Stomach', 'hemodynamics': 'Hyperacidity | Ulcer', 'summary': 'Digestive.'}, {'name': 'Fetid', 'badge': 'Gum or lung', 'hemodynamics': 'ANUG | Bronchiectasis', 'summary': 'Rotting.'}, {'name': 'Fruity', 'badge': 'Recovery room', 'hemodynamics': 'After ether', 'summary': 'Transient.'}]},
    'om_m49_oral_causes': {'title': 'Find the Oral Source (TOM p1028)', 'types': [{'name': 'Papilla', 'badge': 'ANUG', 'hemodynamics': 'Rotting hay', 'summary': 'Fusobacteria.'}, {'name': 'Tongue', 'badge': 'Coat', 'hemodynamics': 'Fever | Bland diet', 'summary': 'Clean it.'}, {'name': 'Appliance', 'badge': 'Deposits', 'hemodynamics': 'Pungent', 'summary': 'Clean daily.'}, {'name': 'Dry mucosa', 'badge': 'Mouth breathing', 'hemodynamics': 'Morning', 'summary': 'Mouth screen.'}]},
})
SPOTTERS.extend([
    {'id': 'spot_m49_anug', 'title': 'Grey Papillae and Rotting Hay', 'clue': 'Young adult with painful punched-out papillae and a metallic fetor.', 'diagnosis': 'Acute necrotizing ulcerative gingivitis.', 'viva_pearl': 'The odor is pathognomonic (TOM p1028).'},
    {'id': 'spot_m49_dm', 'title': 'Sweet Acetone on the Breath', 'clue': 'Drowsy patient with multiple abscesses; breath smells of acetone.', 'diagnosis': 'Uncontrolled diabetes mellitus.', 'viva_pearl': 'Ketones (TOM p1028).'},
    {'id': 'spot_m49_mou', 'title': 'Dead Rat Smell', 'clue': 'Jaundiced patient with spider nevi has musty breath.', 'diagnosis': 'Liver cirrhosis.', 'viva_pearl': 'Mousy odor (TOM p1029).'},
    {'id': 'spot_m49_osm', 'title': 'Tube With Side Holes', 'clue': 'The patient breathes in at one end, the examiner smells at the other.', 'diagnosis': 'Osmoscope.', 'viva_pearl': 'Above Po3 is halitosis (TOM p1029).'},
])
PAIRS.extend([
    {'id': 'comp_m49_ft', 'title': 'Fetor ex Ore versus True Halitosis (TOM p1027)', 'table': [['Fetor ex ore', 'From the mouth'], ['True halitosis', 'From the intestine']]},
    {'id': 'comp_m49_au', 'title': 'Acetone versus Ammonia (TOM p1029)', 'table': [['Acetone', 'Diabetes'], ['Ammonia', 'Uremia']]},
])
# ---- END TOM Chapter 49


# ---- BEGIN TOM Chapter 50
PRESETS.update({
    'om_m50_overview': {'title': 'Old Name to New Name (TOM p1031-1038)', 'types': [{'name': 'Cysts', 'badge': 'Renamed', 'hemodynamics': 'Primordial: keratocyst | Traumatic: bone cavity', 'summary': 'Check the lining.'}, {'name': 'Midline cysts', 'badge': 'Discarded', 'hemodynamics': 'Globulomaxillary | Median mandibular', 'summary': 'No trapped epithelium.'}, {'name': 'Cementum', 'badge': 'Three names', 'hemodynamics': 'Dysplasia | Cementoblastoma | Ossifying fibroma', 'summary': 'Three natures.'}, {'name': 'Nerve', 'badge': 'Two names', 'hemodynamics': 'Schwannoma | Granular cell tumor', 'summary': 'S-100.'}, {'name': 'Histiocyte', 'badge': 'One name', 'hemodynamics': 'Langerhans cell histiocytosis', 'summary': 'Three forms.'}]},
    'om_m50_primordial_globulomaxillary': {'title': 'Pear Between Lateral and Canine (TOM p1033-1034)', 'types': [{'name': 'Lateral nonvital', 'badge': 'Radicular', 'hemodynamics': 'Pulp test first', 'summary': 'Treat the tooth.'}, {'name': 'Teeth vital', 'badge': 'Keratocyst or lateral periodontal', 'hemodynamics': 'Aspirate | Biopsy', 'summary': 'Odontogenic.'}, {'name': 'Unerupted canine', 'badge': 'Adenomatoid tumor', 'hemodynamics': 'Pebbles', 'summary': 'Look past the neck.'}, {'name': 'Dry tap', 'badge': 'Bone cavity', 'hemodynamics': 'Empty', 'summary': 'No lining.'}]},
    'om_m50_giant_cell': {'title': 'Multilocular Swelling (TOM p1037)', 'types': [{'name': 'Under 30, molar', 'badge': 'Aneurysmal bone cyst', 'hemodynamics': 'Rapid | Soap bubble', 'summary': 'No bruit.'}, {'name': 'Under 20, front', 'badge': 'Giant cell granuloma', 'hemodynamics': 'Unclear margin', 'summary': 'May regress.'}, {'name': 'Bruit', 'badge': 'Hemangioma', 'hemodynamics': 'Profuse blood', 'summary': 'Do not open.'}, {'name': 'Both sides, child', 'badge': 'Cherubism', 'hemodynamics': 'Bilateral', 'summary': 'Younger.'}]},
})
SPOTTERS.extend([
    {'id': 'spot_m50_pear', 'title': 'Pear Between Two Roots', 'clue': 'Pear-shaped radiolucency between upper lateral incisor and canine, roots diverging, teeth vital.', 'diagnosis': 'So-called globulomaxillary cyst.', 'viva_pearl': 'Today odontogenic or radicular (TOM p1033-1034).'},
    {'id': 'spot_m50_w', 'title': 'Jaw Like a W', 'clue': 'Lower border of the mandible drops on both sides, dense like a cumulus cloud.', 'diagnosis': 'Leontiasis ossea.', 'viva_pearl': "Look for fibrous dysplasia or Paget's disease (TOM p1032)."},
    {'id': 'spot_m50_aot', 'title': 'Pebbles Around a Canine', 'clue': 'Teenage girl; radiolucency around an impacted upper canine beyond its neck, small dots inside.', 'diagnosis': 'Adenomatoid odontogenic tumor.', 'viva_pearl': 'Dentigerous cyst stops at the neck (TOM p1035-1036).'},
    {'id': 'spot_m50_soap', 'title': 'Soap Bubbles in the Molar Region', 'clue': 'Rapid firm swelling in a girl of 17, fine septa, ballooned cortex, no bruit.', 'diagnosis': 'Aneurysmal bone cyst.', 'viva_pearl': 'No aneurysm, no lining (TOM p1037).'},
    {'id': 'spot_m50_sty', 'title': 'Bony Cord From the Skull to the Hyoid', 'clue': 'Neck pain; panoramic film shows a very long styloid.', 'diagnosis': 'Eagle syndrome.', 'viva_pearl': 'Stylohyoid ligament ossified (TOM p1038).'},
])
PAIRS.extend([
    {'id': 'comp_m50_ad', 'title': 'Adenomatoid Tumor versus Dentigerous Cyst (TOM p1035-1036)', 'table': [['Adenomatoid tumor', 'Beyond the neck, pebbles'], ['Dentigerous cyst', 'Crown only']]},
    {'id': 'comp_m50_ah', 'title': 'Aneurysmal Bone Cyst versus Hemangioma (TOM p1037)', 'table': [['Aneurysmal bone cyst', 'No bruit'], ['Hemangioma', 'Bruit']]},
    {'id': 'comp_m50_cc', 'title': 'Cemento-osseous Dysplasia versus Cementoblastoma (TOM p1036)', 'table': [['Dysplasia', 'Disorganized reaction'], ['Cementoblastoma', 'Neoplasm on a molar root']]},
])
# ---- END TOM Chapter 50


# ---- BEGIN TOM Chapter 51
PRESETS.update({
    'om_m51_principles': {'title': 'Read the Family Tree (TOM p1041)', 'types': [{'name': 'Every generation', 'badge': 'Autosomal dominant', 'hemodynamics': 'Half the children', 'summary': 'Both sexes.'}, {'name': 'Siblings only', 'badge': 'Autosomal recessive', 'hemodynamics': '1 to 2 to 1', 'summary': 'Parents look normal.'}, {'name': 'Only males, through mothers', 'badge': 'X-linked recessive', 'hemodynamics': 'Half the sons', 'summary': 'Never father to son.'}, {'name': 'Father to all sons', 'badge': 'Y-linked', 'hemodynamics': 'No daughters', 'summary': 'Holandric.'}]},
    'om_m51_arches': {'title': 'Cleft Palate: What Else? (TOM p1049-1052)', 'types': [{'name': 'Lip pits', 'badge': 'Van der Woude', 'hemodynamics': 'Lower lip', 'summary': 'Check the parents.'}, {'name': 'Lip pits and knee web', 'badge': 'Popliteal pterygium', 'hemodynamics': 'Jaw bands', 'summary': 'Genital defects.'}, {'name': 'Small jaw, tongue back', 'badge': 'Pierre Robin', 'hemodynamics': 'U-shaped cleft', 'summary': 'Watch the airway.'}, {'name': 'Heart defect, long face', 'badge': 'Velocardiofacial', 'hemodynamics': 'Shprintzen', 'summary': 'Speech.'}, {'name': 'Slant eyes, small ears', 'badge': 'Treacher-Collins', 'hemodynamics': 'Fish mouth', 'summary': 'Fistulae.'}]},
    'om_m51_teeth_gingiva': {'title': 'Big Gums in a Syndrome (TOM p1044-1052)', 'types': [{'name': 'Cherubism, epilepsy', 'badge': 'Ramon', 'hemodynamics': 'Hypertrichosis', 'summary': 'Fibromatosis.'}, {'name': 'Hyaline fibromas', 'badge': 'Murray Puretic-Drescher', 'hemodynamics': 'Contractures', 'summary': 'Fibromatosis.'}, {'name': 'Nail, ear, nose', 'badge': 'Zimmerman-Laband', 'hemodynamics': 'Big liver, spleen', 'summary': 'Fibromatosis.'}, {'name': 'Corneal dystrophy', 'badge': 'Rutherford', 'hemodynamics': 'Altered eruption', 'summary': 'Congenital.'}, {'name': 'Pale skin, small eyes', 'badge': 'Cross', 'hemodynamics': 'Athetosis', 'summary': 'Enlargement.'}]},
    'om_m51_immune_mucosa': {'title': 'Oral Ulcers Plus (TOM p1043-1051)', 'types': [{'name': 'Genital ulcer, uveitis', 'badge': 'Behcet', 'hemodynamics': 'Pustules', 'summary': 'Eye care.'}, {'name': 'Urethritis, arthritis', 'badge': 'Reiter', 'hemodynamics': 'Conjunctivitis', 'summary': 'Joints.'}, {'name': 'Cartilage', 'badge': 'Magic', 'hemodynamics': 'Mouth, genital', 'summary': 'Letters.'}, {'name': 'Fever, neutrophils', 'badge': 'Sweet', 'hemodynamics': 'Tender plaques', 'summary': 'Blood count.'}]},
    'om_m51_nerve_pain': {'title': 'Eyelid and Pupil (TOM p1046-1047)', 'types': [{'name': 'Small pupil, dry face', 'badge': 'Horner', 'hemodynamics': 'Ptosis', 'summary': 'Sympathetic.'}, {'name': 'Lid lifts on chewing', 'badge': 'Marcus-Gunn', 'hemodynamics': 'Congenital', 'summary': 'Jaw winking.'}, {'name': 'Eye shuts on opening', 'badge': 'Marin Amat', 'hemodynamics': 'After palsy', 'summary': 'Inverted.'}, {'name': 'Cannot close either', 'badge': 'Mobius', 'hemodynamics': 'No expression', 'summary': 'Congenital.'}]},
})
SPOTTERS.extend([
    {'id': 'spot_m51_tc', 'title': 'Down-Slanting Eyes and Fish Mouth', 'clue': 'Small malar bones, receding chin, malformed ears, blind fistula near the mouth angle.', 'diagnosis': 'Treacher-Collins syndrome.', 'viva_pearl': 'Mandibulofacial dysostosis, dominant (TOM p1051).'},
    {'id': 'spot_m51_gd', 'title': 'Too Many Teeth, Bony Lumps', 'clue': 'Panoramic film with jaw osteomas and several unerupted supernumerary teeth; scalp cysts.', 'diagnosis': "Gardner's syndrome.", 'viva_pearl': 'Polyposis of the large bowel (TOM p1046).'},
    {'id': 'spot_m51_gg', 'title': 'Several Jaw Cysts and a Forked Rib', 'clue': 'Multiple keratocysts, palmar pits, basal cell carcinoma, bifid rib.', 'diagnosis': 'Gorlin-Goltz syndrome.', 'viva_pearl': 'Not the same as Goltz-Gorlin (TOM p1046-1047).'},
    {'id': 'spot_m51_pl', 'title': 'Hard Palms, Loose Teeth', 'clue': 'Child with thick palms and soles and deep pockets.', 'diagnosis': 'Papillon-Lefevre syndrome.', 'viva_pearl': 'Juvenile periodontitis (TOM p1049).'},
    {'id': 'spot_m51_mr', 'title': 'Swollen Lip, Furrowed Tongue', 'clue': 'Lip swelling, facial palsy, scrotal tongue.', 'diagnosis': 'Melkersson Rosenthal syndrome.', 'viva_pearl': "Cheilitis granulomatosa alone is Miescher's (TOM p1048)."},
    {'id': 'spot_m51_cc', 'title': 'Shoulders That Almost Meet', 'clue': 'Open fontanelle, absent clavicles, many impacted teeth.', 'diagnosis': 'Cleidocranial dysplasia.', 'viva_pearl': 'Scheuthauer-Marie-Sainton syndrome (TOM p1051).'},
])
PAIRS.extend([
    {'id': 'comp_m51_ac', 'title': 'Apert versus Crouzon (TOM p1042, p1044)', 'table': [['Apert', 'Fused fingers'], ['Crouzon', 'Parrot beak, exophthalmos']]},
    {'id': 'comp_m51_hh', 'title': 'Hurler versus Hunter (TOM p1047)', 'table': [['Hurler', 'Cloudy cornea'], ['Hunter', 'Clear cornea']]},
    {'id': 'comp_m51_mm', 'title': 'Marcus-Gunn versus Marin Amat (TOM p1047)', 'table': [['Marcus-Gunn', 'Eye opens'], ['Marin Amat', 'Eye closes']]},
    {'id': 'comp_m51_m23', 'title': 'MEN 2 versus MEN 3 (TOM p1048-1049)', 'table': [['MEN 2', 'Parathyroid disease'], ['MEN 3', 'Mucosal neuromas']]},
])
# ---- END TOM Chapter 51


# ---- BEGIN TOM Chapter 52
PRESETS.update({
    'om_m52_classification': {'title': 'Which Group? (TOM p1054)', 'types': [{'name': 'Independent, minor illness', 'badge': 'Well elderly', 'hemodynamics': 'Routine care', 'summary': 'Recall.'}, {'name': 'Support, many drugs', 'badge': 'Frail elderly', 'hemodynamics': 'Short visits', 'summary': 'Drug list.'}, {'name': 'Homebound', 'badge': 'Functionally dependent', 'hemodynamics': 'Portable unit', 'summary': 'Caregiver.'}, {'name': 'Skilled nursing', 'badge': 'Severely disabled', 'hemodynamics': 'Relieve pain, infection', 'summary': 'Team care.'}]},
    'om_m52_medical_heart': {'title': 'Before You Start (TOM p1056)', 'types': [{'name': 'Infarct 3 months ago', 'badge': 'Wait', 'hemodynamics': '6 months', 'summary': 'Emergency care only (extra).'}, {'name': 'Prosthetic valve', 'badge': 'Prophylaxis', 'hemodynamics': 'Amoxicillin 2 g | 1 hour before', 'summary': 'Allergy: see guideline.'}, {'name': 'On warfarin', 'badge': 'INR', 'hemodynamics': 'Same day or 24 hours', 'summary': 'Avoid azoles, NSAIDs.'}, {'name': 'Diabetic, confused', 'badge': 'Low sugar', 'hemodynamics': 'Give sugar (extra)', 'summary': 'Subtle in the old.'}]},
    'om_m52_medical_neuro': {'title': 'Adapt the Visit (TOM p1055-1057)', 'types': [{'name': 'Arthritis', 'badge': 'Late morning', 'hemodynamics': 'Short visit | Neck care', 'summary': 'Hygiene aids.'}, {'name': 'Osteoporosis', 'badge': 'Pillows', 'hemodynamics': 'Gentle force', 'summary': 'Ask bisphosphonate.'}, {'name': 'Parkinsonism', 'badge': 'Care with sharp tools', 'hemodynamics': 'Denture skill poor', 'summary': 'Tremor at rest.'}, {'name': 'Stroke', 'badge': 'Wait 6 months', 'hemodynamics': 'Short words | Pictures', 'summary': 'Weak muscles.'}, {'name': 'Before radiotherapy', 'badge': 'Extract hopeless teeth', 'hemodynamics': 'Early exam', 'summary': 'Prevents osteoradionecrosis.'}]},
    'om_m52_dental_care': {'title': 'Problem to Treatment (TOM p1057-1058)', 'types': [{'name': 'Dry mouth', 'badge': 'Moisten and stimulate', 'hemodynamics': 'Fluoride | Pilocarpine', 'summary': 'Watch candida.'}, {'name': 'Candidiasis', 'badge': 'Clotrimazole', 'hemodynamics': '10 mg, 5 times', 'summary': 'Nystatin has sugar.'}, {'name': 'Burning mouth', 'badge': 'Amitriptyline', 'hemodynamics': 'Clonazepam | Capsaicin', 'summary': 'No lesion.'}, {'name': 'Cannot hold brush', 'badge': 'Handle aid', 'hemodynamics': 'Electric brush', 'summary': 'Arthritis, stroke.'}]},
})
SPOTTERS.extend([
    {'id': 'spot_m52_tongue', 'title': 'Blue Worms Under the Tongue', 'clue': 'Bluish tortuous vessels on the ventral surface in a 72-year-old.', 'diagnosis': 'Lingual varicosities.', 'viva_pearl': 'Second commonest tongue change of age (TOM p1054).'},
    {'id': 'spot_m52_pulp', 'title': 'Where Did the Canal Go?', 'clue': 'Radiograph of an old molar with tiny pulp and calcified body.', 'diagnosis': 'Secondary dentin and pulp stone.', 'viva_pearl': 'Canals may be fully sclerosed (TOM p1054).'},
    {'id': 'spot_m52_root', 'title': 'Brown Cavities at the Neck', 'clue': 'Dry mouth, recession, soft brown lesions on exposed roots.', 'diagnosis': 'Root surface caries.', 'viva_pearl': 'Fluoride varnish, saliva care (TOM p1054, p1058).'},
    {'id': 'spot_m52_conf', 'title': 'Suddenly Confused in the Chair', 'clue': 'Diabetic of 78, fasted for the visit, agitated.', 'diagnosis': 'Hypoglycemia.', 'viva_pearl': 'Old patients may show no tremor (TOM p1056).'},
])
PAIRS.extend([
    {'id': 'comp_m52_bd', 'title': 'Before versus After Radiotherapy (TOM p1057)', 'table': [['Before', 'Extract hopeless teeth'], ['After', 'Risk of osteoradionecrosis']]},
    {'id': 'comp_m52_pt', 'title': 'Parkinsonism versus Tardive Dyskinesia (TOM p1056)', 'table': [['Parkinsonism', 'Tremor, slow, rigid'], ['Tardive dyskinesia', 'Spasms, neuroleptics']]},
    {'id': 'comp_m52_yo', 'title': 'Hypoglycemia: Young versus Old (TOM p1056)', 'table': [['Young', 'Tremor, seizure'], ['Old', 'Confusion']]},
])
# ---- END TOM Chapter 52
