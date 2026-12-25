# -*- coding: utf-8 -*-
"""Builds the Oral Medicine and Radiology portal: python build_master_suite.py

This file holds only what is particular to the subject. Everything else is made by portal-core,
which is edited in the bds-vault repository.
"""

import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [BASE, os.path.join(BASE, "portal-core")]

from content.diagrams_data import FLASHCARDS, LAYMAN_ANALOGIES, generate_svg_schematic
from content.interactive_data import CLASSIFICATION_PRESETS, EXAM_RUBRIC_CRITERIA, SPOTTER_HOTSPOTS
from portal_build import Portal, load_topics

# The content files, in the order the topics appear
TOPIC_FILES = """
    chapters om_introduction om_neoplasm om_infection_control om_case_history om_investigations om_teeth_anomalies om_developmental_defects
    om_keratotic_nonkeratotic_lesions om_oral_premalignant_lesions om_cysts_orofacial_region om_odontogenic_tumors om_benign_tumors_orofacial
    om_malignant_tumors_orofacial om_vesicular_bullous_erosive_lesions om_orofacial_pain om_infections_oral_cavity om_oral_pigmentation
    om_dental_caries om_tongue_diseases om_lip_diseases om_gingival_periodontal om_tmj_disorders om_salivary_gland_disorders
    om_maxillary_sinus_disorders om_traumatic_injuries om_soft_tissue_calcifications om_bacterial_infections om_viral_infections om_fungal_infections
    om_specific_system_disorders om_bone_diseases om_aids om_endocrine om_blood om_vitamins om_metabolic om_antibiotics om_analgesics om_banned_drugs
    om_anticancer_drugs om_antiviral_drugs om_corticosteroids om_immunomodulators om_drugs_pregnancy om_emergency_drugs om_antifungal_drugs
    om_desensitizers_mouthwashes om_forensic_dentistry om_halitosis om_controversial_terms om_syndromes om_geriatrics rad_history_of_radiology
    rad_radiation_physics rad_properties_of_xrays rad_production_of_xrays rad_radiation_biology rad_radiation_protection rad_ideal_radiographs
    rad_faulty_radiographs rad_xray_films_accessories rad_film_processing rad_intraoral_techniques rad_extraoral_techniques rad_panoramic_radiography
    rad_computed_tomography rad_mri rad_specialized_imaging rad_digital_radiography rad_prescription_quality_infection
    rad_normal_anatomy_interpretation rad_ct_mri_normal_anatomy rad_implant_radiology cheat_sheet
""".split()

# Read aloud in full by the Voice Walk
SPEECH = {
   
}

if __name__ == "__main__":
    Portal("omr", BASE).build(
        load_topics(TOPIC_FILES), "Oral Medicine and Radiology", EXAM_RUBRIC_CRITERIA,
        analogies=LAYMAN_ANALOGIES, flashcards=FLASHCARDS, presets=CLASSIFICATION_PRESETS, diagram=generate_svg_schematic,
        spotters=SPOTTER_HOTSPOTS, speech=SPEECH.items(),
    )
