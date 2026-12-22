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
