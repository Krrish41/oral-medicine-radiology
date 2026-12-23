# -*- coding: utf-8 -*-
"""
Original inline SVG schematics, analogies and flashcards for Part A (Oral Medicine, TOM Reference).
Merged into the registries of diagrams_data.py. Zero textbook images, radiographs or Unicode emojis.
Coverage so far: TOM Reference Chapters 8, 9, 10 (with DMR Reference Chapter 25), 11 and 12 (with DMR Reference Chapter 26), 13 (with DMR Reference Chapter 27), 14, 15, 16 (with DMR Reference Chapter 24), 17, 18 (with DMR Reference Chapter 21) and 21 (with DMR Reference Chapter 22), 19, 20, 22 (with DMR Reference Chapter 30), 23 (with DMR Reference Chapter 35), 24 (with DMR Reference Chapter 31).
"""

_SVG_OPEN = '<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:\'Plus Jakarta Sans\',sans-serif; background:#0b1329; border-radius:12px;">'
_PANEL = "#101a33"
_ACCENT = "#3b82f6"
_ACCENT_TEXT = "#93c5fd"
_TITLE = "#bfdbfe"


def _title(w, text):
    return f'<rect width="{w}" height="100%" fill="#0b1329" rx="12"/><text x="{w // 2}" y="32" fill="{_TITLE}" font-size="15" font-weight="700" text-anchor="middle">{text}</text>'


def _box(x, y, w, h, text, col="#60a5fa", size=10.5):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{_PANEL}" stroke="{col}" stroke-width="1.5"/>'
            f'<text x="{x + w / 2}" y="{y + h / 2 + 4}" fill="#e2e8f0" font-size="{size}" text-anchor="middle">{text}</text>')


def _panel(x, y, w, h, head):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>'
            f'<text x="{x + w / 2}" y="{y + 22}" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">{head}</text>')


def _t(x, y, text, col="#cbd5e1", size=10, anchor="middle", weight=None):
    w = f' font-weight="{weight}"' if weight else ""
    return f'<text x="{x}" y="{y}" fill="{col}" font-size="{size}" text-anchor="{anchor}"{w}>{text}</text>'


def _line(x1, y1, x2, y2, col="#94a3b8", dash=False):
    d = ' stroke-dasharray="4,3"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="1.5"{d}/>'


# ---------------------------------------------------------------- TOM Chapter 8

def _svg_m08_normal():
    p = [_SVG_OPEN.format(w=900, h=440), _title(900, "WHITE LESION GROUPS (TABLE 8.1) AND NORMAL VARIATIONS (TOM p172-174)")]
    groups = [("Normal variation", "#10b981"), ("Non-keratotic", "#f59e0b"), ("Candidiasis", "#ef4444"), ("Keratotic", "#a78bfa"), ("Genodermatoses", "#3b82f6")]
    p.append(_box(340, 50, 220, 36, "WHITE LESIONS OF ORAL MUCOSA", "#e2e8f0", 11))
    for i, (g, c) in enumerate(groups):
        x = 30 + i * 172
        p.append(_line(450, 86, x + 70, 120, c))
        p.append(_box(x, 120, 140, 36, g, c, 10.5))
    p.append(_panel(24, 180, 270, 240, "LEUKOEDEMA"))
    p.append('<path d="M50 260 Q90 240 130 262 T210 258 T270 262" fill="none" stroke="#e2e8f0" stroke-width="2"/><path d="M50 290 Q90 270 130 292 T210 288 T270 292" fill="none" stroke="#cbd5e1" stroke-width="2"/>')
    p.append(_t(159, 330, "Grayish white folded veil, mother of pearl"))
    p.append(_t(159, 348, "Bilateral buccal mucosa, 15-35 years"))
    p.append(_t(159, 372, "Stretch: disappears, re-forms at once", "#fbbf24"))
    p.append(_t(159, 396, "No treatment, no malignant potential", "#bbf7d0"))
    p.append(_panel(315, 180, 270, 240, "FORDYCE'S GRANULES"))
    for (cx, cy) in [(380, 270), (410, 262), (440, 278), (470, 266), (500, 282), (395, 296), (430, 306), (475, 304), (520, 270)]:
        p.append(f'<circle cx="{cx}" cy="{cy}" r="5" fill="#fbbf24"/>')
    p.append(_t(450, 336, "Heterotopic sebaceous glands, yellow spots"))
    p.append(_t(450, 354, "Cheek opposite molars; lips; retromolar"))
    p.append(_t(450, 378, "Increase at puberty; histology: sebaceous acini", "#fbbf24"))
    p.append(_t(450, 400, "Excise only if disfiguring", "#bbf7d0"))
    p.append(_panel(606, 180, 270, 240, "LINEA ALBA"))
    p.append('<rect x="640" y="250" width="200" height="60" fill="#13223e" stroke="#94a3b8"/><line x1="640" y1="280" x2="840" y2="280" stroke="#e2e8f0" stroke-width="3"/>')
    p.append(_t(741, 244, "commissure to posterior teeth", "#94a3b8", 9))
    p.append(_t(741, 336, "Line of keratinization at occlusal line"))
    p.append(_t(741, 354, "Hard diet, friction, smoking"))
    p.append(_t(741, 378, "Spontaneous regression", "#fbbf24"))
    p.append(_t(741, 400, "No treatment", "#bbf7d0"))
    p.append('</svg>')
    return "".join(p)


def _svg_m08_burns():
    p = [_SVG_OPEN.format(w=900, h=450), _title(900, "ORAL BURNS AND CHEEK BITING (TOM p175-177)")]
    p.append(_panel(24, 50, 270, 380, "BY SEVERITY"))
    for i, (t, c) in enumerate([("Mild: keratotic white lesion", "#10b981"), ("Intermediate: localized mucositis", "#f59e0b"), ("Severe: coagulated, diffuse white,", "#ef4444")]):
        p.append(_box(44, 80 + i * 56, 230, 40, t, c, 10))
    p.append(_t(159, 262, "raw bleeding painful surface when scraped", "#fca5a5", 9.5))
    p.append(_t(159, 292, "BY CAUSE", _ACCENT_TEXT, 11.5, weight="700"))
    for i, (t, c) in enumerate([("Thermal", "#f59e0b"), ("Electrical: contact (fatal), arc", "#ef4444"), ("Chemical", "#a78bfa"), ("Radiation", "#3b82f6")]):
        p.append(_box(44, 304 + i * 30, 230, 24, t, c, 10))
    p.append(_panel(315, 50, 270, 380, "SPECIFIC BURNS"))
    items = ["Pizza burn: middle third hard palate", "Popsicle panniculitis: frost bite of lip", "Electrical: child, commissure, painless,", "up to 3000 C, slough 2-4 weeks,", "tooth germs destroyed; acrylic splint", "Peroxide over 3 percent; aspirin;", "silver nitrate; phenol drops; alcohol 25 %", "Cotton roll stomatitis: epithelium stripped"]
    for i, s in enumerate(items):
        p.append(_t(450, 90 + i * 30, s, "#e2e8f0", 10))
    p.append(_panel(606, 50, 270, 380, "CHEEK BITING (MORSICATIO)"))
    for i, s in enumerate(["Buccarum: buccal mucosa", "Labiorum: lip", "Linguarum: lateral tongue"]):
        p.append(_t(741, 92 + i * 26, s, "#e2e8f0", 10.5))
    p.append('<rect x="640" y="190" width="200" height="60" fill="#13223e" stroke="#94a3b8"/><path d="M650 220 Q700 205 740 222 T830 218" fill="none" stroke="#e2e8f0" stroke-width="5" opacity="0.8"/>')
    p.append(_t(741, 270, "Opaque homogeneous white at occlusal line", "#cbd5e1"))
    p.append(_t(741, 292, "Rough on palpation; tags of necrotic tissue"))
    p.append(_t(741, 322, "Treatment", "#fbbf24", 11, weight="700"))
    p.append(_t(741, 342, "Diazepam 5-10 mg at bedtime"))
    p.append(_t(741, 360, "Acrylic guard over facial surfaces"))
    p.append('</svg>')
    return "".join(p)


def _svg_m08_rad_uremic():
    p = [_SVG_OPEN.format(w=900, h=440), _title(900, "RADIATION MUCOSITIS AND UREMIC STOMATITIS (TOM p177-178)")]
    p.append(_panel(24, 50, 420, 370, "RADIATION MUCOSITIS"))
    steps = [("Radiation over 3500-4000 rads", "#f59e0b"), ("End of week 1: redness", "#ef4444"), ("Pseudomembrane, gray white slough", "#e2e8f0"), ("Ulceration (non-keratinized first)", "#ef4444"), ("Acute: heals over weeks", "#10b981"), ("Chronic: vascular change, fibrosis", "#a78bfa")]
    for i, (s, c) in enumerate(steps):
        p.append(_box(70, 80 + i * 44, 330, 32, s, c, 10.5))
        if i < len(steps) - 1:
            p.append(_line(235, 112 + i * 44, 235, 124 + i * 44, c))
    p.append(_t(234, 360, "Rinse: antihistamine + kaopectate; high dose betamethasone", "#fbbf24", 9.5))
    p.append(_t(234, 380, "Best: oral hygiene, remove foci of infection", "#bbf7d0", 9.5))
    p.append(_panel(466, 50, 410, 370, "UREMIC STOMATITIS"))
    p.append(_t(671, 88, "Raised creatinine / blood urea nitrogen", "#e2e8f0", 10.5))
    p.append(_line(671, 96, 671, 112, "#94a3b8"))
    p.append(_t(671, 128, "Urea in saliva forms ammonia: alkaline saliva", "#e2e8f0", 10.5))
    p.append(_box(490, 150, 170, 60, "TYPE I", "#10b981", 11))
    p.append(_t(575, 192, "pseudomembrane, no ulcer after removal", "#cbd5e1", 8.5))
    p.append(_box(682, 150, 170, 60, "TYPE II", "#ef4444", 11))
    p.append(_t(767, 192, "ulcer under pseudomembrane", "#cbd5e1", 8.5))
    p.append(_t(671, 246, "Buccal mucosa, tongue, floor of mouth", "#cbd5e1"))
    p.append(_t(671, 266, "Ammoniacal breath, unpleasant taste, burning", "#fbbf24"))
    p.append(_t(671, 290, "May mimic oral hairy leukoplakia", "#cbd5e1"))
    p.append(_t(671, 322, "Management: palliative antihistamine-kaopectate rinse;", "#bbf7d0", 9.5))
    p.append(_t(671, 340, "mild acidic rinse, diluted hydrogen peroxide", "#bbf7d0", 9.5))
    p.append('</svg>')
    return "".join(p)


def _svg_m08_candida_class():
    p = [_SVG_OPEN.format(w=900, h=460), _title(900, "CANDIDIASIS: TABLE 8.2 CLASSIFICATION AND TABLE 8.5 PREDISPOSING FACTORS (TOM p179-180)")]
    p.append(_box(300, 46, 300, 34, "CANDIDIASIS (Candida albicans, dimorphic)", "#e2e8f0", 10.5))
    groups = [("Acute oral", "thrush; acute atrophic", "#ef4444"), ("Chronic oral", "atrophic (denture, MRG, angular);", "#f59e0b"), ("Chronic mucocutaneous", "familial, localized, diffuse, endocrinopathy", "#a78bfa"), ("Extraoral", "GI, vulvovaginitis, intertriginous", "#10b981"), ("Systemic", "eye, kidney, skin", "#3b82f6")]
    for i, (g, s, c) in enumerate(groups):
        x = 24 + i * 174
        p.append(_line(450, 80, x + 80, 108, c))
        p.append(_box(x, 108, 160, 34, g, c, 10.5))
        p.append(_t(x + 80, 160, s, "#cbd5e1", 8.5))
    p.append(_line(24 + 174 + 80, 164, 24 + 174 + 80, 170, "#f59e0b"))
    p.append(_t(278, 176, "hyperplastic; id reaction", "#cbd5e1", 8.5))
    cols = [("ALTERED LOCAL RESISTANCE", ["Poor oral hygiene", "Xerostomia", "Recent antibiotics", "Dental appliance"]),
            ("COMPROMISED IMMUNITY", ["Early infancy", "Genetic immune deficiency", "AIDS", "Corticosteroids", "Pancytopenia"]),
            ("GENERALIZED DEBILITATION", ["Anemia, malnutrition", "Diabetes mellitus", "Advanced systemic disease"])]
    for i, (h, items) in enumerate(cols):
        x = 24 + i * 292
        p.append(_panel(x, 200, 276, 240, h))
        for j, s in enumerate(items):
            p.append(_t(x + 138, 252 + j * 28, s, "#e2e8f0", 10.5))
    p.append('</svg>')
    return "".join(p)


def _svg_m08_candida_forms():
    p = [_SVG_OPEN.format(w=900, h=450), _title(900, "FOUR CLINICAL FORMS OF ORAL CANDIDIASIS AND THE WIPE TEST (TOM p180-182)")]
    forms = [("THRUSH", "Pearly white curd plaques", "Wipes off: red, atrophic or ulcer", "Infants day 6-10; burning", "#e2e8f0"),
             ("ACUTE ATROPHIC", "Red erythematous tongue or palate", "Antibiotics sore mouth", "Steroids, antibiotics, AIDS, dentures", "#ef4444"),
             ("CHRONIC HYPERPLASTIC", "Firm white leathery plaque", "Does not wipe off; candidal leukoplakia", "Male smokers; cheeks, lips, tongue", "#f59e0b"),
             ("DENTURE STOMATITIS", "Bright red granular palate", "Sharp outline = denture contact", "Women; clotrimazole, nystatin troches", "#a78bfa")]
    for i, (h, a, b, c, col) in enumerate(forms):
        x = 20 + i * 220
        p.append(_panel(x, 50, 208, 360, h))
        p.append(f'<ellipse cx="{x + 104}" cy="150" rx="70" ry="48" fill="#13223e" stroke="{col}" stroke-width="1.8"/>')
        if i == 0:
            for (dx, dy) in [(-30, -10), (-8, 6), (14, -14), (32, 8), (-14, -26), (4, 24)]:
                p.append(f'<circle cx="{x + 104 + dx}" cy="{150 + dy}" r="7" fill="#e2e8f0"/>')
        elif i == 1:
            p.append(f'<ellipse cx="{x + 104}" cy="150" rx="50" ry="32" fill="#7f1d1d" opacity="0.8"/>')
        elif i == 2:
            p.append(f'<path d="M{x + 60} 150 Q{x + 104} 120 {x + 150} 150 Q{x + 104} 180 {x + 60} 150" fill="#e2e8f0" opacity="0.85"/><line x1="{x + 80}" y1="146" x2="{x + 130}" y2="154" stroke="#0b1329" stroke-width="2"/>')
        else:
            p.append(f'<path d="M{x + 60} 140 Q{x + 104} 110 {x + 150} 140 L{x + 150} 175 Q{x + 104} 195 {x + 60} 175 Z" fill="#b91c1c" opacity="0.85"/>')
        p.append(_t(x + 104, 236, a, "#e2e8f0", 10))
        p.append(_t(x + 104, 262, b, "#fbbf24", 9.5))
        p.append(_t(x + 104, 292, c, "#cbd5e1", 9.5))
    p.append(_t(450, 436, "Id reaction (monolids): sterile vesicopapular rash, allergic to candida antigen", "#94a3b8", 10))
    p.append('</svg>')
    return "".join(p)


def _svg_m08_candida_treatment():
    p = [_SVG_OPEN.format(w=900, h=470), _title(900, "ANTIFUNGAL DOSES AND CHRONIC MUCOCUTANEOUS CANDIDIASIS (TOM p183-185)")]
    p.append(_panel(24, 50, 440, 400, "ORAL CANDIDIASIS DRUGS (7 DAYS)"))
    rows = [("Clotrimazole", "10 mg troche, five times daily"), ("Nystatin vaginal tab", "100,000 units, TDS"), ("Nystatin pastille", "200,000 units, five times daily"), ("Amphotericin B", "0.1 mg/mL, 5-10 mL rinse 3-4 times"),
            ("Nystatin systemic", "250 mg TDS for 2 weeks"), ("Ketoconazole", "200 mg with food daily; liver"), ("Fluconazole", "100 mg daily for 2 weeks"), ("Itraconazole", "200 mg daily for 14 days")]
    for i, (a, b) in enumerate(rows):
        y = 92 + i * 40
        p.append(f'<rect x="40" y="{y - 16}" width="408" height="32" fill="#13223e" rx="5"/>')
        p.append(_t(52, y + 4, a, "#93c5fd", 10.5, "start", "700"))
        p.append(_t(436, y + 4, b, "#e2e8f0", 10, "end"))
    p.append(_t(244, 424, "Itraconazole: not with astemizole, triazolam, midazolam, cisapride", "#fca5a5", 9.5))
    p.append(_panel(486, 50, 390, 400, "CMC: AUTOSOMAL RECESSIVE, CELLULAR IMMUNITY"))
    types = [("Familial", "under 10 y; mouth, nails, skin"), ("Localized", "infancy; face and scalp horny masses"), ("Endocrinopathy", "hypoparathyroid, hypoadrenal; caries"), ("Diffuse", "late; candida granuloma; larynx"), ("With thymoma", "rare; oral and skin")]
    for i, (a, b) in enumerate(types):
        y = 94 + i * 38
        p.append(_box(504, y - 16, 110, 30, a, "#a78bfa", 10))
        p.append(_t(628, y + 4, b, "#e2e8f0", 9.5, "start"))
    p.append(_t(681, 306, "Systemic: amphotericin B 10 mg QID; endocarditis,", "#cbd5e1", 9.5))
    p.append(_t(681, 322, "meningitis, septicemia", "#cbd5e1", 9.5))
    p.append(_t(681, 352, "Immune defects: Swiss agammaglobulinemia,", "#cbd5e1", 9.5))
    p.append(_t(681, 368, "thymic dysplasia, Di George (3rd and 4th pouch), AIDS", "#cbd5e1", 9.5))
    p.append('</svg>')
    return "".join(p)


def _svg_m08_keratotic():
    p = [_SVG_OPEN.format(w=900, h=450), _title(900, "TRAUMATIC KERATOSIS, PSORIASIS AND FOCAL EPITHELIAL HYPERPLASIA (TOM p185-187)")]
    p.append(_panel(24, 50, 270, 380, "TRAUMATIC KERATOSIS"))
    p.append('<path d="M60 160 Q130 120 250 160 L250 200 Q130 230 60 200 Z" fill="#13223e" stroke="#94a3b8"/><ellipse cx="150" cy="178" rx="48" ry="16" fill="#e2e8f0" opacity="0.85"/>')
    for i, s in enumerate(["Isolated thick white patch", "Irritant: denture, clasp, restoration, smoking", "Glassblower's white patch", "Remove irritant: heals in 2 weeks", "Not healed: biopsy"]):
        p.append(_t(159, 262 + i * 26, s, "#e2e8f0" if i < 3 else "#fbbf24", 10))
    p.append(_panel(315, 50, 270, 380, "PSORIASIS"))
    p.append('<rect x="350" y="86" width="200" height="30" fill="#7f1d1d" rx="4"/><rect x="350" y="86" width="200" height="12" fill="#e2e8f0" opacity="0.85" rx="4"/>')
    p.append(_t(450, 136, "silvery scale: mica; Auspitz bleeding points", "#cbd5e1", 9.5))
    for i, s in enumerate(["Stable plaque (commonest)", "Guttate: children, after strep sore throat", "Erythrodermic", "Pustular: nails shed", "Munro abscess; test-tube rete pegs", "Dithranol gold standard; UV; PUVA", "Methotrexate, retinoid, cyclosporine", "Oral: geographic tongue; TMJ arthritis"]):
        p.append(_t(450, 170 + i * 30, s, "#e2e8f0" if i < 4 else "#fbbf24", 10))
    p.append(_panel(606, 50, 270, 380, "HECK DISEASE (FEH)"))
    for (cx, cy) in [(680, 120), (710, 112), (740, 124), (770, 116), (700, 142), (730, 150), (760, 142), (790, 130)]:
        p.append(f'<circle cx="{cx}" cy="{cy}" r="7" fill="#e2e8f0" opacity="0.8"/>')
    for i, s in enumerate(["HPV 13 and 32; HIV", "Children 3-18 years", "Soft papules 1-5 mm, cobblestone", "Fade on stretching; non-tender", "Regress in 4-6 months", "DD: condyloma acuminatum (cauliflower)"]):
        p.append(_t(741, 200 + i * 30, s, "#e2e8f0" if i < 5 else "#fbbf24", 10))
    p.append('</svg>')
    return "".join(p)


def _svg_m08_genoderm():
    p = [_SVG_OPEN.format(w=940, h=470), _title(940, "ORAL GENODERMATOSES: EPONYM, INHERITANCE AND KEY CLUE (TOM p187-191)")]
    rows = [("White sponge nevus", "Cannon", "AD", "not removed by stretching; nose, esophagus"),
            ("Hered. benign intraepithelial dyskeratosis", "Witkop-Von Sallmann", "AD", "eye plaques, worse in spring"),
            ("Pachyonychia congenita", "Jadassohn-Lewandowsky", "AD", "thick nails; natal teeth; aphthae"),
            ("Porokeratosis", "Mibelli", "AD", "opalescent rings on palate; ridged nails"),
            ("Keratosis follicularis", "Darier-White", "AD", "corps ronds and grains; cobblestone palate"),
            ("Warty dyskeratoma", "isolated Darier", "-", "single umbilicated nodule"),
            ("Pseudoxanthoma elasticum", "-", "AR", "angioid streaks; hound dog; plucked chicken skin"),
            ("Hyalinosis cutis et mucosa oris", "Urbach-Wiethe", "AR", "hoarse voice; hypodontia of laterals and premolars")]
    p.append(f'<rect x="24" y="48" width="892" height="30" fill="{_PANEL}" stroke="{_ACCENT}" rx="6"/>')
    for x, h, a in [(36, "Disease", "start"), (330, "Eponym", "start"), (500, "Inh.", "start"), (560, "Key clue", "start")]:
        p.append(_t(x, 68, h, _ACCENT_TEXT, 11, a, "700"))
    for i, (a, b, c, d) in enumerate(rows):
        y = 100 + i * 44
        p.append(f'<rect x="24" y="{y - 18}" width="892" height="38" fill="#13223e" rx="5"/>')
        p.append(_t(36, y + 5, a, "#e2e8f0", 10.5, "start"))
        p.append(_t(330, y + 5, b, "#fbbf24", 10.5, "start"))
        p.append(_t(500, y + 5, c, "#93c5fd" if c == "AD" else "#f9a8d4", 10.5, "start", "700"))
        p.append(_t(560, y + 5, d, "#cbd5e1", 10, "start"))
    p.append(_t(470, 458, "AD = autosomal dominant; AR = autosomal recessive. All are keratotic lesions without increased malignant potential.", "#94a3b8", 9.5))
    p.append('</svg>')
    return "".join(p)


REGISTRY = {
    "om_m08_normal_variations_white_lesions": _svg_m08_normal,
    "om_m08_cheek_biting_burns": _svg_m08_burns,
    "om_m08_radiation_mucositis_uremic_stomatitis": _svg_m08_rad_uremic,
    "om_m08_candidiasis_classification_etiology": _svg_m08_candida_class,
    "om_m08_candidiasis_clinical_forms": _svg_m08_candida_forms,
    "om_m08_candidiasis_management_extraoral": _svg_m08_candida_treatment,
    "om_m08_keratotic_lesions_no_precancer": _svg_m08_keratotic,
    "om_m08_oral_genodermatoses": _svg_m08_genoderm,
}


LAYMAN_ANALOGIES = {
    "om_m08_normal_variations_white_lesions": {
        "title": "A Sheet of Tracing Paper on the Cheek",
        "analogy": "Leukoedema is a thin sheet of tracing paper laid over the cheek: stretch the cheek and the sheet flattens and the milky look vanishes, but let go and it folds back. Leukoplakia is paint, not paper - stretching does not remove it."
    },
    "om_m08_cheek_biting_burns": {
        "title": "Rubbing Skin Raw Versus Scalding It",
        "analogy": "Cheek biting is the mucosa rubbed rough by the same patch of friction day after day, so it thickens and whitens at the bite line. A burn is the same tissue scalded or etched in one event: the surface coagulates, turns white, and wipes off to a raw red base."
    },
    "om_m08_radiation_mucositis_uremic_stomatitis": {
        "title": "A Sunburn Inside the Mouth and a Chemical Scald From the Inside",
        "analogy": "Radiation mucositis is a sunburn of the fastest-dividing lining: it peels first where cells turn over fastest. Uremic stomatitis is the body's own waste, urea, turning to ammonia in the saliva and scalding the mucosa from within, which is why the breath smells of ammonia."
    },
    "om_m08_candidiasis_classification_etiology": {
        "title": "A Weed That Grows When the Lawn is Weak",
        "analogy": "Candida is a weed that lives quietly on most lawns; it takes over when the grass is thinned (antibiotics, dryness, dentures) or the gardener is away (weak immunity, steroids, diabetes). Every predisposing factor in Table 8.5 is a way of thinning the lawn."
    },
    "om_m08_candidiasis_clinical_forms": {
        "title": "Mould on Bread: Wipe It and Look Underneath",
        "analogy": "Thrush is the mould you can wipe off, leaving a raw patch; the atrophic form is the raw patch itself; the hyperplastic form is mould that has rooted into the crust and will not wipe; denture stomatitis is mould confined exactly under the lid of the container."
    },
    "om_m08_candidiasis_management_extraoral": {
        "title": "Weeding Then Fixing the Soil",
        "analogy": "Antifungals clear the weeds in about a week, but unless you fix the soil (the denture, the antibiotic, the diabetes, the immune defect) the weeds return; chronic mucocutaneous candidiasis is a lawn whose soil was faulty from the start."
    },
    "om_m08_keratotic_lesions_no_precancer": {
        "title": "A Callus, a Scale and a Wart-like Crop",
        "analogy": "Traumatic keratosis is a callus: remove the rubbing shoe and it fades in two weeks, and if it does not you check it. Psoriasis is skin shedding silvery scale too fast, and Heck disease is a crop of soft viral bumps that the body clears by itself in months."
    },
    "om_m08_oral_genodermatoses": {
        "title": "A Family Recipe With One Wrong Ingredient",
        "analogy": "Each genodermatosis is the same recipe for epithelium with one inherited ingredient wrong - keratin filaments, cell glue, elastin, hyaline deposits - so the skin, nails, eyes and mouth that use the recipe all show the fault, and the extra-oral clue names the disease."
    },
}


FLASHCARDS = {
    "om_m08_normal_variations_white_lesions": [
        {"q": "How does leukoedema behave on stretching?", "a": "It is eliminated but re-establishes almost immediately (p173)."},
        {"q": "Age, race and sex of leukoedema?", "a": "15 to 35 years, black race, male 2:1 (p173)."},
        {"q": "What are Fordyce's granules?", "a": "Heterotopic sebaceous glands, yellow spots opposite the molars (p173)."},
        {"q": "When do Fordyce's granules increase?", "a": "At puberty and through adult life (p174)."},
        {"q": "Define linea alba.", "a": "Line of keratinization on the buccal mucosa at the line of occlusion (p174)."}
    ],
    "om_m08_cheek_biting_burns": [
        {"q": "Three morsicatio terms?", "a": "Buccarum, labiorum, linguarum (p175)."},
        {"q": "Treatment of cheek biting?", "a": "Diazepam 5 to 10 mg at bedtime; acrylic guard (p175)."},
        {"q": "Which burn is painless and affects commissures?", "a": "Electrical burn in children (p176)."},
        {"q": "Hydrogen peroxide limit?", "a": "Concentration above 3 percent causes necrosis (p176)."},
        {"q": "Pizza burn site?", "a": "Middle third of the hard palate (p176)."}
    ],
    "om_m08_radiation_mucositis_uremic_stomatitis": [
        {"q": "Dose for radiation mucositis?", "a": "More than 3500 to 4000 rads (p177)."},
        {"q": "First mucosa affected?", "a": "Non-keratinized (p177)."},
        {"q": "Drug very effective for mucositis?", "a": "High dose betamethasone mouthwash (p178)."},
        {"q": "Why alkaline saliva in uremia?", "a": "Ammonia from retained urea (p178)."},
        {"q": "Types of uremic stomatitis?", "a": "I no ulcer; II ulcer after pseudomembrane removal (p178)."}
    ],
    "om_m08_candidiasis_classification_etiology": [
        {"q": "Synonyms of candidiasis?", "a": "Candidosis; moniliasis (p178)."},
        {"q": "Dimorphism of Candida?", "a": "Yeast form and hyphal form (p178)."},
        {"q": "Colony on blood agar?", "a": "Dull gray (p178)."},
        {"q": "Five groups of Table 8.2?", "a": "Acute, chronic, CMC, extraoral, systemic (p179)."},
        {"q": "Why does xerostomia predispose?", "a": "Loss of antimicrobial and flushing effect of saliva (p180)."}
    ],
    "om_m08_candidiasis_clinical_forms": [
        {"q": "Neonatal thrush timing and source?", "a": "6th to 10th day; maternal vaginal canal (p180)."},
        {"q": "Plaque composition?", "a": "Hyphae, yeast, desquamated epithelial cells, debris (p180)."},
        {"q": "Acute atrophic candidiasis other name?", "a": "Antibiotics sore mouth (p181)."},
        {"q": "Candidal leukoplakia profile?", "a": "Middle-aged male heavy smokers; does not rub off (p181)."},
        {"q": "Denture stomatitis management?", "a": "Clotrimazole and nystatin troches 4 to 5 times (p182)."}
    ],
    "om_m08_candidiasis_management_extraoral": [
        {"q": "Duration of therapy?", "a": "7 days; relapses common (p183)."},
        {"q": "Fluconazole dose?", "a": "100 mg daily for 2 weeks (p183)."},
        {"q": "Itraconazole contraindications?", "a": "Astemizole, triazolam, midazolam, cisapride (p183)."},
        {"q": "CMC inheritance?", "a": "Autosomal recessive, defective cellular immunity (p183)."},
        {"q": "Systemic candidiasis drug?", "a": "Amphotericin B 10 mg QID, miconazole, 5-flucytosine (p184)."}
    ],
    "om_m08_keratotic_lesions_no_precancer": [
        {"q": "Traumatic keratosis resolves in?", "a": "About 2 weeks after removing the irritant (p185)."},
        {"q": "Auspitz's sign?", "a": "Bleeding points on removing deep scales in psoriasis (p186)."},
        {"q": "Psoriasis histology?", "a": "Munro abscess; test-tube rete pegs (p186)."},
        {"q": "Gold standard topical therapy?", "a": "Dithranol (p186)."},
        {"q": "Heck disease virus and course?", "a": "HPV 13 and 32; regresses in 4 to 6 months (p187)."}
    ],
    "om_m08_oral_genodermatoses": [
        {"q": "Cannon's disease?", "a": "White sponge nevus, autosomal dominant (p187)."},
        {"q": "Witkop-Von Sallmann extraoral site?", "a": "Eye: bulbar conjunctiva and cornea (p188)."},
        {"q": "Mibelli's disease?", "a": "Porokeratosis (p189)."},
        {"q": "Corps ronds and grains?", "a": "Darier's disease dyskeratosis (p189)."},
        {"q": "Hound dog appearance?", "a": "Pseudoxanthoma elasticum (p190)."},
        {"q": "Dental sign of Urbach-Wiethe?", "a": "Hypodontia of maxillary laterals and premolars (p191)."}
    ],
}


# ---------------------------------------------------------------- TOM Chapter 9

def _cols(title, panels, h=450, w=900):
    """Generic labelled schematic: titled panels, each with a heading and coloured lines."""
    n = len(panels)
    pw = (w - 48 - (n - 1) * 14) / n
    p = [_SVG_OPEN.format(w=w, h=h), _title(w, title)]
    for i, (head, lines) in enumerate(panels):
        x = 24 + i * (pw + 14)
        p.append(_panel(round(x), 50, round(pw), h - 70, head))
        for j, item in enumerate(lines):
            txt, col = (item if isinstance(item, tuple) else (item, "#e2e8f0"))
            p.append(_t(round(x + pw / 2), 88 + j * 26, txt, col, 10))
    p.append('</svg>')
    return "".join(p)


def _svg_m09_precancer():
    return _cols("PRECANCEROUS LESION VERSUS CONDITION AND LEUKOPLAKIA CLASSIFICATION (TOM p193-195)", [
        ("PRECANCEROUS LESION", ["Altered tissue: cancer more likely", "Leukoplakia", "Erythroplakia", "Smoking mucosal change", "Carcinoma in situ; Bowen", "Actinic keratosis, cheilitis, elastosis", ("69 times risk vs tobacco users", "#fbbf24")]),
        ("PRECANCEROUS CONDITION", ["Generalized state: higher risk", "Oral submucous fibrosis", "Syphilis", "Sideropenic dysplasia", "Oral lichen planus", "Dyskeratosis congenita", "Lupus erythematosus"]),
        ("LEUKOPLAKIA TYPES", [("Homogeneous: flat, corrugated,", "#93c5fd"), ("pumice-like, wrinkled", "#93c5fd"), ("Non-homogeneous: nodular, verrucous,", "#f9a8d4"), ("ulcerated, erythroleukoplakia", "#f9a8d4"), ("High risk: floor, lateral/ventral tongue,", "#fca5a5"), ("soft palate", "#fca5a5"), ("Low risk: dorsum tongue, hard palate", "#bbf7d0")]),
        ("ETIOLOGY (FIG 9.1)", ["Tobacco (smoke, smokeless, snuff pH 8.2-9.3)", "Alcohol; sanguinaria", "Chronic irritation; galvanism", "Candida", "Syphilis; vitamin A, B deficiency", "Xerostomia; HSV, HPV", ("Idiopathic: higher risk", "#fbbf24")])])


def _svg_m09_staging():
    p = [_SVG_OPEN.format(w=900, h=460), _title(900, "LEUKOPLAKIA STAGING: L S C P GRID AND STAGE GROUPS (TOM p197-199)")]
    p.append(_panel(24, 50, 420, 390, "CATEGORIES"))
    rows = [("L size", "L1 under 2 cm; L2 2-4 cm; L3 over 4 cm; Lx"), ("S site", "S1 all except floor and tongue; S2 floor, tongue; S3"), ("C clinical", "C1 homogeneous; C2 non-homogeneous; Cx"), ("P pathology", "P1 none; P2 mild; P3 moderate; P4 severe; Px")]
    for i, (a, b) in enumerate(rows):
        y = 100 + i * 52
        p.append(f'<rect x="40" y="{y - 18}" width="388" height="40" fill="#13223e" rx="5"/>')
        p.append(_t(52, y + 5, a, "#93c5fd", 11, "start", "700"))
        p.append(_t(130, y + 5, b, "#e2e8f0", 9.5, "start"))
    p.append(_t(234, 330, "Doubt: choose the lower category", "#fbbf24", 10))
    p.append(_t(234, 350, "Multiple lesions: highest L or S; multiple biopsies: highest P", "#fbbf24", 9.5))
    p.append(_panel(466, 50, 410, 390, "STAGE GROUPS"))
    for i, (a, b, c) in enumerate([("Stage 1", "Any L, S1, C1, P1 or P2", "#10b981"), ("Stage 2", "S1 C2, or S2 C1; P1 or P2", "#f59e0b"), ("Stage 3", "Any L, S2, C2, P1 or P2", "#f97316"), ("Stage 4", "Any L, S, C; P3 or P4", "#ef4444")]):
        y = 100 + i * 56
        p.append(_box(484, y - 20, 90, 38, a, c, 11))
        p.append(_t(590, y + 4, b, "#e2e8f0", 10.5, "start"))
    p.append(_t(671, 340, "Sharp: I translucent; II opaque elevated; III indurated, fissured", "#cbd5e1", 9.5))
    p.append(_t(671, 372, "Malignant transformation 0.3-10 percent; women 6, men 3.9 percent", "#fbbf24", 9.5))
    p.append('</svg>')
    return "".join(p)


def _svg_m09_leuk_mgmt():
    p = [_SVG_OPEN.format(w=900, h=470), _title(900, "LEUKOPLAKIA MANAGEMENT GUIDELINES AFTER FIG 9.20 (TOM p200-202)")]
    steps = [("Biopsy (cracks, fissures, erythema)", "#e2e8f0"), ("Eliminate smoking, irritants, alcohol, galvanism, syphilis", "#10b981"), ("Heals in 2-3 weeks? yes: follow up", "#f59e0b"), ("No: conservative therapy (vitamin A, retinoids, nystatin)", "#3b82f6"), ("Not healed in 3 months: surgery", "#ef4444"), ("Excision, cryosurgery, laser peel or ablation", "#a78bfa"), ("Recall twice a year; re-biopsy at 5-6 months", "#fbbf24")]
    for i, (s, c) in enumerate(steps):
        y = 54 + i * 52
        p.append(_box(40, y, 500, 38, s, c, 10.5))
        if i < len(steps) - 1:
            p.append(_line(290, y + 38, 290, y + 52, c))
    p.append(_panel(566, 54, 310, 390, "DOSES AND NUMBERS"))
    for j, s in enumerate(["Vitamin A 4000 IU daily; 75000-300000 IU x 3 mo", "13-cis-retinoic acid 1.5-2 mg/kg x 3 mo,", "relapse 0.5 mg/kg x 9 mo", "Nystatin 500,000 IU twice daily", "Cryo: -20 C; freeze 1 min, thaw 5 min, x 2-3", "CO2 laser 0.2-0.3 mm; ablation 0.5 mm", "Nodular, verrucous: excise", "6-10 percent of dysplastic progress"]):
        p.append(_t(721, 96 + j * 34, s, "#e2e8f0", 9.5))
    p.append('</svg>')
    return "".join(p)


def _svg_m09_erythro():
    p = [_SVG_OPEN.format(w=900, h=450), _title(900, "ERYTHROPLAKIA FORMS AND CARCINOMA IN SITU EPITHELIUM (TOM p202-204)")]
    forms = [("HOMOGENEOUS", "bright red velvety, sharp margin", "#ef4444"), ("GRANULAR / SPECKLED", "elevated, tiny white plaques", "#f97316"), ("ERYTHROLEUKOPLAKIA", "red with white patches; biopsy red", "#fbbf24")]
    for i, (h, s, c) in enumerate(forms):
        x = 24 + i * 150
        p.append(_panel(x, 50, 140, 200, h.split(" ")[0]))
        p.append(f'<ellipse cx="{x + 70}" cy="130" rx="46" ry="30" fill="{c}" opacity="0.8"/>')
        if i == 1:
            for dx in (-20, 0, 18, -8, 22):
                p.append(f'<circle cx="{x + 70 + dx}" cy="{130 + (dx % 9) - 4}" r="3" fill="#e2e8f0"/>')
        if i == 2:
            p.append(f'<ellipse cx="{x + 90}" cy="125" rx="20" ry="14" fill="#e2e8f0" opacity="0.85"/>')
        p.append(_t(x + 70, 190, s.split(",")[0], "#cbd5e1", 8))
        p.append(_t(x + 70, 206, s.split(",")[-1].strip(), "#cbd5e1", 8))
    p.append(_t(240, 280, "Asymptomatic; 6th-7th decades; usually under 1.5 cm", "#e2e8f0", 10))
    p.append(_t(240, 300, "Toluidine blue 1 %: malignant cells retain dye", "#fbbf24", 10))
    p.append(_t(240, 322, "Incisional biopsy; recall 3-monthly yr 1, then 6-monthly x 4", "#bbf7d0", 9.5))
    p.append(_panel(490, 50, 386, 390, "CARCINOMA IN SITU"))
    p.append('<rect x="520" y="110" width="150" height="150" fill="#13223e" stroke="#94a3b8"/>')
    for i in range(6):
        for j in range(5):
            p.append(f'<ellipse cx="{538 + i * 22}" cy="{128 + j * 26}" rx="8" ry="10" fill="#a78bfa" opacity="0.8" transform="rotate({(i * 37 + j * 53) % 90 - 40} {538 + i * 22} {128 + j * 26})"/>')
    p.append('<rect x="670" y="110" width="140" height="150" fill="#13223e" stroke="#94a3b8"/>')
    for i in range(6):
        for j in range(5):
            p.append(f'<ellipse cx="{686 + i * 21}" cy="{128 + j * 26}" rx="7" ry="10" fill="#34d399" opacity="0.8"/>')
    p.append(_line(670, 100, 670, 270, "#fbbf24", True))
    p.append(_t(595, 282, "altered: loss of polarity", "#c4b5fd", 9.5))
    p.append(_t(740, 282, "normal", "#6ee7b7", 9.5))
    p.append(_t(683, 306, "Sharp line of division surface to connective tissue", "#fbbf24", 9.5))
    p.append(_t(683, 326, "Parakeratin; high N/C ratio; hyperchromatism", "#cbd5e1", 9.5))
    p.append(_t(683, 356, "Actinic keratosis: UV, p53, under 7 mm, sandpaper,", "#cbd5e1", 9.5))
    p.append(_t(683, 372, "keratin horn; cryotherapy, 5-FU, photodynamic", "#cbd5e1", 9.5))
    p.append('</svg>')
    return "".join(p)


def _svg_m09_tobacco():
    p = [_SVG_OPEN.format(w=900, h=450), _title(900, "STOMATITIS NICOTINA PALATE AND SNUFF DIPPER LESION (TOM p204-206)")]
    p.append(_panel(24, 50, 440, 390, "STOMATITIS NICOTINA (HEAT)"))
    p.append('<ellipse cx="244" cy="170" rx="150" ry="70" fill="#13223e" stroke="#94a3b8" stroke-width="1.6"/>')
    for (dx, dy) in [(-80, -20), (-40, 0), (0, -25), (40, -5), (80, -20), (-60, 28), (-10, 30), (50, 28), (96, 10), (-100, 10)]:
        p.append(f'<circle cx="{244 + dx}" cy="{170 + dy}" r="7" fill="#e2e8f0"/><circle cx="{244 + dx}" cy="{170 + dy}" r="2.5" fill="#ef4444"/>')
    p.append(_t(244, 268, "White umbilicated nodules with red center = gland orifice", "#cbd5e1", 9.5))
    for j, s in enumerate(["Mild: red dots on blanched area", "Moderate: elevation, central umbilication", "Severe: papules 5 mm+, umbilication 2-3 mm", "Dried mud appearance; resolves in 2 weeks", "Biopsy if white lesion persists 1 month"]):
        p.append(_t(244, 296 + j * 24, s, "#e2e8f0" if j < 3 else "#fbbf24", 10))
    p.append(_panel(486, 50, 390, 390, "SNUFF DIPPER AND LIP LESION"))
    for j, s in enumerate(["Tobacco pouch keratosis, spit tobacco keratosis", "NNN from curing bacteria and salivary nitrites", "Thin gray translucent plaque; velvety pouch", "Fissures like ebbing tide sand on stretch", "Gingival and periodontal loss; stain; erosion", ("Verrucous carcinoma (snuff dipper cancer)", "#fca5a5"), ("Biopsy if present 6 months after quitting", "#fbbf24"), "Smoker's lip: flat or nodular white lip lesion", "where the cigarette is held; stippling, redness"]):
        txt, col = (s if isinstance(s, tuple) else (s, "#e2e8f0"))
        p.append(_t(681, 96 + j * 32, txt, col, 10))
    p.append('</svg>')
    return "".join(p)


def _svg_m09_lp_clinical():
    p = [_SVG_OPEN.format(w=900, h=470), _title(900, "LICHEN PLANUS: SIX Ps, RETICULAR PATTERN AND ORAL TYPES (TOM p206-209)")]
    p.append(_panel(24, 50, 300, 400, "RETICULAR PATTERN"))
    for i in range(5):
        p.append(f'<path d="M50 {110 + i * 30} Q110 {90 + i * 30} 170 {112 + i * 30} T290 {108 + i * 30}" fill="none" stroke="#e2e8f0" stroke-width="1.6"/>')
    for i in range(4):
        p.append(f'<path d="M{70 + i * 60} 100 L{100 + i * 60} 240" stroke="#cbd5e1" stroke-width="1.3"/>')
    for (cx, cy) in [(95, 150), (155, 150), (215, 150), (122, 205), (182, 205), (242, 205)]:
        p.append(f'<circle cx="{cx}" cy="{cy}" r="3.2" fill="#fbbf24"/>')
    p.append(_t(174, 268, "Tiny white dots at intersections = Wickham's striae", "#fbbf24", 9))
    for j, s in enumerate(["Six Ps: planar, polygonal, purple,", "pruritic, papules, plaques", "Koebner: new lesions at trauma sites", "Graham-Little: alopecia (planopilaris)", "Grinspan: LP, diabetes, hypertension", "Vaginogingival: oral plus genital", "Buccal mucosa 84 percent"]):
        p.append(_t(174, 296 + j * 22, s, "#e2e8f0", 9.5))
    p.append(_panel(344, 50, 532, 400, "ORAL TYPES AND RISK"))
    types = [("Reticular", "commonest, bilateral", "#10b981"), ("Papular", "0.5-1 mm pebbled", "#10b981"), ("Plaque", "tongue, papillae lost", "#f59e0b"), ("Atrophic", "red; desquamative gingivitis", "#ef4444"), ("Bullous", "vesicles, painful ulcer", "#ef4444"), ("Hypertrophic", "resembles leukoplakia", "#f59e0b"), ("Annular", "ring, pink center", "#3b82f6")]
    for i, (a, b, c) in enumerate(types):
        y = 90 + i * 40
        p.append(_box(364, y - 4, 120, 30, a, c, 10.5))
        p.append(_t(500, y + 16, b, "#e2e8f0", 10, "start"))
    p.append(_t(610, 392, "Malignant transformation 0.4-12.3 percent (India 0.4)", "#fbbf24", 10))
    p.append(_t(610, 412, "Atrophic, erosive, erythroplakic, tobacco chewers: higher risk", "#fca5a5", 9.5))
    p.append('</svg>')
    return "".join(p)


def _svg_m09_lp_mgmt():
    p = [_SVG_OPEN.format(w=900, h=470), _title(900, "LICHEN PLANUS TREATMENT GROUPS (TABLE 9.1) AND DRUG DOSES (TOM p211-212)")]
    groups = [("Group I", "Reticular or atrophic, no symptoms", "No treatment; follow-up; diazepam for anxiety", "#10b981"), ("Group II", "Reticular or atrophic, mild-moderate pain", "Benzocaine 10 %; diazepam 2 mg; topical or intralesional steroid", "#f59e0b"), ("Group III", "Erosive, with or without symptoms", "Immediate biopsy; pain control; intralesional steroid; antibiotic if infected", "#ef4444"), ("Group IV", "Lichenoid reaction", "Discontinue the offending drug; local benzocaine", "#a78bfa")]
    for i, (g, a, b, c) in enumerate(groups):
        y = 56 + i * 64
        p.append(_box(24, y, 90, 50, g, c, 11))
        p.append(_t(130, y + 20, a, "#e2e8f0", 10.5, "start", "700"))
        p.append(_t(130, y + 38, b, "#cbd5e1", 9.5, "start"))
    p.append(_panel(24, 320, 440, 130, "STEROID REGIMEN"))
    for j, s in enumerate(["Prednisolone 30 mg/day wk 1, 15 mg wk 2, 5 mg wk 3", "Intralesional methylprednisolone 40 mg/mL or triamcinolone 10 mg/mL", "Always add antifungal cover: clotrimazole, nystatin, ketoconazole"]):
        p.append(_t(244, 366 + j * 24, s, "#e2e8f0", 9.5))
    p.append(_panel(486, 56, 390, 394, "OTHER AGENTS"))
    for j, s in enumerate(["Retinoids: tretinoin 0.1 %; recur on withdrawal", "Cyclosporine 8 mg/kg/day x 8 weeks", "Cyclosporine rinse 5 mL TID x 8 weeks", "Dapsone: severe erosive lesions", "PUVA: psoralen plus long-wave UVA", "Surgery, cryosurgery for solitary lesions", "Psychotherapy; avoid treating asymptomatic LP", "Histology: Civatte bodies, saw-tooth rete pegs", "DIF: subepithelial fibrinogen", "Erosive LP: F:M 2:1, age 50, malignancy 1-25 %"]):
        p.append(_t(681, 98 + j * 34, s, "#e2e8f0", 9.5))
    p.append('</svg>')
    return "".join(p)


def _svg_m09_gvhd():
    return _cols("LICHEN PLANUS VERSUS LICHENOID REACTION VERSUS GVHD (TOM p207-214)", [
        ("LICHEN PLANUS", ["Immune, T-cell mediated", "Bilateral reticular", "Band-like infiltrate", "Civatte bodies", "Steroids, retinoids, cyclosporine"]),
        ("LICHENOID REACTION", ["Drug, dental material, systemic disease", "Often unilateral", "Deep and superficial infiltrate", ("Gold, thiazides, ACE inhibitors, NSAIDs", "#fbbf24"), ("Stop the drug: resolves", "#bbf7d0")]),
        ("GVHD", ["Allogenic bone marrow graft", "Acute 1-2 weeks; chronic after 3 months", "Tongue, labial, buccal; xerostomia", ("Topical steroids; thalidomide", "#bbf7d0"), ("Prophylaxis: cyclosporine, prednisone", "#bbf7d0")])], h=400)


def _svg_m09_osmf():
    p = [_SVG_OPEN.format(w=940, h=480), _title(940, "ORAL SUBMUCOUS FIBROSIS: MOUTH OPENING GAUGE AND SIGNS (TOM p216-219)")]
    p.append(_panel(24, 50, 440, 410, "TABLE 9.2 MOUTH OPENING"))
    grades = [("I", 44, "#10b981", "no fibrosis"), ("II", 31, "#a3e635", "26-35 mm; blanched"), ("III", 20, "#f59e0b", "15-25 mm; vertical bands"), ("IV(a)", 8, "#ef4444", "2-15 mm; thick bands")]
    for i, (g, mm, c, s) in enumerate(grades):
        y = 96 + i * 58
        p.append(_t(52, y + 22, "Grade " + g, "#e2e8f0", 11, "start", "700"))
        p.append(f'<rect x="130" y="{y}" width="{mm * 5}" height="30" fill="{c}" opacity="0.85" rx="4"/>')
        p.append(_t(130 + mm * 5 + 8, y + 20, s, "#cbd5e1", 9.5, "start"))
    p.append(_t(244, 340, "Grade V(b): leukoplakia, lichen planus, malignant change", "#fca5a5", 10))
    p.append(_t(244, 370, "Khanna and Andrade groups I, II, III, IV A, IV B", "#93c5fd", 10))
    p.append(_t(244, 394, "Interincisal 26-35, 15-25, under 15 mm (groups II-IV A)", "#cbd5e1", 9.5))
    p.append(_panel(486, 50, 430, 410, "SIGNS AND AREAS"))
    for j, s in enumerate(["First: burning on spicy food (prodrome 2-5 years)", "Earliest sign: blanching, marble-like", "Vertical fibrous bands on buccal mucosa", "Circular band around rima oris; elliptical mouth", "Uvula: bud-like or hockey stick; soft palate 49 %", "Faucial pillars short; tonsils buried", "Tongue depapillated; protrusion limited", "Areca: arecoline raises collagen; tannin, catechin", "stabilize it", "Leukoplakia 6-8 times higher; WHO: predisposes"]):
        p.append(_t(701, 92 + j * 34, s, "#e2e8f0", 9.5))
    p.append('</svg>')
    return "".join(p)


def _svg_m09_osmf_mgmt():
    p = [_SVG_OPEN.format(w=900, h=470), _title(900, "OSMF MANAGEMENT LADDER AND DOSES (TOM p220-221)")]
    steps = [("1 Stop the habit; education", "#10b981"), ("2 Vitamin diet, iron, iodine-B complex (2 mL x 5)", "#a3e635"), ("3 Steroid injection with hyaluronidase; vitamin E", "#f59e0b"), ("4 Lycopene, pentoxifylline, placental extract, interferon gamma", "#f97316"), ("5 Physiotherapy, diathermy, cryosurgery", "#3b82f6"), ("6 Surgery: bands excision, tongue flap, laser, stent", "#ef4444")]
    for i, (s, c) in enumerate(steps):
        y = 54 + i * 62
        p.append(_box(40 + i * 18, y, 500, 44, s, c, 10.5))
    p.append(_panel(566, 54, 310, 396, "NUMBERS"))
    for j, s in enumerate(["Hydrocortisone 100 mg/day; local fortnightly", "Placentrax 2 mL x 5 regions, every 3 days x 15 d", "Lycopene 2000 mg x 3 months", "Pentoxifylline 400 mg TDS", "Surgery if opening under 1.5 cm", "Tongue mucosa immune to fibrosis", "Diathermy 20 W x 2450 cycles", "Stent: posterior vertical stops"]):
        p.append(_t(721, 98 + j * 36, s, "#e2e8f0", 9.5))
    p.append('</svg>')
    return "".join(p)


def _svg_m09_dc_lupus():
    return _cols("DYSKERATOSIS CONGENITA AND LUPUS ERYTHEMATOSUS (TOM p222-224)", [
        ("DYSKERATOSIS CONGENITA", ["Zinsser-Engman-Cole; DKC1", "Triad: leukoplakia, nail dystrophy, pigmentation", "Males, first decade", ("Age 14-20: ulcers, erythroplasia", "#fbbf24"), ("Age 20-30: erosive leukoplakia, carcinoma", "#fca5a5"), "Thrombocytopenia; pancytopenia", "Periodic check-up"]),
        ("DISCOID LUPUS", ["Skin and mucosa only; female 5:1", "Carpet tack extension", "Butterfly: malar and nose bridge", "Oral: erythema, white spots, radiating striae", "Sunscreen; steroid; antimalarial; retinoid"]),
        ("SYSTEMIC LUPUS", ["Multiorgan; female 8:1", "Wire loop kidney; Libman-Sacks", "Central red atrophy, 2-4 mm keratotic rim", "LE cell; lupus band test; Coombs", ("Check platelets; prophylaxis; avoid", "#fbbf24"), ("penicillin, sulfonamide, photosensitizing NSAID", "#fbbf24")])], h=420)


REGISTRY.update({
    "om_m09_precancer_leukoplakia_etiology": _svg_m09_precancer,
    "om_m09_leukoplakia_clinical_staging": _svg_m09_staging,
    "om_m09_leukoplakia_dd_management": _svg_m09_leuk_mgmt,
    "om_m09_erythroplakia_cis_actinic": _svg_m09_erythro,
    "om_m09_tobacco_associated_lesions": _svg_m09_tobacco,
    "om_m09_lichen_planus_etiology_clinical": _svg_m09_lp_clinical,
    "om_m09_lichen_planus_diagnosis_management": _svg_m09_lp_mgmt,
    "om_m09_gvhd_lichenoid_reaction": _svg_m09_gvhd,
    "om_m09_oral_submucous_fibrosis_clinical": _svg_m09_osmf,
    "om_m09_oral_submucous_fibrosis_management": _svg_m09_osmf_mgmt,
    "om_m09_dyskeratosis_congenita_lupus": _svg_m09_dc_lupus,
})

LAYMAN_ANALOGIES.update({
    "om_m09_precancer_leukoplakia_etiology": {"title": "Cracks in a Dam", "analogy": "A precancerous lesion is a visible crack in a dam wall, a precancerous condition is a dam built on weak ground: neither guarantees collapse, but both raise the risk sharply, and leukoplakia is the crack you can see and test."},
    "om_m09_leukoplakia_clinical_staging": {"title": "A Spot on a Fruit", "analogy": "Staging looks at the size of the spot (L), where on the fruit it sits (S), how it looks (C) and what is underneath when you cut it (P); a spot with a bad inside (P3 or P4) is stage 4 however small."},
    "om_m09_leukoplakia_dd_management": {"title": "Remove the Cause, Then Watch or Cut", "analogy": "Like a callus: remove the rubbing shoe, give it a few weeks, treat it gently, and cut it out if it will not go, then keep checking the area because the skin that grew one callus can grow another."},
    "om_m09_erythroplakia_cis_actinic": {"title": "The Red Flag Patch", "analogy": "A white patch is a thickened roof; a red patch has lost its roof and the raw lining shows through, which is why red is the more dangerous colour and why the red part of a mixed lesion is where you cut the biopsy."},
    "om_m09_tobacco_associated_lesions": {"title": "A Burnt Roof and a Pouch Under the Lip", "analogy": "Smoker's palate is the roof of the mouth scorched by heat, each red dot a swollen gland opening; a snuff pouch is mucosa soaked in chemicals where the tobacco sits. Remove the heat or the tobacco and both recover."},
    "om_m09_lichen_planus_etiology_clinical": {"title": "Friendly Fire", "analogy": "In lichen planus the body's own T cells mistake the basal skin cells for invaders and attack them, leaving a lace-like pattern of repair on the surface and, in the worst form, raw erosions."},
    "om_m09_lichen_planus_diagnosis_management": {"title": "Calming the Army", "analogy": "Treatment calms the immune attack: steroids lower the inflammation, cyclosporine silences the T cells, retinoids slow the keratin, and because steroids also let yeast grow you give an antifungal alongside."},
    "om_m09_gvhd_lichenoid_reaction": {"title": "Wrong Guest or Wrong Medicine", "analogy": "GVHD is a transplanted immune system attacking its new host; a lichenoid reaction is the host reacting to a drug or metal. Both look like lichen planus, so you find the guest or the medicine."},
    "om_m09_oral_submucous_fibrosis_clinical": {"title": "Mucosa Turning Into Leather", "analogy": "Betel nut makes the cells build collagen faster and stops it from being broken down, so the soft lining stiffens like a drying leather strap, first a few bands, then the whole cheek, until the mouth cannot open."},
    "om_m09_oral_submucous_fibrosis_management": {"title": "Loosening a Leather Strap", "analogy": "Stop tanning it (habit), soften it (steroid, hyaluronidase, antioxidants), stretch it (exercises, diathermy), and only if it has set solid cut the bands and cover with tongue mucosa, which never stiffens."},
    "om_m09_dyskeratosis_congenita_lupus": {"title": "Worn Telomere Clocks and a Misfiring Immune System", "analogy": "In dyskeratosis congenita the cell's lifespan clock (telomerase) is faulty, so skin, nails and mucosa wear out early; lupus is the opposite, an immune system that aims antibodies at the body's own cells and shows up on the cheeks as a butterfly."},
})

FLASHCARDS.update({
    "om_m09_precancer_leukoplakia_etiology": [
        {"q": "Precancerous lesion versus condition?", "a": "Lesion: altered tissue with higher cancer likelihood; condition: generalized state with increased risk (p193)."},
        {"q": "Risk of oral cancer in precancer?", "a": "69 times that of tobacco users without precancer (p193)."},
        {"q": "High-risk leukoplakia sites?", "a": "Floor of mouth, lateral or ventral tongue, soft palate (p194)."},
        {"q": "Snuff pH?", "a": "8.2 to 9.3 (p194)."},
        {"q": "Banoczy types?", "a": "Simplex, erosiva, verrucosa (p194)."}
    ],
    "om_m09_leukoplakia_clinical_staging": [
        {"q": "Commissural leukoplakia?", "a": "Triangular lesion extending about 2 cm from the commissure (p195)."},
        {"q": "Homogeneous and ulcerated percentages?", "a": "84 percent and 13 percent (p196-197)."},
        {"q": "Stage 4?", "a": "Any L, S, C with P3 or P4 (p199)."},
        {"q": "Malignant transformation range?", "a": "0.3 to 10 percent; women 6, men 3.9 (p199)."},
        {"q": "PVL features?", "a": "Female, non-tobacco, becomes verrucous or squamous carcinoma (p197)."}
    ],
    "om_m09_leukoplakia_dd_management": [
        {"q": "Vitamin A dosing?", "a": "4000 IU daily; therapeutic 75000 to 300000 IU for 3 months (p200)."},
        {"q": "13-cis-retinoic acid?", "a": "1.5 to 2 mg/kg x 3 months; relapse 0.5 mg/kg x 9 months (p200)."},
        {"q": "Cryosurgery cycle?", "a": "-20 C; freeze 1 min, thaw 5 min, repeat 2 to 3 times (p200)."},
        {"q": "When to proceed to surgery?", "a": "Conservative treatment fails by 3 months (p201)."},
        {"q": "Recall schedule?", "a": "Twice a year; re-biopsy at 5 to 6 months (p202)."}
    ],
    "om_m09_erythroplakia_cis_actinic": [
        {"q": "Why is erythroplakia red?", "a": "No surface keratin and enlarged capillaries close to the surface (p202)."},
        {"q": "Toluidine blue use?", "a": "1 percent; retained by malignant cells (p203)."},
        {"q": "Biopsy type?", "a": "Incisional, from red areas (p203)."},
        {"q": "Follow-up?", "a": "3-monthly year 1, 6-monthly 4 years, then annual (p203)."},
        {"q": "CIS histology?", "a": "Loss of polarity, sharp line of division, increased N/C ratio (p204)."}
    ],
    "om_m09_tobacco_associated_lesions": [
        {"q": "Cause of stomatitis nicotina?", "a": "Heat rather than tobacco (p204)."},
        {"q": "Dried mud appearance?", "a": "Fissured thickened palatal keratin (p205)."},
        {"q": "Reversal time?", "a": "Within 2 weeks of stopping; biopsy if persists 1 month (p205)."},
        {"q": "Snuff dipper cancer?", "a": "Verrucous carcinoma (p206)."},
        {"q": "NNN?", "a": "N-nitroso-nor-nicotine (p206)."}
    ],
    "om_m09_lichen_planus_etiology_clinical": [
        {"q": "Six Ps?", "a": "Planar, polygonal, purple, pruritic, papules, plaques (p207)."},
        {"q": "Commonest oral site and type?", "a": "Buccal mucosa 84 percent; reticular (p208)."},
        {"q": "Grinspan syndrome?", "a": "Lichen planus, diabetes mellitus, hypertension (p208)."},
        {"q": "Malignant transformation?", "a": "0.4 to 12.3 percent; India 0.4 (p209)."},
        {"q": "Kaliakatsou score 3?", "a": "White striae and erosion over 1 cm sq (p211)."}
    ],
    "om_m09_lichen_planus_diagnosis_management": [
        {"q": "Histology?", "a": "Civatte bodies, saw-tooth rete pegs, band-like infiltrate (p211)."},
        {"q": "DIF finding?", "a": "Subepithelial fibrinogen (p211)."},
        {"q": "Cyclosporine?", "a": "8 mg/kg/day x 8 weeks or 5 mL rinse TID (p212)."},
        {"q": "Table 9.1 Group III?", "a": "Erosive: immediate biopsy, intralesional steroid (p212)."},
        {"q": "Erosive LP malignant potential?", "a": "1 to 25 percent (p213)."}
    ],
    "om_m09_gvhd_lichenoid_reaction": [
        {"q": "Acute versus chronic GVHD?", "a": "1 to 2 weeks versus after 3 months (p213-214)."},
        {"q": "Drug for resistant chronic GVHD?", "a": "Thalidomide (p214)."},
        {"q": "Lichenoid reaction defined by?", "a": "Drug or systemic disease association and resolution on withdrawal (p214)."},
        {"q": "Lichenoid histology?", "a": "Deep and superficial lymphocyte infiltrate (p214)."}
    ],
    "om_m09_oral_submucous_fibrosis_clinical": [
        {"q": "Sushruta and Schwartz terms?", "a": "Vidhari; atrophica idiopathica mucosae oris (p215)."},
        {"q": "Earliest sign?", "a": "Blanching, marble-like (p216)."},
        {"q": "Mouth opening Grade II and III?", "a": "26-35 mm and 15-25 mm (p219)."},
        {"q": "Uvula changes?", "a": "Bud-like or hockey stick (p217)."},
        {"q": "WHO evidence?", "a": "Leukoplakia 6 to 8 times higher in OSMF (p220)."}
    ],
    "om_m09_oral_submucous_fibrosis_management": [
        {"q": "First step?", "a": "Stop the habit with education (p220)."},
        {"q": "Placentrax dose?", "a": "2 mL x 5 regions every 3 days for 15 days (p221)."},
        {"q": "Pentoxifylline and lycopene?", "a": "400 mg TDS; 2000 mg x 3 months (p221)."},
        {"q": "Why tongue flap?", "a": "Vascular and tongue mucosa is immune to fibrosis (p221)."},
        {"q": "Oral stent?", "a": "Acrylic with posterior vertical stops (p221)."}
    ],
    "om_m09_dyskeratosis_congenita_lupus": [
        {"q": "Dyskeratosis congenita triad?", "a": "Oral leukoplakia, nail dystrophy, skin pigmentation (p222)."},
        {"q": "DLE versus SLE sex ratio?", "a": "5:1 versus 8:1 female (p222-223)."},
        {"q": "Wire loop lesion?", "a": "Glomerular capillary fibrinoid thickening in SLE (p223)."},
        {"q": "Lupus band test?", "a": "IgG, IgM or complement in skin (p224)."},
        {"q": "Dental precautions in SLE?", "a": "Platelet count, endocarditis prophylaxis, avoid penicillin and sulfonamide, avoid elective surgery (p224)."}
    ],
})


# ---------------------------------------------------------------- TOM Chapter 14
import textwrap as _tw


def _wrap(cx, y, items, chars=46, size=10, step=15, gap=5):
    """Centred text lines, wrapped to the panel width. Items are strings or (string, colour)."""
    out = []
    for it in items:
        txt, col = it if isinstance(it, tuple) else (it, "#e2e8f0")
        for ln in _tw.wrap(txt, chars):
            out.append(_t(cx, y, ln, col, size))
            y += step
        y += gap
    return "".join(out)


def _open14(h, title):
    return [_SVG_OPEN.format(w=900, h=h), _title(900, title)]


def _cell(x, y, w=22, h=18, fill="#24406f", nucleus=True):
    n = f'<circle cx="{x + w / 2}" cy="{y + h / 2}" r="3.4" fill="#93c5fd"/>' if nucleus else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{fill}" stroke="#60a5fa" stroke-width="1"/>{n}'


def _cells(x, y, cols, rows, fill="#24406f"):
    return "".join(_cell(x + c * 24, y + r * 20, fill=fill) for r in range(rows) for c in range(cols))


def _svg_m14_definitions():
    p = _open14(470, "VESICLE, BULLA, EROSION, ULCER AND BURKET'S GROUPS (TOM p380-382)")
    base = '<rect x="{x}" y="185" width="196" height="34" fill="#3b1f35"/>'
    names = [("VESICLE", "Clear fluid, under 1 cm"), ("BULLA", "Clear fluid, over 1 cm"), ("EROSION", "Superficial, within epithelium"), ("ULCER", "Epidermal layer lost")]
    for i, (n, cap) in enumerate(names):
        x = 24 + i * 215
        p.append(_panel(x, 50, 206, 200, n))
        p.append(base.format(x=x + 5))
        l, r = x + 5, x + 201
        if n == "VESICLE":
            p.append(f'<path d="M{l} 150 H{l + 70} Q{l + 98} 112 {l + 126} 150 H{r} V185 H{l} Z" fill="#24406f" stroke="#60a5fa"/><ellipse cx="{l + 98}" cy="153" rx="20" ry="14" fill="#7dd3fc"/>')
        elif n == "BULLA":
            p.append(f'<path d="M{l} 150 H{l + 28} Q{l + 98} 74 {l + 168} 150 H{r} V185 H{l} Z" fill="#24406f" stroke="#60a5fa"/><ellipse cx="{l + 98}" cy="148" rx="54" ry="24" fill="#7dd3fc"/>')
        elif n == "EROSION":
            p.append(f'<path d="M{l} 150 H{l + 50} Q{l + 98} 184 {l + 146} 150 H{r} V185 H{l} Z" fill="#24406f" stroke="#60a5fa"/><path d="M{l + 50} 150 Q{l + 98} 184 {l + 146} 150" fill="none" stroke="#ef4444" stroke-width="4"/>')
        else:
            p.append(f'<path d="M{l} 150 H{l + 50} L{l + 64} 185 H{l} Z M{r} 150 H{l + 146} L{l + 132} 185 H{r} Z" fill="#24406f" stroke="#60a5fa"/><path d="M{l + 60} 186 Q{l + 98} 214 {l + 136} 186 Z" fill="#fbbf24"/>')
            p.append(_t(x + 103, 214, "necrotic surface", "#fde68a", 8.5))
        p.append(_t(x + 103, 238, cap, "#fbbf24", 10))
    p.append(_t(450, 276, "BURKET'S CLASSIFICATION", _ACCENT_TEXT, 12, weight="700"))
    groups = [("Acute multiple", "Herpetic stomatitis, erythema multiforme, zoster, CMV, Coxsackie, NUG, allergy", "#ef4444"),
              ("Chronic", "Pemphigus, pemphigoid, epidermolysis bullosa, linear IgA, paraneoplastic", "#a78bfa"),
              ("Recurrent", "Recurrent aphthous stomatitis, Behcet's disease", "#f59e0b"),
              ("Single", "Traumatic, eosinophilic, histoplasmosis, blastomycosis, mucormycosis", "#10b981")]
    for i, (g, m, c) in enumerate(groups):
        x = 24 + i * 215
        p.append(_box(x, 290, 206, 30, g, c, 11))
        p.append(_wrap(x + 103, 340, [m], 34, 9.5, 14))
    p.append(_box(24, 410, 420, 36, "SHORT-TERM: less than three weeks", "#10b981", 11))
    p.append(_box(456, 410, 420, 36, "PERSISTENT: more than three weeks (exclude carcinoma)", "#ef4444", 11))
    p.append('</svg>')
    return "".join(p)


def _svg_m14_trauma():
    p = _open14(450, "ULCERS ASSOCIATED WITH TRAUMA (TOM p382-383)")
    p.append(_panel(24, 50, 274, 380, "TRAUMATIC ULCER"))
    p.append('<path d="M110 90 h100 l-10 60 l-22 34 l-14 -28 l-20 20 l-22 -26 Z" fill="#e2e8f0" stroke="#94a3b8"/>')
    p.append(_t(160, 112, "sharp tooth", "#0b1329", 10))
    p.append('<rect x="44" y="222" width="234" height="60" rx="8" fill="#7f1d3a"/><ellipse cx="161" cy="246" rx="60" ry="20" fill="#ef4444"/><ellipse cx="161" cy="246" rx="52" ry="15" fill="#cbd5e1"/>')
    p.append(_t(161, 250, "grayish slough", "#0b1329", 9.5))
    p.append(_t(161, 276, "narrow red border", "#fecaca", 9.5))
    p.append(_wrap(161, 306, ["Single; round, oval or elliptical", "Flat or slightly depressed; red raw base", ("Heals in 5 to 10 days", "#bbf7d0"), "Repeated trauma: crater-like ulcer"], 44))
    p.append(_panel(313, 50, 274, 380, "MANAGEMENT LADDER"))
    steps = [("1. Remove the cause", "#10b981"), ("2. Dyclonine HCl for pain", "#3b82f6"), ("3. Persistent: triamcinolone in base", "#f59e0b"), ("4. No response: excise completely", "#ef4444"), ("5. Entire tissue to histopathology", "#a78bfa")]
    for i, (s, c) in enumerate(steps):
        p.append(_box(333, 90 + i * 62, 234, 40, s, c, 10.5))
        if i < 4:
            p.append(_line(450, 130 + i * 62, 450, 152 + i * 62, c))
    p.append(_panel(602, 50, 274, 380, "SPECIAL SITES"))
    p.append('<path d="M660 190 Q660 90 739 90 Q818 90 818 190 Z" fill="#7f1d3a" stroke="#fda4af" stroke-width="2"/><line x1="664" y1="158" x2="814" y2="158" stroke="#fda4af" stroke-dasharray="4,3"/><circle cx="712" cy="130" r="9" fill="#e2e8f0" stroke="#ef4444" stroke-width="2"/><circle cx="739" cy="175" r="9" fill="#ef4444"/>')
    p.append(_t(766, 134, "hard palate", "#fecaca", 9))
    p.append(_t(776, 179, "soft palate", "#fecaca", 9))
    p.append(_wrap(739, 218, [("White dot: anesthetic necrosis", "#e2e8f0"), "Rapid or excess injection, vasoconstrictor; delayed healing; bone may sequestrate", ("Red dot: fellatio lesion", "#fca5a5"), ("Floor of mouth: cunnilingus lesion", "#fbbf24"), "Taut frenum rubs on mandibular incisors; horizontal ulcer, linear fibrous hyperplasia", ("No treatment needed", "#bbf7d0")], 44))
    p.append('</svg>')
    return "".join(p)


def _svg_m14_aphthae():
    p = _open14(470, "APHTHOUS ULCERS: THREE TYPES AND PREDISPOSING FACTORS (TOM p383-385)")
    data = [("MINOR (CANKER SORE)", ["0.3 to 1 cm, oval", "10 to 14 days", "Non-keratinized mucosa", ("No scar", "#bbf7d0")]),
            ("MAJOR (SUTTON'S DISEASE)", ["Over 1 cm, up to 5 cm; crater form", "10 to 40 days", "Both mucosal types", ("Heals with scar", "#fca5a5")]),
            ("HERPETIFORM", ["Pinhead, under 0.5 cm, up to 100", "Continuous for 1 to 3 years", "Both mucosal types; older, female", ("Not a herpes infection", "#fbbf24")])]
    for i, (h, ls) in enumerate(data):
        x = 24 + i * 289
        c = x + 137
        p.append(_panel(x, 50, 274, 240, h))
        p.append(f'<rect x="{x + 22}" y="84" width="230" height="100" rx="10" fill="#7f1d3a"/>')
        if i == 0:
            p.append(f'<ellipse cx="{c}" cy="134" rx="21" ry="16" fill="#ef4444"/><ellipse cx="{c}" cy="134" rx="15" ry="11" fill="#e5e7eb"/>')
        elif i == 1:
            p.append(f'<path d="M{c - 62} 134 Q{c - 44} 92 {c} 100 Q{c + 50} 92 {c + 62} 130 Q{c + 50} 176 {c} 168 Q{c - 50} 176 {c - 62} 134 Z" fill="#e5e7eb" stroke="#ef4444" stroke-width="7"/>')
        else:
            for k in range(26):
                cx = c - 88 + (k * 37) % 180
                cy = 98 + (k * 23) % 74
                p.append(f'<circle cx="{cx}" cy="{cy}" r="4" fill="#e5e7eb" stroke="#ef4444" stroke-width="2"/>')
        p.append(_wrap(c, 206, ls, 46))
    p.append(_t(450, 316, "PREDISPOSING FACTORS (IDIOPATHIC DISEASE)", _ACCENT_TEXT, 12, weight="700"))
    f = [("Immune: T-cell mediated", "#ef4444"), ("Genetic: HLA-B51, 40 percent", "#a78bfa"), ("L-form Streptococcus", "#f59e0b"), ("B12, folic acid, iron", "#10b981"), ("Menstruation; stress", "#3b82f6"), ("Stopping smoking", "#f97316"), ("Food or drug allergy", "#14b8a6"), ("Crohn's, celiac disease", "#eab308")]
    for i, (s, c) in enumerate(f):
        p.append(_box(24 + (i % 4) * 215, 332 + (i // 4) * 46, 206, 34, s, c, 10.5))
    p.append(_t(450, 446, "Prodrome 24 to 48 hours, enlarges over 48 to 72 hours, 2 to 6 lesions per episode; pregnancy brings remission", "#fbbf24", 10.5))
    p.append('</svg>')
    return "".join(p)


def _svg_m14_aph_mgmt():
    p = _open14(480, "MANAGEMENT OF APHTHOUS ULCER AND BEHCET'S CRITERIA (TOM p386-387)")
    p.append(_panel(24, 50, 500, 410, "TREATMENT LADDER"))
    steps = [("1. Correct the cause", "Vitamin B12, ferritin, folate, iron", "#10b981"),
             ("2. Topical steroid", "Triamcinolone 0.1 percent, 3 to 4 times daily", "#3b82f6"),
             ("3. Topical adjuncts", "Lidocaine 2 percent; tetracycline 250 mg per 30 mL x 4", "#14b8a6"),
             ("4. Intralesional", "Triamcinolone 0.1 to 0.5 mL per lesion (major)", "#f59e0b"),
             ("5. Systemic steroid", "Prednisolone 20 to 30 mg/day, 4 to 8 days", "#f97316"),
             ("6. Severe", "IV pulse 100 mg/day for 3 days", "#ef4444"),
             ("7. Laser or cautery", "Nd:YAG, CO2; silver nitrate 1 to 2 percent", "#a78bfa")]
    for i, (a, b, c) in enumerate(steps):
        y = 84 + i * 48
        p.append(_box(40, y, 150, 36, a, c, 10.5))
        p.append(_t(202, y + 22, b, "#e2e8f0", 10.5, "start"))
    p.append(_t(274, 440, "Topical treatment does not prevent recurrence", "#fbbf24", 10.5))
    p.append(_panel(540, 50, 336, 410, "BEHCET'S DISEASE (ISG)"))
    p.append('<g fill="#24406f" stroke="#60a5fa" stroke-width="1.5"><circle cx="610" cy="118" r="24"/><rect x="584" y="146" width="52" height="96" rx="14"/><rect x="560" y="150" width="18" height="84" rx="9"/><rect x="642" y="150" width="18" height="84" rx="9"/><rect x="586" y="246" width="21" height="104" rx="9"/><rect x="613" y="246" width="21" height="104" rx="9"/></g>')
    marks = [(618, 113, "C. Eye: uveitis, vasculitis", 104, "#38bdf8"), (610, 129, "A. Mouth: 3 times in 12 months", 136, "#ef4444"), (651, 205, "E. Pathergy test positive", 200, "#a78bfa"), (610, 240, "B. Genital aphthae or scar", 244, "#f59e0b"), (624, 312, "D. Skin: erythema nodosum-like", 306, "#10b981")]
    for (mx, my, lab, ly, c) in marks:
        p.append(f'<circle cx="{mx}" cy="{my}" r="5" fill="{c}"/>')
        p.append(_line(mx + 5, my, 676, ly, c, True))
        p.append(_t(680, ly + 4, lab, "#e2e8f0", 10, "start"))
    p.append(_box(560, 372, 296, 34, "DIAGNOSIS: A plus 2 or more of B, C, D, E", "#fbbf24", 11))
    p.append(_t(708, 430, "Oral ulcers in 99 to 100 percent of patients", "#cbd5e1", 10.5))
    p.append('</svg>')
    return "".join(p)


def _svg_m14_allergy():
    p = _open14(470, "ALLERGIC ORAL REACTIONS: MECHANISM MAP (TOM p387-391)")
    p.append(_panel(24, 50, 274, 400, "DRUG ALLERGY (MEDICAMENTOSA)"))
    p.append(_box(96, 84, 130, 30, "Drug", "#e2e8f0", 11))
    p.append(_line(161, 114, 95, 140) + _line(161, 114, 228, 140))
    p.append(_box(36, 140, 118, 34, "Hapten: immune", "#ef4444", 10) + _box(168, 140, 118, 34, "Direct mast cell", "#f59e0b", 10))
    p.append(_wrap(95, 194, ["IgE", "Cytotoxic", "Immune complex"], 22) + _wrap(227, 194, ["Overdose", "Toxicity", "Side effect"], 22))
    p.append(_wrap(161, 272, [("Erythema to extensive erosion", "#e2e8f0"), ("Fixed reaction: same site each time", "#fbbf24"), "Stop drug; antihistamine; topical steroid", "Prednisone 10 to 20 mg/day, 1 to 2 weeks", ("Anaphylactic stomatitis: adrenaline", "#fca5a5")], 44))
    p.append(_panel(313, 50, 274, 400, "CONTACT ALLERGY (VENENATA)"))
    p.append(_box(333, 84, 234, 30, "Delayed hypersensitivity", "#a78bfa", 11))
    p.append('<rect x="340" y="136" width="220" height="70" rx="10" fill="#c08457"/><rect x="420" y="150" width="60" height="42" rx="6" fill="#ef4444"/><rect x="426" y="156" width="48" height="30" rx="4" fill="#e2e8f0"/>')
    p.append(_t(450, 175, "patch", "#0b1329", 10))
    p.append(_t(450, 226, "Upper back, 48 hours, persistent erythema", "#fbbf24", 10))
    p.append(_wrap(450, 254, ["Amalgam: lichenoid reaction on cheek and lateral tongue", "Gingiva: plasma cell gingivitis", "Acute: erosion. Chronic: white hyperkeratosis", ("Remove the allergen", "#bbf7d0"), "Severe: prednisolone 20 to 30 mg/day"], 44))
    p.append(_panel(602, 50, 274, 400, "ANGIOEDEMA (QUINCKE'S)"))
    p.append('<path d="M660 122 Q700 88 739 108 Q778 88 818 122 Q778 134 739 128 Q700 134 660 122 Z" fill="#fb7185"/><path d="M660 122 Q739 146 818 122 Q800 186 739 188 Q678 186 660 122 Z" fill="#f43f5e"/>')
    p.append(_t(739, 210, "smooth, diffuse puffy lip", "#fecdd3", 10))
    p.append(_wrap(739, 238, ["Food allergy, physical stimuli: histamine", "ACE inhibitors: bradykinin", "Hereditary: complement pathway", ("Lasts 24 to 36 hours", "#fbbf24"), ("Danger: edema of the glottis", "#fca5a5"), "Antihistamine 50 to 75 mg", ("Severe: IM epinephrine", "#bbf7d0")], 44))
    p.append('</svg>')
    return "".join(p)


def _svg_m14_em():
    p = _open14(460, "ERYTHEMA MULTIFORME: TARGET LESION, LIP AND TYPES (TOM p391-393)")
    p.append(_panel(24, 50, 274, 390, "TARGET (BULL'S EYE) LESION"))
    p.append('<rect x="44" y="84" width="234" height="190" rx="10" fill="#d6a77a"/><circle cx="161" cy="179" r="80" fill="#dc2626"/><circle cx="161" cy="179" r="54" fill="#fbcfe8"/><circle cx="161" cy="179" r="26" fill="#7f1d1d"/>')
    p.append(_t(161, 183, "bulla", "#ffffff", 10) + _t(161, 142, "edema", "#7f1d1d", 10) + _t(161, 114, "erythema", "#ffffff", 10))
    p.append(_wrap(161, 298, ["Central bulla or pale clearing area", "Then edema, then band of erythema", "Hands, feet, elbows, knees; symmetric", "Lesions 0.5 to 2 cm", ("Nikolsky's sign negative", "#bbf7d0")], 44))
    p.append(_panel(313, 50, 274, 390, "LIP: HEMORRHAGIC CRUSTING"))
    p.append('<path d="M345 150 Q400 100 450 128 Q500 100 555 150 Q500 160 450 154 Q400 160 345 150 Z" fill="#e11d48"/><path d="M345 150 Q450 176 555 150 Q530 222 450 224 Q370 222 345 150 Z" fill="#be123c"/><g fill="#3f0d12"><ellipse cx="392" cy="136" rx="14" ry="6"/><ellipse cx="486" cy="134" rx="18" ry="6"/><ellipse cx="410" cy="190" rx="22" ry="9"/><ellipse cx="470" cy="200" rx="26" ry="9"/><ellipse cx="516" cy="178" rx="13" ry="7"/></g>')
    p.append(_wrap(450, 254, ["Bullae on erythematous base break rapidly", "Large, irregular, deep, bleed freely", "Blood tinged saliva drools", ("Gingiva rarely involved", "#fbbf24"), "Skin and mouth together in 45 percent"], 44))
    p.append(_panel(602, 50, 274, 390, "MINOR VERSUS MAJOR"))
    p.append(_t(672, 98, "MINOR", "#10b981", 11, weight="700") + _t(806, 98, "MAJOR", "#ef4444", 11, weight="700"))
    rows = [("Herpes simplex", "Drugs"), ("One mucosal site", "Two or more sites"), ("Skin under 10 percent", "Skin under 10 percent"), ("Heals up to 3 weeks", "Heals up to 6 weeks"), ("Prednisolone", "Prednisolone"), ("20 to 40 mg/day", "40 to 80 mg/day"), ("4 to 6 days", "taper 2 to 3 weeks")]
    for i, (a, b) in enumerate(rows):
        y = 126 + i * 30
        p.append(_t(672, y, a, "#e2e8f0", 10) + _t(806, y, b, "#e2e8f0", 10))
    p.append(_line(739, 90, 739, 316))
    p.append(_wrap(739, 346, [("HSV recurrences: acyclovir 400 mg twice a day for 4 to 6 months", "#fbbf24"), "Cells: CD8 T lymphocytes, macrophages; keratinocyte apoptosis"], 44))
    p.append('</svg>')
    return "".join(p)


def _svg_m14_sjs():
    p = _open14(440, "SJS TO TEN: BODY SURFACE SCALE AND PATHOGENESIS (TOM p393-395)")
    p.append(_t(450, 66, "EPIDERMAL INVOLVEMENT (PERCENT OF BODY SURFACE)", _ACCENT_TEXT, 12, weight="700"))
    p.append('<rect x="60" y="84" width="130" height="46" fill="#f59e0b"/><rect x="190" y="84" width="260" height="46" fill="#f97316"/><rect x="450" y="84" width="390" height="46" fill="#dc2626"/>')
    p.append(_t(125, 112, "SJS", "#0b1329", 13, weight="700") + _t(320, 112, "OVERLAP", "#0b1329", 13, weight="700") + _t(645, 112, "TEN (LYELL'S DISEASE)", "#ffffff", 13, weight="700"))
    p.append(_t(60, 150, "0") + _t(190, 150, "10") + _t(450, 150, "30") + _t(836, 150, "over 30"))
    p.append(_wrap(125, 176, ["Atypical flat targets", "Widespread, multiple mucosae", ("Mortality 1 to 5 percent", "#fbbf24")], 30))
    p.append(_wrap(320, 176, ["No typical target lesions", "Flat atypical targets"], 40))
    p.append(_wrap(645, 176, ["Large epidermal sheets, as if badly scalded", ("Mortality 25 to 35 percent", "#fca5a5")], 60))
    p.append(_t(450, 262, "PATHWAY", _ACCENT_TEXT, 12, weight="700"))
    steps = [("Culprit drug", "#e2e8f0"), ("CD8 T-cells", "#a78bfa"), ("FasL, granulysin, TNF", "#ef4444"), ("Keratinocyte apoptosis", "#f59e0b"), ("Skin sloughs", "#dc2626")]
    for i, (s, c) in enumerate(steps):
        x = 24 + i * 174
        p.append(_box(x, 278, 156, 38, s, c, 10.5))
        if i < 4:
            p.append(_line(x + 156, 297, x + 174, 297, c))
    p.append(_t(450, 346, "Drugs: allopurinol, barbiturates, carbamazepine, NSAIDs, penicillin, phenytoin, sulfonamides", "#e2e8f0", 10.5))
    p.append(_t(450, 370, "Flu-like prodrome 1 to 3 days; mucosa in 85 to 95 percent; Nikolsky's sign positive", "#e2e8f0", 10.5))
    p.append(_t(450, 400, "Withdraw the drug; hospital or burn center; fluids and electrolytes; steroids; IV immunoglobulin", "#bbf7d0", 10.5))
    p.append('</svg>')
    return "".join(p)


def _svg_m14_pv():
    p = _open14(470, "PEMPHIGUS VULGARIS: SUPRABASILAR SPLIT AND IMMUNOFLUORESCENCE (TOM p396-398)")
    p.append(_panel(24, 50, 420, 400, "HISTOLOGY"))
    p.append('<path d="M44 128 H432 V148 H44 Z" fill="#1e3a5f"/>')
    p.append(_cells(46, 130, 16, 3))
    p.append('<rect x="44" y="192" width="388" height="64" fill="#0e7490" opacity="0.45"/>')
    for (cx, cy) in [(90, 214), (150, 232), (214, 212), (276, 234), (338, 214), (392, 232)]:
        p.append(f'<circle cx="{cx}" cy="{cy}" r="11" fill="#24406f" stroke="#7dd3fc" stroke-width="1.5"/><circle cx="{cx}" cy="{cy}" r="5.5" fill="#c4b5fd"/>')
    for c in range(16):
        p.append(_cell(46 + c * 24, 258, 18, 26, "#31558f"))
    p.append('<rect x="44" y="286" width="388" height="5" fill="#fbbf24"/><rect x="44" y="291" width="388" height="34" fill="#3b1f35"/>')
    p.append(_t(234, 98, "Roof: spinous layer", "#cbd5e1", 10) + _t(234, 116, "Blister with free floating Tzanck cells below it", "#7dd3fc", 10))
    p.append(_t(234, 312, "connective tissue, scant inflammation", "#fecdd3", 10))
    p.append(_wrap(234, 350, [("Basal cells stay on the basal lamina: tombstone row", "#fbbf24"), "Split just above the basal layer (acantholysis)", "IgG against Dsg3; half also against Dsg1", "IgG4 in active disease, IgG1 in remission"], 66))
    p.append(_panel(460, 50, 416, 400, "DIRECT IMMUNOFLUORESCENCE"))
    p.append('<rect x="490" y="86" width="356" height="150" fill="#04120a"/>')
    for r in range(5):
        for c in range(10):
            x = 494 + c * 35 + (17 if r % 2 else 0)
            if x < 815:
                p.append(f'<rect x="{x}" y="{90 + r * 28}" width="32" height="25" rx="8" fill="#052e16" stroke="#4ade80" stroke-width="2.5"/>')
    p.append(_t(668, 256, "IgG and complement on every keratinocyte surface: net pattern", "#86efac", 10))
    p.append(_t(668, 288, "NIKOLSKY'S SIGN", _ACCENT_TEXT, 11.5, weight="700"))
    p.append(_wrap(668, 310, ["Lateral pressure removes the upper epidermis", ("Wet base: active disease", "#fca5a5"), ("Dry base: re-epithelization", "#bbf7d0"), "Asboe-Hansen: vertical pressure, blister spreads", ("Biopsy an intact blister under 24 hours old", "#fbbf24"), "IIF: patient's serum on monkey esophagus"], 64))
    p.append('</svg>')
    return "".join(p)


def _svg_m14_variants():
    p = _open14(490, "VARIANTS OF PEMPHIGUS: ANTIGEN AND HALLMARK (TOM p395-398, p403)")
    p.append(_box(350, 48, 200, 34, "PEMPHIGUS", "#e2e8f0", 12))
    v = [("VEGETANS", "Variant of vulgaris", ["Neumann: bullae", "Hallopeau: pustules", "Vegetations, eosinophils"], "#10b981"),
         ("FOLIACEOUS", "Dsg1", ["Scales; mouth rarely involved", "Brazilian: endemic", "Erythematosus: Senear-Usher"], "#3b82f6"),
         ("PARANEOPLASTIC", "Desmoplakin", ["Lymphoma, thymoma, CLL", "Palmar and plantar bullae", "Lung in up to 40 percent"], "#ef4444"),
         ("IgA", "Dsg2", ["IgA autoantibodies", "Desmosomal junction"], "#a78bfa"),
         ("DRUG-INDUCED", "Chemical group", ["Thiol: captopril, penicillamine", "Phenol: aspirin, rifampin", "Neither: NSAIDs, glibenclamide"], "#f59e0b")]
    for i, (n, a, ls, c) in enumerate(v):
        x = 20 + i * 174
        p.append(_line(450, 82, x + 82, 112, c))
        p.append(_box(x, 112, 164, 32, n, c, 10.5))
        p.append(_t(x + 82, 164, a, "#fbbf24", 10, weight="700"))
        p.append(_wrap(x + 82, 184, ls, 29, 9.5, 13, 4))
    p.append(_panel(24, 272, 852, 200, "FAMILIAL BENIGN CHRONIC PEMPHIGUS (HAILEY-HAILEY DISEASE)"))
    offs = [(0, 0), (5, -4), (-3, 3), (4, 5), (-4, -3), (3, 2), (-2, 5), (5, -2)]
    for r in range(4):
        for c in range(10):
            dx, dy = offs[(r * 3 + c) % 8]
            p.append(_cell(56 + c * 36 + dx + (10 if r % 2 else 0), 312 + r * 30 + dy, 28, 20))
    p.append(_t(236, 456, "Dilapidated brick wall: some bridges persist", "#fbbf24", 10))
    p.append(_wrap(660, 318, ["Autosomal dominant; adolescents and young adults", "Axillae, groin, neck, genital area", "Worse with heat and sweating, better in cold weather", ("Nikolsky's sign positive; heals in the center", "#fca5a5"), "Mouth: crops of vesicles, raw eroded areas", ("Antibiotics, aluminium acetate, intermittent steroid", "#bbf7d0")], 62))
    p.append('</svg>')
    return "".join(p)


def _svg_m14_pem_mgmt():
    p = _open14(470, "PEMPHIGUS: STEROID LADDER, TAPER AND ADJUVANTS (TOM p399-400)")
    p.append(_panel(24, 50, 500, 400, "PREDNISOLONE COURSE"))
    p.append(_line(84, 330, 500, 330) + _line(84, 330, 84, 90))
    p.append('<path d="M84 210 H140 V170 H190 V120 H270 L330 225 L390 276 L490 312" fill="none" stroke="#f59e0b" stroke-width="3"/>')
    p.append(_t(74, 214, "40-60", "#e2e8f0", 9, "end") + _t(74, 174, "60-100", "#e2e8f0", 9, "end") + _t(74, 124, "over 100", "#fca5a5", 9, "end") + _t(74, 100, "mg/day", "#94a3b8", 9, "end"))
    p.append(_t(230, 108, "pulse IV above 100 mg/day", "#fca5a5", 10))
    p.append(_t(390, 208, "50 percent cut every 2 weeks", "#bbf7d0", 10) + _t(436, 262, "slower below 20 mg", "#bbf7d0", 10))
    p.append(_t(292, 350, "time", "#94a3b8", 10))
    p.append(_wrap(274, 374, ["No response in 5 to 7 days: raise by 50 to 100 percent", "Blistering stops in 2 to 3 weeks; healing in 6 to 8 weeks", ("Pulse: methylprednisolone 250 to 1000 mg, 1 to 5 days", "#fbbf24")], 74))
    p.append(_panel(540, 50, 336, 400, "ADJUVANTS"))
    a = [("Azathioprine", "1 to 3 mg/kg"), ("Cyclophosphamide", "100 mg oral"), ("Mycophenolate mofetil", "2 to 2.5 g/day"), ("Methotrexate", "12 mg weekly"), ("Tetracycline", "2 g/day"), ("Nicotinamide", "1 to 1.5 g/day"), ("IV immunoglobulin", "every 2 to 4 weeks"), ("Plasma exchange", "with immunosuppression"), ("Photopheresis", "2-day cycles, 2 or more")]
    for i, (d, s) in enumerate(a):
        y = 92 + i * 30
        p.append(f'<rect x="552" y="{y - 15}" width="312" height="24" rx="5" fill="#13223e"/>')
        p.append(_t(562, y + 1, d, "#93c5fd", 10, "start", "700") + _t(854, y + 1, s, "#e2e8f0", 10, "end"))
    p.append(_wrap(708, 382, [("Topical: betamethasone 0.5 mg in 10 mL water", "#fbbf24"), "Treat oral candidiasis", ("Maintain on the minimum dose", "#bbf7d0")], 52))
    p.append('</svg>')
    return "".join(p)


def _svg_m14_pemphigoid():
    p = _open14(480, "PEMPHIGOID: SUBEPITHELIAL SPLIT AND LINEAR DEPOSIT (TOM p400-403)")
    p.append(_panel(24, 50, 420, 270, "HISTOLOGY AND IMMUNE DEPOSIT"))
    p.append(_cells(46, 84, 16, 4))
    p.append('<rect x="44" y="166" width="388" height="5" fill="#4ade80"/>')
    p.append('<rect x="44" y="171" width="388" height="56" fill="#0e7490" opacity="0.5"/><rect x="44" y="227" width="388" height="5" fill="#4ade80"/><rect x="44" y="232" width="388" height="34" fill="#3b1f35"/>')
    p.append(_t(234, 204, "blister below the whole epithelium, no Tzanck cells", "#cffafe", 10.5))
    p.append(_t(234, 253, "lymphocytes, histiocytes, eosinophils", "#fecdd3", 10))
    p.append(_t(234, 286, "Green line: IgG and C3 at the basement membrane zone", "#86efac", 10.5))
    p.append(_t(234, 306, "Schematic; the split is in the lamina lucida region", "#94a3b8", 9.5))
    p.append(_panel(460, 50, 416, 270, "HEMIDESMOSOME ANTIGENS"))
    p.append('<rect x="490" y="86" width="250" height="70" fill="#24406f" stroke="#60a5fa"/><rect x="490" y="156" width="250" height="40" fill="#13223e"/><rect x="490" y="196" width="250" height="16" fill="#fbbf24"/><rect x="490" y="212" width="250" height="40" fill="#3b1f35"/>')
    for x in (540, 612, 684):
        p.append(f'<rect x="{x - 16}" y="140" width="32" height="12" rx="4" fill="#f472b6"/><rect x="{x - 3}" y="134" width="6" height="62" fill="#4ade80"/>')
    p.append(_t(615, 114, "basal cell", "#e2e8f0", 10) + _t(615, 236, "connective tissue", "#fecdd3", 10))
    p.append(_t(750, 150, "BP 230: plaque", "#f9a8d4", 10, "start") + _t(750, 180, "BP 180: crosses", "#86efac", 10, "start") + _t(750, 208, "lamina densa", "#fbbf24", 10, "start") + _t(577, 180, "lamina lucida", "#cbd5e1", 9))
    p.append(_t(668, 286, "Mucous membrane type: IgG 97, C3 78, IgA 27, IgM 12 percent", "#e2e8f0", 10))
    p.append(_panel(24, 332, 420, 130, "BULLOUS PEMPHIGOID"))
    p.append(_wrap(234, 374, ["Over 60; pruritus, then thick-walled bullae on scalp and limbs", ("Nikolsky's sign negative; self-limited, up to 5 years", "#fbbf24"), "Prednisolone 40 to 80 mg/day, then alternate day"], 70))
    p.append(_panel(460, 332, 416, 130, "MUCOUS MEMBRANE (CICATRICIAL) PEMPHIGOID"))
    p.append(_wrap(668, 374, ["Over 50, female 2:1; desquamative gingivitis", ("Eye: symblephron, entropion, trichiasis, blindness", "#fca5a5"), "Steroid in mouth guard; 30 to 60 mg/day; dapsone if no G6PD defect"], 70))
    p.append('</svg>')
    return "".join(p)


def _svg_m14_dh():
    p = _open14(450, "IgA PATTERNS: DERMATITIS HERPETIFORMIS VERSUS LINEAR IgA DISEASE (TOM p399, p403-404)")
    wave = "M{a} 170 q20 -44 40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0"
    for i, a in enumerate((44, 482)):
        p.append(_panel(a - 20, 50, 414, 380, "DERMATITIS HERPETIFORMIS" if i == 0 else "LINEAR IgA DISEASE"))
        p.append(f'<rect x="{a}" y="88" width="360" height="140" fill="#04120a"/>')
        d = wave.format(a=a)
        p.append(f'<path d="{d} V88 H{a} Z" fill="#0f2a4a"/>')
        if i:
            p.append(f'<path d="{d}" fill="none" stroke="#4ade80" stroke-width="5"/>')
        else:
            p.append(f'<path d="{d}" fill="none" stroke="#334155" stroke-width="2"/>')
            for k in range(5):
                for j, (dx, dy) in enumerate([(12, -13), (18, -19), (24, -17), (29, -10), (15, -7), (22, -9), (10, -4), (28, -3)]):
                    p.append(f'<circle cx="{a + k * 80 + dx}" cy="{170 + dy + 10}" r="2.6" fill="#4ade80"/>')
    p.append(_t(224, 248, "GRANULAR IgA and C3 in the papillary dermis", "#86efac", 10.5, weight="700"))
    p.append(_t(662, 248, "Smooth LINE of IgA at the basement membrane", "#86efac", 10.5, weight="700"))
    p.append(_wrap(224, 278, ["Celiac disease; tissue transglutaminase", "20 to 55 years, male at least 2:1, worse in summer", "Itching papules and vesicles on extensor surfaces", "Oral lesions very rare; halogen patch test positive", ("Gluten-free diet", "#bbf7d0"), ("Dapsone 100 to 200 mg/day, then sulfapyridine 1 to 2 g/day", "#bbf7d0")], 66))
    p.append(_wrap(662, 278, ["Antigen BP 180, lamina lucida or densa", "Pruritic papules and blisters at sites of trauma", "Arms, knees and buttocks", ("Oral lesions in 25 percent", "#fbbf24"), "Desquamative gingivitis", "Indirect immunofluorescence usually negative"], 66))
    p.append('</svg>')
    return "".join(p)


def _svg_m14_eb():
    p = _open14(490, "EPIDERMOLYSIS BULLOSA AND ANGINA BULLOSA HEMORRHAGICA (TOM p404-406)")
    p.append(_panel(24, 50, 274, 420, "SITES OF THE DEFECT"))
    p.append('<rect x="44" y="84" width="234" height="60" fill="#24406f" stroke="#60a5fa"/><rect x="44" y="144" width="234" height="34" fill="#13223e"/><rect x="44" y="178" width="234" height="14" fill="#fbbf24"/><rect x="44" y="192" width="234" height="60" fill="#3b1f35"/>')
    for x in (62, 92, 230, 260):
        p.append(f'<rect x="{x - 10}" y="134" width="20" height="10" rx="3" fill="#f472b6"/><path d="M{x} 192 q-8 14 0 28 q8 14 0 26" fill="none" stroke="#4ade80" stroke-width="2.5"/>')
    p.append(_t(161, 112, "basal cell", "#e2e8f0", 10) + _t(161, 165, "lamina lucida", "#cbd5e1", 9.5) + _t(161, 189, "lamina densa", "#0b1329", 9.5) + _t(161, 226, "type VII collagen", "#86efac", 9.5))
    p.append(_wrap(161, 276, [("Hereditary: genetic defect in basal cells, hemidesmosomes or anchoring filaments, by type", "#e2e8f0"), ("Acquired: IgG against type VII collagen below the lamina densa", "#fbbf24"), "Minor trauma then raises a blister", "Prednisolone 30 to 100 mg/day, colchicine, IV immunoglobulin"], 42))
    p.append(_panel(313, 50, 274, 420, "TYPES, SCAR AND TEETH"))
    t = [("Simplex", "No scar; teeth normal; good outlook", "#10b981"), ("Dystrophic dominant", "Scar; oral milia; teeth normal", "#3b82f6"), ("Dystrophic recessive", "Scar, mitten hand; dental defects", "#f59e0b"), ("Junctional (Herlitz)", "No scar; enamel and dentin; fatal", "#ef4444"), ("Acquired", "Adult onset; autoimmune", "#a78bfa")]
    for i, (a, b, c) in enumerate(t):
        y = 86 + i * 74
        p.append(_box(331, y, 238, 30, a, c, 11))
        p.append(_t(450, y + 50, b, "#e2e8f0", 10))
    p.append(_panel(602, 50, 274, 420, "ANGINA BULLOSA HEMORRHAGICA"))
    p.append('<path d="M650 236 Q650 90 739 90 Q828 90 828 236 Z" fill="#9f1239" stroke="#fda4af" stroke-width="2"/><path d="M654 180 H824" stroke="#fda4af" stroke-dasharray="4,3"/><path d="M726 236 q13 26 26 0" fill="#9f1239" stroke="#fda4af" stroke-width="2"/><ellipse cx="772" cy="206" rx="24" ry="17" fill="#3f0713" stroke="#fecdd3" stroke-width="1.5"/>')
    p.append(_t(739, 140, "hard palate", "#fecdd3", 9.5) + _t(692, 210, "soft palate", "#fecdd3", 9.5) + _t(772, 209, "blood", "#fecdd3", 9))
    p.append(_wrap(739, 286, ["Badham, 1967", "Middle aged or elderly; solitary blister", "Hot, crispy food; injection; steroid inhaler", "Up to 1 to 3 cm; heals without scar", ("Tightness; may obstruct the airway", "#fca5a5"), ("Antiseptic mouthwash only", "#bbf7d0")], 44))
    p.append('</svg>')
    return "".join(p)


REGISTRY.update({
    "om_m14_ulcer_definitions_classification": _svg_m14_definitions,
    "om_m14_traumatic_ulcers": _svg_m14_trauma,
    "om_m14_aphthous_stomatitis_clinical": _svg_m14_aphthae,
    "om_m14_aphthous_management_behcet": _svg_m14_aph_mgmt,
    "om_m14_allergic_ulcers_angioedema": _svg_m14_allergy,
    "om_m14_erythema_multiforme": _svg_m14_em,
    "om_m14_sjs_ten": _svg_m14_sjs,
    "om_m14_pemphigus_vulgaris": _svg_m14_pv,
    "om_m14_pemphigus_variants": _svg_m14_variants,
    "om_m14_pemphigus_dd_management": _svg_m14_pem_mgmt,
    "om_m14_pemphigoid": _svg_m14_pemphigoid,
    "om_m14_dermatitis_herpetiformis_liga": _svg_m14_dh,
    "om_m14_epidermolysis_bullosa_abh": _svg_m14_eb,
})

LAYMAN_ANALOGIES.update({
    "om_m14_ulcer_definitions_classification": {"title": "Paint on a Wall", "analogy": "A vesicle is a small bubble under the paint, a bulla a large one. When it bursts and only the top coat is gone you have an erosion; when the coat is lost down to the plaster you have an ulcer."},
    "om_m14_traumatic_ulcers": {"title": "A Blister from a Bad Shoe", "analogy": "Take off the shoe and the sore heals within days. If it does not heal once the shoe is gone, the shoe was never the whole problem, and the tissue has to be examined."},
    "om_m14_aphthous_stomatitis_clinical": {"title": "Potholes on a Soft Road", "analogy": "Minor aphthae are small potholes that fill in smoothly, major ones are deep craters that leave a patch mark, and herpetiform ulcers are a stretch of road peppered with tiny pits. They appear mostly on the soft, unpaved (non-keratinized) stretches."},
    "om_m14_aphthous_management_behcet": {"title": "Cooling a Fire That Returns", "analogy": "Topical treatment puts out the present fire but does not stop the next one, so you also look for what feeds it. In Behcet's disease fires break out in several rooms: mouth, genitals, eyes and skin."},
    "om_m14_allergic_ulcers_angioedema": {"title": "A Guard Who Overreacts", "analogy": "In drug allergy the guard has learned a face and attacks it on sight; in contact allergy he reacts a day or two after touching the visitor; in angioedema he opens the water valves and the lips swell."},
    "om_m14_erythema_multiforme": {"title": "A Dartboard on the Hand", "analogy": "The skin lesion is a dartboard: a dark center, a pale swollen ring and a red outer ring. The immune system is aiming at a virus or drug and hits the skin and lips."},
    "om_m14_sjs_ten": {"title": "Wallpaper Coming Off in Sheets", "analogy": "The glue-bearing cells die all at once, so the surface peels like wet wallpaper. How much of the wall is bare, under 10, 10 to 30 or over 30 percent, gives the disease its name and its danger."},
    "om_m14_pemphigus_vulgaris": {"title": "Bricks Without Mortar", "analogy": "Desmogleins are the mortar between bricks. Antibodies dissolve it, the bricks float loose (Tzanck cells), and only the bottom row, cemented to the floor, still stands like a row of tombstones."},
    "om_m14_pemphigus_variants": {"title": "One Family, Different Locks", "analogy": "Each variant attacks a different lock: Dsg3 in the mouth, Dsg1 in the skin, Dsg2 in the IgA type, desmoplakin in the tumor-related type. In Hailey-Hailey disease the wall is poorly built from birth and sags without falling."},
    "om_m14_pemphigus_dd_management": {"title": "Brakes on a Runaway Car", "analogy": "Brake hard first with steroid, use the engine (adjuvant drugs) to share the load, then ease off the pedal slowly. Release too fast and the car runs away again."},
    "om_m14_pemphigoid": {"title": "A Carpet Lifting from the Floor", "analogy": "In pemphigoid the carpet stays whole but its fixing to the floor fails, so it lifts as a thick, tough blister. In pemphigus the carpet itself falls apart."},
    "om_m14_dermatitis_herpetiformis_liga": {"title": "Sand or a Chalk Line", "analogy": "Both diseases leave IgA at the same border. In dermatitis herpetiformis it looks like scattered sand, in linear IgA disease like one clean chalk line."},
    "om_m14_epidermolysis_bullosa_abh": {"title": "A Label with Weak Glue", "analogy": "In epidermolysis bullosa the skin is a label with poor glue: the slightest rub lifts it. In angina bullosa hemorrhagica one small spot on the soft palate lifts and fills with blood after a hot, crisp bite."},
})

FLASHCARDS.update({
    "om_m14_ulcer_definitions_classification": [
        {"q": "Vesicle versus bulla?", "a": "Clear fluid under 1 cm versus over 1 cm (p380)."},
        {"q": "Define erosion.", "a": "Moist red superficial lesion within epithelium (p380)."},
        {"q": "Burket's four groups?", "a": "Acute multiple, chronic, recurrent, single (p381)."},
        {"q": "Persistent ulcer?", "a": "Lasts more than three weeks (p381)."},
        {"q": "Local allergic ulcer name?", "a": "Stomatitis venenata (p381)."}
    ],
    "om_m14_traumatic_ulcers": [
        {"q": "Synonyms of traumatic ulcer?", "a": "Decubitus, tropic, Bednar's ulcer (p382)."},
        {"q": "Healing time?", "a": "5 to 10 days (p383)."},
        {"q": "Not responding?", "a": "Excise; entire tissue to histopathology (p383)."},
        {"q": "Site of anesthetic necrosis?", "a": "Hard palate (p383)."},
        {"q": "Cunnilingus lesion?", "a": "Floor of mouth, horizontal ulcer with linear fibrous hyperplasia (p383)."}
    ],
    "om_m14_aphthous_stomatitis_clinical": [
        {"q": "Sutton's disease?", "a": "Major aphthae: over 1 cm, scars, 10 to 40 days (p384-385)."},
        {"q": "HLA type?", "a": "HLA-B51 (p384)."},
        {"q": "Smoking and RAS?", "a": "Stopping increases frequency and severity (p384)."},
        {"q": "Herpetiform count?", "a": "Up to 100, under 0.5 cm (p384-385)."},
        {"q": "Complex aphthosis?", "a": "Almost constant three or more ulcers, or orogenital aphthosis (p384)."}
    ],
    "om_m14_aphthous_management_behcet": [
        {"q": "Tetracycline mouthwash?", "a": "250 mg per 30 mL, four times daily, 5 to 7 days (p387)."},
        {"q": "Aphtha versus herpes site?", "a": "Movable mucosa versus mucosa bound to periosteum (p386)."},
        {"q": "Systemic steroid in RAS?", "a": "Prednisolone 20 to 30 mg/day for 4 to 8 days (p387)."},
        {"q": "ISG rule?", "a": "A plus two or more of B, C, D, E (p387)."},
        {"q": "Pathergy needle?", "a": "20-gauge or smaller, oblique, sterile (p387)."}
    ],
    "om_m14_allergic_ulcers_angioedema": [
        {"q": "Medicamentosa versus venenata?", "a": "Systemic drug versus contact (p387, p389)."},
        {"q": "Patch test?", "a": "48 hours on the upper back; persistent erythema (p390)."},
        {"q": "Amalgam allergy?", "a": "Lichenoid reaction; clears when restoration is removed (p390)."},
        {"q": "ACE inhibitor mediator?", "a": "Bradykinin (p390)."},
        {"q": "Severe angioedema?", "a": "Intramuscular epinephrine (p391)."}
    ],
    "om_m14_erythema_multiforme": [
        {"q": "Minor and major triggers?", "a": "Herpes simplex virus; drugs (p391)."},
        {"q": "Target lesion zones?", "a": "Central bulla or clearing, edema, band of erythema (p391)."},
        {"q": "Nikolsky's sign?", "a": "Negative (p392)."},
        {"q": "Steroid doses?", "a": "20 to 40 mg/day minor; 40 to 80 mg/day major (p393)."},
        {"q": "Acyclovir?", "a": "400 mg twice a day for 4 to 6 months (p393)."}
    ],
    "om_m14_sjs_ten": [
        {"q": "Body surface cut-offs?", "a": "Under 10 SJS, 10 to 30 overlap, over 30 TEN (p393)."},
        {"q": "Lyell's disease?", "a": "Toxic epidermal necrolysis (p393)."},
        {"q": "Cytolytic molecules?", "a": "FasL and granulysin (p395)."},
        {"q": "Mucosal involvement?", "a": "85 to 95 percent (p395)."},
        {"q": "Mortality?", "a": "SJS 1 to 5, TEN 25 to 35 percent (p395)."}
    ],
    "om_m14_pemphigus_vulgaris": [
        {"q": "Main antigen?", "a": "Desmoglein 3; 50 percent also Dsg1 (p396)."},
        {"q": "Split level?", "a": "Suprabasilar, tombstone basal cells (p397)."},
        {"q": "Oral lesion first?", "a": "In 60 percent (p396)."},
        {"q": "Wet Nikolsky?", "a": "Active disease (p396-397)."},
        {"q": "IIF substrate?", "a": "Monkey esophagus (p398)."}
    ],
    "om_m14_pemphigus_variants": [
        {"q": "Senear-Usher syndrome?", "a": "Pemphigus erythematosus (p398)."},
        {"q": "Hallopeau type starts with?", "a": "Pustules (p398)."},
        {"q": "Foliaceous antigen?", "a": "Dsg1 (p398)."},
        {"q": "Paraneoplastic clue?", "a": "Palmar and plantar bullae (p398)."},
        {"q": "Hailey-Hailey histology?", "a": "Dilapidated brick wall (p403)."}
    ],
    "om_m14_pemphigus_dd_management": [
        {"q": "Starting prednisolone?", "a": "40 to 60 mg/day; severe 60 to 100 (p399)."},
        {"q": "When to pulse?", "a": "Need above 100 mg/day (p399)."},
        {"q": "Taper?", "a": "50 percent every 2 weeks, slower below 20 mg (p399)."},
        {"q": "Methotrexate?", "a": "Mean 12 mg weekly (p399)."},
        {"q": "Eye involvement in MMP?", "a": "80 percent (p399)."}
    ],
    "om_m14_pemphigoid": [
        {"q": "BP 230 and BP 180 position?", "a": "Intracellular plaque; transmembrane (p400)."},
        {"q": "Nikolsky in bullous pemphigoid?", "a": "Negative (p400)."},
        {"q": "Cicatricial pemphigoid sex ratio?", "a": "Female 2:1, over 50 (p401)."},
        {"q": "Eye triad?", "a": "Symblephron, entropion, trichiasis (p401)."},
        {"q": "Dapsone caution?", "a": "G6PD deficiency (p402)."}
    ],
    "om_m14_dermatitis_herpetiformis_liga": [
        {"q": "Duhring-Brocq disease?", "a": "Dermatitis herpetiformis (p403)."},
        {"q": "IgA pattern?", "a": "Granular in DH, linear in linear IgA disease (p399, p403)."},
        {"q": "First line drug in DH?", "a": "Dapsone 100 to 200 mg/day (p404)."},
        {"q": "Linear IgA antigen?", "a": "BP 180 (p404)."},
        {"q": "Oral lesions in linear IgA?", "a": "25 percent (p404)."}
    ],
    "om_m14_epidermolysis_bullosa_abh": [
        {"q": "Weber-Cockayne?", "a": "Localized EB simplex (p404)."},
        {"q": "Herlitz?", "a": "Junctional EB, death within three months (p404, p406)."},
        {"q": "Acquired EB antigen?", "a": "Type VII collagen (p404)."},
        {"q": "Mitten deformity?", "a": "Recessive dystrophic EB (p406)."},
        {"q": "Angina bullosa hemorrhagica?", "a": "Badham 1967; blood blister, soft palate (p406)."}
    ],
})


# ---------------------------------------------------------------- TOM Chapter 10 with DMR Chapter 25

def _bone(x, y, w, h):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#475569" stroke="#94a3b8" stroke-width="1.5"/>'


def _tooth(x, y, h=60, up=False, col="#e2e8f0", s=1.0):
    """Tooth with its neck at (x, y). Root runs down (mandibular) or up (maxillary)."""
    d = -1 if up else 1
    a = 11 * s
    return (f'<path d="M{x - a} {y} Q{x - a - 3} {y - d * 22 * s} {x} {y - d * 20 * s} Q{x + a + 3} {y - d * 22 * s} {x + a} {y} '
            f'L{x + 4 * s} {y + d * h} Q{x} {y + d * (h + 6)} {x - 4 * s} {y + d * h} Z" fill="{col}" stroke="#64748b"/>')


def _cyst(cx, cy, rx, ry, col="#e2e8f0", dash=False):
    d = ' stroke-dasharray="5,4"' if dash else ""
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#0b1329" stroke="{col}" stroke-width="2.5"{d}/>'


def _svg_m10_general():
    p = _open14(470, "GROWTH OF A JAW CYST AND ASPIRATION (TOM p228-229; DMR p511-512)")
    data = [("1. EXPANSION", "Smooth, hard, painless; new subperiosteal bone", 20, "#e2e8f0", 7),
            ("2. ELASTIC", "Thin bone, indented by pressure", 32, "#93c5fd", 3),
            ("3. WINDOW", "Round boneless area at the summit; egg shell crackling", 42, "#fbbf24", 3),
            ("4. FLUCTUATION", "Lining lies under the mucosa; fluid may discharge", 50, "#fca5a5", 0)]
    for i, (h, cap, r, c, sw) in enumerate(data):
        x = 24 + i * 215
        cx = x + 103
        p.append(_panel(x, 50, 206, 210, h))
        p.append(f'<rect x="{x + 14}" y="150" width="178" height="42" fill="#475569"/>')
        p.append(f'<path d="M{cx - r - 14} 152 Q{cx} {152 - r * 1.6} {cx + r + 14} 152 Q{cx} {152 + r * 0.9} {cx - r - 14} 152 Z" fill="#0b1329" stroke="{c}" stroke-width="{max(sw, 1.5)}"{" stroke-dasharray=" + chr(34) + "14,9" + chr(34) if i == 2 else ""}/>')
        p.append(_t(cx, 154, "cyst", "#7dd3fc", 9.5))
        p.append(_wrap(cx, 212, [cap], 34, 10, 14))
    p.append(_panel(24, 276, 420, 176, "ASPIRATION"))
    for i, (a, b, c) in enumerate([("Straw colored fluid", "Cyst", "#fbbf24"), ("Air", "Needle is in the antrum", "#7dd3fc"), ("Neither", "Solid lesion", "#ef4444")]):
        p.append(_box(44, 310 + i * 44, 170, 34, a, c))
        p.append(_line(214, 327 + i * 44, 254, 327 + i * 44, c))
        p.append(_box(254, 310 + i * 44, 170, 34, b, c))
    p.append(_panel(456, 276, 420, 176, "RADIOGRAPHIC SHAPES"))
    p.append(_cyst(510, 340, 30, 22))
    p.append('<path d="M618 324 Q600 304 590 326 Q588 346 618 368 Q648 346 646 326 Q636 304 618 324 Z" fill="#0b1329" stroke="#fda4af" stroke-width="2.5"/>')
    p.append('<path d="M722 312 Q752 312 748 340 Q742 360 722 372 Q702 360 696 340 Q692 312 722 312 Z" fill="#0b1329" stroke="#a7f3d0" stroke-width="2.5"/>')
    p.append('<path d="M784 346 Q790 316 800 340 Q812 312 824 340 Q836 316 846 346 Q842 372 815 372 Q788 372 784 346 Z" fill="#0b1329" stroke="#fbbf24" stroke-width="2.5"/>')
    for x, a, b in [(510, "Round, oval", "radicular, dentigerous"), (618, "Heart", "incisive canal"), (722, "Inverted pear", "globulomaxillary"), (815, "Scalloped", "traumatic bone")]:
        p.append(_t(x, 398, a, "#fbbf24", 10))
        p.append(_t(x, 414, b, "#cbd5e1", 9))
    p.append('</svg>')
    return "".join(p)


def _svg_m10_enlargement():
    p = _open14(470, "THEORIES OF CYST ENLARGEMENT, AFTER HARRIES (TOM p229)")
    cols = [("MURAL GROWTH", ["Peripheral cell division from an irritant stimulus", "Accumulation of mural squames (Kramer)", ("Example: keratocyst, finger-like projections", "#fbbf24")], "#a78bfa"),
            ("HYDROSTATIC ENLARGEMENT", ["Secretion: goblet cells", "Transudation: follicular cyst", "Exudation: periodontal cyst", ("Dialysis: fluid 10 mosmoles above serum", "#fbbf24")], "#3b82f6"),
            ("BONE RESORBING FACTOR", ["Capsule and leukocytes", "Phospholipid to arachidonic acid to prostaglandin", ("PGE2 and PGE3", "#fbbf24")], "#ef4444")]
    for i, (h, ls, c) in enumerate(cols):
        x = 24 + i * 289
        p.append(_panel(x, 50, 274, 160, h))
        p.append(_wrap(x + 137, 92, ls, 46))
        p.append(_line(x + 137, 210, 450, 238, c))
    p.append(_cyst(450, 306, 150, 66, "#93c5fd"))
    p.append(_t(450, 296, "CYST CAVITY", _ACCENT_TEXT, 12, weight="700"))
    p.append(_t(450, 314, "raised internal hydrostatic pressure", "#e2e8f0", 10))
    p.append(_t(450, 332, "fluid enters from capsule capillaries", "#7dd3fc", 9.5))
    for i, s in enumerate(["1. Attraction of fluid", "2. Retention of fluid", "3. Raised pressure", "4. Bone resorption"]):
        p.append(_box(24 + i * 215, 398, 206, 36, s, ["#10b981", "#14b8a6", "#f59e0b", "#ef4444"][i], 11))
    p.append(_t(450, 456, "The mechanism may be the same irrespective of the type of cyst", "#fbbf24", 10.5))
    p.append('</svg>')
    return "".join(p)


def _svg_m10_keratocyst():
    p = _open14(490, "ODONTOGENIC KERATOCYST: MANDIBLE AND FOUR RADIOLOGICAL TYPES (DMR p513-518)")
    p.append(_panel(24, 50, 520, 300, "TYPICAL LESION AT THE ANGLE"))
    p.append('<path d="M60 170 H350 Q380 170 392 120 L404 88 H470 Q492 88 488 130 L470 270 Q460 326 400 326 H90 Q56 326 60 280 Z" fill="#475569" stroke="#94a3b8" stroke-width="2"/>')
    for x in (100, 150, 200, 250):
        p.append(_tooth(x, 172, 50))
    p.append('<path d="M232 246 Q252 226 280 238 Q306 216 336 226 Q366 206 396 196 Q420 150 446 148 Q464 160 452 210 Q440 262 396 278 Q352 292 312 282 Q276 294 244 276 Q222 264 232 246 Z" fill="#0b1329" stroke="#f8fafc" stroke-width="3"/>')
    p.append('<path d="M476 130 Q470 262 430 296 Q380 312 300 306 H80" fill="none" stroke="#fbbf24" stroke-width="3" stroke-dasharray="7,4"/>')
    p.append(_t(346, 250, "cloudy interior", "#93c5fd", 10))
    p.append(_t(150, 298, "canal displaced downward", "#fde68a", 9.5))
    p.append(_t(284, 344, "Grows along the bone with little expansion; undulating hyperostotic border", "#fbbf24", 10))
    p.append(_panel(558, 50, 318, 300, "FOUR TYPES"))
    for i, (n, c) in enumerate([("Envelopmental", "embraces an unerupted tooth"), ("Replacement", "in place of a tooth"), ("Extraneous", "ramus, away from teeth"), ("Collateral", "beside the roots")]):
        x = 638 + (i % 2) * 158
        y = 84 + (i // 2) * 132
        p.append(_bone(x - 66, y, 132, 72))
        if i == 0:
            p.append(_cyst(x, y + 36, 32, 27) + _tooth(x, y + 38, 20, s=0.7))
        elif i == 1:
            p.append(_tooth(x - 48, y + 20, 34, s=0.7) + _cyst(x, y + 36, 26, 22) + _tooth(x + 48, y + 20, 34, s=0.7))
        elif i == 2:
            p.append(_tooth(x - 50, y + 20, 34, s=0.7) + _tooth(x - 26, y + 20, 34, s=0.7) + _cyst(x + 32, y + 36, 26, 22))
        else:
            p.append(_tooth(x - 28, y + 20, 34, s=0.7) + _tooth(x + 28, y + 20, 34, s=0.7) + _cyst(x, y + 42, 13, 18))
        p.append(_t(x, y + 90, n, "#93c5fd", 10.5, weight="700"))
        p.append(_t(x, y + 105, c, "#cbd5e1", 9))
    for i, (s, c) in enumerate([("11 percent of jaw cysts", "#3b82f6"), ("Over 50 percent at the angle", "#f59e0b"), ("Aspirate: cheesy keratin", "#fbbf24"), ("Satellite cysts: recurrence", "#ef4444")]):
        p.append(_box(24 + i * 215, 366, 206, 36, s, c))
    p.append(_t(450, 430, "PRIMORDIAL CYST: cystic change in the stellate reticulum before mineralization, so the tooth is missing", "#a7f3d0", 11))
    p.append(_t(450, 456, "Multiple keratocysts: Gorlin Goltz, Marfan, Ehlers-Danlos and Noonan's syndromes", "#e2e8f0", 10.5))
    p.append('</svg>')
    return "".join(p)


def _svg_m10_gorlin():
    p = _open14(490, "GORLIN-GOLTZ SYNDROME BODY MAP (TOM p254; DMR p518-519)")
    p.append(_panel(310, 50, 280, 420, "PTCH, AUTOSOMAL DOMINANT"))
    p.append('<ellipse cx="450" cy="136" rx="46" ry="52" fill="#334155" stroke="#93c5fd" stroke-width="2"/><line x1="450" y1="88" x2="450" y2="118" stroke="#fbbf24" stroke-width="4"/><circle cx="428" cy="134" r="5" fill="#e2e8f0"/><circle cx="472" cy="134" r="5" fill="#e2e8f0"/>')
    p.append(_cyst(432, 168, 9, 6) + _cyst(452, 174, 8, 6) + _cyst(470, 166, 8, 6))
    p.append('<path d="M388 208 Q450 188 512 208 L522 380 H378 Z" fill="#1e293b" stroke="#93c5fd" stroke-width="2"/><line x1="450" y1="212" x2="450" y2="360" stroke="#94a3b8" stroke-width="4"/>')
    for i in range(4):
        y = 236 + i * 30
        p.append(f'<path d="M450 {y} Q410 {y - 12} 396 {y + 12}" fill="none" stroke="#cbd5e1" stroke-width="4"/>')
        if i != 1:
            p.append(f'<path d="M450 {y} Q490 {y - 12} 504 {y + 12}" fill="none" stroke="#cbd5e1" stroke-width="4"/>')
    p.append('<path d="M450 266 Q470 256 482 262 M482 262 L506 254 M482 262 L504 282" fill="none" stroke="#ef4444" stroke-width="4"/>')
    p.append('<circle cx="340" cy="372" r="20" fill="#334155" stroke="#93c5fd" stroke-width="2"/><circle cx="334" cy="368" r="2.5" fill="#ef4444"/><circle cx="345" cy="366" r="2.5" fill="#ef4444"/><circle cx="341" cy="379" r="2.5" fill="#ef4444"/>')
    p.append(_t(342, 408, "palmar pits", "#fca5a5", 9.5))
    p.append(_t(450, 440, "Appears after 5 and before 30 years", "#fbbf24", 10.5))
    left = [("Skull", "Frontal and temporoparietal bossing; calcified falx cerebri", "#fbbf24"), ("Eye", "Hypertelorism, dystopia canthorum, internal strabismus, blindness", "#7dd3fc"),
            ("Jaws", "Multiple keratocysts in many quadrants; mild prognathism", "#a7f3d0"), ("Skin", "Basal cell papules; palmar pits; keratosis; dermal calcinosis", "#fca5a5")]
    right = [("Ribs", "Bifid rib, agenesis, deformity, synostosis", "#ef4444"), ("Skeleton", "Kyphoscoliosis, vertebral fusion, polydactyly, short metacarpals", "#cbd5e1"),
             ("Nervous system", "Mental retardation, medulloblastoma, hydrocephalus, no corpus callosum", "#a78bfa"), ("Sexual", "Hypogonadism in males, ovarian tumors", "#f59e0b")]
    for side, x in ((left, 24), (right, 606)):
        for i, (h, b, c) in enumerate(side):
            y = 50 + i * 107
            p.append(f'<rect x="{x}" y="{y}" width="270" height="96" rx="8" fill="{_PANEL}" stroke="{c}" stroke-width="1.5"/>')
            p.append(_t(x + 135, y + 24, h, c, 12, weight="700"))
            p.append(_wrap(x + 135, y + 46, [b], 42))
    p.append('</svg>')
    return "".join(p)


def _svg_m10_dentigerous():
    p = _open14(460, "DENTIGEROUS CYST: THOMA'S RADIOGRAPHIC TYPES (TOM p232-234; DMR p522-524)")
    caps = [("CENTRAL", ["Crown enveloped symmetrically", "Tooth pushed away from its direction of eruption"]),
            ("LATERAL", ["Follicle dilated on one aspect of the crown", "Partially erupted mandibular molar"]),
            ("CIRCUMFERENTIAL", ["Entire tooth appears enveloped", "Tooth may erupt through the cyst"])]
    for i, (h, ls) in enumerate(caps):
        x = 24 + i * 289
        c = x + 137
        p.append(_panel(x, 50, 274, 280, h))
        p.append(_bone(x + 14, 90, 246, 170))
        if i == 0:
            p.append(_cyst(c, 150, 56, 48) + _tooth(c, 186, 50, s=1.5))
            p.append(f'<circle cx="{c - 17}" cy="186" r="4" fill="#ef4444"/><circle cx="{c + 17}" cy="186" r="4" fill="#ef4444"/>')
            p.append(_t(c + 70, 212, "attached at CEJ", "#fecaca", 9.5))
        elif i == 1:
            p.append(_cyst(c + 34, 156, 42, 40) + _tooth(c, 166, 66, s=1.5))
        else:
            p.append(_cyst(c, 174, 62, 78) + _tooth(c, 160, 60, s=1.5))
        p.append(_wrap(c, 284, ls, 46))
    for i, (s, c) in enumerate([("Follicle normal: 2 to 3 mm", "#10b981"), ("Over 5 mm: suspect cyst", "#ef4444"), ("Class I: completely unerupted", "#3b82f6"), ("Class II: partially erupted", "#a78bfa")]):
        p.append(_box(24 + i * 215, 346, 206, 36, s, c))
    p.append(_t(450, 410, "Common sites: mandibular third molar and maxillary canine. Pseudo-multilocular look comes from bony ridges, not septa", "#e2e8f0", 10.5))
    p.append(_t(450, 434, "Complications: ameloblastoma, mucoepidermoid carcinoma, squamous cell carcinoma, pathological fracture", "#fbbf24", 10.5))
    p.append('</svg>')
    return "".join(p)


def _svg_m10_newborn():
    p = _open14(440, "ERUPTION CYST AND CYSTS OF THE NEWBORN (TOM p234, p238; DMR p521, p525)")
    p.append(_panel(24, 50, 420, 370, "ERUPTION CYST"))
    p.append(_bone(44, 210, 380, 110))
    p.append('<path d="M44 186 H170 Q234 104 298 186 H424 V212 H44 Z" fill="#7f1d3a" stroke="#fda4af" stroke-width="1.5"/>')
    p.append('<path d="M184 212 Q180 146 234 142 Q288 146 284 212 Z" fill="#312e81" stroke="#a5b4fc" stroke-width="2"/>')
    p.append(_tooth(234, 214, 70, s=1.6))
    p.append(_t(234, 162, "fluid or blood", "#c7d2fe", 9.5))
    p.append(_t(100, 202, "gingiva", "#fecaca", 9.5))
    p.append(_t(100, 262, "bone", "#e2e8f0", 9.5))
    p.append(_wrap(234, 344, ["Soft tissue only; under 10 years; first permanent molar and maxillary incisors", ("Blood filled: eruption hematoma. Treatment: excise the roof", "#fbbf24")], 62))
    p.append(_panel(456, 50, 420, 370, "NEWBORN: UPPER ARCH"))
    p.append('<path d="M540 320 Q530 100 666 96 Q802 100 792 320 Z" fill="#7f1d3a" stroke="#fda4af" stroke-width="2"/><path d="M566 320 Q560 132 666 126 Q772 132 766 320" fill="none" stroke="#fda4af" stroke-width="2"/><line x1="666" y1="136" x2="666" y2="250" stroke="#fda4af" stroke-dasharray="5,4"/><line x1="570" y1="258" x2="762" y2="258" stroke="#fda4af" stroke-dasharray="5,4"/>')
    for y in (160, 190, 220):
        p.append(f'<circle cx="666" cy="{y}" r="6" fill="#fef3c7"/>')
    for x in (606, 640, 694, 728):
        p.append(f'<circle cx="{x}" cy="256" r="6" fill="#7dd3fc"/>')
    for x, y in [(556, 220), (572, 158), (626, 114), (708, 114), (760, 158), (777, 220)]:
        p.append(f'<circle cx="{x}" cy="{y}" r="6" fill="#a7f3d0"/>')
    p.append(_wrap(666, 344, [("Cream: Epstein's pearls, midpalatine raphe", "#fef3c7"), ("Blue: Bohn's nodules, hard and soft palate junction", "#7dd3fc"), ("Green: dental lamina cysts, ridge crest, rare after 3 months", "#a7f3d0")], 62))
    p.append('</svg>')
    return "".join(p)


def _svg_m10_lateral():
    p = _open14(440, "LATERAL PERIODONTAL, BOTRYOID AND GINGIVAL CYSTS (TOM p235-237; DMR p520-521)")
    caps = [("LATERAL PERIODONTAL CYST", ["Vital canine and premolars; under 1 cm", "Ovoid, hyperostotic border; mucosa normal", ("Mean age 50 years", "#fbbf24")]),
            ("BOTRYOID CYST", ["Cluster of lateral periodontal cysts (Waldron)", "Multilocular, thin fibrous septa", ("Recurs: careful excision", "#fca5a5")]),
            ("GINGIVAL CYST OF ADULT", ["Dome shaped, bluish, soft tissue counterpart", "Faint shadow of cup shaped cortical erosion", ("Excision; does not tend to recur", "#bbf7d0")])]
    for i, (h, ls) in enumerate(caps):
        x = 24 + i * 289
        c = x + 137
        p.append(_panel(x, 50, 274, 300, h))
        p.append(_bone(x + 14, 122, 246, 132))
        if i < 2:
            p.append(_tooth(c - 46, 124, 96, s=1.4) + _tooth(c + 46, 124, 96, s=1.4))
        if i == 0:
            p.append(_cyst(c, 176, 22, 32))
        elif i == 1:
            p.append(_cyst(c - 8, 158, 18, 18) + _cyst(c + 10, 182, 18, 18) + _cyst(c - 8, 208, 19, 17))
        else:
            p.append(f'<path d="M{x + 14} 132 Q{x + 14} 104 {x + 60} 104 H{c - 44} Q{c} 60 {c + 44} 104 H{x + 214} Q{x + 260} 104 {x + 260} 132 Z" fill="#7f1d3a" stroke="#fda4af"/>')
            p.append(f'<path d="M{c - 34} 124 Q{c} 148 {c + 34} 124 Q{c} 78 {c - 34} 124 Z" fill="#1d4ed8" stroke="#93c5fd" stroke-width="2"/>')
            p.append(_t(c, 170, "cup shaped depression", "#fbbf24", 9.5))
            p.append(_t(c, 190, "of the cortical plate", "#fbbf24", 9.5))
        p.append(_wrap(c, 280, ls, 48))
    p.append(_box(24, 366, 852, 34, "Common origin: postfunctional rests of dental lamina - intraosseous and extraosseous manifestations of the same lesion", "#3b82f6", 11))
    p.append(_t(450, 422, "Non-vital tooth with broken lamina dura: lateral radicular cyst. Under 1.5 cm: considered an abscess", "#fbbf24", 10.5))
    p.append('</svg>')
    return "".join(p)


def _svg_m10_ceoc():
    p = _open14(440, "CEOC, GLANDULAR AND ADENOMATOID ODONTOGENIC CYSTS (TOM p235-240; DMR p525-528)")
    caps = [("CEOC (GORLIN'S CYST)", ["75 percent anterior to the first molar", "White flecks; ghost cells", ("Keratin 100-200 HU, calcification 800-1600 HU", "#fbbf24")]),
            ("GLANDULAR ODONTOGENIC CYST", ["Smooth or scalloped, sclerotic margin", "Mucus and cylindrical cells in the lining", ("Recurrence is common", "#fca5a5")]),
            ("ADENOMATOID ODONTOGENIC CYST", ["Anterior maxilla, young women", "Unilocular around an impacted tooth", ("Small pebbles of calcification", "#fbbf24")])]
    for i, (h, ls) in enumerate(caps):
        x = 24 + i * 289
        c = x + 137
        p.append(_panel(x, 50, 274, 290, h))
        p.append(_bone(x + 14, 86, 246, 154))
        if i == 0:
            p.append(_cyst(c - 40, 162, 66, 56))
            for a, b in [(-70, 150), (-50, 182), (-30, 140), (-14, 172), (-60, 128), (-36, 200), (-84, 172)]:
                p.append(f'<circle cx="{c + a}" cy="{b}" r="3.5" fill="#f8fafc"/>')
            p.append(f'<ellipse cx="{c + 78}" cy="150" rx="26" ry="22" fill="#fda4af" stroke="#fecdd3" stroke-width="2"/><circle cx="{c + 78}" cy="150" r="7" fill="none" stroke="#be123c" stroke-dasharray="2,2"/>')
            p.append(_t(c + 78, 190, "ghost cell", "#fecdd3", 9.5))
            p.append(_t(c + 78, 203, "no nucleus", "#fecdd3", 9.5))
        elif i == 1:
            p.append(f'<path d="M{c - 90} 160 Q{c - 86} 118 {c - 52} 128 Q{c - 26} 98 {c} 124 Q{c + 32} 98 {c + 52} 128 Q{c + 92} 120 {c + 88} 164 Q{c + 90} 212 {c + 44} 204 Q{c + 16} 226 {c - 12} 206 Q{c - 50} 224 {c - 66} 198 Q{c - 94} 194 {c - 90} 160 Z" fill="#0b1329" stroke="#f8fafc" stroke-width="3"/>')
            p.append(_line(c - 12, 126, c - 12, 204, "#cbd5e1"))
            p.append(_t(c + 40, 168, "mucin", "#7dd3fc", 10))
        else:
            p.append(_cyst(c, 162, 70, 66) + _tooth(c, 158, 40, True, s=1.4))
            for a, b in [(-52, 142), (-56, 168), (-44, 194), (50, 140), (56, 168), (44, 194), (-20, 214), (22, 212)]:
                p.append(f'<circle cx="{c + a}" cy="{b}" r="3" fill="#f8fafc"/>')
        p.append(_wrap(c, 266, ls, 48))
    p.append(_box(24, 356, 852, 32, "Praetorius types of CEOC: simple unicystic, odontome producing, ameloblastomatous proliferating", "#3b82f6", 11))
    p.append(_t(450, 414, "WHO has categorized calcifying odontogenic cysts as benign tumors (DMR p525); follow up after enucleation", "#fbbf24", 10.5))
    p.append('</svg>')
    return "".join(p)


def _svg_m10_radicular():
    p = _open14(470, "RADICULAR CYST: APICAL, LATERAL AND RESIDUAL POSITIONS (TOM p241-243; DMR p529-532)")
    p.append(_panel(24, 50, 420, 300, "THREE POSITIONS"))
    p.append(_bone(44, 130, 380, 190))
    p.append(_tooth(110, 132, 76, s=1.6) + '<path d="M96 116 q14 -14 26 2 q-10 14 -26 -2 Z" fill="#78350f"/>')
    p.append(_cyst(110, 246, 42, 36))
    p.append(_tooth(240, 132, 100, s=1.6) + '<path d="M226 116 q14 -14 26 2 q-10 14 -26 -2 Z" fill="#78350f"/>')
    p.append(_cyst(272, 190, 20, 26))
    p.append(_cyst(366, 214, 36, 26))
    p.append(_t(110, 250, "apical", "#7dd3fc", 10) + _t(272, 194, "lateral", "#7dd3fc", 9) + _t(366, 218, "residual", "#7dd3fc", 10))
    p.append(_t(366, 164, "tooth extracted", "#e2e8f0", 9.5))
    p.append(_t(234, 340, "Border is continuous with the lamina dura; tooth is non-vital", "#fbbf24", 10))
    p.append(_panel(456, 50, 420, 300, "PATHOGENESIS"))
    st = [("Caries or trauma, pulp death", "#ef4444"), ("Inflammation stimulates rests of Malassez", "#f59e0b"), ("Epithelial mass: center loses nutrition", "#a78bfa"), ("Central necrosis: cavity forms", "#3b82f6"), ("Fluid enters, cyst enlarges", "#10b981")]
    for i, (s, c) in enumerate(st):
        p.append(_box(506, 84 + i * 52, 320, 34, s, c, 11))
        if i < 4:
            p.append(_line(666, 118 + i * 52, 666, 136 + i * 52, c))
    for i, (s, c) in enumerate([("Under 1.5 cm: granuloma likely", "#10b981"), ("1.5 to 3 cm: radicular cyst", "#ef4444"), ("Maxillary anterior, 3rd decade", "#3b82f6"), ("Root canal treatment first", "#f59e0b")]):
        p.append(_box(24 + i * 215, 366, 206, 36, s, c))
    p.append(_t(450, 430, "Morse: alkaline copper tartrate; cyst fluid gives an intense albumin pattern on electrophoresis", "#e2e8f0", 10.5))
    p.append(_t(450, 452, "Healing bone forms first at the periphery of the shrinking cyst", "#bbf7d0", 10.5))
    p.append('</svg>')
    return "".join(p)


def _svg_m10_residual():
    p = _open14(450, "RESIDUAL, PARADENTAL AND BUCCAL BIFURCATION CYSTS (TOM p243-245; DMR p532-534)")
    caps = [("RESIDUAL CYST", ["Edentulous area; average 52 years; male 2:1", "5 to 10 mm, round or ovoid", ("Stafne defect lies below the canal", "#fbbf24")]),
            ("PARADENTAL CYST (CRAIG 1976)", ["Partially erupted lower third molar", "Distal; vital tooth; pericoronitis", ("Periodontal ligament space intact", "#bbf7d0")]),
            ("BUCCAL BIFURCATION CYST", ["Child, lower first molar, vital pulp", "Apices tipped to the lingual cortex", ("Best film: mandibular occlusal", "#fbbf24")])]
    for i, (h, ls) in enumerate(caps):
        x = 24 + i * 289
        c = x + 137
        p.append(_panel(x, 50, 274, 300, h))
        if i < 2:
            p.append(_bone(x + 14, 120, 246, 134))
        if i == 0:
            p.append(_tooth(x + 42, 122, 60, s=1.2) + _cyst(c + 8, 156, 36, 20))
            p.append(f'<path d="M{x + 14} 206 H{x + 260} M{x + 14} 216 H{x + 260}" stroke="#fbbf24" stroke-width="1.5" stroke-dasharray="6,3"/>')
            p.append(_cyst(c + 60, 234, 26, 12, "#a7f3d0") + _t(c + 60, 238, "Stafne", "#a7f3d0", 9) + _t(x + 52, 202, "canal", "#fde68a", 9))
        elif i == 1:
            p.append(_tooth(c - 74, 122, 74, s=1.5) + _cyst(c + 44, 158, 34, 40) + _tooth(c - 6, 138, 74, s=1.7))
            p.append(_t(c + 52, 162, "distal", "#7dd3fc", 9.5))
        else:
            p.append(f'<path d="M{c - 52} 118 Q{c - 92} 180 {c - 48} 250 Q{c} 268 {c + 44} 250 Q{c + 62} 180 {c + 46} 118 Z" fill="#475569" stroke="#cbd5e1" stroke-width="3"/>')
            p.append(_cyst(c - 34, 178, 34, 38))
            p.append(f'<g transform="rotate(-22 {c} 160)">' + _tooth(c + 4, 130, 80, s=1.8) + '</g>')
            p.append(_t(c - 100, 150, "buccal", "#fbbf24", 9.5) + _t(c + 96, 150, "lingual", "#fbbf24", 9.5))
        p.append(_wrap(c, 284, ls, 48))
    p.append(_box(24, 366, 420, 32, "SUPPURATING: thin cortex lost, broad granular sclerosed band", "#ef4444"))
    p.append(_box(456, 366, 420, 32, "HEALING: cortex lost, dark shadow turns gray", "#10b981"))
    p.append(_t(450, 424, "Collateral cysts are rare because the lateral periodontium drains through the gingival crevice", "#e2e8f0", 10.5))
    p.append('</svg>')
    return "".join(p)


def _svg_m10_nasopalatine():
    p = _open14(460, "NASOPALATINE CYST AND THE MIDLINE CYSTS (TOM p245-248; DMR p535-542)")
    p.append(_panel(24, 50, 420, 330, "HEART SHAPED RADIOLUCENCY"))
    p.append(_bone(54, 84, 360, 200))
    p.append('<path d="M234 134 Q200 94 172 134 Q162 182 234 236 Q306 182 296 134 Q268 94 234 134 Z" fill="#0b1329" stroke="#f8fafc" stroke-width="3"/>')
    p.append('<path d="M222 90 L234 136 L246 90 Z" fill="#e2e8f0"/>')
    p.append(_t(234, 176, "cyst", "#7dd3fc", 10.5))
    p.append(_t(326, 104, "anterior nasal spine", "#e2e8f0", 9.5) + _line(276, 101, 246, 101))
    p.append(f'<g transform="rotate(-12 196 282)">{_tooth(196, 282, 96, True, s=1.7)}</g><g transform="rotate(12 272 282)">{_tooth(272, 282, 96, True, s=1.7)}</g>')
    p.append(_wrap(234, 342, ["Vital central incisors with diverging roots", ("Under 6 mm without symptoms: normal incisive fossa", "#fbbf24")], 62))
    p.append(_panel(456, 50, 420, 330, "WHERE EACH MIDLINE CYST LIES"))
    p.append('<path d="M530 330 Q520 100 666 96 Q812 100 802 330 Z" fill="#475569" stroke="#cbd5e1" stroke-width="2"/>')
    for x, y in [(646, 112), (686, 112), (606, 126), (726, 126), (572, 156), (760, 156), (552, 200), (780, 200), (542, 250), (790, 250)]:
        p.append(f'<circle cx="{x}" cy="{y}" r="12" fill="#e2e8f0" stroke="#64748b"/>')
    p.append(_cyst(666, 92, 13, 10, "#a7f3d0") + _cyst(666, 158, 22, 18, "#fda4af") + _cyst(666, 238, 26, 32, "#fbbf24"))
    p.append(_wrap(666, 348, [("Green: anterior alveolar. Pink: nasopalatine. Yellow: median palatine", "#e2e8f0")], 80))
    p.append(_t(666, 300, "hard palate", "#cbd5e1", 9.5))
    for i, (s, c) in enumerate([("Males 3:1, 4th and 6th decades", "#3b82f6"), ("Salty taste, numb palate", "#f59e0b"), ("SLOB rule, vitality test", "#10b981"), ("Median mandibular: symphysis", "#a78bfa")]):
        p.append(_box(24 + i * 215, 396, 206, 36, s, c))
    p.append('</svg>')
    return "".join(p)


def _svg_m10_globulo():
    p = _open14(450, "GLOBULOMAXILLARY AND NASOLABIAL CYSTS (TOM p247; DMR p538-541)")
    p.append(_panel(24, 50, 420, 330, "GLOBULOMAXILLARY CYST"))
    p.append(_bone(54, 84, 360, 200))
    p.append('<path d="M234 268 Q222 236 196 196 Q168 110 234 104 Q300 110 272 196 Q246 236 234 268 Z" fill="#0b1329" stroke="#f8fafc" stroke-width="3"/>')
    p.append(f'<g transform="rotate(-20 200 284)">{_tooth(200, 284, 110, True, s=1.4)}</g><g transform="rotate(20 270 284)">{_tooth(270, 284, 140, True, s=1.7)}</g>')
    p.append(_t(234, 160, "inverted pear", "#7dd3fc", 10.5))
    p.append(_t(110, 312, "lateral incisor", "#cbd5e1", 9.5) + _t(352, 312, "canine", "#cbd5e1", 9.5))
    p.append(_wrap(234, 342, ["Vital teeth, lamina dura intact, up to 3 to 4 cm", ("Nowadays not included in cysts (WHO table, TOM p230)", "#fbbf24")], 64))
    p.append(_panel(456, 50, 420, 330, "NASOLABIAL (KLESTADT'S) CYST"))
    p.append('<path d="M548 84 Q540 200 590 262 Q666 320 742 262 Q792 200 784 84 Z" fill="#334155" stroke="#93c5fd" stroke-width="2"/><path d="M652 96 L640 178 Q636 194 652 196 H680 Q700 196 704 184 L680 96" fill="none" stroke="#e2e8f0" stroke-width="2"/><path d="M626 244 Q666 232 706 244 Q666 262 626 244 Z" fill="#be123c"/>')
    p.append('<path d="M702 170 Q738 164 742 196 Q738 222 712 220 Q696 216 706 200 Q712 188 702 170 Z" fill="#fbbf24" stroke="#fde68a" stroke-width="2"/>')
    p.append(_t(832, 180, "flared ala,", "#fde68a", 9.5) + _t(832, 194, "lost fold", "#fde68a", 9.5))
    p.append(_wrap(666, 324, ["Soft tissue cyst; bone involved secondarily", "Women 3:1; plain film may be normal, use CT or MRI", ("Contrast, tangential view: kidney shape below nasal fossa", "#fbbf24")], 64, 10, 14, 4))
    p.append(_box(24, 396, 420, 34, "Origin: epithelium in the globulomaxillary suture", "#10b981"))
    p.append(_box(456, 396, 420, 34, "Origin: fissural rests or embryonic nasolacrimal duct", "#a78bfa"))
    p.append('</svg>')
    return "".join(p)


def _svg_m10_bone_cysts():
    p = _open14(450, "SIMPLE BONE CYST AND ANEURYSMAL BONE CYST (TOM p248-249; DMR p544-549)")
    p.append(_panel(24, 50, 420, 330, "SIMPLE (TRAUMATIC) BONE CYST"))
    p.append(_bone(44, 130, 380, 140))
    p.append('<path d="M84 214 Q92 156 118 156 Q136 158 142 192 Q150 206 160 192 Q172 150 192 152 Q210 156 218 192 Q226 206 236 192 Q248 150 270 152 Q288 156 294 192 Q302 206 312 192 Q324 156 346 160 Q376 172 380 214 Q370 254 234 256 Q96 254 84 214 Z" fill="#0b1329" stroke="#fbbf24" stroke-width="2.5"/>')
    for x in (151, 227, 303):
        p.append(_tooth(x, 132, 62, s=1.5))
    p.append(_t(234, 238, "no epithelial lining, often empty", "#7dd3fc", 10))
    p.append(_wrap(234, 296, ["Scallops up between vital roots; lamina dura spared", "6 to 20 years, males 3:2; aspiration unproductive", ("Explore, then enucleation and curettage", "#bbf7d0")], 60))
    p.append(_panel(456, 50, 420, 330, "ANEURYSMAL BONE CYST"))
    p.append('<path d="M476 164 H560 Q580 88 666 86 Q756 88 776 164 H856 V230 H776 Q752 284 666 284 Q580 284 560 230 H476 Z" fill="#475569" stroke="#94a3b8" stroke-width="1.5"/>')
    p.append('<ellipse cx="666" cy="186" rx="96" ry="88" fill="#0b1329" stroke="#f8fafc" stroke-width="2"/>')
    for a, b, r in [(-44, 156, 30), (12, 134, 28), (52, 176, 30), (-46, 212, 28), (4, 196, 32), (40, 232, 26)]:
        p.append(f'<circle cx="{666 + a}" cy="{b}" r="{r}" fill="#450a0a" stroke="#fca5a5" stroke-width="1.8"/>')
    p.append(_t(666, 200, "soap bubble", "#fecaca", 10))
    p.append(_wrap(666, 304, ["Ballooning of both cortical plates; septa", "Under 30 years, females; fast, painful, tender", ("No pulsation, no bruit; curettage or cryosurgery", "#fbbf24")], 60))
    p.append(_box(24, 396, 420, 34, "TOM: trauma and failed clot organization. DMR: no evidence for trauma", "#3b82f6", 10))
    p.append(_box(456, 396, 420, 34, "Bruit with profuse bleeding: central hemangioma", "#ef4444"))
    p.append('</svg>')
    return "".join(p)


def _svg_m10_dermoid():
    p = _open14(450, "DERMOID AND EPIDERMOID CYSTS (TOM p249-250; DMR p542-544)")
    for i, (h, ls) in enumerate([("SUPRAMYLOHYOID DERMOID", ["Tongue raised; breathing and speech affected", ("Intraoral approach", "#bbf7d0")]), ("INFRAMYLOHYOID DERMOID", ["Submental swelling: double chin", ("Extraoral approach", "#bbf7d0")])]):
        x = 24 + i * 289
        c = x + 137
        p.append(_panel(x, 50, 274, 290, h))
        ty = 122 if i == 0 else 146
        p.append(f'<path d="M{c - 90} {ty + 28} Q{c - 80} {ty - 36} {c} {ty - 34} Q{c + 86} {ty - 32} {c + 92} {ty + 28} Z" fill="#be123c" stroke="#fda4af"/>')
        p.append(_t(c, ty + 4, "tongue", "#ffe4e6", 10))
        p.append(f'<path d="M{c - 104} 206 Q{c} {228 if i == 0 else 200} {c + 104} 206" fill="none" stroke="#fbbf24" stroke-width="5"/>')
        p.append(_t(c + 78, 200, "mylohyoid", "#fde68a", 9.5))
        p.append(f'<path d="M{c - 112} 226 Q{c} {256 if i == 0 else 316} {c + 112} 226" fill="none" stroke="#93c5fd" stroke-width="3"/>')
        cy = 178 if i == 0 else 236
        p.append(f'<ellipse cx="{c}" cy="{cy}" rx="48" ry="26" fill="#fef3c7" stroke="#f59e0b" stroke-width="2.5"/>')
        p.append(_t(c, cy + 4, "dermoid", "#78350f", 10))
        p.append(_wrap(c, 300, ls, 48))
    p.append(_panel(602, 50, 274, 290, "WALL AND CONTENT"))
    for i, (n, d, c) in enumerate([("EPIDERMOID", "Epidermis only; keratin or fluid", "#7dd3fc"), ("DERMOID", "Epidermis plus skin appendages; sebaceous material, keratin", "#fbbf24"), ("TERATOMA", "Bone, muscle, teeth or hair", "#fca5a5")]):
        y = 90 + i * 82
        p.append(f'<rect x="616" y="{y}" width="246" height="72" rx="8" fill="#0b1329" stroke="{c}" stroke-width="1.5"/>')
        p.append(_t(739, y + 20, n, c, 11, weight="700"))
        p.append(_wrap(739, y + 40, [d], 42, 9.5, 14))
    for i, (s, c) in enumerate([("Does not move with tongue", "#ef4444"), ("Fluctuation usually positive", "#10b981"), ("Transillumination usually negative", "#f59e0b"), ("Apparent at 12 to 25 years", "#3b82f6")]):
        p.append(_box(24 + i * 215, 356, 206, 36, s, c))
    p.append(_t(450, 422, "Contrast study: lipiodol (iodine and poppy seed oil). Epidermoid cysts are associated with Gardner's syndrome", "#e2e8f0", 10.5))
    p.append('</svg>')
    return "".join(p)


def _svg_m10_neck():
    p = _open14(490, "CYSTS OF THE NECK (TOM p251-252)")
    p.append(_panel(24, 50, 420, 420, "THYROGLOSSAL TRACT AND BRANCHIAL CYST"))
    p.append('<path d="M150 96 Q234 72 318 96 Q330 160 292 186 Q234 214 176 186 Q138 160 150 96 Z" fill="#334155" stroke="#93c5fd" stroke-width="2"/>')
    p.append('<path d="M176 186 L160 440 H308 L292 186" fill="#1e293b" stroke="#93c5fd" stroke-width="2"/>')
    p.append('<circle cx="234" cy="128" r="6" fill="#ef4444"/><path d="M234 128 V356" stroke="#ef4444" stroke-width="2.5" stroke-dasharray="6,4"/>')
    p.append('<path d="M190 236 Q234 262 278 236" fill="none" stroke="#e2e8f0" stroke-width="8"/>')
    p.append('<path d="M204 290 L234 276 L264 290 L258 326 L234 334 L210 326 Z" fill="none" stroke="#a7f3d0" stroke-width="2"/>')
    p.append('<path d="M198 352 Q206 412 226 384 L234 352 L242 384 Q262 412 270 352 Q252 366 234 352 Q216 366 198 352 Z" fill="#b45309" stroke="#fbbf24"/>')
    p.append('<circle cx="234" cy="264" r="17" fill="#fbbf24" stroke="#fde68a" stroke-width="2"/>')
    p.append('<path d="M302 184 L278 436" stroke="#7f1d1d" stroke-width="13" opacity="0.8"/><ellipse cx="276" cy="212" rx="17" ry="24" fill="#7dd3fc" stroke="#bae6fd" stroke-width="2"/>')
    for x, y, s, c in [(96, 130, "foramen cecum", "#fca5a5"), (88, 240, "hyoid", "#e2e8f0"), (92, 268, "thyroglossal cyst", "#fde68a"), (90, 308, "thyroid cartilage", "#a7f3d0"), (92, 372, "pyramidal lobe", "#fbbf24"), (370, 214, "branchial cyst", "#7dd3fc"), (374, 330, "sternocleidomastoid", "#fca5a5")]:
        p.append(_t(x, y, s, c, 9.5))
    for x1, y1, x2, y2 in [(134, 127, 226, 128), (108, 237, 188, 238), (134, 265, 216, 264), (134, 305, 206, 303), (130, 369, 206, 372), (332, 211, 294, 211), (320, 327, 296, 327)]:
        p.append(_line(x1, y1, x2, y2))
    p.append(_t(234, 460, "Duct forms in week 4 and disappears by week 10", "#fbbf24", 10))
    p.append(_panel(456, 50, 420, 206, "MOVEMENT TEST"))
    p.append(_t(560, 96, "SWELLING", _ACCENT_TEXT, 10, weight="700") + _t(690, 96, "SWALLOWING", _ACCENT_TEXT, 10, weight="700") + _t(806, 96, "TONGUE OUT", _ACCENT_TEXT, 10, weight="700"))
    for i, (n, a, b) in enumerate([("Thyroglossal cyst", "moves", "moves"), ("Subhyoid bursal cyst", "moves", "still"), ("Dermoid cyst", "still", "still")]):
        y = 112 + i * 44
        p.append(_box(474, y, 172, 32, n))
        p.append(_box(656, y, 92, 32, a, "#10b981" if a == "moves" else "#ef4444") + _box(760, y, 92, 32, b, "#10b981" if b == "moves" else "#ef4444"))
    p.append(_panel(456, 270, 420, 200, "OTHER POINTS"))
    p.append(_wrap(666, 312, [("Sistrunk: 1 cm block, pyramidal lobe to foramen cecum", "#bbf7d0"), "Branchial cyst: near angle of mandible, up to 10 cm", "Parotid lymphoepithelial cyst: HIV infection", ("Cystic hygroma: birth, compressible, transilluminates, endothelial lining", "#7dd3fc"), "Gastric or intestinal cyst: 2 to 11 years, male 3:1"], 62))
    p.append('</svg>')
    return "".join(p)


def _svg_m10_parasitic():
    p = _open14(470, "HYDATID CYST AND CYSTICERCOSIS (TOM p252-254)")
    p.append(_panel(24, 50, 420, 400, "HYDATID CYST: ECHINOCOCCUS"))
    for i, (s, c) in enumerate([("Dog: adult worm", "#f59e0b"), ("Ova in feces", "#a78bfa"), ("Sheep, cattle, man", "#3b82f6")]):
        p.append(_box(40 + i * 132, 86, 122, 32, s, c, 10))
        if i < 2:
            p.append(_line(162 + i * 132, 102, 172 + i * 132, 102, c))
    p.append('<circle cx="146" cy="216" r="78" fill="#7f1d3a" stroke="#fda4af" stroke-width="2"/><circle cx="146" cy="216" r="62" fill="#e2e8f0"/><circle cx="146" cy="216" r="56" fill="#cbd5e1"/><circle cx="146" cy="216" r="50" fill="#1d4ed8"/><circle cx="146" cy="216" r="45" fill="#0b1329"/>')
    for x, y in [(130, 240), (150, 246), (166, 234), (140, 226), (158, 218)]:
        p.append(f'<circle cx="{x}" cy="{y}" r="4" fill="#fbbf24"/>')
    for y, s, c in [(164, "outer fibrous layer", "#fda4af"), (192, "laminated, non-nucleated layer", "#e2e8f0"), (220, "inner germinal layer", "#93c5fd"), (248, "hydatid sand", "#fbbf24")]:
        p.append(_t(336, y, s, c, 10))
    p.append(_wrap(234, 326, ["Liver commonest; tongue and angle of mandible", ("Stage 1: grape like cysts. Stage 2: infection, coarse septa", "#fbbf24"), ("Stage 3: abscesses. Stage 4: jumble of calcareous bubbles", "#fca5a5"), "Surgery; deworm dogs"], 64))
    p.append(_panel(456, 50, 420, 400, "CYSTICERCOSIS: TAENIA SOLIUM"))
    for i, (s, c) in enumerate([("Infested pork, eggs", "#f59e0b"), ("Intestinal wall", "#a78bfa"), ("Blood to tissues", "#3b82f6")]):
        p.append(_box(472 + i * 132, 86, 122, 32, s, c, 10))
        if i < 2:
            p.append(_line(594 + i * 132, 102, 604 + i * 132, 102, c))
    p.append('<ellipse cx="566" cy="214" rx="72" ry="54" fill="#0c4a6e" stroke="#fda4af" stroke-width="5"/><path d="M546 214 q0 -20 20 -20 q24 0 24 22 q0 24 -28 22 q-14 -2 -10 -16 q6 -12 18 -6" fill="none" stroke="#f8fafc" stroke-width="5"/>')
    p.append(_t(566, 288, "coiled white larva in fluid", "#e2e8f0", 9.5))
    p.append('<rect x="668" y="152" width="186" height="118" rx="8" fill="#334155"/><path d="M700 178 q14 -8 26 16 q-20 6 -26 -16 Z" fill="#f8fafc"/><rect x="762" y="180" width="38" height="8" rx="4" fill="#f8fafc" transform="rotate(24 780 184)"/><circle cx="724" cy="236" r="6" fill="#f8fafc"/><path d="M790 224 q16 -4 22 20 q-20 2 -22 -20 Z" fill="#f8fafc"/>')
    p.append(_t(761, 288, "rod, drop or round shadows", "#e2e8f0", 9.5))
    p.append(_wrap(666, 326, ["Tongue commonest oral site; then cheek and lips", ("Dead larvae calcify: 1 mm or more wide, 1.5 cm long", "#fbbf24"), "CNS involvement is serious", "Surgery; mebendazole has some value; cook pork properly"], 64))
    p.append('</svg>')
    return "".join(p)


def _svg_m10_treatment():
    p = _open14(480, "MARSUPIALIZATION AND ENUCLEATION (TOM p255-256; DMR p549-551)")
    p.append(_panel(24, 50, 420, 344, "MARSUPIALIZATION (PARTSCH)"))
    p.append(_bone(44, 104, 380, 130))
    p.append('<path d="M150 98 V150 Q136 222 234 224 Q332 222 318 150 V98 Z" fill="#0b1329"/><path d="M150 100 V150 Q136 222 234 224 Q332 222 318 150 V100" fill="none" stroke="#a78bfa" stroke-width="5"/>')
    p.append('<path d="M156 98 H312 V148 Q300 176 234 178 Q168 176 156 148 Z" fill="#fef3c7" stroke="#f59e0b" stroke-dasharray="4,3"/>')
    p.append('<path d="M44 92 H150 V108 H44 Z M318 92 H424 V108 H318 Z" fill="#be123c"/>')
    p.append(_t(234, 142, "pack in wide opening", "#78350f", 10) + _t(234, 206, "lining left", "#c4b5fd", 10))
    p.append(_wrap(234, 256, [("Child; vital structure near; tooth to erupt; vital neighbours; fracture", "#bbf7d0"), "Simple, local anesthesia, no fistula, saves ridge and tooth", ("Long aftercare, irrigation, plug adjustment", "#fbbf24"), ("Slit-like cavity; new cyst may form", "#fca5a5")], 64))
    p.append(_panel(456, 50, 420, 344, "ENUCLEATION"))
    p.append(_bone(476, 104, 380, 130))
    p.append('<path d="M582 102 V150 Q568 222 666 224 Q764 222 750 150 V102 Z" fill="#7f1d1d" stroke="#e2e8f0" stroke-width="2"/>')
    p.append('<rect x="476" y="90" width="380" height="16" fill="#be123c"/><path d="M580 88 V108 M752 88 V108" stroke="#f8fafc" stroke-width="2.5"/>')
    p.append(_t(666, 166, "blood clot, then new bone", "#fecaca", 10.5) + _t(666, 102, "mucoperiosteal flap", "#ffffff", 9.5))
    p.append(_wrap(666, 256, [("Odontogenic keratocyst; recurrence of any cyst", "#bbf7d0"), "Primary closure, rapid healing, whole cavity examined", ("Healing cannot be observed; unerupted teeth removed", "#fbbf24"), ("Mandible weakened; adjacent structures at risk", "#fca5a5")], 64))
    p.append(_box(24, 410, 852, 34, "Small radicular cysts, perhaps up to 1.5 cm, may regress after the canal is cleaned and effectively filled", "#3b82f6", 11))
    p.append('</svg>')
    return "".join(p)


REGISTRY.update({
    "om_m10_definitions_general_features": _svg_m10_general,
    "om_m10_enlargement_classification": _svg_m10_enlargement,
    "om_m10_primordial_keratocyst": _svg_m10_keratocyst,
    "om_m10_gorlin_goltz_syndrome": _svg_m10_gorlin,
    "om_m10_dentigerous_cyst": _svg_m10_dentigerous,
    "om_m10_eruption_newborn_cysts": _svg_m10_newborn,
    "om_m10_lateral_periodontal_gingival": _svg_m10_lateral,
    "om_m10_ceoc_glandular_adenomatoid": _svg_m10_ceoc,
    "om_m10_radicular_cyst": _svg_m10_radicular,
    "om_m10_residual_paradental_buccal": _svg_m10_residual,
    "om_m10_nasopalatine_median_cysts": _svg_m10_nasopalatine,
    "om_m10_globulomaxillary_nasolabial": _svg_m10_globulo,
    "om_m10_simple_aneurysmal_bone_cyst": _svg_m10_bone_cysts,
    "om_m10_epidermoid_dermoid_cysts": _svg_m10_dermoid,
    "om_m10_neck_soft_tissue_cysts": _svg_m10_neck,
    "om_m10_parasitic_cysts": _svg_m10_parasitic,
    "om_m10_treatment_of_cysts": _svg_m10_treatment,
})

LAYMAN_ANALOGIES.update({
    "om_m10_definitions_general_features": {"title": "A Balloon in a Plaster Wall", "analogy": "A slowly inflated balloon bulges the plaster, thins it, cracks it and finally shows through. The jaw goes through the same steps: hard swelling, elastic bone, egg shell crackling, fluctuation."},
    "om_m10_enlargement_classification": {"title": "A Tea Bag in Water", "analogy": "Shed cells make the cyst fluid stronger than serum, so water is drawn in through the wall like water into a sealed bag of sugar. The bag swells and presses the bone away."},
    "om_m10_primordial_keratocyst": {"title": "Water Running Along a Corridor", "analogy": "The keratocyst takes the easy path along soft cancellous bone instead of pushing the hard walls outward, so it can be long before the face shows anything."},
    "om_m10_gorlin_goltz_syndrome": {"title": "One Faulty Brake, Many Accidents", "analogy": "PTCH is a brake on growth. When it is faulty, trouble appears in many places at once: jaws, skin, ribs, eyes and brain."},
    "om_m10_dentigerous_cyst": {"title": "A Shower Cap on the Crown", "analogy": "The cyst fits over the crown like a shower cap held by elastic at the neck of the tooth. Fill the cap with water and the tooth is pushed backwards."},
    "om_m10_eruption_newborn_cysts": {"title": "A Tooth Under a Thin Roof", "analogy": "In an eruption cyst the tooth has left the bone and waits under a fluid filled roof of gum. Open the roof and it comes through."},
    "om_m10_lateral_periodontal_gingival": {"title": "The Same Seed, Indoors and Outdoors", "analogy": "The same leftover rests of dental lamina form a cyst. Inside bone it is the lateral periodontal cyst; outside, in the gum, it is the gingival cyst."},
    "om_m10_ceoc_glandular_adenomatoid": {"title": "Snow Globes in the Jaw", "analogy": "White flecks in a dark cavity look like a snow globe: scattered flecks in the calcifying cyst, a ring of flecks near the edge in the adenomatoid lesion."},
    "om_m10_radicular_cyst": {"title": "A Leaking Drainpipe", "analogy": "The dead root canal leaks irritants at the root tip. Fix the pipe with root canal treatment and the pool at its end often dries up."},
    "om_m10_residual_paradental_buccal": {"title": "The Puddle Left Behind", "analogy": "Pull out the leaking pipe but leave the puddle and it stays on: that is a residual cyst. The buccal cyst instead pushes the feet of the tooth towards the tongue so that its head leans to the cheek."},
    "om_m10_nasopalatine_median_cysts": {"title": "A Shadow That Draws a Heart", "analogy": "The cyst itself is round. The nasal spine casts a white notch at the top, and the notch turns the circle into a heart."},
    "om_m10_globulomaxillary_nasolabial": {"title": "A Pear in the Bone, a Cushion Under the Nose", "analogy": "One hangs like an upside down pear between two roots; the other is a soft cushion under the side of the nose that lifts the nostril."},
    "om_m10_simple_aneurysmal_bone_cyst": {"title": "An Empty Room and a Blood Soaked Sponge", "analogy": "The simple bone cyst is an empty room that reaches up between the roots. The aneurysmal bone cyst is a sponge full of blood that keeps blowing the walls out."},
    "om_m10_epidermoid_dermoid_cysts": {"title": "Upstairs and Downstairs of the Mylohyoid", "analogy": "The mylohyoid is the floor. A cyst upstairs lifts the tongue; a cyst downstairs hangs as a double chin."},
    "om_m10_neck_soft_tissue_cysts": {"title": "A Bead on a String", "analogy": "The thyroglossal cyst is a bead on a string tied to the tongue and hyoid. Pull the string by swallowing or putting out the tongue and the bead rises."},
    "om_m10_parasitic_cysts": {"title": "Wrong House for the Guest", "analogy": "The larva reaches man by mistake, cannot finish its life cycle and settles in a cyst. When it dies it turns to chalk and shows up on the film."},
    "om_m10_treatment_of_cysts": {"title": "Open the Tent or Remove It", "analogy": "Marsupialization opens the tent, lets it collapse and waits. Enucleation takes the whole tent away and closes the ground over it."},
})

FLASHCARDS.update({
    "om_m10_definitions_general_features": [
        {"q": "Kramer's definition?", "a": "Pathologic cavity having fluid, semifluid, or gaseous content but not always is lined by epithelium (TOM p228)."},
        {"q": "Air on aspiration?", "a": "Needle is in the antrum (TOM p229)."},
        {"q": "Both walls expanded?", "a": "Often a lesion other than cyst (TOM p228)."},
        {"q": "Lip numbness in a cyst?", "a": "Acute infection with neuropraxia (TOM p228)."},
        {"q": "CT sections?", "a": "2-5 mm axial, 4 mm coronal (DMR p512)."}
    ],
    "om_m10_enlargement_classification": [
        {"q": "Osmotic difference?", "a": "Cyst fluid 10 mosmoles above serum (TOM p229)."},
        {"q": "Resorbing prostaglandins?", "a": "PGE2 and PGE3 (TOM p229)."},
        {"q": "Transudation in which cyst?", "a": "Follicular; exudation in periodontal (TOM p229)."},
        {"q": "Year of Robinson and Gorlin?", "a": "1945 and 1964 (TOM p230)."},
        {"q": "WHO 1995 excludes?", "a": "Radicular and mucus cysts (TOM p230)."}
    ],
    "om_m10_primordial_keratocyst": [
        {"q": "Origin of primordial cyst?", "a": "Stellate reticulum before mineralization (DMR p513)."},
        {"q": "OKC share of jaw cysts?", "a": "About 11 percent (DMR p515)."},
        {"q": "OKC aspirate?", "a": "Thick, yellow, cheesy keratin (DMR p515)."},
        {"q": "Four radiological types?", "a": "Envelopmental, replacement, extraneous, collateral (DMR p516)."},
        {"q": "Why does it recur?", "a": "Thin lining and satellite microcysts (DMR p514)."}
    ],
    "om_m10_gorlin_goltz_syndrome": [
        {"q": "Gene?", "a": "PTCH, tumor suppressor (TOM p254)."},
        {"q": "Age window?", "a": "5 to 30 years (TOM p254)."},
        {"q": "PA skull sign?", "a": "Calcified falx cerebri (TOM p254)."},
        {"q": "Rib sign?", "a": "Bifid rib (TOM p254)."},
        {"q": "Screening film?", "a": "OPG (DMR p519)."}
    ],
    "om_m10_dentigerous_cyst": [
        {"q": "Attachment?", "a": "Cementoenamel junction (TOM p232)."},
        {"q": "Normal follicle?", "a": "2 to 3 mm; over 5 mm suspicious (TOM p234)."},
        {"q": "Three types?", "a": "Central, lateral, circumferential (TOM p232-233)."},
        {"q": "Blue domed cyst?", "a": "Dentigerous cyst containing blood (TOM p232)."},
        {"q": "Bilateral cysts?", "a": "Basal cell nevus syndrome, cleidocranial dysplasia, amelogenesis imperfecta (TOM p232)."}
    ],
    "om_m10_eruption_newborn_cysts": [
        {"q": "Eruption hematoma?", "a": "Eruption cyst containing blood (TOM p234)."},
        {"q": "Treatment of eruption cyst?", "a": "Excision of the roof (TOM p234)."},
        {"q": "Epstein's pearls?", "a": "Midpalatine raphe (TOM p238)."},
        {"q": "Bohn's nodules?", "a": "Junction of hard and soft palate (TOM p238)."},
        {"q": "Dental lamina cyst age limit?", "a": "Rare after 3 months (TOM p238)."}
    ],
    "om_m10_lateral_periodontal_gingival": [
        {"q": "Common origin?", "a": "Postfunctional dental lamina rests (TOM p236)."},
        {"q": "Mean age of LPC?", "a": "50 years, range 22 to 85 (TOM p236)."},
        {"q": "Botryoid coined by?", "a": "Waldron (TOM p236)."},
        {"q": "Faint cup shaped shadow?", "a": "Gingival cyst of adult (TOM p237)."},
        {"q": "Lateral radicular cyst differs by?", "a": "Non-vital tooth, lamina dura not intact (TOM p236)."}
    ],
    "om_m10_ceoc_glandular_adenomatoid": [
        {"q": "Gorlin's cyst?", "a": "CEOC, described in 1962 (TOM p238)."},
        {"q": "Ghost cell?", "a": "Swollen eosinophilic cell without nucleus (TOM p240)."},
        {"q": "Keratin on CT?", "a": "100 to 200 HU (DMR p528)."},
        {"q": "Sialo-odontogenic cyst?", "a": "Glandular odontogenic cyst (TOM p240)."},
        {"q": "Adenomatoid odontogenic cyst site?", "a": "Anterior maxilla (TOM p235)."}
    ],
    "om_m10_radicular_cyst": [
        {"q": "Source of epithelium?", "a": "Cell rests of Malassez (TOM p241)."},
        {"q": "Size rule?", "a": "Over 1.5 cm cyst; under 1.5 cm granuloma (TOM p242)."},
        {"q": "Commonest site?", "a": "Maxillary anterior teeth (TOM p241)."},
        {"q": "Morse's reagent?", "a": "Alkaline copper tartrate (TOM p242)."},
        {"q": "Treatment of choice?", "a": "Root canal treatment (TOM p243)."}
    ],
    "om_m10_residual_paradental_buccal": [
        {"q": "Average age of residual cyst?", "a": "About 52 years (TOM p243)."},
        {"q": "Craig 1976?", "a": "Paradental cyst (TOM p244)."},
        {"q": "Best film for buccal bifurcation cyst?", "a": "Mandibular occlusal (DMR p534)."},
        {"q": "Tooth tilt?", "a": "Apices lingual, occlusal surface buccal (DMR p534)."},
        {"q": "First sign of healing?", "a": "Gradual loss of the cortex (TOM p245)."}
    ],
    "om_m10_nasopalatine_median_cysts": [
        {"q": "Why heart shaped?", "a": "Superimposed anterior nasal spine (TOM p246)."},
        {"q": "Normal incisive fossa?", "a": "Under 6 mm, no symptoms (TOM p246-247)."},
        {"q": "Sex ratio?", "a": "Males three times more (TOM p246)."},
        {"q": "Median palatine cyst site?", "a": "Behind the incisive canal, premolar-molar region (DMR p538)."},
        {"q": "Anterior alveolar cyst?", "a": "Closer to the incisor crowns than roots (TOM p248)."}
    ],
    "om_m10_globulomaxillary_nasolabial": [
        {"q": "Inverted pear?", "a": "Globulomaxillary cyst (DMR p539)."},
        {"q": "Klestadt's cyst?", "a": "Nasolabial cyst (TOM p247)."},
        {"q": "Kidney shape?", "a": "Nasolabial cyst with contrast, tangential view (TOM p247)."},
        {"q": "Sex ratio of nasolabial cyst?", "a": "Women 3:1 (TOM p247)."},
        {"q": "Vitality in globulomaxillary cyst?", "a": "Usually vital (DMR p538)."}
    ],
    "om_m10_simple_aneurysmal_bone_cyst": [
        {"q": "Lining of simple bone cyst?", "a": "Connective tissue, no epithelium (DMR p544)."},
        {"q": "Typical border?", "a": "Scalloped between the roots (TOM p249)."},
        {"q": "Aspiration?", "a": "Usually unproductive (TOM p248)."},
        {"q": "Soap bubble, ballooning?", "a": "Aneurysmal bone cyst (DMR p547)."},
        {"q": "Bruit present?", "a": "Central hemangioma (DMR p547)."}
    ],
    "om_m10_epidermoid_dermoid_cysts": [
        {"q": "Epidermoid or dermoid: appendages?", "a": "Present only in the dermoid (TOM p249-250)."},
        {"q": "Double chin?", "a": "Inframylohyoid dermoid (TOM p250)."},
        {"q": "Lipiodol?", "a": "Iodine with poppy seed oil (TOM p250)."},
        {"q": "Transillumination in dermoid?", "a": "Usually negative (TOM p250)."},
        {"q": "Gardner's syndrome?", "a": "Epidermoid cysts (TOM p250)."}
    ],
    "om_m10_neck_soft_tissue_cysts": [
        {"q": "Moves with tongue protrusion?", "a": "Thyroglossal duct cyst (TOM p251)."},
        {"q": "Sistrunk operation?", "a": "1 cm block of tissue with the duct to the foramen cecum (TOM p251-252)."},
        {"q": "Parotid lymphoepithelial cyst?", "a": "HIV infection (TOM p251)."},
        {"q": "Branchial cyst site?", "a": "Angle of mandible, anterior to sternocleidomastoid (TOM p251)."},
        {"q": "Lining of cystic hygroma?", "a": "Endothelial cells (TOM p252)."}
    ],
    "om_m10_parasitic_cysts": [
        {"q": "Hydatid parasite?", "a": "Echinococcus granulosus, E. multilocularis (TOM p252)."},
        {"q": "Hydatid sand?", "a": "Brood capsules and scolices (TOM p253)."},
        {"q": "Stage 4 on radiograph?", "a": "Meaningless jumble of calcareous bubbles (TOM p253)."},
        {"q": "Cysticercosis parasite?", "a": "Taenia solium larva (TOM p253)."},
        {"q": "Commonest oral site?", "a": "Tongue (TOM p253)."}
    ],
    "om_m10_treatment_of_cysts": [
        {"q": "Partsch's operation?", "a": "Marsupialization (TOM p255)."},
        {"q": "Indication for enucleation?", "a": "Keratocyst and recurrent cysts (TOM p255)."},
        {"q": "Main risk of marsupialization?", "a": "Invagination and new cyst formation (TOM p255)."},
        {"q": "What fills an enucleated cavity?", "a": "Blood clot that organizes into bone (TOM p255)."},
        {"q": "Cyst size that may regress?", "a": "Perhaps up to 1.5 cm (TOM p255)."}
    ],
})


# ---------------------------------------------------------------- TOM Chapter 11 with DMR Chapter 26 (odontogenic tumors)

def _dots(pts, r=4, col="#f8fafc"):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>' for x, y in pts)


def _blob(cx, cy, r, col="#f8fafc", fill="#0b1329", sw=2.5):
    """Lobulated outline of roughly radius r."""
    k = r / 40
    pts = [(-44, 4), (-46, -26), (-20, -34), (0, -46), (22, -34), (48, -24), (44, 4), (46, 28), (20, 34), (0, 44), (-22, 34), (-46, 28)]
    d = f"M{cx + pts[0][0] * k:.0f} {cy + pts[0][1] * k:.0f} "
    for i in range(1, 12, 2):
        a, b = pts[i], pts[(i + 1) % 12]
        d += f"Q{cx + a[0] * k * 1.12:.0f} {cy + a[1] * k * 1.12:.0f} {cx + b[0] * k:.0f} {cy + b[1] * k:.0f} "
    return f'<path d="{d}Z" fill="{fill}" stroke="{col}" stroke-width="{sw}"/>'


def _strip(p, y, items, h=36):
    """Row of evenly spaced fact boxes across the canvas."""
    n = len(items)
    w = (852 - 10 * (n - 1)) / n
    for i, (s, c) in enumerate(items):
        p.append(_box(round(24 + i * (w + 10)), y, round(w), h, s, c, 10))


def _cases(p, y, h, data, bone=True, art=130):
    """Equal panels: (heading, drawing function(cx, cy), [captions])."""
    n = len(data)
    w = round((852 - 10 * (n - 1)) / n)
    for i, (head, draw, caps) in enumerate(data):
        x = 24 + i * (w + 10)
        cx, cy = x + w / 2, y + 34 + art / 2
        p.append(_panel(x, y, w, h, head))
        if bone:
            p.append(_bone(x + 12, y + 34, w - 24, art))
        p.append(draw(cx, cy))
        p.append(_wrap(cx, y + 34 + art + 20, caps, int(w / 5.9), 10, 14, 4))


def _svg_m11_general():
    p = _open14(500, "BENIGN JAW TUMORS: ORIGIN, CORTEX, ROOTS AND WHO 2005 GROUPS (DMR p553-554; TOM p259-260)")
    p.append(_panel(24, 50, 420, 236, "WHERE THE EPICENTER LIES"))
    p.append('<path d="M50 150 H300 Q326 150 334 116 L344 88 H404 Q420 88 418 116 L406 214 Q396 262 340 262 H80 Q46 262 50 220 Z" fill="#475569" stroke="#94a3b8" stroke-width="2"/>')
    for x in (90, 140, 190, 240):
        p.append(_tooth(x, 152, 38, s=0.9))
    p.append('<path d="M396 120 Q392 214 344 232 H74" fill="none" stroke="#fbbf24" stroke-width="4" stroke-dasharray="7,4"/>')
    p.append(_cyst(292, 184, 24, 18, "#7dd3fc") + _cyst(210, 232, 20, 9, "#fca5a5") + _cyst(388, 96, 16, 10, "#a7f3d0"))
    p.append(_t(292, 214, "odontogenic", "#7dd3fc", 9.5) + _t(210, 254, "vascular, neural", "#fca5a5", 9.5) + _t(376, 82, "cartilaginous", "#a7f3d0", 9.5))
    p.append(_t(234, 278, "Odontogenic lesions start above the inferior alveolar canal", "#fbbf24", 10))
    p.append(_panel(454, 50, 206, 236, "CORTEX BOWS OUTWARD"))
    p.append('<path d="M474 150 Q556 250 640 150" fill="none" stroke="#e2e8f0" stroke-width="8"/>' + _cyst(557, 150, 50, 34, "#94a3b8", True))
    p.append(_t(557, 150, "tumor", "#7dd3fc") + _wrap(557, 226, ["Resorption inside, periosteal bone outside; the cortex is maintained"], 34, 10, 14))
    p.append(_panel(670, 50, 206, 236, "ROOT RESORPTION"))
    p.append(_tooth(722, 120, 38) + '<path d="M812 120 Q808 98 822 100 Q836 98 834 120 L824 194 L821 194 Z" fill="#fca5a5" stroke="#64748b"/>')
    p.append(_t(722, 214, "Benign: smooth", "#a7f3d0") + _t(822, 214, "Malignant:", "#fca5a5") + _t(822, 228, "spiked", "#fca5a5"))
    p.append(_t(773, 262, "Fibrous dysplasia: none", "#cbd5e1", 9.5))
    p.append(_box(310, 300, 280, 30, "WHO 2005 ODONTOGENIC TUMORS", "#e2e8f0", 11))
    cols = [("Epithelium only", ["Ameloblastoma, squamous odontogenic tumor, Pindborg's tumor"], "#3b82f6"),
            ("Epithelium + ectomesenchyme", ["Ameloblastic fibroma group, odontoameloblastoma, AOT, odontomas"], "#10b981"),
            ("Ectomesenchyme", ["Odontogenic fibroma, myxoma, benign cementoblastoma"], "#f59e0b"),
            ("Malignant", ["Odontogenic carcinomas and odontogenic sarcomas"], "#ef4444")]
    for i, (h, c, col) in enumerate(cols):
        x = 24 + i * 215
        p.append(_line(450, 330, x + 103, 352, col))
        p.append(f'<rect x="{x}" y="352" width="206" height="126" rx="8" fill="{_PANEL}" stroke="{col}" stroke-width="1.5"/>')
        p.append(_t(x + 103, 378, h, col, 11, weight="700") + _wrap(x + 103, 404, c, 32, 10.5, 17))
    p.append('</svg>')
    return "".join(p)


def _svg_m11_ameloblastoma():
    p = _open14(520, "AMELOBLASTOMA: RADIOGRAPHIC PATTERNS AND HISTOLOGY (TOM p268-270; DMR p560-564)")

    def uni(cx, cy):
        return _cyst(cx, cy, 56, 38, "#f8fafc")

    def spider(cx, cy):
        s = _cyst(cx, cy, 60, 42, "#f8fafc")
        for dx, dy in [(-46, -26), (-20, -39), (24, -38), (48, -24), (50, 20), (20, 39), (-24, 38), (-50, 20)]:
            s += _line(cx, cy, cx + dx, cy + dy, "#cbd5e1")
        return s + _dots([(cx, cy)], 6, "#cbd5e1")

    def honey(cx, cy):
        s = ""
        for r in range(5):
            for c in range(6):
                s += _cyst(cx - 50 + c * 19 + (r % 2) * 8, cy - 36 + r * 18, 9, 9, "#f8fafc")
        return s

    def soap(cx, cy):
        return "".join(_cyst(cx + dx, cy + dy, r, r * 0.9, "#f8fafc") for dx, dy, r in [(-42, -14, 26), (2, -24, 22), (42, -10, 28), (-20, 24, 24), (24, 28, 22), (66, 20, 14)])

    _cases(p, 50, 236, [("UNILOCULAR", uni, ["Cyst-like, hyperostotic border, usually in the ramus"]),
                        ("SPIDER", spider, ["Coarse strands, some over 2 mm wide"]),
                        ("HONEYCOMB", honey, ["Numerous small, fairly uniform compartments"]),
                        ("SOAP BUBBLE", soap, ["Larger compartments of variable size"])])
    p.append(_panel(24, 298, 270, 164, "FOLLICULAR"))
    for cx, cy in [(90, 372), (160, 356), (228, 378)]:
        for a in range(0, 12):
            import math as _m
            p.append(f'<circle cx="{cx + 26 * _m.cos(a * _m.pi / 6):.0f}" cy="{cy + 22 * _m.sin(a * _m.pi / 6):.0f}" r="5" fill="#3b82f6"/>')
        p.append(_dots([(cx - 6, cy - 4), (cx + 7, cy + 2), (cx - 2, cy + 8)], 2.5, "#93c5fd"))
    p.append(_wrap(159, 424, ["Discrete islands, peripheral columnar cells, stellate center"], 44))
    p.append(_panel(304, 298, 270, 164, "PLEXIFORM"))
    p.append('<path d="M326 350 Q370 326 410 356 T500 350 T554 366 M330 396 Q376 372 414 396 T504 388 T552 400 M370 342 Q380 368 372 388 M452 352 Q444 374 456 392 M520 358 Q514 376 524 394" fill="none" stroke="#3b82f6" stroke-width="9"/>')
    p.append(_wrap(439, 424, ["Network of interconnecting strands bounded by columnar cells"], 44))
    p.append(_panel(584, 298, 292, 164, "WHY IT RECURS"))
    p.append(_cyst(700, 366, 84, 40, "#ef4444", True) + _cyst(700, 366, 44, 28, "#f8fafc"))
    p.append(_dots([(638, 360), (644, 380), (762, 350), (768, 378), (700, 334), (690, 400)], 4, "#ef4444"))
    p.append(_t(700, 368, "visible margin", "#e2e8f0", 9) + _t(730, 424, "Red: actual margin between the trabeculae", "#fca5a5", 10) + _t(730, 442, "Curettage leaves tumor; resect with normal bone", "#fbbf24", 10))
    _strip(p, 474, [("Falkson 1879, Churchill 1934", "#3b82f6"), ("11 percent of odontogenic tumors", "#10b981"), ("Molar ramus area", "#f59e0b"), ("Teeth pushed apically", "#ef4444")], 32)
    p.append('</svg>')
    return "".join(p)


def _svg_m11_types():
    p = _open14(470, "TYPES OF AMELOBLASTOMA BY SITE (TOM p267-271)")

    def peri(cx, cy):
        return (_bone(cx - 80, cy + 10, 160, 50) + _tooth(cx - 40, cy + 10, 36) + _tooth(cx + 46, cy + 10, 36)
                + f'<path d="M{cx - 22} {cy + 10} Q{cx + 4} {cy + 32} {cx + 28} {cy + 10}" fill="#0b1329" stroke="#fbbf24" stroke-width="2.5"/>'
                + f'<ellipse cx="{cx + 3}" cy="{cy - 6}" rx="26" ry="18" fill="#f472b6" stroke="#fda4af"/>')

    def mural(cx, cy):
        return (_bone(cx - 100, cy - 56, 200, 116) + _cyst(cx, cy, 62, 44) + _tooth(cx, cy + 22, 22, s=0.9)
                + f'<path d="M{cx + 40} {cy - 32} Q{cx + 20} {cy - 14} {cx + 46} {cy - 4} Q{cx + 66} {cy - 12} {cx + 40} {cy - 32} Z" fill="#3b82f6"/>')

    def desmo(cx, cy):
        s = _bone(cx - 100, cy - 56, 200, 116) + _blob(cx, cy, 42)
        return s + _dots([(cx - 26, cy - 16), (cx - 8, cy - 24), (cx + 14, cy - 10), (cx + 28, cy + 8), (cx - 18, cy + 12), (cx + 4, cy + 18), (cx - 30, cy + 4)], 3)

    _cases(p, 50, 250, [("PERIPHERAL", peri, ["Gingival nodule 3 mm to 2 cm", ("Saucer-shaped erosion; simple excision", "#fbbf24")]),
                        ("MURAL, UNICYSTIC", mural, ["Grows from the lining of a dentigerous cyst", ("2nd and 3rd decades", "#fbbf24")]),
                        ("DESMOPLASTIC", desmo, ["Anterior maxilla, minute flecks of bone", ("Eversole et al 1984", "#fbbf24")])], bone=False)
    p.append(_panel(24, 312, 421, 140, "PITUITARY AMELOBLASTOMA"))
    p.append('<path d="M60 410 Q90 410 100 384 Q124 420 148 384 Q158 410 190 410" fill="none" stroke="#e2e8f0" stroke-width="5"/>' + _cyst(124, 366, 30, 18, "#ef4444"))
    p.append(_t(124, 434, "sella tursica", "#94a3b8", 9.5) + _wrap(320, 362, ["Craniopharyngioma, Rathke's pouch tumor", "Before 25 years; suprasellar", ("Diabetes insipidus, nerve compression", "#fbbf24")], 40, 10, 15))
    p.append(_panel(455, 312, 421, 140, "ADAMANTINOMA OF LONG BONES"))
    p.append('<path d="M500 346 Q494 360 506 368 L506 414 Q494 422 500 434 H540 Q546 422 534 414 L534 368 Q546 360 540 346 Z" fill="#475569" stroke="#94a3b8" stroke-width="2"/>' + _cyst(520, 392, 11, 16, "#ef4444"))
    p.append(_wrap(700, 366, ["Tibia, ulna, femur, occasionally others", "Misplaced rests or trauma implanting epithelium", ("Sometimes aggressive and metastasizing", "#fbbf24")], 52, 10, 15))
    p.append('</svg>')
    return "".join(p)


def _snow(cx, cy, n=22, rx=48, ry=30):
    pts = []
    for i in range(n):
        import math as _m
        a, r = i * 2.4, (i + 1) / n
        pts.append((round(cx + rx * r * _m.cos(a)), round(cy + ry * r * _m.sin(a))))
    return "".join(_dots([pt], 2 + (i % 3)) for i, pt in enumerate(pts))


def _svg_m11_ceot():
    p = _open14(440, "CALCIFYING EPITHELIAL ODONTOGENIC TUMOR (TOM p261-262; DMR p566-567)")

    def film(cx, cy):
        return _blob(cx, cy, 56) + _tooth(cx, cy + 14, 40) + _snow(cx, cy - 16, 26, 58, 30) + _line(cx - 52, cy - 16, cx + 48, cy + 30, "#64748b") + _line(cx + 50, cy - 24, cx - 46, cy + 34, "#64748b")

    def histo(cx, cy):
        s = _cells(round(cx - 120), round(cy - 58), 10, 6)
        for dx, dy in [(-60, -10), (40, 16)]:
            s += "".join(f'<circle cx="{cx + dx}" cy="{cy + dy}" r="{r}" fill="{"#312e81" if r == 26 else "none"}" stroke="#c4b5fd" stroke-width="2"/>' for r in (26, 19, 12, 5))
        return s

    _cases(p, 50, 260, [("DRIVEN SNOW ON THE FILM", film, ["Radiopaque foci close to the crown of an unerupted tooth", "Fine trabeculae cross in many directions"]),
                        ("LIESEGANG RINGS ON THE SLIDE", histo, ["Sheets of polyhedral epithelial cells", "Ringed calcification in amyloid-like material"])])
    _strip(p, 326, [("1 percent of odontogenic tumors", "#3b82f6"), ("Men, 8 to 92, mean 42 years", "#10b981"), ("Mandible 2:1, premolar-molar", "#f59e0b")])
    _strip(p, 374, [("Painless hard swelling", "#a78bfa"), ("Locally invasive, high recurrence", "#ef4444"), ("Local excision, limited margins", "#14b8a6")])
    p.append('</svg>')
    return "".join(p)


def _svg_m11_aot():
    p = _open14(440, "ADENOMATOID AND SQUAMOUS ODONTOGENIC TUMORS (DMR p567-571; TOM p271-272)")

    def aot(cx, cy):
        s = _cyst(cx, cy, 58, 56) + _tooth(cx, cy - 6, 50)
        import math as _m
        return s + _dots([(round(cx + 46 * _m.cos(a * 0.5)), round(cy + 44 * _m.sin(a * 0.5))) for a in range(13)], 3)

    def dent(cx, cy):
        return _cyst(cx, cy - 20, 48, 34) + _tooth(cx, cy + 8, 46) + _line(cx - 30, cy + 8, cx + 30, cy + 8, "#fbbf24", True)

    def target(cx, cy):
        return _cyst(cx, cy, 48, 44) + _dots([(cx, cy)], 20)

    def sot(cx, cy):
        return (f'<path d="M{cx - 26} {cy - 46} H{cx + 26} L{cx} {cy + 26} Z" fill="#0b1329" stroke="#f8fafc" stroke-width="2.5"/>'
                + _tooth(cx - 38, cy - 42, 78) + _tooth(cx + 38, cy - 42, 78))

    _cases(p, 50, 270, [("AOT, FOLLICULAR", aot, ["Encloses part of the root; pebbles at the periphery"]),
                        ("DENTIGEROUS CYST", dent, ["Attached at the cementoenamel junction"]),
                        ("TARGET APPEARANCE", target, ["Radiolucent halo around a dense center"]),
                        ("SQUAMOUS TUMOR", sot, ["Triangular or semicircular, cervical part of vital roots"])])
    _strip(p, 336, [("AOT: female, upper canine", "#3b82f6"), ("3 percent; 73 percent follicular", "#10b981"), ("First reported by Stafne", "#f59e0b")])
    _strip(p, 384, [("Squamous: rests of Malassez", "#a78bfa"), ("11 to 67 years, mean 40", "#14b8a6"), ("Enucleation and curettage", "#ef4444")])
    p.append('</svg>')
    return "".join(p)


def _svg_m11_mixed():
    p = _open14(440, "THREE MIXED TUMORS OVER AN UNERUPTED MOLAR (TOM p260-282; DMR p583-585)")

    def fib(cx, cy):
        return _cyst(cx, cy - 14, 62, 40) + _tooth(cx, cy + 34, 22)

    def fo(cx, cy):
        s = fib(cx, cy)
        for dx, dy in [(-34, -20), (-12, -34), (14, -18), (36, -28), (-8, -6), (34, -2)]:
            s += f'<circle cx="{cx + dx}" cy="{cy + dy}" r="6" fill="none" stroke="#f8fafc" stroke-width="4"/>'
        return s

    def ao(cx, cy):
        return (_blob(cx, cy - 10, 54, "#fca5a5") + _blob(cx, cy - 14, 24, "#f8fafc", "#e2e8f0") + _tooth(cx, cy + 36, 20)
                + _line(cx - 60, cy - 50, cx - 84, cy - 66, "#ef4444") + _line(cx + 60, cy - 50, cx + 84, cy - 66, "#ef4444"))

    _cases(p, 50, 290, [("AMELOBLASTIC FIBROMA", fib, ["No enamel, dentin or cementum", "Under 20 years, 40 percent under 10", ("Curettage", "#a7f3d0")]),
                        ("FIBRO-ODONTOMA", fo, ["Scattered doughnut opacities", "Mean 12 years, tooth fails to erupt", ("Curettage or enucleation", "#a7f3d0")]),
                        ("AMELOBLASTIC ODONTOMA", ao, ["Ameloblastoma with composite odontome", "Cortex destroyed, teeth displaced", ("Treat like ameloblastoma", "#fca5a5")])])
    _strip(p, 356, [("Cortex intact", "#10b981"), ("Expanded, smooth corticated border", "#f59e0b"), ("Cortical destruction", "#ef4444")])
    p.append(_t(450, 420, "Left alone, ameloblastic fibroma may differentiate to fibro-odontoma and mature into complex odontoma (TOM p260)", "#fbbf24", 11))
    p.append('</svg>')
    return "".join(p)


def _svg_m11_odontoma():
    p = _open14(450, "ODONTOMA: RADIOGRAPHIC TYPES (TOM p264-265; DMR p589-592)")

    def comp(cx, cy):
        s = _cyst(cx, cy - 18, 52, 34, "#cbd5e1")
        for dx, dy in [(-30, -20), (-8, -32), (16, -22), (32, -10), (-16, -4), (8, 0)]:
            s += _tooth(cx + dx, cy + dy, 14, s=0.55)
        return s + _tooth(cx, cy + 40, 18)

    def cplx(cx, cy):
        return _cyst(cx, cy - 14, 52, 40, "#cbd5e1") + _blob(cx, cy - 14, 32, "#f8fafc", "#e2e8f0") + _tooth(cx, cy + 42, 16)

    def cyst(cx, cy):
        return _cyst(cx, cy, 62, 46) + _blob(cx - 14, cy + 12, 20, "#f8fafc", "#e2e8f0")

    def dil(cx, cy):
        return _cyst(cx, cy, 46, 46, "#cbd5e1") + f'<circle cx="{cx}" cy="{cy}" r="27" fill="none" stroke="#f8fafc" stroke-width="17"/>'

    _cases(p, 50, 260, [("COMPOUND", comp, ["Denticles, each with a dark line; upper canine region"]),
                        ("COMPLEX", cplx, ["One disorganized mass; lower first and second molars"]),
                        ("CYSTIC", cyst, ["Mass or denticles inside a corticated cavity"]),
                        ("DILATED", dil, ["Doughnut with a radiolucent center"])])
    _strip(p, 326, [("Hamartoma: fails at morphodifferentiation", "#3b82f6"), ("Compound twice as common", "#10b981"), ("70 percent: adjacent tooth changes", "#f59e0b")])
    p.append(_t(450, 392, "Dark band around the mass = soft tissue capsule. Enostosis has none.", "#fbbf24", 11.5))
    p.append(_t(450, 418, "Treatment: simple local excision", "#a7f3d0", 11.5))
    p.append('</svg>')
    return "".join(p)


def _svg_m11_enameloma():
    p = _open14(420, "ENAMEL PEARL, PROJECTION SHADOW AND DENTINOMA (TOM p263-264; DMR p571)")

    def molar(cx, cy):
        return (f'<path d="M{cx - 40} {cy - 30} Q{cx - 44} {cy - 62} {cx} {cy - 56} Q{cx + 44} {cy - 62} {cx + 40} {cy - 30} L{cx + 32} {cy + 56} L{cx + 18} {cy + 56} Q{cx + 10} {cy + 4} {cx} {cy} Q{cx - 10} {cy + 4} {cx - 18} {cy + 56} L{cx - 32} {cy + 56} Z" fill="#cbd5e1" stroke="#64748b"/>')

    def pearl(cx, cy):
        return molar(cx, cy) + f'<circle cx="{cx}" cy="{cy + 4}" r="8" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/><path d="M{cx + 37} {cy - 8} q12 6 -2 16 Z" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>'

    def shadow(cx, cy):
        return molar(cx, cy) + f'<ellipse cx="{cx}" cy="{cy + 8}" rx="9" ry="12" fill="#94a3b8" stroke="#fbbf24" stroke-width="2" stroke-dasharray="3,3"/>' + _line(cx - 84, cy - 40, cx + 70, cy + 40, "#fbbf24", True)

    def dentinoma(cx, cy):
        return _cyst(cx, cy - 14, 58, 38, "#cbd5e1") + _dots([(cx - 30, cy - 16), (cx - 8, cy - 30), (cx + 18, cy - 18)], 9, "#e2e8f0") + _dots([(cx + 36, cy - 4), (cx - 14, cy - 2)], 6, "#e2e8f0") + _tooth(cx, cy + 40, 18)

    _cases(p, 50, 256, [("ENAMEL PEARL", pearl, ["Furcation of the upper molar, or profile on the root", ("Pocket formation", "#fbbf24")]),
                        ("PROJECTION SHADOW", shadow, ["Overlap of the two roots at the furcation", ("Gone when rays pass between the roots", "#fbbf24")]),
                        ("DENTINOMA", dentinoma, ["Masses at the crown of an impacted lower molar", ("Swelling with pain; dentinoid", "#fbbf24")])], bone=True)
    _strip(p, 322, [("Enameloma: 1 to 3 mm or more, hemispherical", "#3b82f6"), ("Misplaced ameloblasts", "#10b981"), ("Dentinoma: under 36, average 26 years", "#f59e0b")])
    p.append(_t(450, 392, "Pearl: remove only if it causes periodontal disease. Dentinoma: excise and curette thoroughly.", "#a7f3d0", 11))
    p.append('</svg>')
    return "".join(p)


def _svg_m11_myxoma():
    p = _open14(450, "ODONTOGENIC MYXOMA (TOM p272-273; DMR p585-588)")

    def racket(cx, cy):
        s = f'<path d="M{cx - 120} {cy - 30} Q{cx - 90} {cy - 46} {cx - 60} {cy - 34} Q{cx - 30} {cy - 46} {cx} {cy - 34} Q{cx + 40} {cy - 46} {cx + 80} {cy - 34} Q{cx + 122} {cy - 40} {cx + 124} {cy} Q{cx + 120} {cy + 42} {cx + 60} {cy + 40} H{cx - 90} Q{cx - 128} {cy + 30} {cx - 120} {cy - 30} Z" fill="#0b1329" stroke="#f8fafc" stroke-width="2.5"/>'
        for i in range(-3, 4):
            s += _line(cx + i * 30, cy - 34, cx + i * 30, cy + 38, "#cbd5e1")
        for dy in (-12, 12):
            s += _line(cx - 116, cy + dy, cx + 116, cy + dy, "#cbd5e1")
        for dx in (-90, -30, 90):
            s += _tooth(cx + dx, cy - 58, 26, s=0.8)
        return s + _t(cx + 30, cy - 52, "missing", "#fbbf24", 9.5)

    def cells(cx, cy):
        s = ""
        for i, (dx, dy) in enumerate([(-90, -30), (-40, 10), (10, -34), (60, 0), (100, -36), (-80, 36), (20, 38), (96, 34)]):
            x, y = cx + dx, cy + dy
            s += f'<path d="M{x - 26} {y - 8} Q{x} {y - 2} {x + 26} {y + 10} M{x - 18} {y + 14} Q{x} {y} {x + 18} {y - 16}" stroke="#93c5fd" stroke-width="2" fill="none"/><ellipse cx="{x}" cy="{y}" rx="7" ry="5" fill="#3b82f6"/>'
        return s

    _cases(p, 50, 256, [("TENNIS RACKET PATTERN", racket, ["Straight thin septa at right angles; scalloped between roots", ("Runs along the bone with little expansion", "#fbbf24")]),
                        ("BIOPSY", cells, ["Loose spindle and stellate cells with long fibrillar processes", ("Loose consistency: difficult to enucleate", "#fbbf24")])])
    _strip(p, 322, [("3 to 6 percent of odontogenic tumors", "#3b82f6"), ("Female, 10 to 30 years", "#10b981"), ("Mandible 3:1, zygoma", "#f59e0b")])
    _strip(p, 370, [("Bosselated surface", "#a78bfa"), ("Bright on T2 weighted MRI", "#14b8a6"), ("Resect with surrounding bone", "#ef4444")])
    p.append('</svg>')
    return "".join(p)


def _svg_m11_fibromas():
    p = _open14(430, "ODONTOGENIC FIBROMAS (TOM p273-278; DMR p581-583)")

    def peri(cx, cy):
        return (_bone(cx - 110, cy + 14, 220, 50) + _tooth(cx - 42, cy + 14, 40) + _tooth(cx + 42, cy + 14, 40)
                + f'<path d="M{cx - 8} {cy + 14} Q{cx - 34} {cy - 6} {cx - 22} {cy - 36} Q{cx} {cy - 56} {cx + 24} {cy - 34} Q{cx + 34} {cy - 6} {cx + 8} {cy + 14} Z" fill="#f472b6" stroke="#fda4af"/>'
                + _dots([(cx - 6, cy - 26), (cx + 8, cy - 18), (cx, cy - 8)], 3))

    def cent(cx, cy):
        return (_bone(cx - 120, cy - 60, 240, 124) + _blob(cx, cy - 6, 46) + _line(cx - 40, cy - 28, cx + 30, cy + 26, "#cbd5e1") + _line(cx + 34, cy - 30, cx - 26, cy + 26, "#cbd5e1")
                + _tooth(cx - 72, cy + 36, 60, up=True) + _tooth(cx + 72, cy + 36, 60, up=True))

    def gran(cx, cy):
        s = ""
        for r in range(4):
            for c in range(6):
                x, y = cx - 90 + c * 36, cy - 46 + r * 32
                s += f'<circle cx="{x}" cy="{y}" r="14" fill="#7f1d1d" stroke="#fda4af"/>' + _dots([(x - 5, y - 4), (x + 4, y - 5), (x + 5, y + 4), (x - 4, y + 5)], 1.6, "#fecaca")
        return s + f'<path d="M{cx - 60} {cy - 14} Q{cx} {cy + 6} {cx + 60} {cy - 20}" stroke="#3b82f6" stroke-width="7" fill="none"/>'

    _cases(p, 50, 270, [("PERIPHERAL", peri, ["Free gingival margin and papilla; separates teeth", ("5 to 25 years, peak 13; irritation", "#fbbf24")]),
                        ("CENTRAL", cent, ["Sclerotic margin; roots diverge or resorb", ("TOM: anterior maxilla. DMR: molar-premolar mandible", "#fbbf24")]),
                        ("GRANULAR CELL TUMOR", gran, ["Eosinophilic granular cells with cords of epithelium", ("Over 40 years, premolar-molar mandible", "#fbbf24")])], bone=False)
    _strip(p, 336, [("Simple excision, send for microscopy", "#10b981"), ("Enucleation and curettage", "#3b82f6"), ("Curettage; no recurrence", "#a78bfa")])
    p.append(_t(450, 402, "Females are affected more often in all three", "#e2e8f0", 11))
    p.append('</svg>')
    return "".join(p)


def _svg_m11_kcot():
    p = _open14(470, "KERATOCYSTIC ODONTOGENIC TUMOR: LINING, SPREAD, RECURRENCE (TOM p274-278)")
    p.append(_panel(24, 50, 420, 236, "LINING UNDER THE MICROSCOPE"))
    p.append('<path d="M44 112 Q56 100 68 112 T92 112 T116 112 T140 112 T164 112 T188 112 T212 112 T236 112 T260 112" fill="none" stroke="#fbbf24" stroke-width="5"/>')
    p.append(_cells(44, 118, 9, 2))
    for i in range(14):
        x = 44 + i * 15.6
        p.append(f'<rect x="{x:.0f}" y="160" width="13" height="30" rx="4" fill="#1d4ed8" stroke="#93c5fd"/><circle cx="{x + 6.5:.0f}" cy="168" r="3.5" fill="#dbeafe"/>')
    p.append('<rect x="44" y="192" width="216" height="66" fill="#334155"/>' + _cyst(110, 226, 17, 13, "#ef4444") + _cyst(196, 232, 14, 11, "#ef4444"))
    for y, s, c in [(112, "Corrugated parakeratin (87 percent)", "#fbbf24"), (140, "4 to 8 cells, no rete pegs", "#93c5fd"), (178, "Picket fence or tombstone layer", "#93c5fd"), (230, "Satellite (daughter) cysts", "#fca5a5")]:
        p.append(_t(350, y, s, c, 9.5))
    p.append(_t(234, 276, "Thin fragile wall is hard to enucleate in one piece", "#e2e8f0", 10))
    p.append(_panel(454, 50, 422, 236, "SPREAD ALONG THE MANDIBLE"))
    p.append('<path d="M480 150 H740 Q768 150 776 112 L784 86 H840 Q858 86 854 118 L840 216 Q830 256 780 256 H510 Q478 256 480 216 Z" fill="#475569" stroke="#94a3b8" stroke-width="2"/>')
    for x in (510, 556, 602):
        p.append(_tooth(x, 152, 34, s=0.9))
    p.append('<path d="M620 190 Q650 176 680 186 Q720 170 760 172 Q790 160 802 130 Q824 124 824 156 Q820 206 780 218 Q720 230 680 220 Q640 226 620 206 Z" fill="#0b1329" stroke="#f8fafc" stroke-width="2.5"/><path d="M838 116 Q832 236 782 240 H496" fill="none" stroke="#fbbf24" stroke-width="3" stroke-dasharray="7,4"/>')
    p.append(_t(712, 204, "cloudy", "#93c5fd", 9.5) + _t(560, 230, "canal pushed down", "#fde68a", 9.5))
    p.append(_t(665, 276, "Over 50 percent at the angle; little expansion", "#fbbf24", 10))
    p.append(_t(450, 310, "WHY IT RECURS", _ACCENT_TEXT, 12, weight="700"))
    _strip(p, 322, [("Satellite cyst left", "#ef4444"), ("New cyst forms", "#f59e0b"), ("Lining tears", "#a78bfa"), ("Intrinsic growth (Toller)", "#3b82f6"), ("Oral basal cells", "#10b981")])
    p.append(_t(450, 382, "MANAGEMENT", _ACCENT_TEXT, 12, weight="700"))
    _strip(p, 394, [("Enucleation, curettage", "#14b8a6"), ("Peripheral osteotomy", "#14b8a6"), ("Carnoy's solution", "#14b8a6"), ("Decompression tube", "#14b8a6")])
    p.append(_t(450, 454, "Renamed by WHO in 2005. Aspirate: odorless, creamy or caseous", "#e2e8f0", 10.5))
    p.append('</svg>')
    return "".join(p)


def _svg_m11_cemental():
    p = _open14(480, "PERIAPICAL CEMENTAL DYSPLASIA AND FLORID OSSEOUS DYSPLASIA (TOM p278-280; DMR p571-581)")

    def st1(cx, cy):
        return _tooth(cx, cy - 42, 50) + _cyst(cx, cy + 26, 26, 22, "#cbd5e1") + _tooth(cx - 44, cy - 42, 50) + _tooth(cx + 44, cy - 42, 50)

    def st2(cx, cy):
        return st1(cx, cy) + _dots([(cx - 8, cy + 24), (cx + 8, cy + 32), (cx + 2, cy + 16), (cx - 6, cy + 38)], 4.5)

    def st3(cx, cy):
        return st1(cx, cy) + f'<ellipse cx="{cx}" cy="{cy + 26}" rx="19" ry="15" fill="#f1f5f9"/>'

    _cases(p, 50, 236, [("STAGE I: RADIOLUCENT", st1, ["Fibrous tissue replaces bone; the tooth is vital"]),
                        ("STAGE II: MIXED", st2, ["Cementicles coalesce in the radiolucency"]),
                        ("STAGE III: RADIOPAQUE", st3, ["Dense mass, usually with a radiolucent rim"])])
    p.append(_panel(24, 298, 480, 166, "FLORID OSSEOUS DYSPLASIA"))
    p.append('<path d="M50 330 Q50 440 264 440 Q478 440 478 330 L440 330 Q440 396 264 396 Q88 396 88 330 Z" fill="#475569" stroke="#94a3b8" stroke-width="2"/>')
    p.append(_dots([(84, 384), (112, 398), (146, 408), (184, 412), (344, 412), (382, 408), (414, 398), (444, 384)], 9, "#f1f5f9"))
    p.append('<path d="M62 380 Q90 434 264 434 Q438 434 466 380" fill="none" stroke="#fbbf24" stroke-width="2" stroke-dasharray="6,4"/>')
    p.append(_t(264, 352, "Cotton wool masses, bilateral, behind the canines", "#e2e8f0", 10) + _t(264, 370, "Above the canal; three or four quadrants", "#fbbf24", 10) + _t(264, 456, "Poor blood supply: avoid infection and denture pressure", "#fca5a5", 10))
    p.append(_panel(514, 298, 362, 166, "RADIOLUCENT RIM?"))
    for i, (a, b, c) in enumerate([("Cemental dysplasia", "Rim, vital tooth", "#10b981"), ("Condensing osteitis", "No rim, non-vital", "#ef4444"), ("Idiopathic osteosclerosis", "No rim, vital", "#f59e0b"), ("Hypercementosis", "Ligament space only", "#3b82f6")]):
        p.append(_box(526, 330 + i * 32, 168, 26, a, c) + _box(700, 330 + i * 32, 164, 26, b, c))
    p.append('</svg>')
    return "".join(p)


def _svg_m11_cementoblastoma():
    p = _open14(450, "CEMENTOBLASTOMA, OSSIFYING FIBROMA AND FIBROUS DYSPLASIA (TOM p280-281; DMR p574-580)")

    def cb(cx, cy):
        import math as _m
        s = _tooth(cx, cy - 34, 40, s=1.3) + f'<circle cx="{cx}" cy="{cy + 20}" r="40" fill="#0b1329" stroke="#e2e8f0" stroke-width="2"/><circle cx="{cx}" cy="{cy + 20}" r="31" fill="#cbd5e1"/>'
        for a in range(8):
            s += _line(cx, cy + 20, round(cx + 30 * _m.cos(a * _m.pi / 4)), round(cy + 20 + 30 * _m.sin(a * _m.pi / 4)), "#475569")
        return s

    def of(cx, cy):
        s = "".join(_cyst(cx, cy + 6, r, r * 0.72, c, d) for r, c, d in [(66, "#f8fafc", False), (48, "#475569", True), (28, "#475569", True)])
        return s + _snow(cx, cy + 6, 18, 48, 32) + f'<path d="M{cx - 120} {cy + 50} Q{cx} {cy + 72} {cx + 120} {cy + 50}" fill="none" stroke="#fbbf24" stroke-width="3" stroke-dasharray="6,4"/>'

    def fd(cx, cy):
        s = "".join(f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r * 0.5:.0f}" fill="#cbd5e1" opacity="0.14"/>' for r in (110, 96, 82, 66, 50))
        return s + _dots([(cx + dx, cy + dy) for dx in range(-60, 70, 20) for dy in (-18, 0, 18)], 1.8, "#f1f5f9")

    _cases(p, 50, 266, [("CEMENTOBLASTOMA", cb, ["Mass fused to the root of a vital lower first molar", ("Wheel spokes, dark halo, pain", "#fbbf24")]),
                        ("OSSIFYING FIBROMA", of, ["Capsule; grows concentrically from an epicenter", ("Canal and teeth displaced; roots resorbed", "#fbbf24")]),
                        ("FIBROUS DYSPLASIA", fd, ["Granular, blends into normal bone", ("Bone keeps its shape; no epicenter", "#fbbf24")])])
    _strip(p, 332, [("Remove tooth with mass, or amputate and root fill", "#10b981"), ("Conservative enucleation", "#3b82f6"), ("Resorption rare", "#a78bfa")])
    p.append(_t(450, 396, "Cementoblastoma: Norberg 1930, under 1 percent of odontogenic tumors", "#e2e8f0", 11))
    p.append(_t(450, 420, "Juvenile ossifying fibroma: first two decades, rapid growth, severe deformity", "#fca5a5", 11))
    p.append('</svg>')
    return "".join(p)


def _svg_m11_malignant():
    p = _open14(470, "MALIGNANT AMELOBLASTOMA AND ODONTOGENIC SARCOMAS (TOM p282-286)")
    p.append(_box(330, 52, 240, 36, "AMELOBLASTOMA", "#e2e8f0", 12))
    p.append(_line(400, 88, 232, 116, "#f59e0b") + _line(500, 88, 668, 116, "#ef4444"))
    for x, h, c, ls in [(24, "MALIGNANT AMELOBLASTOMA", "#f59e0b", ["Primary looks like ordinary ameloblastoma", "Metastasis has the SAME histology", "Diagnosis rests on metastasis"]),
                        (456, "AMELOBLASTIC CARCINOMA", "#ef4444", ["Obvious histological malignant change", "Metastasis does NOT resemble the primary odontogenic tumor"])]:
        p.append(f'<rect x="{x}" y="116" width="420" height="96" rx="8" fill="{_PANEL}" stroke="{c}" stroke-width="1.5"/>')
        p.append(_t(x + 210, 138, h, c, 12, weight="700") + _wrap(x + 210, 160, ls, 64, 10.5, 15, 3))
    p.append(_t(450, 238, "METASTATIC SITES", _ACCENT_TEXT, 12, weight="700"))
    _strip(p, 248, [("Lungs", "#ef4444"), ("Spleen", "#f59e0b"), ("Kidney", "#a78bfa"), ("Lymph nodes", "#3b82f6"), ("Ileum", "#14b8a6")], 32)
    data = [("FIBROSARCOMA", ["Ameloblastic; mesenchyme malignant", "Average 30, males, painful, soft"], "#ef4444"), ("ODONTOSARCOMA", ["As fibrosarcoma with limited dysplastic dentin and enamel"], "#f59e0b"),
            ("ODONTOGENIC FIBROSARCOMA", ["Fleshy bulky growth, poor prognosis"], "#a78bfa"), ("CLEAR CELL CARCINOMA", ["Women over 60", "Glycogen-rich clear cells"], "#3b82f6")]
    for i, (h, ls, c) in enumerate(data):
        x = 24 + i * 215
        p.append(f'<rect x="{x}" y="296" width="206" height="116" rx="8" fill="{_PANEL}" stroke="{c}" stroke-width="1.5"/>')
        p.append(_t(x + 103, 320, h, c, 10.5, weight="700") + _wrap(x + 103, 344, ls, 34, 10, 15))
    p.append(_t(450, 442, "Radical or en-bloc resection; radiation and chemotherapy for pulmonary metastasis of malignant ameloblastoma", "#fbbf24", 11))
    p.append('</svg>')
    return "".join(p)


def _svg_m11_pioc():
    p = _open14(460, "PRIMARY INTRAOSSEOUS CARCINOMA AND CARCINOMA IN A CYST (TOM p284-285)")
    p.append(_panel(24, 50, 420, 220, "TEETH FLOATING IN SPACE"))
    p.append(_bone(44, 116, 380, 118))
    p.append('<path d="M120 116 L134 142 L122 160 L146 182 L140 206 L170 200 L190 220 L214 204 L246 216 L262 196 L290 200 L286 172 L306 158 L292 138 L304 116 Z" fill="#0b1329" stroke="#fca5a5" stroke-width="2"/>')
    for x in (80, 170, 212, 254, 350):
        p.append(_tooth(x, 118, 42))
    p.append(_t(212, 194, "ragged, purely lytic", "#fca5a5", 9.5) + _t(234, 256, "Lamina dura and supporting bone are lost", "#fbbf24", 10.5))
    p.append(_panel(454, 50, 422, 220, "THREE TYPES AND KEY FACTS"))
    for i, (s, c) in enumerate([("1. From an odontogenic cyst", "#3b82f6"), ("2. From an ameloblastoma", "#f59e0b"), ("3. De novo from epithelial residues", "#ef4444")]):
        p.append(_box(474, 84 + i * 36, 382, 28, s, c, 11))
    p.append(_wrap(665, 210, ["6th and 7th decades, males 2:1, molar region of the mandible", ("Non-healing socket, lip paresthesia, normal surface epithelium", "#fbbf24")], 66, 10.5, 16))
    p.append(_panel(24, 282, 852, 160, "CARCINOMA EX ODONTOGENIC CYST: THE BORDER TELLS THE STORY"))

    def ragged(cx, cy):
        return f'<path d="M{cx - 60} {cy - 8} L{cx - 40} {cy - 34} L{cx - 14} {cy - 24} L{cx + 12} {cy - 40} L{cx + 34} {cy - 20} L{cx + 66} {cy - 14} L{cx + 46} {cy + 8} L{cx + 58} {cy + 28} L{cx + 16} {cy + 22} L{cx - 8} {cy + 36} L{cx - 32} {cy + 20} L{cx - 64} {cy + 24} Z" fill="#0b1329" stroke="#475569" stroke-width="1"/>'

    p.append(_bone(44, 314, 246, 84) + _cyst(167, 356, 52, 30, "#f8fafc") + _bone(327, 314, 246, 84) + _cyst(450, 356, 54, 30, "#f8fafc", True)
             + '<path d="M486 334 Q520 340 506 372 Q480 388 470 366 Z" fill="#7f1d1d" stroke="#ef4444"/>' + _bone(610, 314, 246, 84) + ragged(733, 356))
    for x, s in [(167, "Early: round, corticated"), (450, "Smooth border being lost"), (733, "Advanced: infiltrative, not hydraulic")]:
        p.append(_t(x, 418, s, "#e2e8f0", 10.5))
    p.append(_t(450, 435, "Keratocyst is most likely to change. Reactive sclerosis at the edge suggests infection instead.", "#fbbf24", 10))
    p.append('</svg>')
    return "".join(p)


REGISTRY.update({
    "om_m11_general_classification": _svg_m11_general,
    "om_m11_ameloblastoma": _svg_m11_ameloblastoma,
    "om_m11_types_of_ameloblastoma": _svg_m11_types,
    "om_m11_ceot_pindborg": _svg_m11_ceot,
    "om_m11_aot_squamous": _svg_m11_aot,
    "om_m11_ameloblastic_mixed_tumors": _svg_m11_mixed,
    "om_m11_odontoma": _svg_m11_odontoma,
    "om_m11_enameloma_dentinoma": _svg_m11_enameloma,
    "om_m11_odontogenic_myxoma": _svg_m11_myxoma,
    "om_m11_odontogenic_fibromas": _svg_m11_fibromas,
    "om_m11_keratocystic_odontogenic_tumor": _svg_m11_kcot,
    "om_m11_cemental_dysplasia": _svg_m11_cemental,
    "om_m11_cementoblastoma_ossifying_fibroma": _svg_m11_cementoblastoma,
    "om_m11_malignant_ameloblastoma_sarcomas": _svg_m11_malignant,
    "om_m11_primary_intraosseous_carcinoma": _svg_m11_pioc,
})

LAYMAN_ANALOGIES.update({
    "om_m11_general_classification": {"title": "A Guest Who Leaves and a Guest Who Stays", "analogy": "A hamartoma grows with the child and stops when the child stops. A neoplasm is the guest who keeps taking more rooms long after the party has ended."},
    "om_m11_ameloblastoma": {"title": "Roots Under a Fence", "analogy": "The tumor creeps between the bony trabeculae like roots under a garden fence. Cutting the grass on your side (curettage) leaves the roots next door, so it grows back."},
    "om_m11_types_of_ameloblastoma": {"title": "One Family, Many Addresses", "analogy": "The same tissue settles at different addresses: the gum, the wall of a cyst, the front of the maxilla, beside the pituitary and in the shin bone. The address decides how it behaves and how it looks."},
    "om_m11_ceot_pindborg": {"title": "Snow Blown Against a Post", "analogy": "The unerupted crown stands like a post in an empty dark field and white flecks collect against it. That is driven snow around the crown."},
    "om_m11_aot_squamous": {"title": "A Sock and a Hat", "analogy": "A dentigerous cyst is a hat that stops at the neck of the tooth. An AOT is a sock pulled further down over the root."},
    "om_m11_ameloblastic_mixed_tumors": {"title": "Three Stages of a Building Site", "analogy": "Ameloblastic fibroma has the workers but no bricks. The fibro-odontoma has bricks scattered around. The ameloblastic odontoma has a finished heap of bricks and also a gang of trespassers who will come back unless cleared out properly."},
    "om_m11_odontoma": {"title": "A Bag of Toy Teeth and a Lump of Clay", "analogy": "The compound odontoma is a bag full of toy teeth. The complex odontoma is the same clay never shaped into teeth. Both sit in a thin soft wrapper, the dark line on the film."},
    "om_m11_enameloma_dentinoma": {"title": "A Drop of Paint on the Wrong Wall", "analogy": "A few painters (ameloblasts) wander down to the root and leave one drop of enamel there. Plaque cannot be brushed from behind the drop, so a pocket forms."},
    "om_m11_odontogenic_myxoma": {"title": "Jelly in a Net", "analogy": "The tumor is jelly held in a net of thin straight strings. Lift it and the jelly slips through into the marrow, so the surgeon takes the net and some of the wall around it."},
    "om_m11_odontogenic_fibromas": {"title": "Outside the Door and Inside the Wall", "analogy": "The peripheral fibroma grows outside the door, on the gum, where rough calculus keeps rubbing. The central one grows inside the wall of bone and is seen only when the wall bulges."},
    "om_m11_keratocystic_odontogenic_tumor": {"title": "Dandelion Seeds in the Lawn", "analogy": "Pull up the dandelion and it returns, because small seeds (satellite cysts) lie in the turf around it. So the surgeon also treats the turf: osteotomy, Carnoy's solution and removal of the mucosa above."},
    "om_m11_cemental_dysplasia": {"title": "Wet Cement Setting", "analogy": "Stage I is the empty hole, stage II is cement with lumps, stage III is the hard set block with a thin gap around it. The tooth standing above it stays alive throughout."},
    "om_m11_cementoblastoma_ossifying_fibroma": {"title": "A Golf Ball Stuck to the Root", "analogy": "Cementoblastoma is a golf ball glued to the root with a thin dark gap around it. Ossifying fibroma is a balloon blown up from one point, while fibrous dysplasia is dough that swells the whole loaf without an edge."},
    "om_m11_malignant_ameloblastoma_sarcomas": {"title": "The Traveller and the Changed Man", "analogy": "Malignant ameloblastoma travels to the lung but keeps the same face. Ameloblastic carcinoma has already changed its face at home before it travels."},
    "om_m11_primary_intraosseous_carcinoma": {"title": "A Balloon That Loses Its Skin", "analogy": "A cyst is a full balloon with a smooth white skin on the film. When the skin blurs and the balloon stops looking tight, suspect that something is eating through the wall."},
})

FLASHCARDS.update({
    "om_m11_general_classification": [
        {"q": "Hamartoma?", "a": "Growth of tissue in its usual location that stops with the associated parts (DMR p552)."},
        {"q": "Benign root resorption?", "a": "Smooth; malignant gives a spiked root (DMR p554)."},
        {"q": "Tumors above the canal?", "a": "Odontogenic (DMR p553)."},
        {"q": "WHO 2005 epithelium only?", "a": "Ameloblastoma, SOT, Pindborg's tumor (TOM p259)."},
        {"q": "Driven snow?", "a": "CEOT (DMR p553)."}
    ],
    "om_m11_ameloblastoma": [
        {"q": "First described?", "a": "Falkson, 1879 (TOM p266)."},
        {"q": "Share of odontogenic tumors?", "a": "11 percent (TOM p266)."},
        {"q": "Tooth displacement?", "a": "Apical (DMR p563)."},
        {"q": "Least efficient treatment?", "a": "Curettage (TOM p271)."},
        {"q": "Never infiltrates?", "a": "Haversian canal (TOM p268)."}
    ],
    "om_m11_types_of_ameloblastoma": [
        {"q": "Peripheral type size?", "a": "3 mm to 2 cm (TOM p270)."},
        {"q": "Rathke's pouch tumor?", "a": "Pituitary ameloblastoma, craniopharyngioma (TOM p270)."},
        {"q": "Desmoplastic site?", "a": "Anterior maxilla (TOM p270)."},
        {"q": "Mural ameloblastoma from?", "a": "Dentigerous cyst lining (TOM p267)."},
        {"q": "Long bones?", "a": "Tibia, ulna, femur (TOM p270)."}
    ],
    "om_m11_ceot_pindborg": [
        {"q": "Synonym?", "a": "Pindborg's tumor, calcifying ameloblastoma (TOM p261)."},
        {"q": "Radiographic sign?", "a": "Driven snow (TOM p262)."},
        {"q": "Histology sign?", "a": "Liesegang rings (TOM p262)."},
        {"q": "Mean age?", "a": "42 years (TOM p261)."},
        {"q": "Treatment?", "a": "Local excision, limited margins (TOM p262)."}
    ],
    "om_m11_aot_squamous": [
        {"q": "AOT patient?", "a": "Young female, upper canine (DMR p568)."},
        {"q": "AOT follicular share?", "a": "73 percent (DMR p568)."},
        {"q": "Target appearance?", "a": "Halo with a dense central mass (DMR p568)."},
        {"q": "SOT origin?", "a": "Rests of Malassez (TOM p271)."},
        {"q": "SOT shape?", "a": "Semicircular or triangular, cervical (TOM p272)."}
    ],
    "om_m11_ameloblastic_mixed_tumors": [
        {"q": "Soft odontoma?", "a": "Ameloblastic fibroma (TOM p260)."},
        {"q": "Under 10 years?", "a": "40 percent of ameloblastic fibromas (TOM p260)."},
        {"q": "Doughnut opacities?", "a": "Ameloblastic fibro-odontoma (DMR p585)."},
        {"q": "Mean age of fibro-odontoma?", "a": "12 years (TOM p281)."},
        {"q": "Treat ameloblastic odontoma?", "a": "As ameloblastoma (TOM p282)."}
    ],
    "om_m11_odontoma": [
        {"q": "Commonest type?", "a": "Compound, 2 to 1 (TOM p264)."},
        {"q": "Complex site?", "a": "Mandibular first and second molar (TOM p264)."},
        {"q": "Failed stage?", "a": "Morphodifferentiation (TOM p264)."},
        {"q": "Tooth disturbance?", "a": "70 percent (TOM p264)."},
        {"q": "Treatment?", "a": "Simple excision (TOM p266)."}
    ],
    "om_m11_enameloma_dentinoma": [
        {"q": "Enameloma site?", "a": "Upper molar furcation (TOM p263)."},
        {"q": "Enameloma shape?", "a": "Hemispherical (TOM p263)."},
        {"q": "Mimic at the furcation?", "a": "Projection shadow (TOM p263)."},
        {"q": "Dentinoma age?", "a": "Average 26 (TOM p263)."},
        {"q": "Dentinoma histology?", "a": "Dentinoid or osteodentin (TOM p264)."}
    ],
    "om_m11_odontogenic_myxoma": [
        {"q": "Pattern?", "a": "Tennis racket (TOM p272)."},
        {"q": "Incidence?", "a": "3 to 6 percent (TOM p272)."},
        {"q": "Tooth clue?", "a": "Congenitally missing (TOM p272)."},
        {"q": "MRI?", "a": "Bright on T2 (DMR p586)."},
        {"q": "Treatment?", "a": "Resection with surrounding bone (TOM p273)."}
    ],
    "om_m11_odontogenic_fibromas": [
        {"q": "Peripheral peak age?", "a": "13 years (TOM p273)."},
        {"q": "Peripheral cause?", "a": "Calculus, faulty restoration (TOM p273)."},
        {"q": "Central types?", "a": "Simple, WHO granular cell (DMR p581)."},
        {"q": "Central biopsy?", "a": "Equidistant fibroblasts (TOM p274)."},
        {"q": "Granular cell age?", "a": "Over 40 (TOM p278)."}
    ],
    "om_m11_keratocystic_odontogenic_tumor": [
        {"q": "Renamed?", "a": "WHO, 2005 (TOM p274)."},
        {"q": "Para to ortho?", "a": "87 to 13 percent (TOM p274)."},
        {"q": "Basal layer?", "a": "Picket fence, tombstone (TOM p277)."},
        {"q": "Aspirate?", "a": "Creamy, caseous, odorless (TOM p275)."},
        {"q": "Drain material?", "a": "Polyethylene tube (TOM p277)."}
    ],
    "om_m11_cemental_dysplasia": [
        {"q": "Sex ratio?", "a": "1:9 male to female (TOM p278)."},
        {"q": "Stage II name?", "a": "Cementoblastic stage (TOM p279)."},
        {"q": "Usual size?", "a": "Less than 1 cm (DMR p572)."},
        {"q": "FOD quadrants?", "a": "Three or four (DMR p580)."},
        {"q": "FOD infection reason?", "a": "Poor vascular supply (DMR p580)."}
    ],
    "om_m11_cementoblastoma_ossifying_fibroma": [
        {"q": "Described by?", "a": "Norberg, 1930 (TOM p280)."},
        {"q": "Commonest tooth?", "a": "Mandibular first molar (TOM p280)."},
        {"q": "Pattern?", "a": "Wheel spoke (TOM p280)."},
        {"q": "COF growth?", "a": "Concentric (DMR p577)."},
        {"q": "COF treatment?", "a": "Conservative enucleation (DMR p580)."}
    ],
    "om_m11_malignant_ameloblastoma_sarcomas": [
        {"q": "Same histology in the lung?", "a": "Malignant ameloblastoma (TOM p283)."},
        {"q": "Mean age?", "a": "28 to 32 years (TOM p283)."},
        {"q": "Fibrosarcoma swelling?", "a": "Soft and painful (TOM p282)."},
        {"q": "Clear cell patient?", "a": "Woman over 60 (TOM p285)."},
        {"q": "Lung metastasis treatment?", "a": "Radiation and chemotherapy (TOM p284)."}
    ],
    "om_m11_primary_intraosseous_carcinoma": [
        {"q": "Sex ratio?", "a": "Males 2:1 (TOM p284)."},
        {"q": "Socket sign?", "a": "Non-healing (TOM p284)."},
        {"q": "Floating teeth?", "a": "Lamina dura and bone lost (TOM p284)."},
        {"q": "Cyst most at risk?", "a": "Keratocyst (TOM p285)."},
        {"q": "Infected cyst clue?", "a": "Reactive sclerosis (TOM p285)."}
    ],
})


# ---------------------------------------------------------------- TOM Chapter 12 with DMR Chapter 26 (non-odontogenic tumors)

def _m12(title, cases, strip, foot, bone=False, art=130, cap=70):
    """Row of equal picture panels, a strip of key facts and footer lines."""
    top = 34 + art + cap
    h = 50 + top + 12 + 36 + 14 + 22 * len(foot) + 10
    p = _open14(h, title)
    _cases(p, 50, top, cases, bone, art)
    _strip(p, 50 + top + 12, strip)
    for i, (s, c) in enumerate(foot):
        p.append(_t(450, 50 + top + 72 + 22 * i, s, c, 11))
    p.append('</svg>')
    return "".join(p)


def _muc(cx, y, w=170, d=34):
    """Surface epithelium over connective tissue, top edge at y."""
    return (f'<rect x="{cx - w / 2}" y="{y}" width="{w}" height="{d}" fill="#3b1f35"/>'
            f'<rect x="{cx - w / 2}" y="{y}" width="{w}" height="9" fill="#f9a8d4"/>')


def _dome(cx, y, rx, ry, fill="#f9a8d4", stroke="#e2e8f0"):
    return f'<path d="M{cx - rx} {y} Q{cx - rx} {y - ry} {cx} {y - ry} Q{cx + rx} {y - ry} {cx + rx} {y} Z" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'


def _path(d, stroke="#e2e8f0", sw=2, fill="none", dash=""):
    x = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{x}/>'


def _oval(cx, cy, rx, ry, fill, stroke="#e2e8f0", sw=1.5):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


_YEL, _RED, _GRN, _WHT = "#fbbf24", "#fca5a5", "#bbf7d0", "#e2e8f0"


def _svg_m12_class():
    p = _open14(470, "BENIGN NON-ODONTOGENIC TUMORS BY TISSUE OF ORIGIN (TOM p289; DMR p554-555)")
    p.append(_box(320, 50, 260, 34, "TISSUE OF ORIGIN", "#e2e8f0", 12))
    data = [("EPITHELIAL", ["Papilloma, keratoacanthoma, squamous acanthoma, nevus"], "#f472b6"),
            ("FIBROUS", ["Fibroma, epulis, histiocytoma, desmoplastic fibroma, myxoma"], "#a78bfa"),
            ("CARTILAGE", ["Chondroma, chondroblastoma, chondromyxoid fibroma"], "#38bdf8"),
            ("ADIPOSE", ["Lipoma, angiolipoma"], "#fbbf24"),
            ("BONE", ["Osteoma, osteoid osteoma, osteoblastoma, tori, osteomatosis"], "#e2e8f0"),
            ("VASCULAR", ["Hemangioma, lymphangioma, arteriovenous fistula, glomus tumor"], "#ef4444"),
            ("NEURAL", ["Neurofibroma, neurolemmoma, ganglioneuroma, neuroma"], "#f59e0b"),
            ("MUSCLE", ["Leiomyoma, rhabdomyoma, granular cell myoblastoma"], "#fb7185"),
            ("GIANT CELL", ["Central and peripheral giant cell lesions"], "#14b8a6"),
            ("TERATOMA", ["Tissue from all three germ layers"], "#10b981")]
    p.append(_line(450, 84, 450, 104, "#e2e8f0") + _line(107, 104, 793, 104, "#e2e8f0"))
    for i, (h, ls, c) in enumerate(data):
        x, y = 24 + (i % 5) * 172, 118 + (i // 5) * 128
        if i < 5:
            p.append(_line(x + 82, 104, x + 82, 118, c))
        p.append(f'<rect x="{x}" y="{y}" width="164" height="114" rx="8" fill="{_PANEL}" stroke="{c}" stroke-width="1.5"/>')
        p.append(_t(x + 82, y + 24, h, c, 11.5, weight="700") + _wrap(x + 82, y + 46, ls, 26, 10, 15))
    p.append(_box(24, 380, 420, 34, "BENIGN: slow, painless, capsule, smooth, never metastasizes", "#10b981", 11))
    p.append(_box(456, 380, 420, 34, "TORI, EXOSTOSES: normal tissue, limited growth, not true tumors", "#f59e0b", 11))
    p.append(_t(450, 442, "DMR adds salivary gland tumors to the table (p555)", "#93c5fd", 11))
    p.append('</svg>')
    return "".join(p)


def _svg_m12_papilloma():
    def pap(cx, cy):
        s = _muc(cx, cy + 30)
        s += f'<rect x="{cx - 9}" y="{cy + 4}" width="18" height="30" fill="#f9a8d4"/>'
        for dx, dy, r in [(-40, 2, 13), (-28, -18, 14), (-8, -30, 15), (14, -30, 15), (32, -16, 14), (42, 4, 13), (0, -6, 22), (-18, 4, 14), (20, 4, 14)]:
            s += _oval(cx + dx, cy + dy, r, r, "#f1f5f9", "#94a3b8", 1)
        return s + _path(f"M{cx - 34} {cy + 32} Q{cx} {cy + 62} {cx + 34} {cy + 32}", _YEL, 2, dash="5,3")

    def xan(cx, cy):
        s = _muc(cx, cy + 14, d=48) + "".join(_path(f"M{cx - 44 + i * 14} {cy + 16} L{cx - 37 + i * 14} {cy - 4} L{cx - 30 + i * 14} {cy + 16} Z", "#94a3b8", 1, "#fef3c7") for i in range(6))
        return s + "".join(_oval(cx - 44 + i * 18, cy + 40, 8, 8, "#fde68a", "#b45309", 1) for i in range(6))

    def kera(cx, cy):
        s = _muc(cx, cy + 24)
        s += _path(f"M{cx - 56} {cy + 26} Q{cx - 58} {cy - 30} {cx - 26} {cy - 28} Q{cx - 14} {cy + 10} {cx} {cy + 10} Q{cx + 14} {cy + 10} {cx + 26} {cy - 28} Q{cx + 58} {cy - 30} {cx + 56} {cy + 26} Z", "#e2e8f0", 1.5, "#f9a8d4")
        return s + _path(f"M{cx - 25} {cy - 26} Q{cx - 13} {cy + 8} {cx} {cy + 8} Q{cx + 13} {cy + 8} {cx + 25} {cy - 26} Q{cx} {cy - 42} {cx - 25} {cy - 26} Z", "#92400e", 1, "#d97706")

    return _m12("PAPILLOMA, VERRUCIFORM XANTHOMA AND KERATOACANTHOMA (TOM p289-291)",
                [("PAPILLOMA", pap, ["Cauliflower surface on a stalk, 2 mm to 2 cm", ("Elliptic incision at the base of the stalk", _YEL)]),
                 ("VERRUCIFORM XANTHOMA", xan, ["Slightly elevated, papillary; gingiva, middle-aged women", ("Foam cells lie below the epithelium", _YEL)]),
                 ("KERATOACANTHOMA", kera, ["Dome with a central keratin plug, 1 to 2 cm", ("Rolled margin; sun exposed skin, lip", _YEL)])],
                [("Grows 4 to 8 weeks", "#ef4444"), ("Static 4 to 8 weeks", "#f59e0b"), ("Regresses 6 to 8 weeks", "#10b981")],
                [("The three boxes above are the life of a keratoacanthoma, the self-healing carcinoma", _WHT), ("All three are excised; in keratoacanthoma the surgical scar is more cosmetic than that of regression", _GRN)])


def _svg_m12_nevus():
    def skin(cx, cy):
        s = f'<rect x="{cx - 86}" y="{cy - 28}" width="172" height="84" fill="#5b3a4a"/>'
        return s + _path(f"M{cx - 86} {cy - 28} H{cx + 86} V{cy - 6} Q{cx + 64} {cy + 8} {cx + 43} {cy - 6} Q{cx + 21} {cy + 8} {cx} {cy - 6} Q{cx - 21} {cy + 8} {cx - 43} {cy - 6} Q{cx - 64} {cy + 8} {cx - 86} {cy - 6} Z", "#f9a8d4", 1, "#f9a8d4")
    J = [(-44, -6), (-32, -4), (-20, 0), (-6, -5), (8, -5), (22, 0), (34, -4), (46, -6)]
    D = [(-30, 16), (-14, 22), (2, 16), (18, 24), (32, 16), (-20, 34), (8, 36), (24, 38)]
    B = [(-34, 42), (-20, 46), (-6, 41), (10, 47), (24, 42), (36, 46)]

    def cells(pts):
        return lambda cx, cy: skin(cx, cy) + _dots([(cx + a, cy + b) for a, b in pts], 5, "#1c1917")

    return _m12("NEVUS: THE LEVEL OF THE NEVUS CELLS (TOM p291-293)",
                [("JUNCTIONAL", cells(J), ["Basal layer, earliest form", ("Flat, brown to black", _YEL)]),
                 ("COMPOUND", cells(J + D), ["Junction and dermis", ("Slightly elevated, brown or tan", _YEL)]),
                 ("INTRADERMAL", cells(D), ["Dermis only", ("Hair; may lack pigment", _YEL)]),
                 ("BLUE", cells(B), ["Deep connective tissue", ("Vessels dampen brown to blue", _YEL)])],
                [("Halo: immune destruction, trunk", "#a78bfa"), ("Spitz: children, under 6 mm", "#f472b6"), ("Congenital: small 1-20 cm, large over 20", "#3b82f6")],
                [("Mouth: hard palate, buccal mucosa, lip, gingiva; usually under 1 cm", _WHT), ("Remove if rubbed by clothing, or suddenly larger, darker or ulcerated", _RED)])


def _svg_m12_fibroma():
    def fib(cx, cy):
        return _muc(cx, cy + 20) + _dome(cx, cy + 24, 40, 50) + _path(f"M{cx - 24} {cy + 8} Q{cx} {cy - 12} {cx + 24} {cy + 8} M{cx - 26} {cy + 18} Q{cx} {cy} {cx + 26} {cy + 18}", "#be185d", 1.5)

    def fiss(cx, cy):
        s = _path(f"M{cx - 86} {cy + 56} V{cy - 10} Q{cx - 50} {cy + 40} {cx - 20} {cy + 34} Q{cx + 6} {cy + 40} {cx + 20} {cy - 20} H{cx + 86} V{cy + 56} Z", "#f9a8d4", 2, "#5b3a4a")
        s += _oval(cx - 46, cy + 10, 17, 24, "#f9a8d4") + _oval(cx + 2, cy + 12, 15, 22, "#f9a8d4")
        return s + _path(f"M{cx - 30} {cy - 60} H{cx + 60} V{cy - 26} H{cx - 10} L{cx - 20} {cy + 28} L{cx - 28} {cy + 28} Z", "#fecdd3", 1.5, "#e11d48")

    def epul(cx, cy):
        return _tooth(cx - 30, cy + 8, 44, s=1.6) + _tooth(cx + 30, cy + 8, 44, s=1.6) + _path(f"M{cx - 86} {cy + 12} H{cx + 86} V{cy + 60} H{cx - 86} Z", "#f9a8d4", 1.5, "#9d4b6e") + _oval(cx, cy, 15, 24, "#ef4444") + _dots([(cx - 14, cy + 22), (cx + 14, cy + 22)], 4, "#a16207")

    def giant(cx, cy):
        s = _muc(cx, cy + 24) + _oval(cx, cy - 6, 26, 30, "#f9a8d4") + f'<rect x="{cx - 7}" y="{cy + 18}" width="14" height="10" fill="#f9a8d4"/>'
        for dx, dy in [(-8, -14), (8, 0)]:
            x, y = cx + dx, cy + dy
            s += _path(f"M{x - 12} {y} L{x - 3} {y - 4} L{x} {y - 11} L{x + 4} {y - 4} L{x + 12} {y} L{x + 3} {y + 4} L{x} {y + 10} L{x - 4} {y + 4} Z", "#1e3a8a", 1, "#93c5fd") + _dots([(x - 3, y), (x + 3, y)], 1.8, "#1e3a8a")
        return s

    return _m12("REACTIVE FIBROUS GROWTHS (TOM p293-297)",
                [("FIBROMA", fib, ["Sessile smooth pink dome", ("Chronic irritation", _YEL)]),
                 ("EPULIS FISSURATUM", fiss, ["Two rolls with a groove for the flange", ("Overextended denture", _YEL)]),
                 ("FIBROUS EPULIS", epul, ["Interdental papilla, females 4:1", ("Subgingival calculus, caries", _YEL)]),
                 ("GIANT CELL FIBROMA", giant, ["Under 1 cm, pedunculated", ("Stellate giant fibroblasts", _YEL)])],
                [("Remove the irritation", "#ef4444"), ("Excise the tissue", "#10b981"), ("Giant cell fibroma: no irritation", "#3b82f6")],
                [("Leaf-like denture fibroma: flattened pink mass under the denture on the hard palate", _WHT)])


def _svg_m12_desmoplastic():
    def jaw(cx, cy):
        s = _bone(cx - 126, cy - 30, 252, 94) + _path(f"M{cx - 86} {cy - 8} Q{cx - 40} {cy - 24} {cx + 6} {cy - 18} Q{cx + 86} {cy - 20} {cx + 92} {cy + 10} L{cx + 70} {cy + 40} L{cx + 78} {cy + 72} L{cx + 34} {cy + 66} L{cx - 20} {cy + 72} L{cx - 74} {cy + 40} Z", "#cbd5e1", 1.5, "#0b1329")
        for a, b, c, d in [(-60, -14, -34, 58), (-10, -18, 6, 66), (40, -18, 44, 64), (-80, 20, 84, 16)]:
            s += f'<line x1="{cx + a}" y1="{cy + b}" x2="{cx + c}" y2="{cy + d}" stroke="#f8fafc" stroke-width="6"/>'
        return s + f'<g transform="rotate(16 {cx - 42} {cy - 28})">{_tooth(cx - 42, cy - 28, 36)}</g><g transform="rotate(-16 {cx + 34} {cy - 28})">{_tooth(cx + 34, cy - 28, 36)}</g>'

    def herring(cx, cy):
        s = f'<rect x="{cx - 80}" y="{cy - 50}" width="160" height="100" rx="8" fill="#3b1f35"/>'
        for c in range(6):
            for r in range(7):
                x, y, k = cx - 70 + c * 24, cy - 42 + r * 13, 1 if c % 2 else -1
                s += f'<line x1="{x}" y1="{y + 5 * k}" x2="{x + 22}" y2="{y - 5 * k}" stroke="#f9a8d4" stroke-width="2.5"/>'
        return s

    def wheel(cx, cy):
        import math as _m
        s = f'<rect x="{cx - 80}" y="{cy - 50}" width="160" height="100" rx="8" fill="#3b1f35"/>'
        for ox, oy in [(-38, -12), (36, 10)]:
            for i in range(12):
                a = i * _m.pi / 6
                s += _path(f"M{cx + ox + 7 * _m.cos(a):.0f} {cy + oy + 7 * _m.sin(a):.0f} Q{cx + ox + 20 * _m.cos(a + .25):.0f} {cy + oy + 20 * _m.sin(a + .25):.0f} {cx + ox + 31 * _m.cos(a + .6):.0f} {cy + oy + 31 * _m.sin(a + .6):.0f}", "#f9a8d4", 2.5)
        return s

    return _m12("DESMOPLASTIC FIBROMA AND FIBROUS HISTIOCYTOMA (TOM p295-296; DMR p593)",
                [("DESMOPLASTIC FIBROMA", jaw, ["Very coarse thick septa; cortex broken", ("Contiguous roots diverge", _YEL)]),
                 ("HERRINGBONE PATTERN", herring, ["Collagen in fascicles: herringbone, chevron or storiform", ("Cells lack pleomorphism", _YEL)]),
                 ("CARTWHEEL PATTERN", wheel, ["Whorls of fibroblast-like cells and histiocytes", ("Fibrous histiocytoma", _YEL)])],
                [("Molar, ramus, angle; 2nd decade", "#3b82f6"), ("Part of Gardner's syndrome", "#a78bfa"), ("Wide excision, follow up", "#10b981")],
                [("Myofibroma: spindle cells, rapid growth. Focal mucinosis: hyaluronic acid. Myxofibroma: softer than fibroma", _WHT), ("Soft tissue myxoma: recurrence is common after excision", _RED)])


def _svg_m12_cartilage():
    def ench(cx, cy):
        return _blob(cx, cy + 4, 50) + _snow(cx, cy + 4, 24, 42, 34)

    def ramus(cx, cy, cor):
        s = _path(f"M{cx - 60} {cy + 62} V{cy - 6} {cor} L{cx + 24} {cy - 14} Q{cx + 22} {cy - 40} {cx + 42} {cy - 46} Q{cx + 64} {cy - 40} {cx + 54} {cy - 14} V{cy + 62} Z", "#94a3b8", 2, "#475569")
        return s

    def ecch(cx, cy):
        return ramus(cx, cy, f"L{cx - 78} {cy - 44} L{cx - 60} {cy - 50} L{cx - 26} {cy - 6}") + _blob(cx, cy - 16, 20) + _snow(cx, cy - 16, 10, 14, 12)

    def drum(cx, cy):
        return ramus(cx, cy, f"L{cx - 52} {cy - 14} Q{cx - 84} {cy - 34} {cx - 62} {cy - 54} Q{cx - 38} {cy - 68} {cx - 20} {cy - 48} Q{cx - 8} {cy - 28} {cx - 32} {cy - 14} L{cx - 24} {cy - 2}") + _t(cx - 50, cy - 38, "coronoid", _WHT, 9.5)

    def tongue(cx, cy):
        s = _path(f"M{cx - 54} {cy + 60} Q{cx - 66} {cy - 30} {cx - 40} {cy - 54} H{cx + 40} Q{cx + 66} {cy - 30} {cx + 54} {cy + 60} Z", "#f9a8d4", 2, "#be5a7d")
        s += _path(f"M{cx - 44} {cy - 16} L{cx} {cy + 8} L{cx + 44} {cy - 16}", "#fecdd3", 2, dash="3,4")
        return s + _oval(cx, cy - 22, 17, 13, "#f8fafc", "#64748b") + _t(cx, cy - 40, "posterior", _WHT, 9)

    return _m12("CHONDROMA AND OSTEOCHONDROMA (TOM p298-304; DMR p594-600)",
                [("ENCHONDROMA", ench, ["Central, commonest type", ("Mottled or blurry opacities", _YEL)]),
                 ("ECCHONDROMA", ecch, ["Mandibular notch looks shallow", ("Coronoid at a less steep angle", _YEL)]),
                 ("DRUMSTICK CORONOID", drum, ["Osteochondroma; bone within the lesion", ("Indents maxilla and malar bone", _YEL)]),
                 ("TONGUE OSTEOCHONDROMA", tongue, ["1 to 2 cm, near the foramen cecum", ("Dysphagia may be the only symptom", _YEL)])],
                [("Ollier: enchondromas", "#3b82f6"), ("Maffucci: plus angiomas", "#ef4444"), ("Chondroblastoma: Codman, epiphysis", "#a78bfa"), ("Chondromyxoid: pain, metaphysis", "#f59e0b")],
                [("Pain suggests chondrosarcoma; chondroma is painless and recurs commonly", _RED)])


def _svg_m12_lipoma():
    def mass(cx, cy):
        return _muc(cx, cy + 14, 240, 50) + _dome(cx, cy + 20, 58, 60, "#fde047") + _path(f"M{cx - 36} {cy} Q{cx - 18} {cy - 24} {cx} {cy - 12} T{cx + 34} {cy - 6} M{cx - 8} {cy - 14} Q{cx - 4} {cy - 26} {cx + 8} {cy - 30}", "#dc2626", 1.8)

    def slip(cx, cy):
        s = _muc(cx, cy + 20, 240, 44) + _dome(cx + 14, cy + 26, 54, 54, "#fde047") + _path(f"M{cx - 104} {cy - 34} Q{cx - 60} {cy - 40} {cx - 38} {cy - 4} Q{cx - 40} {cy + 14} {cx - 56} {cy + 8} Q{cx - 72} {cy - 14} {cx - 106} {cy - 10} Z", "#fed7aa", 1, "#c2855a")
        return s + _path(f"M{cx + 20} {cy - 44} H{cx + 74} M{cx + 64} {cy - 51} L{cx + 76} {cy - 44} L{cx + 64} {cy - 37}", _YEL, 3)

    def cells(cx, cy):
        s = f'<rect x="{cx - 96}" y="{cy - 56}" width="192" height="112" rx="8" fill="#3b1f35"/>'
        for r in range(4):
            for c in range(6):
                x, y = cx - 78 + c * 30 + (r % 2) * 10, cy - 40 + r * 27
                s += _oval(x, y, 13, 12, "#fffbeb", "#a16207", 1) + _dots([(x + 11, y + 3)], 2.4, "#1e3a8a")
        return s + _path(f"M{cx - 96} {cy - 14} Q{cx} {cy + 6} {cx + 96} {cy - 20}", "#f9a8d4", 4)

    return _m12("LIPOMA (TOM p299-301)",
                [("YELLOW SUBMUCOSAL SWELLING", mass, ["Thin epithelium shows yellow fat and superficial vessels", ("Buccal mucosa, mucobuccal fold", _YEL)]),
                 ("SLIP SIGN", slip, ["The soft compressible edge slips from the examining finger", ("Transillumination may be positive", _YEL)]),
                 ("BIOPSY", cells, ["Mature fat cells", ("Collagen strands course through", _YEL)])],
                [("Over 40, peak 50, sexes equal", "#3b82f6"), ("About 1 cm, soft, cheesy", "#f59e0b"), ("Local excision", "#10b981")],
                [("Dercum's disease: painful fat in women. Lipoblastomatosis: infants. Hibernoma: brown fat, not reported in the mouth", _WHT)])


def _svg_m12_osteoma():
    def ivory(cx, cy):
        s = _path(f"M{cx - 110} {cy - 20} H{cx + 40} L{cx + 50} {cy - 56} H{cx + 104} L{cx + 96} {cy + 20} Q{cx + 84} {cy + 36} {cx + 50} {cy + 36} H{cx - 110} Z", "#94a3b8", 2, "#475569")
        for x in (-86, -54, -22, 10):
            s += _tooth(cx + x, cy - 20, 32)
        return s + _oval(cx + 62, cy + 40, 30, 20, "#f8fafc", "#cbd5e1")

    def canc(cx, cy):
        s = _bone(cx - 110, cy - 4, 220, 64) + _path(f"M{cx - 26} {cy} Q{cx - 50} {cy - 50} {cx} {cy - 54} Q{cx + 50} {cy - 50} {cx + 26} {cy} Z", "#e2e8f0", 2, "#475569")
        for a, b, c, d in [(-30, -30, 28, -14), (-24, -10, 30, -36), (-8, -52, -12, 24), (12, -52, 10, 24), (-34, 18, 34, 14)]:
            s += _line(cx + a, cy + b, cx + c, cy + d, "#e2e8f0")
        return s

    def gard(cx, cy):
        s = _oval(cx, cy - 38, 22, 24, "#1e293b", "#94a3b8") + _path(f"M{cx - 40} {cy + 62} V{cy + 4} Q{cx - 38} {cy - 10} {cx - 14} {cy - 12} H{cx + 14} Q{cx + 38} {cy - 10} {cx + 40} {cy + 4} V{cy + 62} Z", "#94a3b8", 1.5, "#1e293b")
        s += _dots([(cx - 8, cy - 54), (cx + 10, cy - 22), (cx - 10, cy - 24)], 4.5, "#f8fafc") + _dots([(cx - 30, cy + 8), (cx + 30, cy + 16)], 4.5, "#fbbf24")
        s += _path(f"M{cx - 20} {cy + 52} V{cy + 24} H{cx + 20} V{cy + 52}", "#f9a8d4", 6) + _dots([(cx - 20, cy + 38), (cx - 4, cy + 24), (cx + 20, cy + 40)], 4, "#ef4444")
        for y, t, c in [(-44, "osteomas", "#f8fafc"), (6, "cysts, fibromas", "#fbbf24"), (40, "polyps", "#fca5a5")]:
            s += _t(cx + 48, cy + y, t, c, 9.5, "start")
        return s + _t(cx - 30, cy - 18, "unerupted teeth", "#93c5fd", 9.5, "end")

    return _m12("OSTEOMA AND GARDNER'S SYNDROME (TOM p301-302; DMR p595-598)",
                [("IVORY OSTEOMA", ivory, ["Compact, homogeneous; males over 40", ("Ramus, inferior border, sinus", _YEL)]),
                 ("CANCELLOUS OSTEOMA", canc, ["Trabeculae continuous with the parent bone; females", ("Alveolar process", _YEL)]),
                 ("GARDNER'S SYNDROME", gard, ["Osteomas come before the polyps", ("Polyps tend to turn malignant: refer early", _RED)])],
                [("No soft tissue capsule", "#ef4444"), ("Condyle: jaw deviates to the unaffected side", "#3b82f6"), ("Resect if function or looks suffer", "#10b981")],
                [("Solid odontome has a capsule; osteochondroma has a cartilaginous capsule; fibrous dysplasia is not homogeneous", _WHT)])


def _svg_m12_osteoid():
    def oo(cx, cy):
        s = _bone(cx - 180, cy - 50, 360, 100) + _path(f"M{cx - 120} {cy + 50} Q{cx} {cy + 78} {cx + 120} {cy + 50}", "#f8fafc", 7)
        return s + _oval(cx, cy + 6, 42, 32, "#e2e8f0", "#f8fafc") + _oval(cx, cy + 6, 22, 18, "#0b1329", "#0b1329") + _oval(cx, cy + 6, 7, 6, "#f8fafc", "#f8fafc")

    def ob(cx, cy):
        s = _bone(cx - 180, cy - 50, 360, 112) + _oval(cx, cy + 6, 84, 46, "#0b1329", "#f8fafc", 3) + _oval(cx, cy + 6, 66, 32, "#64748b", "#64748b")
        for i in range(-5, 6):
            s += _line(cx + i * 4, cy + 22, cx + i * 11, cy - 20, "#f8fafc")
        return s

    return _m12("OSTEOID OSTEOMA AND OSTEOBLASTOMA (TOM p302-304; DMR p598-599)",
                [("OSTEOID OSTEOMA: TARGET", oo, ["Nidus about 1 cm with a calcified spot, sclerotic rim and thick cortex", ("Severe night pain, relieved by aspirin; males 10 to 15 years", _YEL)]),
                 ("OSTEOBLASTOMA: OVER 2 CM", ob, ["Radiolucent halo with granular or sun-ray calcification", ("Less painful, not relieved by aspirin; 2nd and 3rd decades", _YEL)])],
                [("Osteoid osteoma: complete excision", "#3b82f6"), ("2 cm divides the two", "#f59e0b"), ("Osteoblastoma: curettage, excision", "#10b981")],
                [("The nidus secretes prostaglandins, which aggravate the pain", _WHT), ("Aggressive osteoblastoma: older patients, locally aggressive, severe pain", _RED)])


def _svg_m12_tori():
    p = _open14(500, "TORI, EXOSTOSIS AND ENOSTOSIS (TOM p305-307; DMR p555-559)")
    p.append(_panel(24, 50, 852, 176, "TORUS PALATINUS: 20 PERCENT OF PEOPLE, FEMALES TWICE AS OFTEN"))
    for i, (h, cap) in enumerate([("Flat", "broad smooth base"), ("Spindle", "midline ridge"), ("Nodular", "separate bases"), ("Lobular", "one base, lobulated")]):
        cx = 130 + i * 213
        p.append(_path(f"M{cx - 84} 176 Q{cx - 74} 96 {cx} 92 Q{cx + 74} 96 {cx + 84} 176", "#f9a8d4", 5))
        if h == "Flat":
            p.append(_path(f"M{cx - 44} 100 Q{cx} 128 {cx + 44} 100 Z", "#e2e8f0", 1.5, "#cbd5e1"))
        elif h == "Spindle":
            p.append(_path(f"M{cx - 12} 94 Q{cx} 146 {cx + 12} 94 Z", "#e2e8f0", 1.5, "#cbd5e1"))
        elif h == "Nodular":
            p.append(_oval(cx - 26, 108, 15, 14, "#cbd5e1") + _oval(cx + 26, 108, 15, 14, "#cbd5e1") + _oval(cx, 104, 9, 9, "#cbd5e1"))
        else:
            p.append(_path(f"M{cx - 12} 94 V108 Q{cx - 42} 108 {cx - 32} 128 Q{cx - 18} 146 {cx} 134 Q{cx + 18} 146 {cx + 32} 128 Q{cx + 42} 108 {cx + 12} 108 V94 Z", "#e2e8f0", 1.5, "#cbd5e1"))
        p.append(_t(cx, 196, h, _WHT, 11.5, weight="700") + _t(cx, 213, cap, _YEL, 10))
    p.append(_panel(24, 238, 278, 206, "TORUS MANDIBULARIS"))
    p.append(_path("M130 292 Q126 400 160 414 Q196 400 188 340 Q214 326 206 308 Q198 296 186 302 L184 292 Z", "#94a3b8", 2, "#475569") + _tooth(157, 292, 44, s=1.2))
    p.append(_path("M182 362 Q220 380 262 372", "#ef4444", 4) + _t(236, 392, "mylohyoid", _RED, 9.5) + _t(240, 304, "torus", _YEL, 10) + _t(80, 350, "buccal", "#cbd5e1", 9.5))
    p.append(_t(163, 434, "8 percent; lingual, premolars, bilateral", _WHT, 10))
    p.append(_panel(311, 238, 278, 206, "EXOSTOSIS AND ENOSTOSIS"))
    p.append(_path("M400 292 Q388 292 380 308 Q368 312 380 326 Q396 412 430 414 Q466 400 460 292 Z", "#f8fafc", 5, "#475569"))
    p.append(_path("M457 346 Q428 346 430 364 Q434 382 455 376 Z", "#f8fafc", 1, "#f8fafc"))
    p.append(_t(348, 296, "exostosis", _YEL, 10) + _t(506, 358, "enostosis", _YEL, 10) + _t(506, 372, "inner cortex", "#cbd5e1", 9.5))
    p.append(_t(450, 434, "Enostosis: no radiolucent margin", _WHT, 10))
    p.append(_panel(598, 238, 278, 206, "SECOND FILM, NEW HORIZONTAL ANGLE"))
    for x, dx, s in [(612, 0, "film 1"), (744, 26, "film 2")]:
        p.append(f'<rect x="{x}" y="276" width="120" height="122" rx="6" fill="#1e293b" stroke="#64748b"/>' + _tooth(x + 36, 304, 60) + _tooth(x + 74, 304, 60) + f'<ellipse cx="{x + 42 + dx}" cy="368" rx="26" ry="14" fill="#f8fafc" fill-opacity="0.75"/>' + _t(x + 60, 412, s, "#cbd5e1", 9.5))
    p.append(_t(737, 434, "Shadow moves relative to the roots: a torus", _WHT, 10))
    p.append(_t(450, 468, "No treatment unless a denture is planned or the lesion is traumatized", _GRN, 11))
    p.append(_t(450, 488, "Five or more enostoses: consider Gardner's syndrome and the family history of intestinal cancer", _RED, 11))
    p.append('</svg>')
    return "".join(p)


def _svg_m12_hemangioma():
    p = _open14(520, "HEMANGIOMA: RADIOGRAPHIC PATTERNS AND COMPRESSIBILITY TEST (TOM p307-312; DMR p601-604)")

    def honey(cx, cy):
        return "".join(_cyst(cx - 44 + c * 18 + (r % 2) * 8, cy - 34 + r * 17, 8, 8, "#f8fafc") for r in range(5) for c in range(5))

    def sun(cx, cy):
        import math as _m
        s = "".join(_line(cx + 40 * _m.cos(a), cy + 10 + 30 * _m.sin(a), cx + 66 * _m.cos(a), cy + 10 + 52 * _m.sin(a), "#f8fafc") for a in [_m.pi + i * _m.pi / 10 for i in range(11)])
        return _cyst(cx, cy + 10, 40, 30, "#f8fafc") + s

    def spokes(cx, cy):
        import math as _m
        return _cyst(cx, cy, 48, 44, "#f8fafc") + "".join(_line(cx, cy, cx + 47 * _m.cos(i * _m.pi / 5), cy + 43 * _m.sin(i * _m.pi / 5), "#f8fafc") for i in range(10)) + _dots([(cx, cy)], 6)

    def canal(cx, cy):
        s = _path(f"M{cx - 84} {cy + 10} Q{cx - 62} {cy - 30} {cx - 42} {cy + 6} T{cx} {cy + 6} T{cx + 42} {cy + 6} T{cx + 84} {cy - 8}", "#f8fafc", 20) + _path(f"M{cx - 86} {cy + 12} Q{cx - 62} {cy - 30} {cx - 42} {cy + 6} T{cx} {cy + 6} T{cx + 42} {cy + 6} T{cx + 86} {cy - 9}", "#0b1329", 15)
        for x, y in [(-40, 46), (6, 50), (44, 44)]:
            s += _oval(cx + x, cy + y, 7, 7, "#0b1329", "#f8fafc", 2) + _dots([(cx + x, cy + y)], 2.5)
        return s

    _cases(p, 50, 226, [("HONEYCOMB", honey, ["Enlarged marrow spaces, coarse trabeculae"]), ("SUNRAY", sun, ["Spicules at the expanding periphery"]),
                        ("SPOKES OF A WHEEL", spokes, ["Rearranged trabeculae"]), ("SERPIGINOUS CANAL", canal, ["Whole canal wide; phleboliths below"])], True)
    p.append(_panel(24, 288, 560, 176, "COMPRESSIBILITY TEST"))
    for cx, ry, h, c in [(116, 46, "Full, bluish red", _RED), (304, 12, "Pressure empties it", _YEL), (492, 46, "Refills on release", _RED)]:
        p.append(_muc(cx, 396, 150, 26) + _dome(cx, 400, 48, ry, "#9f1239") + _t(cx, 446, h, c, 10.5))
    p.append(_path("M304 326 V374 M296 364 L304 378 L312 364", _YEL, 3) + _t(210, 380, "then", "#94a3b8", 10) + _t(398, 380, "then", "#94a3b8", 10))
    p.append(_panel(594, 288, 282, 176, "CENTRAL HEMANGIOMA"))
    p.append(_wrap(735, 334, [("Pumping tooth: rebounds within minutes", _YEL), "Bleeding around the tooth necks", "Throbbing pain, bruit, blood on aspiration", ("Aspirate first: excision can exsanguinate", _RED)], 42, 10.5, 16, 8))
    p.append(_t(450, 488, "Sclerose: 1 mL of 5 percent sodium morrhuate, repeat after two weeks. Also embolization, laser, en bloc resection", _GRN, 11))
    p.append(_t(450, 508, "Strawberry angioma involutes by 7 to 8 years; salmon patch goes in the first year", _WHT, 11))
    p.append('</svg>')
    return "".join(p)


def _svg_m12_sturge():
    def face(cx, cy):
        s = _oval(cx, cy, 48, 62, "#d6a98a", "#e2e8f0") + _path(f"M{cx} {cy - 61} Q{cx + 48} {cy - 58} {cx + 47} {cy} Q{cx + 44} {cy + 26} {cx + 24} {cy + 26} L{cx + 8} {cy + 14} L{cx + 2} {cy - 12} Z", "#7f1d3f", 1, "#9f1239")
        return s + _dots([(cx - 18, cy - 12), (cx + 18, cy - 12)], 5, "#0b1329") + _path(f"M{cx - 16} {cy + 34} Q{cx} {cy + 42} {cx + 16} {cy + 34}", "#7f1d1d", 3)

    def skull(cx, cy):
        s = _path(f"M{cx - 72} {cy + 26} Q{cx - 84} {cy - 56} {cx + 6} {cy - 60} Q{cx + 88} {cy - 54} {cx + 80} {cy + 14} Q{cx + 60} {cy + 44} {cx + 20} {cy + 38} L{cx - 20} {cy + 60} L{cx - 62} {cy + 58} Z", "#cbd5e1", 3, "#1e293b")
        for o in (0, 9):
            s += _path(f"M{cx + 26} {cy - 34 + o} Q{cx + 40} {cy - 20 + o} {cx + 48} {cy - 26 + o} T{cx + 64} {cy - 6 + o}", "#f8fafc", 2.5)
        return s + _t(cx - 14, cy, "tram-track", _YEL, 10) + _t(cx + 38, cy + 24, "occipital", "#cbd5e1", 9.5)

    def roach(cx, cy):
        s = ""
        for i, (h, d) in enumerate([("I", "face, brain, glaucoma"), ("II", "face; some glaucoma"), ("III", "brain only, no glaucoma")]):
            s += _box(cx - 118, cy - 58 + i * 42, 236, 34, f"Type {h}: {d}", ["#ef4444", "#f59e0b", "#3b82f6"][i], 11)
        return s

    return _m12("STURGE-WEBER SYNDROME (TOM p312-313; DMR p604)",
                [("PORT-WINE STAIN", face, ["Nevus flammeus from birth in the trigeminal distribution", ("Glaucoma, buphthalmos on the eye", _YEL)]),
                 ("SKULL FILM", skull, ["Calcification in vessel walls on the brain surface", ("Seizures; weakness on the opposite side", _YEL)]),
                 ("ROACH SCALE", roach, ["First classification: tri-, bi- and monosymptomatic", ("Eye, skin and central nervous system", _YEL)])],
                [("Laser early, camouflage", "#a78bfa"), ("Anticonvulsants", "#3b82f6"), ("Anti-glaucoma drops", "#14b8a6"), ("Dental: hemorrhage", "#ef4444")],
                [("Hereditary hemorrhagic telangiectasia: enlarged superficial capillaries spread over skin and oral mucosa", _WHT)])


def _svg_m12_lymph():
    def tong(cx, cy):
        s = _path(f"M{cx - 56} {cy - 54} H{cx + 56} Q{cx + 66} {cy + 30} {cx} {cy + 62} Q{cx - 66} {cy + 30} {cx - 56} {cy - 54} Z", "#f9a8d4", 2, "#be5a7d")
        for i, (dx, dy) in enumerate([(-34, -30), (-18, -36), (-30, -14), (-14, -20), (-36, 2), (-20, 0), (-4, -8), (-26, 16), (-10, 14), (2, -26), (4, 6), (-12, 30)]):
            s += _oval(cx + dx, cy + dy, 8, 8, ["#cbd5e1", "#fbcfe8"][i % 2], "#64748b", 1)
        return s

    def vess(cx, cy):
        return _path(f"M{cx - 70} {cy - 60} V{cy + 60}", "#ef4444", 14) + _path(f"M{cx + 70} {cy - 60} V{cy + 60}", "#3b82f6", 14) + _t(cx - 44, cy + 58, "artery", _RED, 9.5) + _t(cx + 46, cy + 58, "vein", "#93c5fd", 9.5)

    def cirs(cx, cy):
        return vess(cx, cy) + _path(f"M{cx - 64} {cy - 20} C{cx - 30} {cy - 60} {cx - 40} {cy + 30} {cx - 10} {cy - 10} S{cx + 10} {cy + 40} {cx + 24} {cy - 14} S{cx + 44} {cy + 30} {cx + 64} {cy}", "#c084fc", 6) + _path(f"M{cx - 64} {cy + 14} C{cx - 30} {cy + 40} {cx - 20} {cy - 40} {cx + 6} {cy + 16} S{cx + 34} {cy - 50} {cx + 64} {cy - 20}", "#f472b6", 4)

    def sac(cx, cy):
        return vess(cx, cy) + _path(f"M{cx - 64} {cy - 4} H{cx + 64}", "#c084fc", 10) + _oval(cx, cy - 4, 32, 26, "#7e22ce", "#e9d5ff", 2) + _t(cx, cy, "sac", _WHT, 10)

    def varix(cx, cy):
        return vess(cx, cy) + _path(f"M{cx - 64} {cy - 4} H{cx + 64}", "#c084fc", 16)

    return _m12("LYMPHANGIOMA AND ARTERIOVENOUS FISTULA (TOM p313-315; DMR p604-606)",
                [("LYMPHANGIOMA", tong, ["Gray and pink grape-like nodules, macroglossia", ("Aspirate: lymph, high in lipid", _YEL)]),
                 ("CIRSOID ANEURYSM", cirs, ["Tortuous mass of small arteries and veins"]),
                 ("VARICOSE ANEURYSM", sac, ["Endothelium-lined sac between artery and vein"]),
                 ("ANEURYSMAL VARIX", varix, ["Direct connection of artery and vein"])],
                [("Cystic hygroma: neck, axilla", "#14b8a6"), ("Fistula: thrill, bruit, warmth", "#ef4444"), ("Excision or embolization", "#10b981")],
                [("An innocent extraction beside a fistula may cause life-threatening bleeding", _RED)])


def _svg_m12_glomus():
    def glom(cx, cy):
        s = _path(f"M{cx - 34} {cy + 60} V{cy - 20} Q{cx - 34} {cy - 56} {cx} {cy - 58} Q{cx + 34} {cy - 56} {cx + 34} {cy - 20} V{cy + 60}", "#e2e8f0", 1.5, "#d6a98a") + _path(f"M{cx - 22} {cy - 4} V{cy - 26} Q{cx - 20} {cy - 46} {cx} {cy - 46} Q{cx + 20} {cy - 46} {cx + 22} {cy - 26} V{cy - 4} Z", "#e2e8f0", 1, "#fecdd3")
        return s + _oval(cx + 4, cy - 22, 9, 9, "#7f1d1d", "#ef4444") + _path(f"M{cx + 44} {cy - 40} L{cx + 58} {cy - 34} L{cx + 50} {cy - 26} L{cx + 66} {cy - 18}", _YEL, 3)

    def hpc(cx, cy):
        import math as _m
        s = f'<rect x="{cx - 80}" y="{cy - 56}" width="160" height="112" rx="8" fill="#3b1f35"/>'
        for ox, oy in [(-36, -16), (36, 14)]:
            s += _oval(cx + ox, cy + oy, 11, 11, "#ef4444", "#f8fafc", 2)
            for ring, n in [(20, 9), (31, 13)]:
                s += _dots([(round(cx + ox + ring * _m.cos(i * 6.283 / n)), round(cy + oy + ring * _m.sin(i * 6.283 / n))) for i in range(n)], 3.6, "#93c5fd")
        return s

    def ang(cx, cy):
        s = f'<rect x="{cx - 84}" y="{cy - 48}" width="86" height="92" rx="10" fill="#1e293b" stroke="#64748b"/>' + _t(cx - 46, cy + 34, "antrum", "#cbd5e1", 9.5)
        s += _path(f"M{cx + 2} {cy - 46} Q{cx - 34} {cy} {cx + 2} {cy + 42}", "#f8fafc", 5)
        return s + _path(f"M{cx + 6} {cy - 40} Q{cx - 26} {cy} {cx + 6} {cy + 38} Q{cx + 60} {cy + 50} {cx + 78} {cy + 4} Q{cx + 66} {cy - 48} {cx + 6} {cy - 40} Z", "#fca5a5", 1.5, "#7f1d1d") + _t(cx + 34, cy + 4, "tumor", _WHT, 10)

    def kad(cx, cy):
        s = ""
        for i, (h, d) in enumerate([("A", "nasal cavity"), ("B", "plus sinuses"), ("C", "beyond both")]):
            s += _box(cx - 84, cy - 58 + i * 42, 168, 34, f"Stage {h}: {d}", ["#10b981", "#f59e0b", "#ef4444"][i], 11)
        return s

    return _m12("RARE VASCULAR AND NASAL TUMORS (TOM p315-317)",
                [("GLOMUS TUMOR", glom, ["Under the nail, under 1 cm", ("Attacks of stabbing pain", _YEL)]),
                 ("HEMANGIOPERICYTOMA", hpc, ["Pericytes ring the capillaries", ("Painless, grows rapidly", _YEL)]),
                 ("ANGIOFIBROMA", ang, ["Posterior antral wall bows forward", ("Boys 10 to 18, epistaxis", _YEL)]),
                 ("KADISH STAGING", kad, ["Olfactory neuroblastoma", ("Peaks: 2nd and 6th decades", _YEL)])],
                [("Glomus: excision cures", "#10b981"), ("Angiofibroma: embolize, then excise", "#ef4444"), ("Neuroblastoma: excise and irradiate", "#a78bfa")],
                [("Hemangiopericytoma lacks the organoid pattern, encapsulation and pain of the glomus tumor", _WHT)])


def _svg_m12_neurofibroma():
    def fus(cx, cy):
        return _path(f"M{cx - 126} {cy - 6} H{cx - 60} Q{cx} {cy - 52} {cx + 60} {cy - 6} H{cx + 126} M{cx - 126} {cy + 8} H{cx - 60} Q{cx} {cy + 54} {cx + 60} {cy + 8} H{cx + 126}", "#f8fafc", 2.5, "#0b1329")

    def serp(cx, cy):
        d = f"Q{cx - 98} {cy - 46} {cx - 70} {cy} T{cx - 14} {cy} T{cx + 42} {cy} T{cx + 98} {cy} L"
        return _path(f"M{cx - 122} {cy} {d}{cx + 122} {cy - 16}", "#f8fafc", 24) + _path(f"M{cx - 124} {cy} {d}{cx + 124} {cy - 17}", "#0b1329", 19)

    def body(cx, cy):
        s = _oval(cx, cy - 42, 18, 20, "#d6a98a") + _path(f"M{cx - 56} {cy + 60} L{cx - 34} {cy - 12} Q{cx} {cy - 28} {cx + 34} {cy - 12} L{cx + 56} {cy + 60} Z", "#e2e8f0", 1.5, "#d6a98a")
        s += _oval(cx - 12, cy + 18, 11, 7, "#92400e", "#92400e") + _oval(cx + 16, cy + 36, 13, 8, "#92400e", "#92400e") + _dots([(cx - 37, cy + 8), (cx - 41, cy + 14), (cx - 35, cy + 16)], 2.2, "#451a03")
        s += _dots([(cx + 10, cy + 4), (cx - 18, cy + 44), (cx + 34, cy + 12)], 5, "#f9a8d4")
        s += _t(cx + 62, cy + 38, "cafe au lait", _YEL, 9.5, "start") + _t(cx - 52, cy + 8, "Crowe's sign", _YEL, 9.5, "end") + _t(cx + 62, cy + 10, "nodules", _RED, 9.5, "start")
        return s + _t(cx + 26, cy - 42, "Lisch: iris", "#93c5fd", 9.5, "start")

    p = _open14(396, "NEUROFIBROMA AND NEUROFIBROMATOSIS (TOM p317-319; DMR p607-608)")
    w = 277
    for i, (head, draw, caps, bone) in enumerate([("NEURAL LESION OF THE CANAL", fus, ["Localized fusiform enlargement", ("Pain or paresthesia", _YEL)], True),
                                                  ("VASCULAR LESION OF THE CANAL", serp, ["Whole canal widened, path altered", ("Serpiginous shape", _YEL)], True),
                                                  ("NEUROFIBROMATOSIS", body, ["Multiple lesions with cafe au lait spots", ("Bags of worms feel; autosomal dominant", _YEL)], False)]):
        x = 24 + i * (w + 10)
        cx = x + w / 2
        p.append(_panel(x, 50, w, 234, head) + (_bone(x + 8, 84, w - 16, 130) if bone else "") + draw(cx, 149) + _wrap(cx, 234, caps, 46, 10, 14, 4))
    _strip(p, 296, [("NF-1 generalized, NF-2 central", "#3b82f6"), ("1 in 3000 births", "#a78bfa"), ("Can become neurofibrosarcoma", "#ef4444")])
    p.append(_t(450, 358, "Mandible: large coronoid notch, obtuse angle, long condylar neck, thin bowed ramus, branched canal", _WHT, 11))
    p.append(_t(450, 380, "Solitary neurofibroma: no cafe au lait spots; surgical excision", _GRN, 11))
    p.append('</svg>')
    return "".join(p)


def _svg_m12_schwannoma():
    def sch(cx, cy):
        s = _bone(cx - 92, cy - 40, 184, 90) + _path(f"M{cx - 60} {cy + 12} H{cx + 90}", "#0b1329", 9) + _oval(cx + 20, cy + 12, 40, 24, "#0b1329", "#f8fafc", 2.5) + _oval(cx - 64, cy + 10, 8, 6, "#0b1329", "#fbbf24", 2)
        return s + _tooth(cx - 64, cy - 40, 34) + _tooth(cx - 30, cy - 40, 34) + _t(cx - 60, cy + 34, "mental foramen", _YEL, 9)

    def neu(cx, cy):
        s = _path(f"M{cx - 86} {cy} H{cx - 26}", "#fde68a", 8) + _path(f"M{cx + 44} {cy} H{cx + 86}", "#a16207", 8, dash="6,4") + f'<rect x="{cx + 24}" y="{cy - 26}" width="16" height="52" rx="5" fill="#94a3b8"/>'
        s += _path(f"M{cx - 28} {cy} C{cx - 10} {cy - 40} {cx + 18} {cy - 20} {cx - 4} {cy} S{cx - 20} {cy + 34} {cx + 14} {cy + 20} S{cx + 20} {cy - 30} {cx - 14} {cy - 14} S{cx - 6} {cy + 26} {cx + 16} {cy}", "#fde68a", 3)
        return s + _t(cx + 32, cy - 34, "scar", "#cbd5e1", 9.5) + _t(cx - 56, cy + 20, "nerve", _YEL, 9.5)

    def ver(cx, cy):
        s = f'<rect x="{cx - 80}" y="{cy - 56}" width="160" height="112" rx="8" fill="#3b1f35"/>'
        for oy in (-26, 26):
            for k in (-13, 13):
                s += "".join(_oval(cx - 56 + i * 14, cy + oy + k, 3, 7, "#93c5fd", "#93c5fd", 0) for i in range(9))
        return s + _t(cx, cy - 23, "Verocay body", _YEL, 9.5) + _t(cx, cy + 29, "Verocay body", _YEL, 9.5)

    def mnti(cx, cy):
        s = _path(f"M{cx - 76} {cy + 56} Q{cx - 80} {cy - 50} {cx} {cy - 54} Q{cx + 80} {cy - 50} {cx + 76} {cy + 56} Q{cx + 40} {cy + 50} {cx + 40} {cy + 10} Q{cx + 30} {cy - 14} {cx} {cy - 14} Q{cx - 30} {cy - 14} {cx - 40} {cy + 10} Q{cx - 40} {cy + 50} {cx - 76} {cy + 56} Z", "#f9a8d4", 2, "#be5a7d")
        return s + _oval(cx + 6, cy - 36, 34, 20, "#1e1b4b", "#6366f1") + _t(cx, cy + 30, "infant maxilla", "#cbd5e1", 9.5)

    return _m12("SCHWANNOMA, NEUROMA AND MELANOTIC NEUROECTODERMAL TUMOR (TOM p320-322; DMR p606-608)",
                [("SCHWANNOMA", sch, ["Fusiform canal behind the mental foramen", ("Aspirate is non-productive", _YEL)]),
                 ("TRAUMATIC NEUROMA", neu, ["Regenerating nerve blocked by scar", ("Severe pain, reflex neuralgia", _YEL)]),
                 ("PALISADED NEUROMA", ver, ["Hard palate, under 1 cm", ("Antoni A with Verocay bodies", _YEL)]),
                 ("MELANOTIC TUMOR", mnti, ["Blue black, under 6 months", ("Raised urinary VMA", _YEL)])],
                [("Ameloblastoma lies above the canal", "#3b82f6"), ("Neuroma: excise with proximal nerve", "#10b981"), ("Schwannoma: Antoni A and B", "#a78bfa")],
                [("Ganglioneuroma: numerous differentiated cells, grows less rapidly than neuroblastoma", _WHT)])


def _svg_m12_muscle():
    def gran(cx, cy):
        s = _path(f"M{cx - 56} {cy - 56} H{cx + 56} Q{cx + 66} {cy + 30} {cx} {cy + 62} Q{cx - 66} {cy + 30} {cx - 56} {cy - 56} Z", "#f9a8d4", 2, "#be5a7d") + _oval(cx + 6, cy - 6, 20, 17, "#fde68a", "#f8fafc")
        return s + _t(cx + 6, cy - 34, "submucosal", _WHT, 9.5)

    def leio(cx, cy):
        s = f'<rect x="{cx - 80}" y="{cy - 56}" width="160" height="112" rx="8" fill="#3b1f35"/>'
        for r in range(5):
            y = cy - 42 + r * 21
            s += _path(f"M{cx - 76} {y} Q{cx - 38} {y - 12} {cx} {y} T{cx + 76} {y}", "#fb7185", 6)
        return s

    def rhab(cx, cy):
        s = f'<rect x="{cx - 80}" y="{cy - 56}" width="160" height="112" rx="8" fill="#3b1f35"/>'
        for dx, dy in [(-42, -24), (6, -30), (48, -14), (-26, 24), (28, 26)]:
            s += _oval(cx + dx, cy + dy, 22, 20, "#fb7185", "#fecdd3") + "".join(_line(cx + dx + k, cy + dy - 14, cx + dx + k, cy + dy + 14, "#881337") for k in (-10, -4, 8, 14)) + _dots([(cx + dx + 2, cy + dy)], 4, "#1e3a8a")
        return s

    def epi(cx, cy):
        s = _path(f"M{cx - 80} {cy - 30} Q{cx} {cy - 74} {cx + 80} {cy - 30}", "#f9a8d4", 8) + _blob(cx, cy + 4, 42, "#fecdd3", "#9d4b6e")
        s += _path(f"M{cx - 20} {cy + 34} q-4 12 2 20 M{cx - 8} {cy + 38} q-2 10 3 18", "#d6a98a", 2)
        return s + _tooth(cx + 18, cy + 14, 16, s=0.7) + _t(cx - 8, cy + 2, "hair, teeth", _WHT, 9.5) + _t(cx, cy - 58, "palate", "#cbd5e1", 9.5)

    return _m12("MUSCLE TUMORS, GRANULAR CELL TUMOR AND TERATOMA (TOM p322-326)",
                [("GRANULAR CELL TUMOR", gran, ["Firm nodule, dorsum of tongue, females", ("Abrikossoff and satellite cells", _YEL)]),
                 ("LEIOMYOMA", leio, ["Interlacing smooth muscle bundles", ("Rare: little smooth muscle here", _YEL)]),
                 ("RHABDOMYOMA, ADULT", rhab, ["Large round cells, cross striations", ("5th decade, males 2:1", _YEL)]),
                 ("EPIGNATHUS", epi, ["Teratoma of the palate at birth", ("May fill the mouth", _YEL)])],
                [("Ectoderm", "#3b82f6"), ("Mesoderm", "#ef4444"), ("Endoderm", "#f59e0b")],
                [("A true teratoma contains all three germ layers", _WHT), ("All four are treated by surgical excision", _GRN)])


def _svg_m12_giant():
    def cgcg(cx, cy):
        s = _path(f"M{cx - 122} {cy - 6} Q{cx} {cy - 40} {cx + 122} {cy - 6} V{cy + 40} Q{cx} {cy + 78} {cx - 122} {cy + 40} Z", "#94a3b8", 2, "#475569") + _oval(cx + 12, cy + 16, 78, 32, "#0b1329", "#cbd5e1", 1)
        for a, b, c, d in [(-40, -8, -34, 14), (-8, -15, -4, 10), (30, -15, 26, 12), (62, -8, 52, 14), (-20, 46, -16, 24), (24, 48, 20, 26), (56, 42, 48, 24)]:
            s += _line(cx + a, cy + b, cx + c, cy + d, "#f8fafc")
        for x in (-90, -60, -30, 0, 30, 60, 90):
            s += _tooth(cx + x, cy - 18 + abs(x) * 0.12, 20, s=0.8)
        return s + _line(cx, cy - 60, cx, cy + 66, _YEL, True) + _t(cx + 32, cy - 54, "midline", _YEL, 9.5)

    def occ(cx, cy):
        s = _path(f"M{cx - 96} {cy + 56} Q{cx - 92} {cy - 46} {cx} {cy - 48} Q{cx + 92} {cy - 46} {cx + 96} {cy + 56} L{cx + 66} {cy + 56} Q{cx + 62} {cy - 8} {cx} {cy - 10} Q{cx - 62} {cy - 8} {cx - 66} {cy + 56} Z", "#94a3b8", 2, "#475569")
        return s + _path(f"M{cx - 74} {cy - 22} Q{cx - 58} {cy - 62} {cx - 32} {cy - 48} Q{cx - 6} {cy - 74} {cx + 18} {cy - 52} Q{cx + 48} {cy - 62} {cx + 56} {cy - 34}", "#f8fafc", 3) + _t(cx, cy + 26, "uneven bossing", _YEL, 10)

    def hour(cx, cy):
        s = f'<rect x="{cx - 120}" y="{cy + 12}" width="240" height="48" fill="#9d4b6e" stroke="#f9a8d4"/>' + _tooth(cx - 34, cy + 10, 40, s=2) + _tooth(cx + 34, cy + 10, 40, s=2)
        return s + _oval(cx, cy + 14, 27, 20, "#7f1d1d", "#fca5a5") + _oval(cx, cy - 26, 20, 14, "#7f1d1d", "#fca5a5") + f'<rect x="{cx - 6}" y="{cy - 16}" width="12" height="16" fill="#7f1d1d"/>' + _t(cx + 78, cy - 30, "lingual end", "#cbd5e1", 9.5) + _t(cx, cy + 50, "buccal end", _WHT, 9.5)

    return _m12("GIANT CELL LESIONS OF THE JAWS (TOM p324-326; DMR p608-613)",
                [("CENTRAL GIANT CELL GRANULOMA", cgcg, ["Wispy septa, no cortication", ("Anterior to the first molar, crosses the midline", _YEL)]),
                 ("OCCLUSAL VIEW", occ, ["Undulating cortex gives a double boundary", ("Lamina dura usually missing", _YEL)]),
                 ("PERIPHERAL GRANULOMA", hour, ["Hourglass with its waist between two teeth", ("Edentulous ridge: cupping of bone", _YEL)])],
                [("Curettage or enucleation", "#10b981"), ("Triamcinolone 10 mg/mL, 6 weeks", "#3b82f6"), ("Check serum calcium", "#ef4444")],
                [("Peripheral type is five times commoner: excise with its entire base and remove the irritant", _WHT), ("Giant cell tumor: long bones, 3rd and 4th decades, egg shell crackling, high recurrence after curettage", _RED)])


def _svg_m12_hyperplasia():
    def pyo(cx, cy):
        return _tooth(cx - 34, cy + 8, 44, s=1.7) + _tooth(cx + 34, cy + 8, 44, s=1.7) + _path(f"M{cx - 86} {cy + 12} H{cx + 86} V{cy + 60} H{cx - 86} Z", "#f9a8d4", 1.5, "#9d4b6e") + _blob(cx, cy, 26, "#fecdd3", "#b91c1c") + _dots([(cx - 20, cy + 24), (cx + 20, cy + 24)], 4, "#a16207")

    def par(cx, cy):
        s = f'<rect x="{cx - 86}" y="{cy - 60}" width="172" height="120" rx="10" fill="#9d4b6e"/>' + _tooth(cx, cy + 32, 52, True, s=1.7) + _oval(cx, cy - 28, 12, 9, "#0b1329", "#fbbf24")
        return s + _path(f"M{cx + 10} {cy - 28} Q{cx + 34} {cy - 24} {cx + 44} {cy - 4}", "#fde68a", 4) + _oval(cx + 48, cy + 4, 12, 10, "#ef4444", "#fecdd3") + _dots([(cx + 50, cy + 4)], 3, "#fef3c7")

    def iph(cx, cy):
        s = _path(f"M{cx - 80} {cy + 56} Q{cx - 84} {cy - 56} {cx} {cy - 58} Q{cx + 84} {cy - 56} {cx + 80} {cy + 56} Z", "#f9a8d4", 5, "#be5a7d")
        for r in range(6):
            for c in range(9):
                x, y = -52 + c * 13, -30 + r * 14
                if abs(x) < 34 + r * 6:
                    s += _oval(cx + x, cy + y, 5.5, 5.5, "#dc2626", "#fecaca", 1)
        return s

    def soc(cx, cy):
        s = _path(f"M{cx - 86} {cy} H{cx - 24} L{cx - 16} {cy + 48} H{cx + 16} L{cx + 24} {cy} H{cx + 86} V{cy + 62} H{cx - 86} Z", "#94a3b8", 1.5, "#475569")
        s += _path(f"M{cx - 15} {cy + 46} L{cx - 22} {cy} Q{cx - 40} {cy - 40} {cx} {cy - 38} Q{cx + 40} {cy - 40} {cx + 22} {cy} L{cx + 15} {cy + 46} Z", "#fca5a5", 1.5, "#991b1b")
        return s + _path(f"M{cx + 22} {cy + 14} L{cx + 6} {cy + 20} L{cx + 19} {cy + 28} Z", "#e2e8f0", 1, "#f8fafc") + _t(cx + 54, cy + 24, "spicule", _YEL, 9.5)

    return _m12("INFLAMMATORY HYPERPLASIAS (TOM p327-331)",
                [("PYOGENIC GRANULOMA", pyo, ["Red lobulated mass over calculus", ("Bleeds; does not blanch", _YEL)]),
                 ("PARULIS", par, ["Oral end of a draining sinus", ("Pressure expresses pus", _YEL)]),
                 ("PAPILLARY HYPERPLASIA", iph, ["Cobblestone palate under a denture", ("3 to 4 percent of wearers", _YEL)]),
                 ("EPULIS GRANULOMATOSA", soc, ["Within 2 weeks of tooth loss", ("Sharp bone spicules in the socket", _YEL)])],
                [("Pregnancy tumor: regresses after delivery", "#10b981"), ("Denture out at night, liner, nystatin", "#3b82f6"), ("Nodular fasciitis: up to 4 cm, benign", "#a78bfa")],
                [("Remove the cause with the lesion; a pregnancy tumor removed during pregnancy usually recurs", _RED)])


REGISTRY.update({
    "om_m12_characteristics_classification": _svg_m12_class,
    "om_m12_papilloma_keratoacanthoma": _svg_m12_papilloma,
    "om_m12_melanocytic_nevus": _svg_m12_nevus,
    "om_m12_fibroma_epulis": _svg_m12_fibroma,
    "om_m12_desmoplastic_other_fibrous": _svg_m12_desmoplastic,
    "om_m12_cartilage_tumors": _svg_m12_cartilage,
    "om_m12_lipoma": _svg_m12_lipoma,
    "om_m12_osteoma_gardner": _svg_m12_osteoma,
    "om_m12_osteoid_osteoma_osteoblastoma": _svg_m12_osteoid,
    "om_m12_tori_exostosis_enostosis": _svg_m12_tori,
    "om_m12_hemangioma": _svg_m12_hemangioma,
    "om_m12_sturge_weber_telangiectasia": _svg_m12_sturge,
    "om_m12_lymphangioma_av_fistula": _svg_m12_lymph,
    "om_m12_glomus_angiofibroma_neuroblastoma": _svg_m12_glomus,
    "om_m12_neurofibroma_neurofibromatosis": _svg_m12_neurofibroma,
    "om_m12_schwannoma_neuroma_mnti": _svg_m12_schwannoma,
    "om_m12_muscle_granular_teratoma": _svg_m12_muscle,
    "om_m12_giant_cell_lesions": _svg_m12_giant,
    "om_m12_inflammatory_hyperplasias": _svg_m12_hyperplasia,
})

LAYMAN_ANALOGIES.update({
    "om_m12_characteristics_classification": {"title": "Shop Shelves", "analogy": "Ask first which shelf the tumor came from: skin, fiber, gristle, fat, bone, vessel, nerve or muscle. The shelf gives you its name, and the name gives its habits."},
    "om_m12_papilloma_keratoacanthoma": {"title": "A Volcano That Goes Quiet", "analogy": "Keratoacanthoma rises quickly like a volcano with a plug in its crater, sits still, then blows out the plug and sinks, leaving a scar."},
    "om_m12_melanocytic_nevus": {"title": "Ink at Different Depths", "analogy": "Ink on the surface looks brown and flat. Ink sinking through the page raises it. Ink at the bottom of the stack looks blue. The level of the melanocyte sets the look."},
    "om_m12_fibroma_epulis": {"title": "A Callus in the Mouth", "analogy": "A shoe that rubs raises a callus; a flange that rubs raises a roll of tissue. Trim the callus but keep the shoe, and the rubbing goes on."},
    "om_m12_desmoplastic_other_fibrous": {"title": "Ropes That Pull the Wall Down", "analogy": "Desmoplastic fibroma lays thick ropes of collagen through the bone. The ropes are clean and orderly, not cancerous, yet they are strong enough to break through the wall."},
    "om_m12_cartilage_tumors": {"title": "Leftover Gristle", "analogy": "The jaw is built without a cartilage model, but a few scraps of gristle from Meckel's bar and the nose are left inside. A chondroma is one of those scraps starting to grow."},
    "om_m12_lipoma": {"title": "A Slippery Butter Pat", "analogy": "Press the edge of a pat of soft butter under cling film and it slides from your finger. That is the slip sign, and the yellow shows through the film."},
    "om_m12_osteoma_gardner": {"title": "The Jaw as an Early Warning Lamp", "analogy": "In Gardner's syndrome the bone lumps light up before the bowel polyps. A dentist who reads the lamp can save the patient from the fire below."},
    "om_m12_osteoid_osteoma_osteoblastoma": {"title": "A Splinter and a Stone", "analogy": "Osteoid osteoma is a splinter: tiny, very painful at night, and soothed by aspirin. Osteoblastoma is a stone: bigger, less painful, and not relieved by aspirin."},
    "om_m12_tori_exostosis_enostosis": {"title": "Knots on the Tree", "analogy": "Tori and exostoses are knots on the outside of the trunk; an enostosis is a knot inside the wood. None is a disease of the tree, but a knot matters when you try to fit a collar round it."},
    "om_m12_hemangioma": {"title": "A Wet Sponge", "analogy": "Squeeze a wet sponge and it flattens; let go in the bucket and it fills again. That is the compressibility test. Cut the sponge open while it is still joined to the tap, and the water does not stop."},
    "om_m12_sturge_weber_telangiectasia": {"title": "One Stain, Three Rooms", "analogy": "The same leak marks the wall of the face, the ceiling of the brain and the window of the eye. When you see the stain on the wall, check the other two rooms."},
    "om_m12_lymphangioma_av_fistula": {"title": "A Road Without Side Streets", "analogy": "Blood should slow down in the small streets of the capillary bed. In a fistula the highway from the artery runs straight into the vein, so the traffic roars (bruit), shakes the road (thrill) and floods any gap you open."},
    "om_m12_glomus_angiofibroma_neuroblastoma": {"title": "The Alarm Bell and the Silent Twin", "analogy": "Two vascular twins grow from the same family of cells. The glomus tumor is tiny but rings an alarm of stabbing pain. The hemangiopericytoma is silent and grows fast."},
    "om_m12_neurofibroma_neurofibromatosis": {"title": "Wire in the Plaster", "analogy": "Neurofibroma is plaster poured round a wire: the axon runs through it and cannot be saved apart. Neurilemoma is a lump pushing the wire aside."},
    "om_m12_schwannoma_neuroma_mnti": {"title": "A Frayed Cable", "analogy": "Cut a cable and block the far end: the strands curl into a painful knot, which is a neuroma. A schwannoma is a smooth bulge in the insulation of a cable that was never cut."},
    "om_m12_muscle_granular_teratoma": {"title": "A Suitcase Packed for the Wrong Country", "analogy": "Other tumors carry clothes that belong where they are found. A teratoma opens to show hair, teeth and gland in the palate: luggage from all three germ layers in the wrong place."},
    "om_m12_giant_cell_lesions": {"title": "The Same Uniform, Different Armies", "analogy": "Giant cells are a uniform worn by several armies: a reaction, a tumor and a hormone disease. Ask for the papers (serum calcium, age and site) before deciding who is at the gate."},
    "om_m12_inflammatory_hyperplasias": {"title": "Moss Under the Mat", "analogy": "Lift a mat that is never taken up and you find a carpet of moss. A denture worn day and night grows the same red carpet on the palate; lift it each night and much of it clears."},
})

FLASHCARDS.update({
    "om_m12_characteristics_classification": [
        {"q": "Benign capsule?", "a": "Fibrous (TOM p289)."},
        {"q": "Hamartoma example?", "a": "Hemangioma (TOM p289)."},
        {"q": "Adipose tumors?", "a": "Lipoma, angiolipoma (TOM p289)."},
        {"q": "Bony growth terms?", "a": "Hyperostosis and exostosis (DMR p555)."},
        {"q": "Metastasis?", "a": "Never (TOM p289)."}
    ],
    "om_m12_papilloma_keratoacanthoma": [
        {"q": "Papilloma base?", "a": "Pedunculated (TOM p289)."},
        {"q": "Verruciform xanthoma cells?", "a": "Foam cells (TOM p290)."},
        {"q": "Keratoacanthoma origin?", "a": "Hair follicles (TOM p291)."},
        {"q": "Growth phase?", "a": "4 to 8 weeks (TOM p291)."},
        {"q": "Ferguson Smith?", "a": "Multiple hereditary keratoacanthomas (TOM p291)."}
    ],
    "om_m12_melanocytic_nevus": [
        {"q": "Benign juvenile melanoma?", "a": "Spitz nevus (TOM p291)."},
        {"q": "Jadassohn-Tieche?", "a": "Blue nevus (TOM p291)."},
        {"q": "Earliest nevus?", "a": "Junctional (TOM p292)."},
        {"q": "Commonest oral site listed first?", "a": "Hard palate (TOM p292)."},
        {"q": "Small congenital nevus?", "a": "1 to 20 cm (TOM p291)."}
    ],
    "om_m12_fibroma_epulis": [
        {"q": "Epulis fissuratum site?", "a": "Buccal sulcus at the flange (TOM p293)."},
        {"q": "Fibrous epulis site?", "a": "Interdental papilla (TOM p295)."},
        {"q": "Giant cell fibroma size?", "a": "Under 1 cm (TOM p296)."},
        {"q": "Fibroma color?", "a": "Pink; white if irritated (TOM p293)."},
        {"q": "Fibroepithelial polyp?", "a": "Leaf-like denture fibroma (TOM p295)."}
    ],
    "om_m12_desmoplastic_other_fibrous": [
        {"q": "Desmoplastic septa?", "a": "Coarse, thick (DMR p593)."},
        {"q": "Cartwheel?", "a": "Fibrous histiocytoma (TOM p295)."},
        {"q": "Myofibroma decade?", "a": "Fourth (TOM p297)."},
        {"q": "Focal mucinosis site?", "a": "Gingiva (TOM p297)."},
        {"q": "Myxoma recurrence?", "a": "Common (TOM p298)."}
    ],
    "om_m12_cartilage_tumors": [
        {"q": "Codman's tumor?", "a": "Chondroblastoma (TOM p299)."},
        {"q": "Maffucci?", "a": "Enchondromas with angiomas (TOM p298)."},
        {"q": "Drumstick?", "a": "Coronoid osteochondroma (TOM p304)."},
        {"q": "Painful cartilage tumor?", "a": "Chondromyxoid fibroma (TOM p299)."},
        {"q": "Chondroma maxillary site?", "a": "Anterior region (TOM p298)."}
    ],
    "om_m12_lipoma": [
        {"q": "Slip sign?", "a": "Lipoma (TOM p300)."},
        {"q": "Peak age?", "a": "50 (TOM p299)."},
        {"q": "Commonest type?", "a": "Encapsulated (TOM p299)."},
        {"q": "Painful fat in women?", "a": "Dercum's disease (TOM p299)."},
        {"q": "Infant variant?", "a": "Lipoblastomatosis (TOM p300-301)."}
    ],
    "om_m12_osteoma_gardner": [
        {"q": "Ivory osteoma sex?", "a": "Males (TOM p301)."},
        {"q": "Condylar osteoma?", "a": "Deviation to the unaffected side (TOM p301)."},
        {"q": "Gardner's bowel sign?", "a": "Polyps with malignant change (DMR p597)."},
        {"q": "Osteoma capsule?", "a": "None (TOM p302)."},
        {"q": "Commonest sinuses?", "a": "Frontal, ethmoid (DMR p596)."}
    ],
    "om_m12_osteoid_osteoma_osteoblastoma": [
        {"q": "Night pain relieved by aspirin?", "a": "Osteoid osteoma (TOM p303-304)."},
        {"q": "Target sign?", "a": "Osteoid osteoma (TOM p304)."},
        {"q": "Size over 2 cm?", "a": "Osteoblastoma (TOM p303)."},
        {"q": "Aggressive form age?", "a": "Older patients (TOM p302)."},
        {"q": "Substance causing pain?", "a": "Prostaglandins (TOM p303)."}
    ],
    "om_m12_tori_exostosis_enostosis": [
        {"q": "Palatal torus frequency?", "a": "20 percent (TOM p305)."},
        {"q": "Mandibular torus frequency?", "a": "8 percent (TOM p305)."},
        {"q": "Torus with midline ridge?", "a": "Spindle (TOM p305)."},
        {"q": "Dense bone island?", "a": "Enostosis (TOM p306)."},
        {"q": "Exostosis under a bridge?", "a": "Subpontine (TOM p306)."}
    ],
    "om_m12_hemangioma": [
        {"q": "Pumping tooth?", "a": "Central hemangioma (TOM p307)."},
        {"q": "Serpiginous canal?", "a": "Vascular lesion (TOM p310)."},
        {"q": "Soft tissue calcification?", "a": "Phlebolith (TOM p310)."},
        {"q": "Second injection after?", "a": "Two weeks (TOM p311)."},
        {"q": "Salmon patch goes by?", "a": "First birthday (DMR p602)."}
    ],
    "om_m12_sturge_weber_telangiectasia": [
        {"q": "Skull film sign?", "a": "Tram-track calcification (TOM p312)."},
        {"q": "Skin sign?", "a": "Port-wine stain (TOM p312)."},
        {"q": "Eye sign?", "a": "Glaucoma (TOM p312)."},
        {"q": "Roach II?", "a": "Facial angioma alone (TOM p312)."},
        {"q": "Rendu-Osler-Weber?", "a": "Hereditary hemorrhagic telangiectasia (DMR p604)."}
    ],
    "om_m12_lymphangioma_av_fistula": [
        {"q": "Cystic hygroma?", "a": "Cystic lymphangioma (TOM p313)."},
        {"q": "Grape-like tongue?", "a": "Lymphangioma (TOM p313)."},
        {"q": "Direct artery-vein link?", "a": "Aneurysmal varix (TOM p314)."},
        {"q": "Thrill and bruit?", "a": "Arteriovenous malformation (TOM p315)."},
        {"q": "Fistula treatment?", "a": "Excision or embolization (DMR p606)."}
    ],
    "om_m12_glomus_angiofibroma_neuroblastoma": [
        {"q": "Stabbing pain?", "a": "Glomus tumor (TOM p316)."},
        {"q": "Teenage boy, epistaxis?", "a": "Angiofibroma (TOM p317)."},
        {"q": "Kadish B?", "a": "Nasal cavity and sinus (TOM p317)."},
        {"q": "Silent rapid vascular tumor?", "a": "Hemangiopericytoma (TOM p316)."},
        {"q": "Glomangioma?", "a": "Glomus tumor (TOM p315)."}
    ],
    "om_m12_neurofibroma_neurofibromatosis": [
        {"q": "Axillary freckles?", "a": "Crowe's sign (TOM p318)."},
        {"q": "Iris?", "a": "Lisch nodules (TOM p318)."},
        {"q": "Canal shape?", "a": "Fusiform (TOM p319)."},
        {"q": "Pathognomonic feel?", "a": "Bags of worms (TOM p318)."},
        {"q": "Forme fruste?", "a": "Solitary oral lesion (DMR p607)."}
    ],
    "om_m12_schwannoma_neuroma_mnti": [
        {"q": "Antoni A and B?", "a": "Schwannoma (TOM p320)."},
        {"q": "Severed nerve knot?", "a": "Traumatic neuroma (TOM p321)."},
        {"q": "Verocay bodies?", "a": "Palisaded encapsulated neuroma (TOM p322)."},
        {"q": "VMA?", "a": "Melanotic neuroectodermal tumor (TOM p322)."},
        {"q": "Differentiated neuroblastoma?", "a": "Ganglioneuroma (TOM p322)."}
    ],
    "om_m12_muscle_granular_teratoma": [
        {"q": "Dorsum of tongue nodule?", "a": "Granular cell tumor (TOM p323)."},
        {"q": "Striated muscle tumor?", "a": "Rhabdomyoma (TOM p323)."},
        {"q": "Palatal teratoma?", "a": "Epignathus (TOM p326)."},
        {"q": "Abrikossoff?", "a": "Granular cell tumor (TOM p324)."},
        {"q": "Three germ layers?", "a": "Teratoma (TOM p326)."}
    ],
    "om_m12_giant_cell_lesions": [
        {"q": "Hourglass epulis?", "a": "Peripheral giant cell granuloma (TOM p325)."},
        {"q": "Wispy septa crossing midline?", "a": "Central giant cell granuloma (DMR p610)."},
        {"q": "Raised calcium?", "a": "Hyperparathyroidism (DMR p611)."},
        {"q": "Steroid?", "a": "Triamcinolone 10 mg/mL (TOM p325)."},
        {"q": "Lamina dura in lesion?", "a": "Usually missing (DMR p611)."}
    ],
    "om_m12_inflammatory_hyperplasias": [
        {"q": "Blanches on pressure?", "a": "Hemangioma, not pyogenic granuloma (TOM p328)."},
        {"q": "Socket granulation?", "a": "Epulis granulomatosa (TOM p330)."},
        {"q": "Cobblestone palate?", "a": "Papillary hyperplasia (TOM p329)."},
        {"q": "Fasciitis maximum size?", "a": "4 cm (TOM p331)."},
        {"q": "Pregnancy tumor treatment?", "a": "None at first (TOM p328)."}
    ],
})


# ---------------------------------------------------------------- TOM Chapter 13 with DMR Chapter 27 (malignant tumors)

def _rag(cx, cy, rx, ry, fill="#0b1329", col="#f8fafc", n=22, k=0.74, sw=1.8):
    """Ragged, spiky outline for an ill-defined malignant margin."""
    import math as _m
    wob = [1, 0.9, 1.08, 0.86, 1.04, 0.95, 1.1]
    pts = []
    for i in range(n * 2):
        a = _m.pi * i / n
        r = wob[i % 7] * (1 if i % 2 == 0 else k)
        pts.append(f"{cx + rx * r * _m.cos(a):.0f} {cy + ry * r * _m.sin(a):.0f}")
    return f'<path d="M{" L".join(pts)} Z" fill="{fill}" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round"/>'


def _rays(cx, cy, r0, r1, n=14, a0=0, a1=360, col="#f8fafc", sw=2.2):
    import math as _m
    s = ""
    for i in range(n):
        a = _m.radians(a0 + (a1 - a0) * i / (n - 1 if a1 - a0 < 360 else n))
        s += f'<line x1="{cx + r0 * _m.cos(a):.0f}" y1="{cy + r0 * _m.sin(a):.0f}" x2="{cx + r1 * _m.cos(a):.0f}" y2="{cy + r1 * _m.sin(a):.0f}" stroke="{col}" stroke-width="{sw}"/>'
    return s


def _jawb(cx, cy, w=172, top=-14, h=72):
    return _bone(cx - w / 2, cy + top, w, h)


def _field(cx, cy, w=160, h=104, fill="#3b1f35"):
    return f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" rx="8" fill="{fill}"/>'


def _grid(cx, cy, cols, rows, dx, dy, r, col, off=True):
    return _dots([(cx + (i - (cols - 1) / 2) * dx + (dx / 2 if off and j % 2 else 0), cy + (j - (rows - 1) / 2) * dy) for j in range(rows) for i in range(cols)], r, col)


def _person(cx, cy, s=1.0, col="#334155"):
    """Simple front outline, about 120 units tall at s=1."""
    return (_oval(cx, cy - 48 * s, 10 * s, 12 * s, col, "#94a3b8") +
            _path(f"M{cx - 24 * s} {cy - 32 * s} Q{cx} {cy - 38 * s} {cx + 24 * s} {cy - 32 * s} L{cx + 27 * s} {cy + 10 * s} H{cx + 20 * s} L{cx + 17 * s} {cy - 16 * s} L{cx + 15 * s} {cy + 60 * s} H{cx + 3 * s} L{cx} {cy + 20 * s} L{cx - 3 * s} {cy + 60 * s} H{cx - 15 * s} L{cx - 17 * s} {cy - 16 * s} L{cx - 20 * s} {cy + 10 * s} H{cx - 27 * s} Z", "#94a3b8", 1.3, col))


def _svg_m13_class():
    def border(cx, cy):
        s = _jawb(cx, cy, top=-52, h=108) + _rag(cx, cy, 44, 32)
        return s + "".join(_path(f"M{cx + a} {cy + b} l{c} {d}", "#0b1329", 7) for a, b, c, d in [(38, 6, 26, 12), (34, 16, 14, 22), (-38, 8, -26, 10), (-20, 24, -8, 20)])

    def floating(cx, cy):
        return _jawb(cx, cy, top=-6, h=62) + _rag(cx, cy + 8, 62, 34) + _tooth(cx - 24, cy - 14, 34) + _tooth(cx + 4, cy - 20, 34) + _tooth(cx + 30, cy - 12, 34)

    def canal(cx, cy):
        return _jawb(cx, cy, top=-52, h=108) + _path(f"M{cx - 84} {cy - 6} Q{cx - 30} {cy - 2} {cx - 10} {cy - 16} Q{cx + 20} {cy - 26} {cx + 40} {cy - 2} L{cx + 84} {cy + 8} V{cy + 16} L{cx + 40} {cy + 14} Q{cx + 14} {cy + 36} {cx - 10} {cy + 22} Q{cx - 30} {cy + 6} {cx - 84} {cy + 4} Z", "#fbbf24", 1.8, "#0b1329")

    def burst(cx, cy):
        return _jawb(cx, cy, top=4, h=52) + _rays(cx, cy + 10, 16, 62, 13, 195, 345) + _rag(cx, cy + 16, 30, 16)

    return _m12("GENERAL RADIOGRAPHIC SIGNS OF MALIGNANCY (TOM p335; DMR p615-616)",
                [("RAGGED BORDER", border, ["Ill-defined margin", ("Finger-like extensions", _YEL)]),
                 ("FLOATING TEETH", floating, ["Alveolar bone lost quickly", ("Teeth stay in position", _YEL)]),
                 ("WIDENED CANAL", canal, ["Inferior alveolar canal enlarged", ("Tumor along the nerve", _YEL)]),
                 ("SUN BURST SPICULES", burst, ["New periosteal bone", ("Osteosarcoma", _YEL)])],
                [("Benign: capsule, cortex expanded", "#10b981"), ("Malignant: no capsule, cortex destroyed", "#ef4444"), ("Primary, or secondary (metastatic)", "#3b82f6")],
                [("A radiograph with no visible sign does not rule out malignancy (DMR p615)", _RED), ("Spread: direct, lymphatic and by blood (TOM p335)", _WHT)])


def _svg_m13_etiology():
    p = _open14(470, "ETIOLOGY OF ORAL CANCER (TOM p335-336, p342)")
    data = [("TOBACCO", ["Major factor; smoked or smokeless", "Nitrosamine, polonium"], "#ef4444", 28, 60),
            ("ALCOHOL", ["Dehydrates the mucosa", "Raises permeability"], "#f59e0b", 322, 50),
            ("POOR DIET", ["With tobacco and alcohol:", "over 90 percent of cases"], "#10b981", 616, 60),
            ("SUNLIGHT", ["Minor factor", "Lip of outdoor workers"], "#fbbf24", 28, 178),
            ("VIRUSES", ["Herpes simplex type I", "HPV and HIV"], "#a78bfa", 616, 178),
            ("VITAMIN A LACK", ["Predisposes the mucosa"], "#38bdf8", 28, 296),
            ("SYPHILIS", ["Arsenic and heavy metals", "once used in treatment"], "#f472b6", 322, 312),
            ("SEPSIS, SPICES", ["Two of the five S"], "#14b8a6", 616, 296)]
    for h, ls, c, x, y in data:
        p.append(_line(450, 212, x + 128, y + 42, c))
    for h, ls, c, x, y in data:
        p.append(f'<rect x="{x}" y="{y}" width="256" height="84" rx="8" fill="{_PANEL}" stroke="{c}" stroke-width="1.6"/>')
        p.append(_t(x + 128, y + 24, h, c, 12, weight="700") + _wrap(x + 128, y + 45, ls, 40, 10.5, 16))
    p.append(_oval(450, 212, 92, 50, "#9f1239", "#fecdd3", 3) + _oval(450, 230, 48, 22, "#f9a8d4", "#be185d"))
    p.append(_t(450, 194, "MOUTH", "#ffffff", 13, weight="700"))
    p.append(_box(24, 416, 852, 34, "THE FIVE S TO REMOVE: smoking, spices, spirit, sepsis and syphilis (TOM p342)", "#fbbf24", 12))
    p.append('</svg>')
    return "".join(p)


def _svg_m13_clinical():
    def ulcer(cx, cy):
        s = f'<rect x="{cx - 120}" y="{cy - 4}" width="240" height="64" fill="#5b3a4a"/>'
        s += _path(f"M{cx - 120} {cy - 10} H{cx - 72} Q{cx - 56} {cy - 44} {cx - 40} {cy - 14} Q{cx - 30} {cy + 16} {cx} {cy + 16} Q{cx + 30} {cy + 16} {cx + 40} {cy - 14} Q{cx + 56} {cy - 44} {cx + 72} {cy - 10} H{cx + 120} V{cy + 2} H{cx + 70} Q{cx + 40} {cy + 30} {cx} {cy + 28} Q{cx - 40} {cy + 30} {cx - 70} {cy + 2} H{cx - 120} Z", "#e2e8f0", 1.2, "#f9a8d4")
        return s + "".join(_oval(cx + a, cy + b, 9, 7, "#f9a8d4", "#be185d") for a, b in [(-42, 42), (-14, 46), (14, 42), (42, 46), (0, 56 - 2)])

    def exo(cx, cy):
        s = _muc(cx, cy + 26, w=230)
        for a, b, r in [(-34, 14, 18), (-14, -8, 20), (14, -14, 20), (34, 10, 18), (0, 12, 24)]:
            s += _oval(cx + a, cy + b, r, r, "#fb7185", "#9f1239")
        return s

    def mouth(cx, cy):
        s = _oval(cx, cy, 96, 58, "#9f1239", "#fecdd3", 5) + _oval(cx, cy - 26, 48, 22, "#fda4af", "#be185d") + _oval(cx, cy + 14, 40, 30, "#f9a8d4", "#be185d")
        for a, b, n in [(-36, 18, "1"), (36, 18, "1"), (0, 55, "2"), (0, 40, "3"), (-74, 0, "4"), (0, -28, "5")]:
            s += _oval(cx + a, cy + b, 9, 9, "#0b1329", "#fbbf24") + _t(cx + a, cy + b + 4, n, "#fbbf24", 10, weight="700")
        return s

    return _m12("ORAL SQUAMOUS CELL CARCINOMA: CLINICAL PICTURE (TOM p336-339)",
                [("CARCINOMATOUS ULCER", ulcer, ["Raised everted edge, indurated base", ("Tumor islands in the connective tissue", _YEL)]),
                 ("EXOPHYTIC GROWTH", exo, ["Fungating, papillary or verruciform", ("Hard on palpation", _YEL)]),
                 ("MOUTH MAP", mouth, ["1 lateral tongue, 2 lower lip, 3 floor of mouth, 4 buccal mucosa, 5 palate", ("1 and 2 are the commonest", _YEL)])],
                [("Males 2:1, about 60 years", "#3b82f6"), ("Nodes: firm to hard, non-tender", "#ef4444"), ("90 percent of oral malignancy", "#f59e0b")],
                [("Floor of mouth lies near the midline, so it often spreads to the opposite nodes (TOM p337-338)", _RED)])


def _svg_m13_radiology():
    def saucer(cx, cy):
        return _path(f"M{cx - 86} {cy - 20} H{cx - 48} Q{cx} {cy + 40} {cx + 48} {cy - 20} H{cx + 86} V{cy + 56} H{cx - 86} Z", "#f8fafc", 2.2, "#475569") + _oval(cx, cy - 26, 50, 26, "#fb7185", "#9f1239")

    def bays(cx, cy):
        return _path(f"M{cx - 86} {cy - 20} H{cx - 50} L{cx - 44} {cy + 14} L{cx - 32} {cy - 2} L{cx - 22} {cy + 36} L{cx - 10} {cy + 6} L{cx + 2} {cy + 44} L{cx + 14} {cy + 6} L{cx + 26} {cy + 30} L{cx + 36} {cy - 2} L{cx + 48} {cy + 12} L{cx + 52} {cy - 20} H{cx + 86} V{cy + 56} H{cx - 86} Z", "#f8fafc", 1.8, "#475569") + _oval(cx, cy - 30, 52, 20, "#fb7185", "#9f1239")

    def frac(cx, cy):
        s = _path(f"M{cx - 88} {cy + 2} H{cx - 40} L{cx - 14} {cy + 50} H{cx - 88} Z", "#f8fafc", 1.5, "#475569") + _path(f"M{cx + 88} {cy + 8} H{cx + 40} L{cx + 2} {cy + 58} H{cx + 88} Z", "#f8fafc", 1.5, "#475569")
        return s + _tooth(cx - 20, cy - 22, 34) + _tooth(cx + 6, cy - 16, 34) + _tooth(cx + 32, cy - 24, 34)

    def cheek(cx, cy):
        s = _path(f"M{cx - 62} {cy - 52} Q{cx - 104} {cy} {cx - 62} {cy + 56} M{cx + 62} {cy - 52} Q{cx + 104} {cy} {cx + 62} {cy + 56}", "#f9a8d4", 9)
        for k in (-1, 1):
            s += _tooth(cx + k * 42, cy - 10, 26, up=True) + _tooth(cx + k * 42, cy + 18, 26) + f'<rect x="{cx + k * 42 - 14}" y="{cy + 26}" width="28" height="30" rx="6" fill="#475569" opacity="0.7"/>'
        return s + _oval(cx, cy + 14, 24, 16, "#f9a8d4", "#be185d") + _t(cx - 68, cy + 4, "air", "#93c5fd", 9) + _t(cx + 68, cy + 4, "air", "#93c5fd", 9)

    return _m12("SQUAMOUS CELL CARCINOMA ON FILM AND CT (TOM p340-341; DMR p617, p623)",
                [("EROSION", saucer, ["Smooth saucer-shaped defect", ("Pressure from outside", _YEL)]),
                 ("INVASION", bays, ["Bays with jagged promontories", ("Finger-like extensions", _YEL)]),
                 ("FLOATING TEETH", frac, ["All bony support lost", ("Pathological fracture", _YEL)]),
                 ("PUFFED CHEEK CT", cheek, ["Air parts cheek from gingiva", ("1 mm cuts, within 10 seconds", _YEL)])],
                [("Bone invaded in over 50 percent", "#ef4444"), ("No periosteal reaction", "#3b82f6"), ("Osteomyelitis does show one", "#10b981")],
                [("Canal widens, then loses its cortical boundary (TOM p340)", _WHT)])


def _svg_m13_detection():
    p = _open14(470, "EARLY DETECTION: FROM SUSPICION TO BIOPSY (DMR p626-629)")
    steps = [("Suspicious lesion", "#f59e0b"), ("Toluidine blue", "#3b82f6"), ("Positive: blue", "#60a5fa"), ("Retest in 10-14 days", "#a78bfa"), ("Still positive: BIOPSY", "#ef4444")]
    for i, (s, c) in enumerate(steps):
        x = 24 + i * 174
        p.append(_box(x, 58, 156, 44, s, c, 11))
        if i < 4:
            p.append(_t(x + 165, 85, "&gt;", "#e2e8f0", 16, weight="700"))
    p.append(_t(450, 128, "The repeat test separates an inflamed traumatic lesion, which also stains", "#cbd5e1", 11))
    heads = ["TEST", "ACTS ON", "NORMAL MUCOSA", "MALIGNANT MUCOSA"]
    rows = [("Toluidine blue", "Nuclear DNA", "Unstained", "Blue", "#334155", "#2563eb"),
            ("Lugol's iodine", "Glycogen", "Brown", "Pale, unstained", "#78350f", "#fde68a"),
            ("Vizilite, 1 percent acetic acid", "Light reflected by nuclei", "Dark", "White", "#1e1b4b", "#ffffff")]
    xs, w = [24, 252, 480, 678], [218, 218, 188, 198]
    for x, ww, h in zip(xs, w, heads):
        p.append(_box(x, 146, ww, 30, h, "#e2e8f0", 11))
    for j, r in enumerate(rows):
        y = 184 + j * 50
        p.append(_box(xs[0], y, w[0], 42, r[0], "#60a5fa", 11) + _box(xs[1], y, w[1], 42, r[1], "#60a5fa", 11))
        for k in (0, 1):
            fill = r[4 + k]
            tc = "#0b1329" if fill in ("#fde68a", "#ffffff") else "#ffffff"
            p.append(f'<rect x="{xs[2 + k]}" y="{y}" width="{w[2 + k]}" height="42" rx="7" fill="{fill}" stroke="#94a3b8"/>' + _t(xs[2 + k] + w[2 + k] / 2, y + 26, r[2 + k], tc, 11.5, weight="700"))
    p.append(_box(24, 344, 420, 40, "CYTOLOGY: class III biopsy advised, IV and V mandatory", "#f59e0b", 11))
    p.append(_box(456, 344, 420, 40, "ORAL CDx: brush biopsy; negative, positive or atypical", "#10b981", 11))
    p.append(_box(24, 396, 852, 34, "Biomarkers: genomic, proliferative, differentiation. Flow cytometry: aneuploid DNA", "#a78bfa", 11))
    p.append(_t(450, 452, "Every aid guides the biopsy; histology makes the diagnosis (DMR p628-629)", _RED, 11.5, weight="700"))
    p.append('</svg>')
    return "".join(p)


def _svg_m13_central():
    def base(cx, cy):
        return _jawb(cx, cy, w=184, top=-46, h=104) + _path(f"M{cx - 92} {cy + 42} H{cx + 92}", "#0b1329", 6) + _tooth(cx - 66, cy - 46, 32) + _tooth(cx + 66, cy - 46, 32)

    def amelo(cx, cy):
        return base(cx, cy) + _blob(cx, cy - 4, 36, sw=3) + _path(f"M{cx - 14} {cy - 34} Q{cx} {cy} {cx - 10} {cy + 28} M{cx + 14} {cy - 34} Q{cx + 4} {cy} {cx + 18} {cy + 26}", "#e2e8f0", 1.8)

    def pioc(cx, cy):
        return base(cx, cy) + _rag(cx, cy - 4, 42, 32) + _path(f"M{cx - 88} {cy - 52} H{cx + 88}", "#f9a8d4", 6)

    def cyst(cx, cy):
        s = base(cx, cy) + _rag(cx + 8, cy - 2, 34, 30, col="none")
        return s + _path(f"M{cx + 2} {cy - 36} A34 34 0 1 0 {cx + 2} {cy + 32}", "#f8fafc", 3.5, "#0b1329")

    def muco(cx, cy):
        s = base(cx, cy) + _path(f"M{cx - 46} {cy + 8} Q{cx - 50} {cy - 34} {cx - 18} {cy - 28} Q{cx} {cy - 42} {cx + 18} {cy - 28} Q{cx + 50} {cy - 34} {cx + 46} {cy + 8} Q{cx + 24} {cy + 30} {cx} {cy + 22} Q{cx - 24} {cy + 30} {cx - 46} {cy + 8} Z", "#f8fafc", 3, "#0b1329")
        return s + "".join(_oval(cx + a, cy + b, r, r, "none", "#cbd5e1", 1.6) for a, b, r in [(-22, -8, 13), (4, -14, 13), (26, -4, 13), (-4, 10, 10)])

    return _m12("ODONTOGENIC AND CENTRAL CARCINOMAS (DMR p620-622, p649)",
                [("MALIGNANT AMELOBLASTOMA", amelo, ["Corticated, scalloped, looks benign", ("Metastasis makes the diagnosis", _YEL)]),
                 ("PRIMARY INTRAOSSEOUS", pioc, ["Ragged, inside the bone", ("Surface mucosa stays normal", _YEL)]),
                 ("CARCINOMA IN A CYST", cyst, ["Cortex being lost on one side", ("Dull pain for months", _YEL)]),
                 ("MUCOEPIDERMOID", muco, ["Corticated soap bubble", ("Lies above the canal", _YEL)])],
                [("PIOC: tooth bearing parts only", "#3b82f6"), ("Clear cell type: women over 60", "#f472b6"), ("Socket that does not heal", "#ef4444")],
                [("An infected cyst shows reactive peripheral sclerosis; carcinoma in a cyst does not (DMR p622)", _WHT)])


def _svg_m13_metastatic():
    def body(cx, cy):
        s = _person(cx - 20, cy + 2, 1.0)
        for a, b, n in [(-20, -44, "Thyroid"), (-8, -18, "Breast"), (-30, -14, "Lung"), (-30, 4, "Kidney"), (-12, 12, "Colon"), (-20, 24, "Prostate")]:
            pass
        lab = [("Thyroid", -20, -34, -44), ("Lung", -28, -22, -22), ("Breast", -10, -20, 0), ("Kidney", -28, -2, 22), ("Colon", -12, 4, 44)]
        for i, (n, a, b, yy) in enumerate(lab):
            left = i % 2 == 0
            x = cx - 100 if left else cx + 92
            s += _dots([(cx + a, cy + b)], 4, "#ef4444") + _line(cx + a, cy + b, x + (22 if left else -22), cy + yy - 4, "#fca5a5") + _t(x, cy + yy, n, _RED, 10)
        s += _dots([(cx - 20, cy + 14)], 4, "#ef4444") + _line(cx - 20, cy + 14, cx + 66, cy + 52, "#fca5a5") + _t(cx + 90, cy + 56, "Prostate", _RED, 10)
        return s + _path(f"M{cx - 26} {cy - 42} Q{cx - 20} {cy - 34} {cx - 14} {cy - 42}", "#fbbf24", 4)

    def moth(cx, cy):
        s = _jawb(cx, cy, w=236, top=-34, h=92) + _tooth(cx - 80, cy - 34, 34) + _tooth(cx - 44, cy - 34, 34)
        return s + "".join(_rag(cx + a, cy + b, rx, ry, n=10) for a, b, rx, ry in [(10, 4, 22, 17), (52, -6, 16, 13), (40, 32, 18, 12), (84, 18, 14, 15), (-14, 38, 12, 9)])

    def salt(cx, cy):
        s = _jawb(cx, cy, w=236, top=-34, h=92) + _tooth(cx - 80, cy - 34, 34) + _tooth(cx - 44, cy - 34, 34)
        import math as _m
        for i in range(34):
            x, y = cx - 14 + (i % 7) * 18 + (i // 7 % 2) * 8, cy - 24 + (i // 7) * 16 + (i % 3) * 4
            s += _oval(x, y, 5 if i % 2 else 4, 5 if i % 2 else 4, "#f8fafc" if i % 2 else "#0b1329", "none", 0)
        return s

    return _m12("METASTATIC CARCINOMA OF THE JAWS (TOM p342-343; DMR p616, p631-632)",
                [("SIX COMMON PRIMARIES", body, ["All travel to the posterior mandible", ("Rich marrow, slow blood flow", _YEL)]),
                 ("OSTEOLYTIC", moth, ["Moth eaten, irregular lucencies", ("Most carcinomas", _YEL)]),
                 ("OSTEOBLASTIC", salt, ["Salt is sclerosis, pepper is tumor nests (TOM p343)", ("Prostate, breast; also thyroid", _YEL)])],
                [("Numb chin syndrome", "#ef4444"), ("Socket that does not heal", "#f59e0b"), ("Send all curettings for histology", "#10b981")],
                [("Ligament space widened irregularly up the side of the root, not centred at the apex (DMR p632)", _WHT)])


def _svg_m13_bcc():
    def face(cx, cy):
        s = _oval(cx, cy, 46, 62, "#d6a77a", "#e2e8f0") + f'<rect x="{cx - 45}" y="{cy - 20}" width="90" height="42" fill="#ef4444" opacity="0.45"/>'
        s += _oval(cx - 17, cy - 14, 6, 3, "#0b1329", "none", 0) + _oval(cx + 17, cy - 14, 6, 3, "#0b1329", "none", 0) + _path(f"M{cx} {cy - 12} L{cx - 7} {cy + 12} H{cx + 6}", "#5b3a29", 2) + _path(f"M{cx - 15} {cy + 32} Q{cx} {cy + 26} {cx + 15} {cy + 32} Q{cx} {cy + 42} {cx - 15} {cy + 32}", "#9f1239", 1, "#e11d48")
        return s + _dots([(cx - 26, cy + 8), (cx + 9, cy + 22)], 4, "#1c1917")

    def ulcer(cx, cy):
        s = f'<rect x="{cx - 120}" y="{cy}" width="240" height="60" fill="#5b3a4a"/>'
        s += _path(f"M{cx - 120} {cy - 8} H{cx - 60} Q{cx - 46} {cy - 30} {cx - 34} {cy - 6} Q{cx} {cy + 14} {cx + 34} {cy - 6} Q{cx + 46} {cy - 30} {cx + 60} {cy - 8} H{cx + 120} V{cy + 4} H{cx + 56} Q{cx} {cy + 24} {cx - 56} {cy + 4} H{cx - 120} Z", "#e2e8f0", 1.2, "#f5c9a6")
        s += _path(f"M{cx - 28} {cy - 2} Q{cx} {cy - 12} {cx + 28} {cy - 2} Q{cx} {cy + 12} {cx - 28} {cy - 2} Z", "#78350f", 1, "#92400e")
        for a, b in [(-54, 24), (-24, 34), (8, 36), (40, 26), (68, 18), (-80, 18)]:
            s += _oval(cx + a, cy + b, 13, 9, "#312e81", "#c7d2fe", 2)
        return s

    def mohs(cx, cy):
        s = _oval(cx, cy, 66, 48, "#f5c9a6", "#94a3b8")
        for r, c in [(54, "#fbbf24"), (40, "#fbbf24"), (26, "#fbbf24")]:
            s += _oval(cx, cy, r, r * 0.72, "none", c, 2)
        return s + _rag(cx + 4, cy + 2, 20, 13, "#312e81", "#c7d2fe", 9)

    return _m12("BASAL CELL CARCINOMA, THE RODENT ULCER (TOM p343-344)",
                [("MIDDLE THIRD OF FACE", face, ["Sun exposed skin; upper lip more than lower", ("Never starts in the mouth", _YEL)]),
                 ("SECTION", ulcer, ["Rolled edge, crusted centre", ("Nests of basal-like cells spread beneath the skin", _YEL)]),
                 ("MOHS SURGERY", mohs, ["Excise layer by layer with frozen section", ("Stop when no tumor is left", _YEL)])],
                [("Ultraviolet light is the main cause", "#fbbf24"), ("Slow; metastasis only occasional", "#10b981"), ("Under 1 cm: simple excision", "#3b82f6")],
                [("Types: nodular, pigmented, sclerosing, superficial, nevoid. Sclerosing looks like a scar", _WHT)])


def _svg_m13_melanoma():
    p = _open14(470, "MALIGNANT MELANOMA: GRADES BY DEPTH AND GROWTH PHASES (TOM p345-347)")
    layers = [(70, 40, "#f5c9a6", "Epithelium", "#0b1329"), (110, 50, "#a16272", "Papillary dermis", "#ffffff"), (160, 80, "#7f4a5a", "Reticular dermis", "#ffffff"), (240, 60, "#fde68a", "Subcutaneous fat", "#0b1329")]
    for y, h, c, n, tc in layers:
        p.append(f'<rect x="24" y="{y}" width="600" height="{h}" fill="{c}"/>' + _t(36, y + h / 2 + 4, n, tc, 11, "start", "700"))
    p.append(_path("M24 160 H624", "#fef3c7", 1.5, dash="6,4"))
    for i, (g, d) in enumerate([("I", 102), ("II", 138), ("III", 160), ("IV", 212), ("V", 276)]):
        x = 200 + i * 92
        p.append(_path(f"M{x - 28} 74 H{x + 28} L{x + 14} {d - 8} Q{x} {d + 4} {x - 14} {d - 8} Z", "#fbbf24", 1.6, "#1c1917") + _t(x, 64, g, "#fbbf24", 13, weight="700"))
    p.append(_panel(640, 56, 236, 118, "RADIAL PHASE") + _panel(640, 184, 236, 116, "VERTICAL PHASE"))
    p.append('<rect x="656" y="92" width="204" height="14" fill="#f5c9a6"/><rect x="696" y="94" width="124" height="10" fill="#1c1917"/>')
    p.append(_path("M690 99 H668 M674 94 L666 99 L674 104 M826 99 H848 M842 94 L850 99 L842 104", "#fbbf24", 2) + _wrap(758, 128, ["Spreads sideways in the basal layer", ("Months to years", _YEL)], 40, 10.5, 16))
    p.append('<rect x="656" y="216" width="204" height="12" fill="#f5c9a6"/>' + _path("M730 214 H786 L770 252 H746 Z", "#fbbf24", 1, "#1c1917") + _path("M758 254 V268 M752 262 L758 270 L764 262", "#fbbf24", 2) + _wrap(758, 286, [("Larger, nodular, invades", _YEL)], 40, 10.5, 16))
    p.append(_box(24, 316, 204, 36, "Superficial spreading: skin", "#f59e0b") + _box(240, 316, 204, 36, "Nodular: head and neck", "#ef4444") + _box(456, 316, 204, 36, "Lentigo maligna: malar, women", "#f472b6") + _box(672, 316, 204, 36, "Acral lentiginous: mouth", "#a78bfa"))
    p.append(_t(450, 384, "Mouth: palate and maxillary gingiva, men, about 55 years, painless", "#e2e8f0", 12))
    p.append(_t(450, 410, "Little induration and no rolled margin, unlike squamous cell carcinoma (TOM p346)", "#bbf7d0", 11.5))
    p.append(_t(450, 436, "Grade III: to the level of the reticular dermis. Amelanotic melanoma has no pigment", _RED, 11.5))
    p.append('</svg>')
    return "".join(p)


def _svg_m13_verrucous():
    def folds(cx, y, base, n=6, w=26):
        d = f"M{cx - n * w / 2} {base}"
        for i in range(n):
            x = cx - n * w / 2 + i * w
            d += f" L{x + 3} {y + 8} Q{x + w / 2} {y - 12} {x + w - 3} {y + 8} L{x + w} {base}"
        return _path(d + " Z", "#94a3b8", 1.4, "#f1f5f9")

    def hyper(cx, cy):
        return f'<rect x="{cx - 120}" y="{cy + 20}" width="240" height="40" fill="#5b3a4a"/><rect x="{cx - 120}" y="{cy + 12}" width="240" height="10" fill="#f9a8d4"/>' + folds(cx, cy - 28, cy + 18) + _path(f"M{cx - 120} {cy + 22} H{cx + 120}", "#fbbf24", 1.6, dash="6,4")

    def carc(cx, cy):
        s = f'<rect x="{cx - 120}" y="{cy}" width="240" height="60" fill="#5b3a4a"/><rect x="{cx - 120}" y="{cy - 8}" width="240" height="10" fill="#f9a8d4"/>' + folds(cx, cy - 34, cy)
        s += "".join(_path(f"M{cx - 78 + i * 26} {cy} V{cy + 28} Q{cx - 65 + i * 26} {cy + 46} {cx - 52 + i * 26} {cy + 28} V{cy} Z", "#be185d", 1.4, "#f9a8d4") for i in range(6))
        return s + _path(f"M{cx - 120} {cy + 2} H{cx + 120}", "#fbbf24", 1.6, dash="6,4")

    def spindle(cx, cy):
        s = _muc(cx, cy + 26, w=230) + _path(f"M{cx - 14} {cy + 28} Q{cx - 50} {cy + 6} {cx - 36} {cy - 28} Q{cx} {cy - 60} {cx + 38} {cy - 26} Q{cx + 48} {cy + 8} {cx + 14} {cy + 28} Z", "#fecdd3", 1.5, "#be123c")
        return s + "".join(f'<ellipse cx="{cx + a}" cy="{cy + b}" rx="9" ry="2.6" fill="#fecdd3" transform="rotate({r} {cx + a} {cy + b})"/>' for a, b, r in [(-18, -20, 40), (4, -30, -20), (20, -12, 60), (-6, -4, 15), (-22, 2, -40), (14, 8, -15), (0, 18, 70)])

    return _m12("VERRUCOUS HYPERPLASIA, VERRUCOUS CARCINOMA, SPINDLE CELL CARCINOMA (TOM p347-349)",
                [("VERRUCOUS HYPERPLASIA", hyper, ["Folds lie above the surrounding mucosa", ("Connective tissue not invaded", _YEL)]),
                 ("VERRUCOUS CARCINOMA", carc, ["Folds sink below the mucosal level", ("Broad pushing margin", _YEL)]),
                 ("SPINDLE CELL CARCINOMA", spindle, ["Polypoid growth, Lane tumor", ("Often follows radiotherapy", _YEL)])],
                [("Ackerman 1948; snuff dippers", "#3b82f6"), ("Nodes enlarged by inflammation", "#10b981"), ("Buccal mucosa, gingiva; 60-70 years", "#f59e0b")],
                [("The dashed line marks the level of the surrounding mucosa", _WHT)])


def _svg_m13_naso():
    p = _open14(470, "HIDDEN CARCINOMAS OF THE NASOPHARYNX, TONSIL AND TONGUE BASE (TOM p344-345, p349)")
    p.append(_path("M250 70 Q400 60 420 170 Q428 250 400 290 L396 400 H262 L258 330 Q190 340 182 312 L186 286 L170 276 L182 262 L172 248 L182 236 L148 222 Q172 180 172 150 Q180 80 250 70 Z", "#e2e8f0", 2, "#5b3a4a"))
    p.append(_path("M186 200 Q250 184 316 196 L330 236 H196 Z", "#93c5fd", 1.2, "#0b1329"))
    p.append(_path("M316 196 Q344 200 344 240 L340 400 H318 L316 250 Z", "#93c5fd", 1.2, "#0b1329"))
    p.append(_path("M192 240 H316", "#e2e8f0", 5) + _path("M198 286 Q210 250 266 252 Q314 258 314 316 Q262 312 198 286 Z", "#be185d", 1.5, "#f9a8d4"))
    p.append(_path("M338 206 Q366 196 386 176", "#fbbf24", 5))
    for x, y, r in [(334, 206, 9), (322, 262, 8), (308, 300, 8)]:
        p.append(_rag(x, y, r, r, "#ef4444", "#fecaca", 8))
    p.append(_oval(376, 340, 17, 13, "#ef4444", "#fecaca", 2))
    for x1, y1, y, s, c in [(344, 204, 84, "Nasopharynx: Epstein-Barr virus, salt fish", "#ef4444"), (386, 176, 126, "Eustachian tube blocked: hearing loss", "#fbbf24"), (330, 262, 200, "Tonsil: transitional cell carcinoma", "#fb7185"), (314, 302, 262, "Base of tongue: transitional cell carcinoma", "#fb7185"), (392, 340, 336, "Firm to hard cervical node: often the first sign", "#ef4444")]:
        p.append(_line(x1, y1, 470, y + 17, c) + _box(470, y, 406, 34, s, c, 11.5))
    p.append(_box(24, 416, 420, 34, "ADENOID SQUAMOUS: lower lip vermilion, excision, good prognosis", "#10b981", 11))
    p.append(_box(456, 416, 420, 34, "Two primaries or more in about 10 percent of patients", "#3b82f6", 11))
    p.append('</svg>')
    return "".join(p)


def _svg_m13_fibro():
    def jaw(cx, cy):
        return _jawb(cx, cy, w=184, top=-10, h=68) + _rag(cx, cy + 20, 84, 26, n=26) + _tooth(cx - 30, cy - 8, 32) + _tooth(cx, cy - 14, 32) + _tooth(cx + 30, cy - 6, 32)

    def sauc(cx, cy):
        return _path(f"M{cx - 90} {cy - 10} H{cx - 44} Q{cx} {cy + 40} {cx + 44} {cy - 10} H{cx + 90} V{cy + 56} H{cx - 90} Z", "#f8fafc", 2, "#475569") + _oval(cx, cy - 22, 50, 30, "#fb7185", "#9f1239")

    def stor(cx, cy):
        s = _field(cx, cy)
        for ox, oy in [(-38, -20), (38, -20), (0, 26)]:
            s += _rays(cx + ox, cy + oy, 5, 26, 14, col="#f9a8d4", sw=2.4)
        return s

    def bi(cx, cy):
        s = _field(cx, cy) + "".join(f'<line x1="{cx - 76 + i * 14}" y1="{cy - 46}" x2="{cx - 66 + i * 14}" y2="{cy + 46}" stroke="#a05a78" stroke-width="2"/>' for i in range(11))
        for a, b, r in [(-30, -14, 24), (32, 14, 26)]:
            s += _oval(cx + a, cy + b, r, 9, "#0b1329", "#fbbf24", 5)
        return s

    return _m12("FIBROSARCOMA AND OTHER SOFT TISSUE SARCOMAS (TOM p349-352; DMR p633-634)",
                [("FIBROSARCOMA IN BONE", jaw, ["Elongates through the marrow", ("Ragged, floating teeth", _YEL)]),
                 ("SAUCER DEPRESSION", sauc, ["From a soft tissue tumor beside the bone", ("No tumor bone is formed", _YEL)]),
                 ("STORIFORM", stor, ["Pinwheel spindle cells", ("Malignant fibrous histiocytoma", _YEL)]),
                 ("BIPHASIC", bi, ["Clefts lined by cuboidal cells", ("Synovial sarcoma, mean 19 years", _YEL)])],
                [("Fibrosarcoma: mandible more", "#3b82f6"), ("Can follow radiation", "#ef4444"), ("Liposarcoma: cheek, then tongue", "#fbbf24")],
                [("Books differ on fibrosarcoma: TOM mean 50 years, males; DMR fourth decade, equal sexes", _WHT)])


def _svg_m13_chondro():
    def condyle(cx, cy):
        s = _path(f"M{cx - 110} {cy - 34} H{cx - 70} Q{cx} {cy - 78} {cx + 70} {cy - 34} H{cx + 110}", "#94a3b8", 8)
        s += _path(f"M{cx - 22} {cy + 60} L{cx - 18} {cy + 30} Q{cx - 62} {cy + 10} {cx - 46} {cy - 18} Q{cx} {cy - 44} {cx + 46} {cy - 18} Q{cx + 62} {cy + 10} {cx + 18} {cy + 30} L{cx + 22} {cy + 60} Z", "#f8fafc", 2, "#475569")
        return s + _dots([(cx - 34 + (i % 5) * 17 + (i // 5 % 2) * 6, cy - 16 + (i // 5) * 13 + (i % 2) * 5) for i in range(14)], 3.6, "#ffffff")

    def speck(cx, cy):
        s = _jawb(cx, cy, w=236, top=-50, h=106)
        for a, b in [(-58, -10), (0, 6), (56, -12)]:
            s += _oval(cx + a, cy + b, 21, 21, "#0b1329", "#f8fafc", 1) + "".join(_dots([(cx + a + x, cy + b + y)], 2.6, "#ffffff") for x, y in [(0, -14), (10, -10), (14, 0), (10, 10), (0, 14), (-10, 10), (-14, 0), (-10, -10)])
        return s

    def pdl(cx, cy):
        s = _jawb(cx, cy, w=236, top=-24, h=80)
        s += _path(f"M{cx - 22} {cy - 24} L{cx - 14} {cy + 40} Q{cx} {cy + 50} {cx + 14} {cy + 40} L{cx + 22} {cy - 24} Z", "#fbbf24", 1.8, "#0b1329") + _tooth(cx, cy - 24, 52)
        return s + _tooth(cx - 72, cy - 24, 52) + _tooth(cx + 72, cy - 24, 52)

    return _m12("CHONDROSARCOMA (TOM p352-354; DMR p634-635)",
                [("CONDYLAR LESION", condyle, ["Expanded condyle with snow-like flecks", ("Fossa and eminence remodel", _YEL)]),
                 ("SPECKLED PATTERN", speck, ["Calcification around a lucent cartilage nidus", ("Flocculent means snow-like", _YEL)]),
                 ("PERIODONTAL LIGAMENT", pdl, ["Band-like widening at the centre tooth", ("Fibrous dysplasia: normal or thin", _YEL)])],
                [("Slow growing, may look benign", "#10b981"), ("Spreads by blood to the lung", "#ef4444"), ("Mesenchymal: 10-30 years, maxilla", "#a78bfa")],
                [("Primary from cartilage; secondary in a benign cartilaginous tumor. Treat by complete resection", _WHT)])


def _svg_m13_osteo():
    def pdl(cx, cy):
        s = _jawb(cx, cy, w=184, top=-26, h=84)
        s += _path(f"M{cx - 24} {cy - 26} L{cx - 15} {cy + 38} Q{cx} {cy + 50} {cx + 15} {cy + 38} L{cx + 24} {cy - 26} Z", "#fbbf24", 1.8, "#0b1329") + _tooth(cx, cy - 26, 52)
        return s + _tooth(cx - 62, cy - 26, 50)

    def sun(cx, cy):
        return _jawb(cx, cy, w=184, top=14, h=44) + _rays(cx, cy + 26, 16, 78, 15, 200, 340) + _rag(cx, cy + 30, 34, 14)

    def cod(cx, cy):
        s = _jawb(cx, cy, w=184, top=16, h=40) + _path(f"M{cx - 78} {cy + 14} Q{cx - 40} {cy - 34} {cx} {cy - 40} Q{cx + 40} {cy - 34} {cx + 78} {cy + 14}", "#94a3b8", 1.5, dash="4,3")
        s += _rag(cx, cy + 2, 42, 30, "#7f1d1d", "#fecaca")
        for k in (-1, 1):
            s += _path(f"M{cx + k * 80} {cy + 15} L{cx + k * 44} {cy + 15} L{cx + k * 47} {cy - 20} Z", "#fbbf24", 1.5, "#f8fafc")
        return s

    def onion(cx, cy):
        return _jawb(cx, cy, w=184, top=14, h=44) + "".join(_path(f"M{cx - 76} {cy + 10 - i * 11} Q{cx} {cy - 22 - i * 11} {cx + 76} {cy + 10 - i * 11}", "#f8fafc", 3) for i in range(4))

    return _m12("OSTEOSARCOMA: FOUR FILM SIGNS (TOM p354-355; DMR p636-637)",
                [("LIGAMENT WIDENING", pdl, ["Symmetrical, around the tooth", ("Earliest sign", _YEL)]),
                 ("SUNRAY", sun, ["Spicules at right angles to the surface", ("Periosteum invaded", _YEL)]),
                 ("CODMAN'S TRIANGLE", cod, ["New bone where periosteum lifts", ("At the edge of the lesion", _YEL)]),
                 ("ONION PEEL", onion, ["Layers parallel to the cortex", ("Rare in osteosarcoma", _YEL)])],
                [("Jaw mean age 33 years, males", "#3b82f6"), ("Alkaline phosphatase raised", "#f59e0b"), ("Doubling time 32 days", "#ef4444")],
                [("Osteolytic: moth eaten. Mixed: honeycomb strands. Osteoblastic: dense, granular", _WHT)])


def _svg_m13_ewing():
    def jaw(cx, cy):
        s = _jawb(cx, cy, w=236, top=-40, h=70) + _rag(cx + 34, cy - 4, 56, 24, n=24) + _tooth(cx - 80, cy - 40, 34) + _tooth(cx - 44, cy - 40, 34)
        return s + "".join(_path(f"M{cx - 40} {cy + 34 + i * 7} Q{cx + 34} {cy + 48 + i * 8} {cx + 108} {cy + 34 + i * 7}", "#f8fafc", 2.6) for i in range(3))

    def cells(cx, cy):
        return _field(cx, cy, 200, 110) + _grid(cx - 6, cy, 11, 7, 16, 14, 6, "#6366f1")

    def temp(cx, cy):
        s = _path(f"M{cx - 100} {cy + 40} H{cx + 100} M{cx - 100} {cy + 40} V{cy - 50}", "#94a3b8", 1.5)
        s += _path(f"M{cx - 96} {cy + 30} Q{cx - 78} {cy + 30} {cx - 68} {cy - 30} Q{cx - 58} {cy + 30} {cx - 34} {cy + 28} Q{cx - 18} {cy + 24} {cx - 6} {cy - 38} Q{cx + 6} {cy + 28} {cx + 32} {cy + 26} Q{cx + 48} {cy + 20} {cx + 58} {cy - 42} Q{cx + 70} {cy + 20} {cx + 96} {cy + 22}", "#ef4444", 2.5)
        return s + _t(cx, cy + 56, "attacks of pain and fever (sketch)", "#94a3b8", 9.5)

    return _m12("EWING'S SARCOMA (TOM p356-357; DMR p639-640)",
                [("POSTERIOR MANDIBLE", jaw, ["Ill-defined, never corticated", ("Onion skin layers of periosteal bone", _YEL)]),
                 ("ROUND CELL FIELD", cells, ["Sheets of small round cells", ("Very little stroma", _YEL)]),
                 ("MIMICS INFECTION", temp, ["Fever, leukocytosis, warm swelling", ("Osteomyelitis has sequestra", _YEL)])],
                [("5 to 25 years, males 2:1", "#3b82f6"), ("James Ewing, 1921", "#a78bfa"), ("Surgery with multidrug chemotherapy", "#10b981")],
                [("Books differ: the layered periosteal reaction is classic in TOM and quite rare in DMR", _WHT)])


def _svg_m13_vascular():
    def sun(cx, cy):
        return _jawb(cx, cy, w=184, top=14, h=44) + _rays(cx, cy + 24, 16, 74, 13, 200, 340) + _rag(cx, cy + 28, 30, 13)

    def spoke(cx, cy):
        return _jawb(cx, cy, w=184, top=-56, h=114) + _oval(cx, cy, 48, 48, "#0b1329", "#f8fafc", 1.5) + _rays(cx, cy, 8, 46, 12)

    def canal(cx, cy):
        s = _jawb(cx, cy, w=184, top=-50, h=106) + _tooth(cx - 60, cy - 50, 32) + _tooth(cx + 60, cy - 50, 32)
        return s + _path(f"M{cx - 92} {cy + 14} H{cx - 50} Q{cx} {cy - 28} {cx + 50} {cy + 14} H{cx + 92} V{cy + 22} H{cx + 50} Q{cx} {cy + 58} {cx - 50} {cy + 22} H{cx - 92} Z", "#fbbf24", 1.8, "#0b1329")

    def vess(cx, cy):
        s = _field(cx, cy)
        for a, b, x, y, r in [(-44, -22, 22, 10, 20), (20, -26, 26, 9, -15), (-20, 14, 30, 11, 35), (44, 18, 20, 12, -40)]:
            s += f'<ellipse cx="{cx + a}" cy="{cy + b}" rx="{x}" ry="{y}" fill="#ef4444" stroke="#fecaca" stroke-width="3" transform="rotate({r} {cx + a} {cy + b})"/>'
        return s

    return _m12("VASCULAR AND NEURAL MALIGNANCIES (TOM p357-358; DMR p640)",
                [("NEUROBLASTOMA", sun, ["Sunburst spicules", ("Under 5 years; jaw usually metastatic", _YEL)]),
                 ("SPOKE WHEEL", spoke, ["Trabeculae arranged radially", ("Neuroblastoma", _YEL)]),
                 ("NEUROFIBROSARCOMA", canal, ["Dilates the mandibular canal", ("Look for neurofibromatosis", _YEL)]),
                 ("ANGIOSARCOMA", vess, ["Irregular vascular channels", ("Bleeds on its own", _YEL)])],
                [("Hemangioendothelioma: slight trauma bleeds", "#ef4444"), ("Neuroblastoma: adrenal, ganglia", "#3b82f6"), ("Rosettes on biopsy", "#a78bfa")],
                [("Angiosarcoma makes up only 2 percent of soft tissue sarcomas (TOM p357)", _WHT)])


def _svg_m13_muscle():
    def cells(cx, cy):
        s = _field(cx, cy, 220, 112)
        s += _oval(cx - 70, cy - 24, 15, 15, "#fb7185", "#fecdd3") + _path(f"M{cx - 60} {cy - 14} L{cx - 34} {cy + 10}", "#fb7185", 7) + _dots([(cx - 70, cy - 24)], 5, "#4c0519") + _t(cx - 62, cy + 40, "racquet", "#fecdd3", 10)
        s += f'<rect x="{cx - 16}" y="{cy - 40}" width="20" height="62" rx="6" fill="#fb7185"/>' + "".join(_line(cx - 16, cy - 32 + i * 9, cx + 4, cy - 32 + i * 9, "#9f1239") for i in range(6)) + _dots([(cx - 6, cy - 12), (cx - 6, cy + 4)], 4, "#4c0519") + _t(cx - 6, cy + 40, "strap", "#fecdd3", 10)
        return s + _path(f"M{cx + 44} {cy - 40} Q{cx + 74} {cy - 24} {cx + 56} {cy - 8} Q{cx + 38} {cy + 8} {cx + 72} {cy + 22}", "#fb7185", 8) + _dots([(cx + 58, cy - 12)], 4, "#4c0519") + _t(cx + 60, cy + 40, "ribbon", "#fecdd3", 10)

    def alv(cx, cy):
        import math as _m
        s = _field(cx, cy, 220, 112)
        for ox in (-54, 54):
            s += _oval(cx + ox, cy, 44, 44, "#0b1329", "#f9a8d4", 3)
            s += _dots([(round(cx + ox + 37 * _m.cos(i * _m.pi / 7)), round(cy + 37 * _m.sin(i * _m.pi / 7))) for i in range(14)], 5.5, "#818cf8")
            s += _dots([(cx + ox - 10, cy - 8), (cx + ox + 12, cy + 4), (cx + ox - 2, cy + 16)], 5.5, "#818cf8")
        return s

    def polyp(cx, cy):
        s = _path(f"M{cx - 110} {cy - 34} H{cx + 30} Q{cx + 72} {cy - 26} {cx + 74} {cy + 20}", "#f9a8d4", 12)
        return s + _path(f"M{cx + 24} {cy - 28} Q{cx - 10} {cy - 8} {cx - 2} {cy + 22} Q{cx + 24} {cy + 52} {cx + 48} {cy + 20} Q{cx + 56} {cy - 6} {cx + 44} {cy - 24} Z", "#fecdd3", 1.5, "#e11d48") + _t(cx - 60, cy - 14, "palate", "#fecdd3", 10)

    return _m12("RHABDOMYOSARCOMA AND RELATED SARCOMAS (TOM p358-359)",
                [("PLEOMORPHIC TYPE", cells, ["Three cell shapes", ("Racquet, strap and ribbon", _YEL)]),
                 ("ALVEOLAR TYPE", alv, ["Cells hang from the septa and float free", ("Dropping off appearance", _YEL)]),
                 ("SOFT PALATE POLYP", polyp, ["Fast fleshy polyp in a child", ("Tonsil and soft palate commonest", _YEL)])],
                [("Leiomyosarcoma: smooth muscle, blood spread", "#f59e0b"), ("Alveolar soft part: tongue, young females", "#f472b6"), ("Vincristine, actinomycin D, cyclophosphamide", "#10b981")],
                [("Rhabdomyosarcoma is the most common soft tissue sarcoma of children and adolescents", _WHT)])


def _svg_m13_hodgkin():
    def stage(nodes, liver=False):
        def draw(cx, cy):
            s = _person(cx, cy + 2, 1.0) + _path(f"M{cx - 38} {cy - 4} Q{cx} {cy - 14} {cx + 38} {cy - 4}", "#fbbf24", 2.5)
            if liver:
                s += _oval(cx - 5, cy + 5, 10, 6, "#b91c1c", "#fecaca", 1)
            return s + _dots([(cx + a, cy + b) for a, b in nodes], 4.5, "#ef4444")
        return draw

    def rs(cx, cy):
        return _oval(cx, cy, 56, 44, "#f5d0fe", "#a21caf", 2) + "".join(_oval(cx + k * 20, cy, 17, 23, "#faf5ff", "#7e22ce", 2) + _oval(cx + k * 20, cy, 7, 8, "#7e22ce", "none", 0) for k in (-1, 1))

    return _m12("HODGKIN'S LYMPHOMA: ANN ARBOR STAGES AND THE DIAGNOSTIC CELL (TOM p359-361)",
                [("STAGE I", stage([(-7, -34)]), ["One node region"]),
                 ("STAGE II", stage([(-7, -34), (17, -26)]), ["Two or more, same side of the diaphragm"]),
                 ("STAGE III", stage([(-7, -34), (17, -26), (8, 16)]), ["Both sides of the diaphragm"]),
                 ("STAGE IV", stage([(-7, -34), (17, -26), (8, 16), (-9, 40)], True), ["Diffuse: liver or bone marrow"]),
                 ("REED-STERNBERG", rs, ["Paired mirror nuclei", ("Diagnostic", _YEL)])],
                [("A: no systemic signs", "#10b981"), ("B: weight loss, fever, night sweats", "#ef4444"), ("I and II: radiotherapy", "#3b82f6"), ("III and IV: MOPP or ABVD", "#a78bfa")],
                [("The yellow line is the diaphragm. Nodes: cervical first, discrete, rubbery, painless", _WHT)])


def _svg_m13_nhl():
    def molar(cx, cy):
        s = _jawb(cx, cy, w=236, top=-30, h=88) + _tooth(cx - 82, cy - 30, 42) + _tooth(cx - 44, cy - 30, 42)
        s += _rag(cx + 36, cy + 24, 56, 26, n=20) + _path(f"M{cx + 20} {cy - 22} Q{cx + 16} {cy - 48} {cx + 36} {cy - 46} Q{cx + 56} {cy - 48} {cx + 52} {cy - 22} L{cx + 46} {cy - 10} L{cx + 36} {cy - 18} L{cx + 26} {cy - 10} Z", "#64748b", 1.5, "#e2e8f0")
        return s + _path(f"M{cx + 84} {cy + 6} V{cy - 44} M{cx + 77} {cy - 36} L{cx + 84} {cy - 46} L{cx + 91} {cy - 36}", "#fbbf24", 2.5)

    def palate(cx, cy):
        s = _path(f"M{cx - 78} {cy + 56} Q{cx - 84} {cy - 58} {cx} {cy - 60} Q{cx + 84} {cy - 58} {cx + 78} {cy + 56} Z", "#e2e8f0", 2, "#f9a8d4")
        for i in range(5):
            for k in (-1, 1):
                s += _oval(cx + k * (74 - i * i * 1.6), cy + 44 - i * 21, 8, 9, "#f1f5f9", "#64748b")
        return s + _path(f"M{cx} {cy - 44} V{cy + 54}", "#be185d", 1.2) + _oval(cx + 28, cy + 22, 25, 21, "#6366f1", "#c7d2fe")

    def myco(cx, cy):
        s = ""
        for i, n in enumerate(["eczema", "plaque", "tumor"]):
            x = cx - 80 + i * 80
            s += f'<rect x="{x - 36}" y="{cy + 14}" width="72" height="30" fill="#d6a77a"/>' + _t(x, cy + 58, n, "#e2e8f0", 10)
            s += [_dots([(x - 22 + j * 11, cy + 14 + (j % 2) * 6) for j in range(5)], 3.5, "#ef4444"), _dome(x, cy + 15, 28, 12, "#dc2626"), _dome(x, cy + 15, 26, 46, "#991b1b")][i]
        return s

    return _m12("NON-HODGKIN'S LYMPHOMA AND MYCOSIS FUNGOIDES (TOM p361-363; DMR p641-643)",
                [("DEVELOPING MOLAR", molar, ["Pushed occlusally by the lymphoma", ("Also leukemia and histiocytosis", _YEL)]),
                 ("PALATAL MASS", palate, ["Slow, painless, bluish", ("The tonsils come first", _YEL)]),
                 ("MYCOSIS FUNGOIDES", myco, ["T cell lymphoma of skin", ("Three stages", _YEL)])],
                [("B-lymphocyte, widespread at diagnosis", "#ef4444"), ("Lymphoma of bone: 50-60 percent at 5 years", "#3b82f6"), ("Sezary syndrome: T cell leukemia", "#a78bfa")],
                [("Primary lymphoma of bone starts in a single bone, with long pain and very loose teeth (TOM p362)", _WHT)])


def _svg_m13_burkitt():
    def jaw(cx, cy):
        s = _path(f"M{cx - 118} {cy - 26} H{cx - 20} Q{cx + 40} {cy - 60} {cx + 100} {cy - 26} Q{cx + 124} {cy + 10} {cx + 100} {cy + 44} Q{cx + 40} {cy + 72} {cx - 20} {cy + 40} H{cx - 118} Z", "#f8fafc", 1.6, "#475569")
        s += _rag(cx + 42, cy + 4, 58, 38, n=24) + _tooth(cx - 92, cy - 26, 32) + _tooth(cx - 56, cy - 26, 32)
        return s + _oval(cx + 22, cy - 40, 11, 9, "#e2e8f0", "#64748b") + _oval(cx + 62, cy + 40, 11, 9, "#e2e8f0", "#64748b")

    def sky(cx, cy):
        s = _field(cx, cy, 220, 114, "#1e1b4b") + _grid(cx - 4, cy, 17, 9, 12.5, 12, 4.6, "#6366f1")
        for a, b in [(-66, -24), (-16, 20), (30, -26), (72, 22), (-78, 34)]:
            s += _oval(cx + a, cy + b, 12, 11, "#f8fafc", "#c7d2fe") + _dots([(cx + a + 2, cy + b)], 3, "#94a3b8")
        return s

    def resp(cx, cy):
        s = _path(f"M{cx - 100} {cy + 44} H{cx + 104} M{cx - 100} {cy + 44} V{cy - 54}", "#94a3b8", 1.5)
        s += _path(f"M{cx - 98} {cy + 38} Q{cx - 40} {cy + 34} {cx - 18} {cy - 44}", "#ef4444", 3) + _path(f"M{cx - 18} {cy - 44} Q{cx} {cy + 34} {cx + 100} {cy + 38}", "#10b981", 3) + _line(cx - 18, cy - 52, cx - 18, cy + 44, "#fbbf24", True)
        return s + _t(cx + 40, cy - 40, "chemotherapy", "#fbbf24", 10) + _t(cx, cy + 58, "tumor size against time (sketch)", "#94a3b8", 9.5)

    return _m12("BURKITT'S LYMPHOMA, AFRICAN JAW LYMPHOMA (TOM p363-364; DMR p643-644)",
                [("CHILD'S JAW", jaw, ["Balloon-like expansion, lamina dura lost", ("Tooth buds displaced", _YEL)]),
                 ("STARRY SKY", sky, ["Pale spots in a dark sea of identical cells", ("Abundant mitoses", _YEL)]),
                 ("RESPONSE", resp, ["Doubles in under 24 hours", ("Teeth return in 1 to 2 weeks", _YEL)])],
                [("African: jaw in 75 percent", "#ef4444"), ("American: abdomen", "#3b82f6"), ("Epstein-Barr virus, B-cell", "#a78bfa"), ("Peak 6 to 9 years", "#f59e0b")],
                [("Untreated: death within 6 months. Cyclophosphamide 40 mg/kg IV, repeated about 2 weeks later", _RED)])


def _svg_m13_leuk_acute():
    p = _open14(500, "ACUTE LEUKEMIA: ONE BLOCK, THREE FAILURES (TOM p364-366; DMR p644-645)")
    p.append(_panel(24, 50, 250, 220, "MARROW FULL OF BLASTS"))
    p.append('<rect x="44" y="84" width="210" height="136" rx="14" fill="#7f1d1d" stroke="#fecaca" stroke-width="3"/>')
    p.append(_grid(146, 152, 9, 6, 21, 21, 8, "#818cf8") + _dots([(80, 110), (190, 194), (214, 130)], 6, "#fca5a5"))
    p.append(_t(149, 244, "Failure of maturation: blasts pile up", "#fbbf24", 10.5))
    rows = [("RED CELLS FALL", "Anemia", "Pallor of mucosa, dyspnea, fatigue", "#ef4444"), ("WHITE CELLS FAIL", "Granulocytopenia", "Ulcers, candidal and other infection", "#f8fafc"), ("PLATELETS FALL", "Thrombocytopenia", "Petechiae, ecchymosis, bleeding gingiva", "#fbbf24")]
    for i, (a, b, c, col) in enumerate(rows):
        y = 58 + i * 72
        p.append(_line(276, 160, 306, y + 28, col) + _box(306, y, 150, 56, a, col, 11) + _box(468, y, 140, 56, b, col, 11) + _box(620, y, 256, 56, c, col, 11))
    p.append(_line(450, 284, 450, 296, "#94a3b8") + _line(140, 296, 760, 296, "#94a3b8") + _t(450, 280, "LEUKEMIA", "#e2e8f0", 11, weight="700"))
    for x, h, s, c in [(24, "ACUTE LYMPHOBLASTIC", ["L1 pediatric, L2 adult, L3 Burkitt's"], "#818cf8"), (314, "ACUTE MYELOID", ["M1 to M7; Auer rods in M2 and M3"], "#fb7185"), (604, "CHRONIC", ["Lymphatic; myeloid"], "#34d399")]:
        p.append(_line(x + 136, 296, x + 136, 306, c) + f'<rect x="{x}" y="306" width="272" height="60" rx="8" fill="{_PANEL}" stroke="{c}" stroke-width="1.6"/>' + _t(x + 136, 330, h, c, 12, weight="700") + _wrap(x + 136, 351, s, 46, 10.5, 15))
    for i, (s, c) in enumerate([("INDUCTION: vincristine, prednisone", "#3b82f6"), ("CONSOLIDATION: plus cranial irradiation", "#a78bfa"), ("MAINTENANCE: two or three years", "#10b981")]):
        p.append(_box(24 + i * 290, 382, 272, 38, s, c, 11))
        if i < 2:
            p.append(_t(305 + i * 290, 406, "&gt;", "#e2e8f0", 16, weight="700"))
    p.append(_t(450, 448, "Gingiva: boggy, edematous, deep red, bleeds easily. Toothache from infiltration of the pulp", _RED, 11.5))
    p.append(_t(450, 474, "Chloroma: tumor of leukemic cells that turns green in light from myeloperoxidase", _GRN, 11.5))
    p.append('</svg>')
    return "".join(p)


def _svg_m13_leuk_chronic():
    def jaw(cx, cy):
        s = _jawb(cx, cy, w=236, top=-30, h=74)
        s += "".join(_rag(cx + a, cy + b, r, r * 0.7, n=9, col="#94a3b8", sw=1) for a, b, r in [(-60, 20, 20), (-20, 26, 17), (14, 8, 16), (52, 22, 22), (90, 4, 15)])
        s += _tooth(cx - 84, cy - 32, 38) + _tooth(cx - 48, cy - 32, 38) + _path(f"M{cx + 30} {cy - 30} Q{cx + 26} {cy - 56} {cx + 46} {cy - 54} Q{cx + 66} {cy - 56} {cx + 62} {cy - 30} Z", "#64748b", 1.5, "#e2e8f0")
        s += _path(f"M{cx + 92} {cy - 26} V{cy - 54} M{cx + 86} {cy - 47} L{cx + 92} {cy - 56} L{cx + 98} {cy - 47}", "#fbbf24", 2.5)
        return s + _path(f"M{cx - 114} {cy + 53} H{cx + 114}", "#f8fafc", 2.6)

    def spleen(cx, cy):
        s = _person(cx, cy + 2, 1.05) + _oval(cx + 7, cy + 0, 11, 15, "#7c3aed", "#ddd6fe")
        return s + _line(cx + 16, cy, cx + 50, cy - 10, "#ddd6fe") + _t(cx + 82, cy - 8, "big spleen", "#ddd6fe", 10) + _t(cx - 74, cy - 30, "nodes normal", _GRN, 10)

    def nodes(cx, cy):
        s = _person(cx, cy + 2, 1.05) + _dots([(cx - 8, cy - 35), (cx + 8, cy - 35), (cx - 20, cy - 24), (cx + 20, cy - 24), (cx - 8, cy + 20), (cx + 8, cy + 20)], 4.5, "#ef4444")
        return s + _t(cx + 78, cy - 34, "cervical", _RED, 10) + _t(cx + 78, cy - 18, "axillary", _RED, 10) + _t(cx + 78, cy + 26, "inguinal", _RED, 10)

    return _m12("CHRONIC LEUKEMIA AND THE RADIOGRAPH (TOM p366-368; DMR p645-646)",
                [("JAW IN LEUKEMIA", jaw, ["Patchy lucencies, lamina dura lost, tooth germ pushed occlusally", ("One periosteal line, no expansion (DMR)", _YEL)]),
                 ("CHRONIC MYELOID", spleen, ["35 to 60 years; Philadelphia chromosome", ("Busulfan 4 mg daily", _YEL)]),
                 ("CHRONIC LYMPHATIC", nodes, ["Males over 45; firm rubbery nodes", ("Chlorambucil 6-10 mg/day", _YEL)])],
                [("A: under three areas", "#10b981"), ("B: over three areas", "#f59e0b"), ("C: anemia or low platelets", "#ef4444")],
                [("Stages A, B and C are for chronic lymphatic leukemia (TOM p367)", _WHT), ("Platelet transfusion and intravenous antibiotics come before any dental treatment (TOM p368)", _RED)])


def _svg_m13_myeloma():
    def skull(cx, cy):
        s = _path(f"M{cx + 92} {cy + 4} Q{cx + 92} {cy - 60} {cx + 10} {cy - 60} Q{cx - 72} {cy - 58} {cx - 74} {cy - 4} L{cx - 84} {cy + 16} L{cx - 70} {cy + 20} V{cy + 54} H{cx - 20} L{cx + 10} {cy + 30} Q{cx + 86} {cy + 32} {cx + 92} {cy + 4} Z", "#e2e8f0", 2, "#475569")
        return s + _dots([(cx - 40, cy - 34, ), (cx - 12, cy - 44), (cx + 18, cy - 36), (cx + 48, cy - 40), (cx + 68, cy - 14), (cx + 34, cy - 12), (cx + 2, cy - 18), (cx - 30, cy - 10), (cx + 56, cy + 10), (cx - 30, cy + 40)], 7, "#0b1329")

    def cell(cx, cy):
        import math as _m
        s = _oval(cx, cy, 70, 46, "#a5b4fc", "#e0e7ff", 2) + _oval(cx - 26, cy, 28, 28, "#eef2ff", "#312e81", 2)
        for i in range(8):
            a = i * _m.pi / 4
            s += _oval(round(cx - 26 + 19 * _m.cos(a)), round(cy + 19 * _m.sin(a)), 5.5, 5.5, "#312e81", "none", 0)
        return s + _dots([(cx - 26, cy)], 5, "#312e81") + _oval(cx + 34, cy + 6, 11, 11, "#fb7185", "#ffe4e6")

    def flow(cx, cy):
        s = ""
        for i, (n, c) in enumerate([("One clone of plasma cells", "#818cf8"), ("Paraprotein in blood", "#fbbf24"), ("Light chains in urine: Bence Jones", "#f59e0b"), ("Renal failure", "#ef4444")]):
            s += _box(cx - 112, cy - 62 + i * 33, 224, 25, n, c, 10.5)
            if i < 3:
                s += _line(cx, cy - 37 + i * 33, cx, cy - 29 + i * 33, "#e2e8f0")
        return s

    return _m12("MULTIPLE MYELOMA (TOM p368-370; DMR p646-648)",
                [("PUNCHED-OUT SKULL", skull, ["Small, round, discrete, no sclerotic rim", ("Jaw: angle of the mandible", _YEL)]),
                 ("PLASMA CELL", cell, ["Eccentric nucleus, cartwheel chromatin", ("Russell bodies are common", _YEL)]),
                 ("WHERE THE PROTEIN GOES", flow, [("Bleeding: globulins bind clotting factors", _YEL)])],
                [("40-70 years, males 4:1", "#3b82f6"), ("Tongue: garnet amyloid nodules", "#ef4444"), ("Serum protein 8-16 gm percent", "#f59e0b")],
                [("Solitary myeloma: one bone, normal blood. Plasmacytoma: mean 51 years, 4000 cGy (TOM p369-370)", _WHT)])


def _svg_m13_beams():
    p = _open14(500, "RADIOTHERAPY BEAMS: DOSE AGAINST DEPTH, SKETCH NOT TO SCALE (TOM p370-373)")
    x0, y0, x1 = 80, 320, 600
    p.append('<rect x="80" y="70" width="14" height="250" fill="#f5c9a6" opacity="0.35"/><rect x="330" y="70" width="60" height="250" fill="#ef4444" opacity="0.25"/>')
    p.append(_line(x0, y0, x1, y0, "#e2e8f0") + _line(x0, 66, x0, y0, "#e2e8f0") + _t(340, 344, "Depth in tissue", "#cbd5e1", 11) + _t(44, 74, "Dose", "#cbd5e1", 11))
    p.append(_t(87, 62, "skin", "#f5c9a6", 10) + _t(360, 62, "deep tumor", _RED, 10))
    p.append(_path("M82 92 Q180 150 300 226 T600 296", "#f59e0b", 3))
    p.append(_path("M82 190 Q104 92 134 90 Q300 140 600 228", "#3b82f6", 3))
    p.append(_path("M82 108 H170 Q206 110 220 300 L600 314", "#10b981", 3))
    p.append(_path("M82 268 Q260 262 326 226 Q352 84 364 82 Q378 84 388 312 H600", "#e879f9", 3))
    p.append(_t(372, 78, "Bragg's peak", "#e879f9", 10.5, "start"))
    for i, (h, s, c) in enumerate([("ORTHOVOLTAGE 250-350 kV", "Maximum at the skin; bone takes more", "#f59e0b"), ("MEGAVOLTAGE 4-8 MeV", "Skin sparing; Compton effect", "#3b82f6"), ("ELECTRONS 4-20 MeV", "Even dose, then virtually none", "#10b981"), ("PROTONS", "Maximum at the end of their range", "#e879f9")]):
        y = 62 + i * 68
        p.append(f'<rect x="620" y="{y}" width="256" height="58" rx="8" fill="{_PANEL}" stroke="{c}" stroke-width="1.8"/>' + _t(748, y + 24, h, c, 11.5, weight="700") + _t(748, y + 44, s, "#e2e8f0", 10.5))
    p.append(_box(24, 362, 272, 38, "COBALT 60: 1.17-1.33 MeV, 5.27 years", "#fbbf24", 11) + _box(314, 362, 272, 38, "SUPERFICIAL X-RAY: 50-140 kV", "#94a3b8", 11) + _box(604, 362, 272, 38, "NEUTRONS: dense ionization", "#f472b6", 11))
    p.append(_box(24, 410, 272, 38, "MOULD: Ir-192, Co-60, Cs-137, Au-198", "#14b8a6", 11) + _box(314, 410, 272, 38, "INTERSTITIAL: source in the tumor", "#14b8a6", 11) + _box(604, 410, 272, 38, "INTRACAVITARY: source in a cavity", "#14b8a6", 11))
    p.append(_t(450, 476, "Brachytherapy dose falls by the inverse square law. Isotopes: iodine-131, phosphorus-32, yttrium-90", "#cbd5e1", 11.5))
    p.append('</svg>')
    return "".join(p)


def _svg_m13_planning():
    p = _open14(500, "RADIOTHERAPY: FRACTIONATION, FIELDS AND COMPLICATIONS (TOM p372-375)")
    rows = [("Conventional", "30 x 200 rads", 15, 26, 22, "#3b82f6"), ("Hypofractionation", "10 x 600 rads: fewer, larger", 5, 78, 44, "#ef4444"), ("Hyperfractionation", "same total, more fractions", 30, 13, 13, "#10b981"), ("Accelerated", "several usual fractions a day", 14, 26, 22, "#f59e0b")]
    for j, (n, s, k, dx, h, c) in enumerate(rows):
        y = 104 + j * 56
        p.append(_t(24, y - 16, n, c, 12, "start", "700") + _t(24, y, s, "#cbd5e1", 10, "start") + _line(212, y + 6, 606, y + 6, "#475569"))
        for i in range(k):
            x = 216 + (i * dx if j < 3 else (i // 2) * 34 + (i % 2) * 11)
            p.append(f'<rect x="{x}" y="{y + 6 - h}" width="8" height="{h}" fill="{c}"/>')
    p.append(_t(410, 296, "Sketch: bar height is dose per fraction. Two in a day need 5 to 6 hours between them", "#94a3b8", 10.5))
    for i, (n, kind) in enumerate([("Parallel opposed", 0), ("Wedge pair", 1), ("Four field brick", 2), ("Rotation or arc", 3)]):
        x, y = 690 + (i % 2) * 120, 104 + (i // 2) * 116
        s = _oval(x, y, 30, 30, "#5b3a4a", "#e2e8f0") + _oval(x, y, 9, 9, "#ef4444", "#fecaca")
        ar = {0: [(-1, 0), (1, 0)], 1: [(-1, 0), (0, -1)], 2: [(-1, 0), (1, 0), (0, -1), (0, 1)], 3: []}[kind]
        for a, b in ar:
            s += _path(f"M{x + a * 50} {y + b * 46} L{x + a * 16} {y + b * 16}", "#fbbf24", 4)
        if kind == 3:
            s += _path(f"M{x - 38} {y + 14} A40 40 0 1 1 {x + 38} {y + 14}", "#fbbf24", 3, dash="6,4")
        p.append(s + _t(x, y + 62, n, "#e2e8f0", 10))
    for i, (s, c) in enumerate([("Plastic shell", "#60a5fa"), ("Simulator", "#60a5fa"), ("Lead strip outline", "#60a5fa"), ("Isodose under 5 percent", "#60a5fa")]):
        p.append(_box(24 + i * 218, 316, 198, 34, f"{i + 1}. {s}", c, 11))
    p.append(_box(24, 364, 420, 40, "OSTEORADIONECROSIS: starts at a mandibular molar papilla", "#ef4444", 11) + _box(456, 364, 420, 40, "MUCOSITIS: second week, redness then pseudomembrane", "#f472b6", 11))
    p.append(_t(450, 432, "Remove unhealthy teeth BEFORE radiation. Extraction and deep curettage are contraindicated after it", _RED, 12, weight="700"))
    p.append(_t(450, 458, "Hypoxic cells need about three times the dose; oxygen enhancement ratio 2.5 to 3.5", "#cbd5e1", 11.5))
    p.append(_t(450, 482, "Osteoradionecrosis: remove sequestra carefully, antibiotics, hyperbaric oxygen", _GRN, 11.5))
    p.append('</svg>')
    return "".join(p)


def _svg_m13_surgery():
    p = _open14(500, "SURGERY AND PHOTODYNAMIC THERAPY (TOM p375-376; DMR p630)")
    p.append(_panel(24, 50, 420, 300, "RADICAL NECK RESECTION: WHAT IS REMOVED"))
    p.append(_path("M60 100 Q110 84 176 92 L182 130 Q176 154 150 158 Q112 172 74 160 Q58 134 60 100 Z", "#e2e8f0", 1.8, "#5b3a4a"))
    p.append(_path("M176 110 Q206 120 206 170 Q208 270 236 326 H90 Q116 270 112 166 Z", "#94a3b8", 1.5, "#7c5563"))
    p.append(_path("M196 124 L122 318", "#ef4444", 13) + _path("M110 178 Q150 210 214 296", "#f59e0b", 5) + _path("M170 160 Q164 240 160 324", "#3b82f6", 6) + _path("M190 150 Q206 230 198 322", "#60a5fa", 4) + _path("M186 150 Q214 200 224 270", "#fde047", 2.5))
    p.append(_oval(128, 160, 18, 9, "#fdba74", "#7c2d12") + _oval(186, 116, 9, 14, "#fdba74", "#7c2d12") + _dots([(152, 186), (176, 200), (170, 236), (186, 262), (146, 280)], 5, "#4ade80"))
    for i, (s, c) in enumerate([("Sternocleidomastoid", "#ef4444"), ("Omohyoid", "#f59e0b"), ("Internal jugular vein", "#3b82f6"), ("External jugular vein", "#60a5fa"), ("Accessory nerve", "#fde047"), ("Submandibular, lower parotid", "#fdba74"), ("Cervical lymph nodes", "#4ade80")]):
        p.append(f'<rect x="250" y="{92 + i * 34}" width="14" height="14" rx="3" fill="{c}"/>' + _t(272, 104 + i * 34, s, "#e2e8f0", 11.5, "start"))
    p.append(_panel(456, 50, 420, 300, "PHOTODYNAMIC THERAPY"))
    for i, (h, s, c) in enumerate([("1. Inject", "Porphyrin 2 mg/kg in the blood", "#a78bfa"), ("2. Wait 48 hours", "It stays longer in tumor cells", "#f59e0b"), ("3. Laser", "628-635 nm on the tumor", "#ef4444"), ("4. Singlet oxygen", "Kills cells, damages vessels", "#10b981")]):
        y = 88 + i * 54
        p.append(f'<rect x="474" y="{y}" width="384" height="44" rx="7" fill="#0b1329" stroke="{c}" stroke-width="1.6"/>' + _t(490, y + 27, h, c, 12, "start", "700") + _t(640, y + 27, s, "#e2e8f0", 11, "start"))
    p.append(_wrap(666, 318, ["Works only to 0.5-1 cm depth", ("Cannot treat metastasis", _RED)], 56, 11, 17))
    for i, (s, c) in enumerate([("EN BLOC: tumor with margins", "#3b82f6"), ("COMMANDO: tumor, bone, neck", "#ef4444"), ("PALLIATIVE: debulking", "#94a3b8")]):
        p.append(_box(24 + i * 290, 366, 272, 36, s, c, 11))
    for i, (s, c) in enumerate([("p53 gene addition", "#10b981"), ("Antisense RNA: myc, ras", "#a78bfa"), ("Suicide gene: HSV-TK", "#f472b6"), ("Vaccines: treat or prevent", "#14b8a6")]):
        p.append(_box(24 + i * 218, 414, 198, 34, s, c, 11))
    p.append(_t(450, 476, "Clear the tumor at the first operation: scarring hides what is left behind (TOM p375)", _RED, 11.5))
    p.append('</svg>')
    return "".join(p)


REGISTRY.update({
    "om_m13_characteristics_classification": _svg_m13_class,
    "om_m13_etiology_risk_factors": _svg_m13_etiology,
    "om_m13_oscc_clinical": _svg_m13_clinical,
    "om_m13_oscc_radiology_management": _svg_m13_radiology,
    "om_m13_early_detection_aids": _svg_m13_detection,
    "om_m13_odontogenic_central_carcinomas": _svg_m13_central,
    "om_m13_metastatic_carcinoma": _svg_m13_metastatic,
    "om_m13_basal_cell_carcinoma": _svg_m13_bcc,
    "om_m13_malignant_melanoma": _svg_m13_melanoma,
    "om_m13_verrucous_spindle_carcinoma": _svg_m13_verrucous,
    "om_m13_adenoid_transitional_nasopharyngeal": _svg_m13_naso,
    "om_m13_fibrosarcoma_soft_tissue": _svg_m13_fibro,
    "om_m13_chondrosarcoma": _svg_m13_chondro,
    "om_m13_osteosarcoma": _svg_m13_osteo,
    "om_m13_ewings_sarcoma": _svg_m13_ewing,
    "om_m13_vascular_neural_malignancies": _svg_m13_vascular,
    "om_m13_muscle_alveolar_sarcomas": _svg_m13_muscle,
    "om_m13_hodgkins_lymphoma": _svg_m13_hodgkin,
    "om_m13_non_hodgkins_mycosis": _svg_m13_nhl,
    "om_m13_burkitts_lymphoma": _svg_m13_burkitt,
    "om_m13_leukemia_acute": _svg_m13_leuk_acute,
    "om_m13_chronic_leukemia_dental": _svg_m13_leuk_chronic,
    "om_m13_multiple_myeloma_plasmacytoma": _svg_m13_myeloma,
    "om_m13_radiotherapy_equipment": _svg_m13_beams,
    "om_m13_radiotherapy_planning": _svg_m13_planning,
    "om_m13_surgery_new_therapies": _svg_m13_surgery,
})

LAYMAN_ANALOGIES.update({
    "om_m13_characteristics_classification": {"title": "The Polite Guest and the Burglar", "analogy": "A benign tumor is a guest who asks the walls to move over. A malignant tumor is a burglar who breaks them, leaves the furniture (teeth) hanging in the air and sends friends to other houses."},
    "om_m13_etiology_risk_factors": {"title": "Fire, Fuel and an Open Door", "analogy": "Tobacco is the fire. Alcohol opens the door by making the mucosa leaky. A poor diet leaves nobody at home to put the fire out."},
    "om_m13_oscc_clinical": {"title": "A Crater with a Raised Rim", "analogy": "A harmless ulcer is a puddle with flat edges. A carcinoma is a crater: the rim is rolled up because tumor is pushing underneath, and the ground around it is hard."},
    "om_m13_oscc_radiology_management": {"title": "Waves on a Cliff", "analogy": "Gentle waves wear a smooth hollow in a cliff: that is erosion. A storm cuts bays and leaves jagged headlands: that is invasion. The houses on top (teeth) end up floating."},
    "om_m13_early_detection_aids": {"title": "Metal Detector, Not a Judge", "analogy": "Dyes, lights and brushes are metal detectors at the gate. They beep and tell you where to look. Only the biopsy opens the bag and says what is inside."},
    "om_m13_odontogenic_central_carcinomas": {"title": "Fire Inside the Wall", "analogy": "The paint on the wall (mucosa) looks perfect because the fire began inside the wall. The first clue is smoke from a hole that will not close: the socket that does not heal."},
    "om_m13_metastatic_carcinoma": {"title": "Seeds on Rich Soil", "analogy": "Seeds blown from a distant garden settle where the soil is rich and the stream runs slowly. In the jaws that is the marrow of the posterior mandible."},
    "om_m13_basal_cell_carcinoma": {"title": "A Slow Rodent", "analogy": "Like a rat gnawing at a floorboard, it rarely travels far, but it destroys everything where it sits. The scab hides the hole and it spreads under the edge."},
    "om_m13_malignant_melanoma": {"title": "Oil on Water, then a Drill", "analogy": "First it spreads flat like oil on water (radial phase). Then it turns into a drill going down (vertical phase). How deep the drill has gone sets the grade."},
    "om_m13_verrucous_spindle_carcinoma": {"title": "A Bulldozer, Not a Needle", "analogy": "Verrucous carcinoma pushes a broad front like a bulldozer. Ordinary carcinoma sends out needles. The bulldozer is slow, local and easier to stop."},
    "om_m13_adenoid_transitional_nasopharyngeal": {"title": "The Thief in the Attic", "analogy": "The thief hides in a small attic at the back of the nose. You meet the accomplice first: a hard lump in the neck, and an ear that is blocked."},
    "om_m13_fibrosarcoma_soft_tissue": {"title": "Damp Along the Beam", "analogy": "Damp creeps along inside a wooden beam further than the stain shows. Fibrosarcoma runs along the marrow in the same way."},
    "om_m13_chondrosarcoma": {"title": "Snow in the Bone", "analogy": "The cartilage lobules collect flecks of calcium like falling snow. The snowfall is slow, so the lesion can pass for something harmless."},
    "om_m13_osteosarcoma": {"title": "A Builder Gone Wrong", "analogy": "This tumor builds bone, but in the wrong places: spikes like sun rays, triangles at the corners, and a wide gap round the tooth before anything else is seen."},
    "om_m13_ewings_sarcoma": {"title": "A Wolf in a Fever Coat", "analogy": "It arrives dressed as an infection, with fever, white cells and a warm swelling. Look for the pus and the dead bone. If there is none, take a biopsy."},
    "om_m13_vascular_neural_malignancies": {"title": "Leaky Pipes and Frayed Wires", "analogy": "Vascular tumors are badly built pipes that leak at a touch. Neural tumors are swollen wires that stretch the conduit they run in, the mandibular canal."},
    "om_m13_muscle_alveolar_sarcomas": {"title": "Grapes from a Ceiling", "analogy": "In the alveolar type the cells line small rooms and some drop off into the space, like grapes falling from a ceiling vine."},
    "om_m13_hodgkins_lymphoma": {"title": "The Owl in the Node", "analogy": "One cell with two mirror nuclei stares back like an owl. Find the owl and you have Hodgkin's lymphoma. Then ask how many trees it has visited, on which side of the river (diaphragm)."},
    "om_m13_non_hodgkins_mycosis": {"title": "Already in Every Town", "analogy": "Hodgkin's lymphoma starts in one town. Non-Hodgkin's has usually reached many towns, and the marrow, by the time anyone notices."},
    "om_m13_burkitts_lymphoma": {"title": "A Balloon That Doubles Daily", "analogy": "Few tumors grow as fast: it doubles in less than a day. The same speed makes it melt when chemotherapy reaches it, and the teeth go back to their places."},
    "om_m13_leukemia_acute": {"title": "A Factory Full of Trainees", "analogy": "The marrow fills with trainees (blasts) who never learn the job and block the benches. So no red cells, no working white cells and no platelets leave the factory."},
    "om_m13_chronic_leukemia_dental": {"title": "Too Many Staff, Little Work", "analogy": "In chronic leukemia the workers look grown up but do little. The trouble builds quietly and is often found by chance on a routine count."},
    "om_m13_multiple_myeloma_plasmacytoma": {"title": "Holes from a Paper Punch", "analogy": "Plasma cells punch neat round holes in the bones, then flood the blood with one useless protein that finally chokes the kidneys."},
    "om_m13_radiotherapy_equipment": {"title": "Torch, Spear and Depth Charge", "analogy": "Orthovoltage is a torch: brightest at the skin. A photon beam is a spear that goes right through. A proton is a depth charge that goes off at a set depth."},
    "om_m13_radiotherapy_planning": {"title": "Rest Between Punches", "analogy": "Healthy tissue gets up again if it is given 5 to 6 hours between blows. Tumor is hit again before it recovers. That is the reason for fractions."},
    "om_m13_surgery_new_therapies": {"title": "Lift the Whole Root", "analogy": "Pull a weed with a ball of clean soil round it in one piece. If you break it, scar hides the pieces, and the second dig seldom gets them all."},
})

FLASHCARDS.update({
    "om_m13_characteristics_classification": [{"q": "Origin of the word cancer?", "a": "Latin for crab (TOM p334)."}, {"q": "Cortex in malignancy?", "a": "Destroyed, not expanded (TOM p335)."}, {"q": "Three routes of spread?", "a": "Direct, lymphatic, blood (TOM p335)."}, {"q": "Why do teeth float?", "a": "Rapid loss of alveolar bone (DMR p616)."}, {"q": "Normal film excludes malignancy?", "a": "No (DMR p615)."}],
    "om_m13_etiology_risk_factors": [{"q": "Major factor?", "a": "Tobacco (TOM p335)."}, {"q": "Action of alcohol?", "a": "Dehydrates, raises permeability (TOM p335)."}, {"q": "Khaini?", "a": "Tobacco and lime (TOM p335)."}, {"q": "Three viruses?", "a": "Herpes simplex type I, HPV, HIV (TOM p336)."}, {"q": "Five S?", "a": "Smoking, spices, spirit, sepsis, syphilis (TOM p342)."}],
    "om_m13_oscc_clinical": [{"q": "Synonyms?", "a": "Epidermoid carcinoma, epithelioma (TOM p336)."}, {"q": "Commonest sites?", "a": "Posterior and lateral tongue, lower lip (TOM p336)."}, {"q": "Edge of the ulcer?", "a": "Raised and everted (TOM p336)."}, {"q": "Field cancerization?", "a": "Multiple mucosal cancers (TOM p337)."}, {"q": "Reverse smoking?", "a": "Carcinoma of the palate (TOM p339)."}],
    "om_m13_oscc_radiology_management": [{"q": "Smooth saucer defect?", "a": "Erosion (TOM p340)."}, {"q": "Bays and promontories?", "a": "Invasion (TOM p340)."}, {"q": "Periosteal reaction?", "a": "Not produced (TOM p341)."}, {"q": "Puffed cheek CT?", "a": "1 mm sections within 10 seconds (DMR p617)."}, {"q": "Bone invaded in?", "a": "More than 50 percent (DMR p623)."}],
    "om_m13_early_detection_aids": [{"q": "Toluidine blue binds?", "a": "Cells with increased DNA (DMR p626)."}, {"q": "Repeat test?", "a": "10 to 14 days (DMR p626)."}, {"q": "Lugol's: malignant tissue?", "a": "Unstained; little glycogen (DMR p626)."}, {"q": "Vizilite rinse?", "a": "1 percent acetic acid (DMR p628)."}, {"q": "Class III smear?", "a": "Biopsy recommended (DMR p628)."}],
    "om_m13_odontogenic_central_carcinomas": [{"q": "Malignant ameloblastoma diagnosed by?", "a": "Metastasis (DMR p620)."}, {"q": "PIOC arises in?", "a": "Tooth bearing parts only (DMR p621)."}, {"q": "Mucosa in PIOC?", "a": "Normal (DMR p621)."}, {"q": "Clear cell carcinoma?", "a": "Women over 60 (DMR p622)."}, {"q": "Central mucoepidermoid site?", "a": "Premolar-molar, above the canal (DMR p649)."}],
    "om_m13_metastatic_carcinoma": [{"q": "Six primaries?", "a": "Breast, lung, kidney, thyroid, prostate, colon (TOM p342)."}, {"q": "Numb chin syndrome?", "a": "Inferior alveolar nerve involved (TOM p342)."}, {"q": "Salt?", "a": "Sclerosis around tumor nests (TOM p343)."}, {"q": "Reach the jaws?", "a": "Less than 1 percent (DMR p631)."}, {"q": "Socket curettings?", "a": "Send all for histology (DMR p631)."}],
    "om_m13_basal_cell_carcinoma": [{"q": "Other name?", "a": "Rodent ulcer (TOM p344)."}, {"q": "Main cause?", "a": "Ultraviolet radiation (TOM p343)."}, {"q": "Site?", "a": "Middle third of the face (TOM p343)."}, {"q": "Lip?", "a": "Upper more than lower (TOM p343)."}, {"q": "Surgery for the sclerosing type?", "a": "Mohs micrographic surgery (TOM p344)."}],
    "om_m13_malignant_melanoma": [{"q": "Four types?", "a": "Superficial spreading, nodular, lentigo maligna, acral lentiginous (TOM p345)."}, {"q": "Commonest in the mouth?", "a": "Acral lentiginous (TOM p345)."}, {"q": "Oral sites?", "a": "Palate, maxillary gingiva (TOM p346)."}, {"q": "Grade II?", "a": "Papillary dermis (TOM p346)."}, {"q": "Grade V?", "a": "Subcutaneous fat (TOM p347)."}],
    "om_m13_verrucous_spindle_carcinoma": [{"q": "Described by?", "a": "Ackerman, 1948 (TOM p347)."}, {"q": "Margin?", "a": "Pushing (TOM p348)."}, {"q": "Nodes?", "a": "Inflammatory (TOM p348)."}, {"q": "Hyperplasia folds?", "a": "Above the mucosa (TOM p348)."}, {"q": "Lane tumor?", "a": "Spindle cell carcinoma (TOM p348)."}],
    "om_m13_adenoid_transitional_nasopharyngeal": [{"q": "Adenoacanthoma site?", "a": "Lower lip vermilion (TOM p349)."}, {"q": "Transitional cell mean age?", "a": "44 years (TOM p344)."}, {"q": "Nasopharyngeal virus?", "a": "Epstein-Barr (TOM p349)."}, {"q": "First sign?", "a": "Cervical node (TOM p349)."}, {"q": "Multiple primaries?", "a": "About 10 percent (TOM p349)."}],
    "om_m13_fibrosarcoma_soft_tissue": [{"q": "Fibrosarcoma shape?", "a": "Elongated through marrow (DMR p633)."}, {"q": "Storiform?", "a": "Pinwheel fascicles (TOM p351)."}, {"q": "Synovial sarcoma age?", "a": "Mean 19 years (TOM p351)."}, {"q": "Biphasic pattern?", "a": "Synovial sarcoma (TOM p351)."}, {"q": "Liposarcoma site?", "a": "Cheek, then tongue (TOM p352)."}],
    "om_m13_chondrosarcoma": [{"q": "Flocculent?", "a": "Snow-like opacities (TOM p352)."}, {"q": "Ligament space?", "a": "Band-like widening (TOM p353)."}, {"q": "Spread?", "a": "Blood, to the lung (TOM p352)."}, {"q": "Mesenchymal age?", "a": "10 to 30 years (TOM p353)."}, {"q": "Treatment?", "a": "Complete resection (TOM p353)."}],
    "om_m13_osteosarcoma": [{"q": "Earliest sign?", "a": "Symmetrical ligament widening (TOM p354)."}, {"q": "Share in the jaws?", "a": "7 percent (TOM p354)."}, {"q": "Mean jaw age?", "a": "33 years (TOM p354)."}, {"q": "Codman's triangle?", "a": "Ossified lifted periosteum at the edge (TOM p355)."}, {"q": "Enzyme?", "a": "Alkaline phosphatase raised (TOM p356)."}],
    "om_m13_ewings_sarcoma": [{"q": "Year and name?", "a": "James Ewing, 1921 (TOM p356)."}, {"q": "Age?", "a": "5 to 25 years (TOM p356)."}, {"q": "Jaw share?", "a": "10 to 15 percent (TOM p356)."}, {"q": "Margin?", "a": "Never corticated (TOM p356)."}, {"q": "Osteomyelitis differs by?", "a": "Sequestra (TOM p357)."}],
    "om_m13_vascular_neural_malignancies": [{"q": "Angiosarcoma share?", "a": "2 percent of soft tissue sarcomas (TOM p357)."}, {"q": "Neuroblastoma age?", "a": "Under 5 (TOM p358)."}, {"q": "Neuroblastoma film?", "a": "Sunburst, spoke wheel (TOM p358)."}, {"q": "Neurofibrosarcoma link?", "a": "Neurofibromatosis (TOM p358)."}, {"q": "Canal?", "a": "Dilated (DMR p640)."}],
    "om_m13_muscle_alveolar_sarcomas": [{"q": "Commonest child sarcoma?", "a": "Rhabdomyosarcoma (TOM p359)."}, {"q": "Four types?", "a": "Pleomorphic, alveolar, embryonal, botryoid (TOM p359)."}, {"q": "Dropping off?", "a": "Alveolar type (TOM p359)."}, {"q": "Oral sites?", "a": "Tonsils, soft palate (TOM p359)."}, {"q": "Leiomyosarcoma spread?", "a": "Blood (TOM p358)."}],
    "om_m13_hodgkins_lymphoma": [{"q": "Cell?", "a": "Reed-Sternberg (TOM p361)."}, {"q": "Fever?", "a": "Pel-Ebstein (TOM p360)."}, {"q": "Stage II?", "a": "Same side of the diaphragm (TOM p360)."}, {"q": "Best prognosis?", "a": "Lymphocyte predominance (TOM p359)."}, {"q": "ABVD?", "a": "Adriamycin, bleomycin, vinblastine, dacarbazine (TOM p361)."}],
    "om_m13_non_hodgkins_mycosis": [{"q": "Cell?", "a": "B-lymphocyte (TOM p361)."}, {"q": "Palate?", "a": "Bluish painless mass (TOM p361)."}, {"q": "Occlusal tooth shift?", "a": "Lymphoma, leukemia, histiocytosis (DMR p643)."}, {"q": "Mycosis stages?", "a": "Eczematous, plaque, tumor (TOM p362-363)."}, {"q": "Lymphoma of bone survival?", "a": "50-60 percent at 5 years (TOM p362)."}],
    "om_m13_burkitts_lymphoma": [{"q": "Peak age?", "a": "6 to 9 years (TOM p363)."}, {"q": "Doubling time?", "a": "Under 24 hours (TOM p363)."}, {"q": "African form?", "a": "Jaw in 75 percent (TOM p363)."}, {"q": "Histology?", "a": "Starry sky (TOM p364)."}, {"q": "Untreated?", "a": "Death within 6 months (TOM p363)."}],
    "om_m13_leukemia_acute": [{"q": "Synonym?", "a": "Leucosis (TOM p364)."}, {"q": "Auer rods?", "a": "M2 and M3 (TOM p364)."}, {"q": "Chloroma color?", "a": "Green, myeloperoxidase (TOM p365)."}, {"q": "Toothache?", "a": "Pulp infiltration (TOM p365)."}, {"q": "Phases?", "a": "Induction, consolidation, maintenance (TOM p365-366)."}],
    "om_m13_chronic_leukemia_dental": [{"q": "Myeloid marker?", "a": "Philadelphia chromosome (TOM p366)."}, {"q": "Busulfan?", "a": "4 mg daily (TOM p367)."}, {"q": "Lymphatic cell?", "a": "Non-functional B lymphocyte (TOM p367)."}, {"q": "Stage C?", "a": "Anemia or thrombocytopenia (TOM p367)."}, {"q": "Before dental work?", "a": "Platelets and intravenous antibiotics (TOM p368)."}],
    "om_m13_multiple_myeloma_plasmacytoma": [{"q": "Cell?", "a": "Plasma cell (TOM p368)."}, {"q": "Bence Jones?", "a": "Light chains in urine (TOM p368)."}, {"q": "Skull film?", "a": "Punched-out lesions (TOM p369)."}, {"q": "Death from?", "a": "Renal failure (TOM p368)."}, {"q": "Plasmacytoma dose?", "a": "4000 cGy (TOM p370)."}],
    "om_m13_radiotherapy_equipment": [{"q": "Cobalt half life?", "a": "5.27 years (TOM p371)."}, {"q": "Bragg's peak?", "a": "Protons, end of range (TOM p371)."}, {"q": "Megavoltage effect?", "a": "Compton (TOM p371)."}, {"q": "Electron energy?", "a": "4-20 MeV (TOM p372)."}, {"q": "Iodine-131 half life?", "a": "8 days (TOM p373)."}],
    "om_m13_radiotherapy_planning": [{"q": "Immobilization?", "a": "Transparent plastic shell (TOM p372)."}, {"q": "Isodose variation?", "a": "Less than 5 percent (TOM p373)."}, {"q": "Oxygen enhancement ratio?", "a": "2.5 to 3.5 (TOM p374)."}, {"q": "Gap between fractions?", "a": "5-6 hours (TOM p374)."}, {"q": "Mucositis starts?", "a": "Second week (TOM p375)."}],
    "om_m13_surgery_new_therapies": [{"q": "Commando?", "a": "Primary, bone and radical neck dissection (TOM p375)."}, {"q": "Porphyrin dose?", "a": "2 mg/kg (TOM p376)."}, {"q": "Laser?", "a": "628-635 nm (TOM p376)."}, {"q": "IMRT also called?", "a": "Tomotherapy (TOM p376)."}, {"q": "Suicide gene?", "a": "HSV thymidine kinase (TOM p376)."}],
})


# ---------------------------------------------------------------- TOM Chapter 15 (orofacial pain)

def _face(cx, cy, s=1.0, fill="#5b6b86"):
    """Front view of a face, about 130 units tall at s=1."""
    r = _oval(cx, cy, 46 * s, 62 * s, fill, "#cbd5e1", 1.5)
    r += _oval(cx - 47 * s, cy, 6 * s, 12 * s, fill, "#cbd5e1", 1.2) + _oval(cx + 47 * s, cy, 6 * s, 12 * s, fill, "#cbd5e1", 1.2)
    for k in (-1, 1):
        r += _oval(cx + k * 18 * s, cy - 14 * s, 8 * s, 4.5 * s, "#f8fafc", "#1e293b", 1) + _oval(cx + k * 18 * s, cy - 14 * s, 2.5 * s, 2.5 * s, "#1e293b", "none", 0)
    r += _path(f"M{cx - 2 * s} {cy - 10 * s} L{cx - 8 * s} {cy + 12 * s} Q{cx} {cy + 17 * s} {cx + 8 * s} {cy + 12 * s}", "#1e293b", 1.4)
    return r + _path(f"M{cx - 17 * s} {cy + 32 * s} Q{cx} {cy + 26 * s} {cx + 17 * s} {cy + 32 * s} Q{cx} {cy + 42 * s} {cx - 17 * s} {cy + 32 * s} Z", "#1e293b", 1, "#c08497")


def _prof(cx, cy, s=1.0, fill="#5b6b86"):
    """Left-facing profile, about 126 units tall at s=1, with the ear."""
    pts = [("M", 38, 64), ("L", 36, 40), ("Q", 60, 10, 52, -24), ("Q", 42, -62, 0, -62), ("Q", -38, -60, -42, -24), ("L", -44, -12), ("L", -57, 8), ("L", -45, 12),
           ("L", -49, 20), ("L", -43, 25), ("L", -47, 32), ("Q", -44, 50, -26, 48), ("L", -8, 46), ("L", -4, 64)]
    d = " ".join(q[0] + " ".join(f"{(cx if i % 2 == 0 else cy) + v * s:.0f}" for i, v in enumerate(q[1:])) for q in pts)
    r = _path(d + " Z", "#cbd5e1", 1.5, fill) + _oval(cx + 14 * s, cy + 2 * s, 7 * s, 12 * s, "#7487a5", "#cbd5e1", 1.2)
    return r + _oval(cx - 32 * s, cy - 12 * s, 6 * s, 3.5 * s, "#f8fafc", "#1e293b", 1)


def _glow(cx, cy, rx, ry, col="#ef4444", op=0.6):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{col}" opacity="{op}"/>'


def _svg_m15_types():
    p = _open14(452, "PAIN: THREE FACTORS OF DIAGNOSIS AND FIVE WAYS TO DESCRIBE IT (TOM p409)")
    p.append(_path("M450 62 L290 150 H610 Z", "#3b82f6", 2, "#101a33") + _t(450, 128, "DIAGNOSIS OF PAIN", "#bfdbfe", 12, weight="700"))
    p.append(_box(370, 46, 160, 28, "HISTORY", "#10b981", 11) + _box(200, 142, 180, 28, "CLINICAL EXAMINATION", "#f59e0b", 11) + _box(520, 142, 180, 28, "KNOWLEDGE", "#a78bfa", 11))
    data = [("INTENSITY", ["Mild: simple analgesic", "Moderate: narcotic", "Severe: remove cause or interrupt pathway"]),
            ("TIME", ["Intermittent, continuous", "Protracted: several days", "Recurrent, periodic", "Intractable: no response"]),
            ("QUALITY", ["Bright or dull", "Steady or paroxysmal", "Pricking, stinging, burning", "Throbbing, aching, itching"]),
            ("ONSET", ["Spontaneous", "Induced", "Triggered: response out of proportion"]),
            ("LOCALIZATION", ["Localized or diffuse", "Radiating, spreading", "Lancinating", "Enlarging, migrating"])]
    for i, (h, ls) in enumerate(data):
        x = 24 + i * 172
        p.append(_panel(x, 190, 164, 176, h) + _wrap(x + 82, 236, ls, 26, 10, 15, 8))
    p.append(_box(24, 380, 420, 32, "SUBJECTIVE: the patient's own description", "#3b82f6", 11) + _box(456, 380, 420, 32, "OBJECTIVE: vital signs, skin color, pupil size, muscle effects", "#3b82f6", 11))
    p.append(_t(450, 436, "The higher the intensity, the shorter the time it can be tolerated", _YEL, 11) + '</svg>')
    return "".join(p)


def _svg_m15_neuro():
    def nerve(cx, cy):
        s = _oval(cx, cy, 62, 58, "#1e3a5f", "#e2e8f0", 4)
        for a, b in ((-26, -18), (24, -20), (0, 24)):
            s += _oval(cx + a, cy + b, 21, 19, "#0b1329", "#fbbf24", 2.5) + _dots([(cx + a + i * 9 - 9, cy + b + j * 9 - 5) for i in range(3) for j in range(2)], 3, "#93c5fd")
        return s

    def mem(inside, na, k, col):
        def draw(cx, cy):
            s = f'<rect x="{cx - 86}" y="{cy - 8}" width="172" height="16" fill="{col}" stroke="#e2e8f0"/>'
            sg = ("+", "-") if inside == "neg" else ("-", "+")
            for i in range(6):
                s += _t(cx - 70 + i * 28, cy - 16, sg[0], "#fca5a5", 13, weight="700") + _t(cx - 70 + i * 28, cy + 24, sg[1], "#93c5fd", 13, weight="700")
            s += _t(cx, cy - 44, "OUTSIDE", "#94a3b8", 9) + _t(cx, cy + 54, "INSIDE", "#94a3b8", 9)
            if na:
                s += _path(f"M{cx - 34} {cy - 40} V{cy + 34} M{cx - 40} {cy + 26} L{cx - 34} {cy + 36} L{cx - 28} {cy + 26}", "#ef4444", 2.5) + _t(cx - 52, cy - 32, "Na+", "#fca5a5", 11, weight="700")
            if k:
                s += _path(f"M{cx + 34} {cy + 40} V{cy - 34} M{cx + 28} {cy - 26} L{cx + 34} {cy - 36} L{cx + 40} {cy - 26}", "#10b981", 2.5) + _t(cx + 52, cy + 42, "K+", "#bbf7d0", 11, weight="700")
            return s
        return draw

    return _m12("NERVE STRUCTURE AND CONDUCTION OF AN IMPULSE (TOM p410-412)",
                [("NERVE SECTION", nerve, ["White: epineurium. Yellow: perineurium", ("Between fibers: endoneurium", _YEL)]),
                 ("1. REST", mem("neg", False, False, "#475569"), ["Polarized: inside negative", "Not permeable to sodium"]),
                 ("2. DEPOLARIZATION", mem("pos", True, False, "#991b1b"), ["Acetylcholine; sodium enters", "Potential abolished"]),
                 ("3. REPOLARIZATION", mem("neg", False, True, "#166534"), ["Potassium leaves", "Potential restored"])],
                [("Sodium pump: active", "#ef4444"), ("Impulse: passive ion movement", "#10b981"), ("Nodes of Ranvier: every 1 mm", "#f59e0b"), ("First synapse: substantia gelatinosa", "#a78bfa")],
                [("Merkel: oral touch. Meissner: skin touch. Ruffini: warmth and pressure. Krause: cold. Free endings: pain", _WHT)])


def _svg_m15_gate():
    p = _open14(440, "GATE CONTROL THEORY OF PAIN (TOM p412-413)")
    p.append(f'<rect x="250" y="120" width="330" height="190" rx="14" fill="{_PANEL}" stroke="#3b82f6" stroke-width="2" stroke-dasharray="6,4"/>' + _t(415, 296, "DORSAL HORN OF THE SPINAL CORD", "#93c5fd", 11, weight="700"))
    p.append(_oval(340, 215, 58, 34, "#1e3a5f", "#fbbf24", 2.5) + _t(340, 211, "SUBSTANTIA", _YEL, 10, weight="700") + _t(340, 225, "GELATINOSA (gate)", _YEL, 10, weight="700"))
    p.append(_oval(516, 215, 40, 34, "#4c1d95", "#c4b5fd", 2.5) + _t(516, 219, "T-CELL", "#ede9fe", 12, weight="700"))
    p.append(_path("M398 215 H470 M462 208 L474 215 L462 222", "#fbbf24", 2.5))
    p.append(_path("M150 170 H240 Q290 170 306 188", "#10b981", 7) + _path("M150 262 H240 Q290 262 306 242", "#ef4444", 2.5))
    p.append(_box(24, 150, 130, 42, "LARGE FIBERS", "#10b981", 11) + _box(24, 242, 130, 42, "SMALL FIBERS", "#ef4444", 11))
    p.append(_t(206, 156, "close the gate", _GRN, 10.5) + _t(206, 284, "open the gate", _RED, 10.5))
    p.append(_box(300, 56, 230, 36, "BRAIN: descending control", "#a78bfa", 11) + _path("M390 92 V176 M384 168 L390 180 L396 168", "#a78bfa", 2.5))
    p.append(_path("M556 215 H640 M630 208 L644 215 L630 222", "#c4b5fd", 3) + _box(646, 180, 230, 70, "PAIN PERCEPTION AND RESPONSE", "#ef4444", 11))
    p.append(_t(761, 272, "only when T-cell output reaches", "#cbd5e1", 10.5) + _t(761, 288, "a critical level", "#cbd5e1", 10.5))
    _strip(p, 330, [("Descartes 1644: specificity", "#64748b"), ("Goldscheiders: pattern", "#64748b"), ("Livingstone: central summation", "#64748b"), ("Noordenbos: sensory interaction", "#64748b")])
    p.append(_t(450, 392, "Measurement: numeric 1-10; visual analogue line 10 cm; McGill 20 groups, 78 words; multiaxial 61 items", _WHT, 11) + _t(450, 416, "Rubbing works because large fibers close the gate", _YEL, 11) + '</svg>')
    return "".join(p)


def _svg_m15_class():
    p = _open14(500, "CLASSIFICATION OF OROFACIAL PAIN (TOM p414-415)")
    p.append(_box(330, 48, 240, 32, "OROFACIAL PAIN", "#e2e8f0", 12) + _line(450, 80, 450, 98) + _line(160, 98, 790, 98))
    for x in (160, 480, 790):
        p.append(_line(x, 98, x, 112))
    p.append(_box(40, 112, 240, 32, "NEUROPATHIC (V, VII, IX, X)", "#ef4444", 11) + _box(340, 112, 280, 32, "NON-NEUROPATHIC", "#3b82f6", 11) + _box(704, 112, 172, 32, "UNKNOWN NATURE", "#94a3b8", 11))
    for x, h, ls, c in [(24, "PAROXYSMAL", ["Trigeminal", "Geniculate", "Glossopharyngeal"], "#ef4444"), (166, "NON-PAROXYSMAL", ["Trauma", "Viral", "Neoplasm"], "#ef4444"),
                        (308, "CENTRAL", ["Neuronal damage", "Phantom limb, causalgia", "Brain tumor", "Multiple sclerosis"], "#3b82f6")]:
        p.append(f'<rect x="{x}" y="164" width="134" height="126" rx="8" fill="{_PANEL}" stroke="{c}" stroke-width="1.5"/>' + _t(x + 67, 184, h, c, 10.5, weight="700") + _wrap(x + 67, 206, ls, 21, 10, 14, 5))
    p.append(f'<rect x="450" y="164" width="240" height="126" rx="8" fill="{_PANEL}" stroke="#3b82f6" stroke-width="1.5"/>' + _t(570, 184, "EXTRANEURAL", "#3b82f6", 10.5, weight="700") + _wrap(570, 206, ["Dental", "Alveolar and adjacent tissue", "Musculoskeletal", "Vascular", "Referred: ear, sinus, gland, heart"], 40, 10, 14, 2))
    p.append(f'<rect x="704" y="164" width="172" height="126" rx="8" fill="{_PANEL}" stroke="#94a3b8" stroke-width="1.5"/>' + _wrap(790, 206, ["Nerve affected only secondarily (caries, periodontal disease, mouth ulcers)"], 26, 10, 15))
    p.append(_panel(24, 306, 420, 134, "ACUTE PAIN") + _wrap(234, 350, ["Protective; sympathetic stimulation", "Shows the nature and site of the disturbance", ("Pulpitis, sinusitis, pericoronitis, quinsy", _YEL)], 60, 10.5, 16, 8))
    p.append(_panel(456, 306, 420, 134, "CHRONIC PAIN") + _wrap(666, 350, ["Over 6 months; nowadays over 3 months", "No biological function; not self limiting", ("Hyperalgesia, allodynia, depression, dysfunction", _YEL)], 60, 10.5, 16, 8))
    p.append(_t(450, 470, "Table 15.2: superficial (cutaneous, mucogingival), deep (dental, musculoskeletal, vascular, visceral), neurogenous, psychogenic", _WHT, 10.5) + '</svg>')
    return "".join(p)


def _svg_m15_dental():
    def pulp(cx, cy):
        s = _bone(cx - 70, cy, 140, 62) + _tooth(cx, cy, 48, s=2.2)
        return s + _path(f"M{cx} {cy - 14} V{cy + 40}", "#ef4444", 5) + _oval(cx + 13, cy - 38, 9, 9, "#3f2a14", "#1c1917") + _path(f"M{cx + 44} {cy - 58} L{cx + 24} {cy - 44}", "#38bdf8", 3) + _t(cx + 50, cy - 60, "heat, cold", "#7dd3fc", 9.5)

    def perio(cx, cy):
        s = _bone(cx - 70, cy, 140, 62) + _path(f"M{cx - 27} {cy + 2} L{cx - 11} {cy + 54} Q{cx} {cy + 62} {cx + 11} {cy + 54} L{cx + 27} {cy + 2}", "#ef4444", 5) + _tooth(cx, cy, 48, s=2.2)
        return s + _path(f"M{cx - 74} {cy - 26} H{cx - 38} M{cx - 46} {cy - 32} L{cx - 36} {cy - 26} L{cx - 46} {cy - 20} M{cx} {cy - 64} V{cy - 48}", "#fbbf24", 3) + _t(cx - 56, cy - 40, "press", _YEL, 9.5)

    def crack(cx, cy):
        s = _bone(cx - 70, cy, 140, 62) + _tooth(cx, cy, 48, s=2.2) + _path(f"M{cx + 4} {cy - 46} L{cx + 9} {cy - 28} L{cx + 3} {cy - 12} L{cx + 8} {cy + 4}", "#b91c1c", 2.5)
        return s + f'<rect x="{cx + 6}" y="{cy - 58}" width="44" height="9" rx="2" fill="#d6a77a"/>' + _t(cx + 50, cy - 38, "stick", "#fcd34d", 9.5)

    def aero(cx, cy):
        s = _bone(cx - 70, cy, 140, 62) + _tooth(cx, cy, 48, s=2.2) + _oval(cx, cy + 50, 14, 10, "#7f1d1d", "#ef4444", 1.5)
        return s + _path(f"M{cx - 60} {cy - 44} L{cx - 34} {cy - 56} L{cx - 30} {cy - 62} L{cx - 26} {cy - 57} L{cx - 14} {cy - 54} L{cx - 26} {cy - 51} L{cx - 36} {cy - 44} Z", "#e2e8f0", 1, "#94a3b8")

    return _m12("PAINS OF DENTAL ORIGIN (TOM p416-417)",
                [("PULPAL", pulp, ["Poorly located, worse at night", ("Late: heat worse, cold relieves", _YEL)]),
                 ("PERIODONTAL", perio, ["Exactly located", ("Lateral or axial pressure", _YEL)]),
                 ("CRACKED TOOTH", crack, ["Pain on starting or releasing the bite", ("Dye, light, stick on one cusp", _YEL)]),
                 ("AERODONTALGIA", aero, ["Altitude or deep sea diving", ("Subclinical pulpitis, poor obturation", _YEL)])],
                [("Superficial: bright, exact, proportional", "#10b981"), ("Deep: dull, diffuse, refers", "#ef4444"), ("Many opposing teeth: bruxism", "#f59e0b")],
                [("Non-dental toothache: nasal mucosa, temporalis, masseter, antrum, heart (TOM p417)", _WHT)], cap=76)


def _svg_m15_muscle():
    p = _open14(470, "ZONES OF PAIN REFERENCE FROM MYOFASCIAL TRIGGERS (TOM p418)")
    p.append(_panel(24, 50, 400, 330, "PROFILE") + _prof(230, 220, 2.1))
    z = [(214, 118, 34, 22, "#ef4444", "1"), (190, 290, 40, 24, "#38bdf8", "2"), (256, 288, 20, 14, "#f59e0b", "3"), (238, 222, 12, 12, "#a78bfa", "4"), (288, 214, 13, 20, "#10b981", "5"), (290, 112, 26, 20, "#f472b6", "6"), (290, 330, 20, 22, "#facc15", "7")]
    for x, y, a, b, c, n in z:
        p.append(_glow(x, y, a, b, c, 0.65) + _t(x, y + 5, n, "#0b1329", 13, weight="700"))
    rows = [("1 Temporalis", "Temple, orbit, maxillary teeth", "#ef4444"), ("2 Masseter", "Ear, TMJ, mandibular teeth", "#38bdf8"), ("3 Medial pterygoid", "Below the ear, behind the mandible", "#f59e0b"), ("4 Lateral pterygoid", "TMJ", "#a78bfa"),
            ("5 Sternomastoid", "Ear, pre-auricular area, whole face", "#10b981"), ("6 Splenius capitis", "Parietal region", "#f472b6"), ("7 Trapezius", "Neck, temple, frontal region", "#facc15")]
    for i, (m, r, c) in enumerate(rows):
        y = 50 + i * 48
        p.append(f'<rect x="440" y="{y}" width="436" height="40" rx="7" fill="{_PANEL}" stroke="{c}" stroke-width="1.5"/>' + _t(454, y + 25, m, c, 11.5, "start", "700") + _t(596, y + 25, r, "#e2e8f0", 11, "start"))
    _strip(p, 396, [("Splinting: painful on active movement only", "#3b82f6"), ("Spasm: contracted even at rest", "#ef4444"), ("Joint surfaces: painless, no receptors", "#10b981")])
    p.append(_t(450, 454, "TMJ pain arises from the disc attachments, retrodiscal pad and capsule", _WHT, 11) + '</svg>')
    return "".join(p)


def _svg_m15_migraine():
    def mig(cx, cy):
        return _face(cx, cy) + _glow(cx + 24, cy - 34, 26, 24) + _rays(cx + 24, cy - 34, 26, 38, 10, col="#fca5a5", sw=1.6)

    def clus(cx, cy):
        s = _face(cx, cy) + _glow(cx + 19, cy - 14, 20, 16) + _glow(cx + 22, cy + 14, 14, 14, "#f59e0b", 0.45)
        return s + _dots([(cx + 22, cy + 2), (cx + 25, cy + 12), (cx + 5, cy + 21)], 3, "#38bdf8")

    def vess(cx, cy):
        s = ""
        for i, (r, c, t) in enumerate([(9, "#93c5fd", "constriction"), (9, "#64748b", "ischemia"), (24, "#ef4444", "dilatation, pain")]):
            y = cy - 42 + i * 42
            s += _oval(cx - 46, y, 25, 25 if r > 10 else 13, "#7f1d1d" if r > 10 else "#1e3a5f", c, 2.5) + _t(cx - 14, y + 4, t, c, 10.5, "start")
        return s

    return _m12("MIGRAINE AND CLUSTER HEADACHE (TOM p418-419)",
                [("MIGRAINE", mig, ["Women 4:1; temporal, frontal, orbital", ("Throbbing, nausea, light and sound", _YEL)]),
                 ("VASCULAR SEQUENCE", vess, ["Trigeminovascular neurons are activated", ("Autosomal dominant tendency", _YEL)]),
                 ("CLUSTER HEADACHE", clus, ["Men; periorbital, 15 min to 3 hours", ("Tears, runny nose, miosis, same hour", _YEL)])],
                [("Prophylaxis: propranolol", "#3b82f6"), ("Sumatriptan 50-100 mg", "#a78bfa"), ("Ergotamine 2 mg sublingual", "#f59e0b"), ("Cluster: oxygen 9 L/min", "#10b981")],
                [("Aura: scintillation, scotoma, aphasia, numbness of one side of face and arm", _WHT)], art=140)


def _svg_m15_headaches():
    def art(cx, cy):
        s = _prof(cx, cy) + _path(f"M{cx + 6} {cy + 10} Q{cx - 4} {cy - 8} {cx + 6} {cy - 20} Q{cx + 14} {cy - 30} {cx + 2} {cy - 38} M{cx + 4} {cy - 18} Q{cx - 10} {cy - 24} {cx - 16} {cy - 36}", "#ef4444", 4.5)
        return s + _glow(cx - 30, cy - 12, 12, 9, "#fbbf24", 0.5) + _glow(cx - 20, cy + 34, 18, 9, "#f59e0b", 0.5)

    def tens(cx, cy):
        s = _face(cx, cy) + f'<rect x="{cx - 48}" y="{cy - 46}" width="96" height="15" rx="6" fill="#ef4444" opacity="0.7"/>'
        return s + _path(f"M{cx - 72} {cy - 38} H{cx - 54} M{cx - 60} {cy - 44} L{cx - 52} {cy - 38} L{cx - 60} {cy - 32} M{cx + 72} {cy - 38} H{cx + 54} M{cx + 60} {cy - 44} L{cx + 52} {cy - 38} L{cx + 60} {cy - 32}", "#fbbf24", 2.5)

    def cph(cx, cy):
        return _face(cx, cy) + _glow(cx + 24, cy - 20, 24, 20) + _dots([(cx + 22, cy + 2), (cx + 24, cy + 12)], 3, "#38bdf8")

    def caro(cx, cy):
        return _prof(cx, cy) + _path(f"M{cx + 14} {cy + 62} V{cy + 40} Q{cx + 12} {cy + 30} {cx + 2} {cy + 24} M{cx + 14} {cy + 42} Q{cx + 20} {cy + 32} {cx + 22} {cy + 22}", "#ef4444", 5) + _glow(cx + 14, cy + 40, 13, 11, "#fbbf24", 0.55)

    return _m12("TEMPORAL ARTERITIS, TENSION HEADACHE, PAROXYSMAL HEMICRANIA, CAROTIDYNIA (TOM p420-421)",
                [("TEMPORAL ARTERITIS", art, ["Over 50; tender swollen artery; jaw pain", ("Danger: blindness", _RED)]),
                 ("TENSION", tens, ["Commonest; bilateral, pressing", ("No nausea; activity harmless", _YEL)]),
                 ("PAROXYSMAL HEMICRANIA", cph, ["Female; short, frequent attacks", ("Indomethacin always works", _YEL)]),
                 ("CAROTIDYNIA", caro, ["Tender throbbing carotid", ("Worst at the bifurcation", _YEL)])],
                [("Corticosteroid", "#ef4444"), ("Aspirin, amitriptyline, relaxation", "#3b82f6"), ("Indomethacin 25-150 mg daily", "#10b981")],
                [("Arteritis: also tongue blanching or gangrene, and polymyalgia rheumatica of shoulders and hips", _WHT)], art=140, cap=76)


def _svg_m15_atypical():
    def tn(cx, cy):
        s = _face(cx, cy) + _glow(cx - 24, cy + 24, 17, 22)
        return s + _dots([(cx - 16, cy + 32), (cx - 9, cy + 12), (cx - 28, cy + 8)], 4, "#fbbf24") + _path(f"M{cx} {cy - 62} V{cy + 62}", "#e2e8f0", 1.2, dash="4,4")

    def afp(cx, cy):
        return _face(cx, cy) + _glow(cx - 8, cy + 22, 48, 28, "#a78bfa", 0.5) + _glow(cx + 40, cy - 22, 24, 26, "#a78bfa", 0.4) + _glow(cx + 6, cy + 62, 34, 14, "#a78bfa", 0.4)

    def psy(cx, cy):
        s = ""
        for i, (t, c) in enumerate([("INTENSIFICATION: commonest", "#f59e0b"), ("CONVERSION HYSTERIA", "#38bdf8"), ("DELUSIONAL: very rare", "#ef4444")]):
            s += _box(cx - 112, cy - 56 + i * 40, 224, 30, t, c, 10.5)
        return s

    return _m12("ATYPICAL FACIAL PAIN AND PSYCHOGENIC PAIN (TOM p421, p427)",
                [("TRIGEMINAL NEURALGIA", tn, ["Seconds; one division; trigger zones", ("Never crosses the midline", _YEL)]),
                 ("ATYPICAL FACIAL PAIN", afp, ["Constant, deep, vague; no anatomy", ("Women, sixth decade; hot spot on scan", _YEL)]),
                 ("PSYCHOGENIC PAIN", psy, ["Emotion opens the gate; many teeth hurt", ("Gate setting in the brainstem", _YEL)])],
                [("Diagnosis by exclusion", "#ef4444"), ("Amitriptyline, nortriptyline", "#3b82f6"), ("Care in coronary heart disease", "#f59e0b"), ("Psychotherapy, TENS, nerve block", "#10b981")],
                [("Rule out: sinus allergy, cracked tooth, referred headache, bone on nerve, myofascial pain, neuralgia, TMJ disorder, nerve trauma", _WHT)], art=140)


def _svg_m15_tn():
    p = _open14(500, "TRIGEMINAL NEURALGIA: DIVISIONS, TRIGGER ZONES AND TREATMENT (TOM p422-424)")
    p.append(_panel(24, 50, 380, 364, "FACE"))
    cx, cy = 214, 230
    p.append(_face(cx, cy, 2.1))
    p.append(_path(f"M{cx - 92} {cy - 44} Q{cx - 60} {cy - 128} {cx} {cy - 129} V{cy + 2} L{cx - 20} {cy - 14} Z", "#10b981", 1.5, "rgba(16,185,129,0.28)"))
    p.append(_path(f"M{cx - 92} {cy - 40} L{cx - 20} {cy - 10} L{cx} {cy + 6} V{cy + 66} L{cx - 40} {cy + 66} L{cx - 90} {cy + 14} Z", "#f59e0b", 1.5, "rgba(245,158,11,0.32)"))
    p.append(_path(f"M{cx - 92} {cy + 20} L{cx - 40} {cy + 70} H{cx} V{cy + 129} Q{cx - 72} {cy + 122} {cx - 92} {cy + 20} Z", "#ef4444", 1.5, "rgba(239,68,68,0.34)"))
    for x, y, t, c in [(62, 150, "V1", "#10b981"), (62, 232, "V2", "#f59e0b"), (62, 330, "V3", "#ef4444")]:
        p.append(_t(x, y, t, c, 14, weight="700"))
    for x, y in [(cx - 34, cy + 66), (cx - 16, cy + 26), (cx - 58, cy + 18), (cx - 38, cy - 46)]:
        p.append(f'<circle cx="{x}" cy="{y}" r="7" fill="#fef08a" stroke="#1e293b" stroke-width="1.5"/>')
    p.append(_t(214, 384, "Yellow dots: lip border, ala, cheek, eye", _YEL, 11) + _t(214, 402, "Right side, lower face, women, after 35", _WHT, 10.5))
    p.append(_t(648, 66, "TREATMENT LADDER", "#93c5fd", 12, weight="700"))
    steps = [("Carbamazepine 100 mg twice daily, never over 1200 mg a day", "#10b981"), ("Phenytoin 300-400 mg, baclofen 5 mg x 3, gabapentin, oxcarbazepine", "#10b981"), ("Alcohol block: V2 at foramen rotundum, V3 at foramen ovale", "#3b82f6"),
             ("Peripheral neurectomy: lingual, mental, buccal", "#3b82f6"), ("Radiofrequency 60 to 90 C, balloon compression of the ganglion", "#a78bfa"), ("Microvascular decompression by retromastoid craniotomy", "#ef4444"), ("Rhizotomy (20 percent recur), gamma knife, bulbar tractotomy", "#ef4444")]
    for i, (s, c) in enumerate(steps):
        y = 80 + i * 48
        p.append(_box(420, y, 456, 34, s, c, 11))
        if i < 6:
            p.append(_path(f"M648 {y + 34} V{y + 46} M643 {y + 41} L648 {y + 47} L653 {y + 41}", "#94a3b8", 1.8))
    _strip(p, 428, [("Seconds to a few minutes", "#f59e0b"), ("None during sleep", "#f59e0b"), ("No sensory loss", "#f59e0b"), ("Never crosses the midline", "#f59e0b")])
    p.append(_t(450, 486, "Cause: superior cerebellar artery on the sensory root, with demyelination (TOM p422)", _WHT, 11) + '</svg>')
    return "".join(p)


def _svg_m15_ninth():
    def v(cx, cy):
        return _prof(cx, cy) + _glow(cx - 34, cy + 22, 18, 22) + _dots([(cx - 45, cy + 22), (cx - 46, cy + 8)], 4, "#fef08a")

    def ix(cx, cy):
        return _prof(cx, cy) + _glow(cx - 4, cy + 34, 18, 14) + _glow(cx + 14, cy + 2, 10, 14, "#ef4444", 0.5) + _dots([(cx - 4, cy + 34)], 5, "#fef08a")

    def vii(cx, cy):
        return _prof(cx, cy) + _glow(cx + 14, cy + 2, 13, 17) + _glow(cx - 30, cy + 22, 14, 7, "#ef4444", 0.45) + _dots([(cx + 14, cy + 6)], 5, "#fef08a") + _dots([(cx + 9, cy - 6), (cx + 18, cy - 8), (cx + 19, cy + 1)], 2.5, "#7dd3fc")

    def occ(cx, cy):
        return _prof(cx, cy) + _glow(cx + 40, cy - 12, 17, 28) + _dots([(cx + 42, cy + 12)], 5, "#fef08a")

    return _m12("FOUR NEURALGIAS: SITE OF PAIN AND TRIGGER OR TENDER POINT (TOM p422-425)",
                [("TRIGEMINAL (V)", v, ["Face and jaws", ("Touch the lip or ala", _YEL)]),
                 ("GLOSSOPHARYNGEAL (IX)", ix, ["Ear, tonsil, posterior tongue", ("Swallowing; 30-60 seconds", _YEL)]),
                 ("GENICULATE (VII)", vii, ["Ear, anterior tongue, soft palate", ("Touch the ear; vesicles in zoster", _YEL)]),
                 ("OCCIPITAL", occ, ["Stabbing pain in the occiput", ("Tender superior nuchal line", _YEL)])],
                [("IX: syncope, arrhythmia", "#ef4444"), ("VII with zoster: Ramsay Hunt", "#a78bfa"), ("IX test: topical anesthetic on tonsil", "#10b981"), ("Occipital nerve block", "#3b82f6")],
                [("Red: area of pain. Yellow: trigger or tender point", _WHT)], art=140)


def _svg_m15_eagle():
    def base(cx, cy, long=True, broken=False):
        s = _path(f"M{cx - 60} {cy - 58} Q{cx} {cy - 72} {cx + 66} {cy - 54} L{cx + 58} {cy - 36} Q{cx + 20} {cy - 44} {cx - 56} {cy - 40} Z", "#94a3b8", 1.5, "#64748b") + _t(cx - 24, cy - 48, "temporal bone", "#e2e8f0", 9)
        s += _oval(cx - 42, cy + 58, 24, 7, "#e2e8f0", "#64748b") + _t(cx - 42, cy + 61, "hyoid", "#1e293b", 9)
        if broken:
            return s + _path(f"M{cx + 30} {cy - 42} L{cx + 12} {cy - 4}", "#f8fafc", 7) + _path(f"M{cx + 16} {cy + 4} L{cx - 22} {cy + 48}", "#f8fafc", 6)
        return s + _path(f"M{cx + 30} {cy - 42} L{cx - 8} {cy + 30}", "#f8fafc", 7) + _path(f"M{cx - 8} {cy + 30} L{cx - 24} {cy + 50}", "#cbd5e1", 2.5, dash="4,3")

    def classic(cx, cy):
        return base(cx, cy) + _oval(cx - 34, cy + 6, 15, 20, "#be185d", "#f9a8d4") + _t(cx - 58, cy + 38, "tonsillar scar", "#f9a8d4", 9)

    def carotid(cx, cy):
        return base(cx, cy) + _path(f"M{cx + 34} {cy + 62} V{cy + 34} Q{cx + 30} {cy + 16} {cx + 10} {cy + 4} M{cx + 34} {cy + 36} Q{cx + 42} {cy + 14} {cx + 44} {cy - 20}", "#ef4444", 7)

    def trauma(cx, cy):
        return base(cx, cy, broken=True) + _t(cx + 48, cy + 4, "fracture", _YEL, 10)

    return _m12("EAGLE'S SYNDROME: THREE TYPES (TOM p425-426)",
                [("CLASSIC", classic, ["After tonsillectomy; scar presses on nerve", ("Pain on swallowing", _YEL)]),
                 ("CAROTID ARTERY", carotid, ["Process or ligament presses on the carotid", ("Vascular pain", _YEL)]),
                 ("TRAUMATIC", trauma, ["Fracture of the mineralized ligament", ("Pain follows injury", _YEL)])],
                [("Rotates the head slowly", "#f59e0b"), ("Topical fails, infiltration relieves", "#10b981"), ("Panoramic radiograph", "#3b82f6"), ("Resect the process", "#ef4444")],
                [("Trotter: nasopharyngeal tumor. Jacod, Godtfredsen, Foix: ophthalmoplegia. Raeder: paratrigeminal. Costen: ear and burning tongue", _WHT)])


def _svg_m15_bms():
    def tongue(cx, cy):
        s = _path(f"M{cx - 44} {cy - 40} Q{cx - 52} {cy + 62} {cx} {cy + 62} Q{cx + 52} {cy + 62} {cx + 44} {cy - 40} Q{cx} {cy - 58} {cx - 44} {cy - 40} Z", "#e2e8f0", 1.5, "#c0657e")
        return s + _path(f"M{cx} {cy - 40} V{cy + 40}", "#7f1d1d", 1.5) + "".join(_path(f"M{cx + a} {cy + b} q-8 -12 0 -22 q8 -10 2 -20 q16 14 12 28 q-2 14 -14 14 Z", "#f59e0b", 1, "#fbbf24") for a, b in ((-22, 24), (16, 34), (-4, 54)))

    def curve(cx, cy):
        s = _path(f"M{cx - 100} {cy + 48} V{cy - 56} M{cx - 100} {cy + 48} H{cx + 104}", "#94a3b8", 1.5)
        s += _path(f"M{cx - 92} {cy + 30} Q{cx} {cy + 24} {cx + 40} {cy - 14} Q{cx + 70} {cy - 44} {cx + 98} {cy - 48}", "#ef4444", 3)
        return s + _t(cx - 74, cy + 62, "morning", "#cbd5e1", 9.5) + _t(cx + 78, cy + 62, "evening", "#cbd5e1", 9.5) + _t(cx - 60, cy - 44, "intensity", "#cbd5e1", 9.5)

    def cause(cx, cy):
        return _wrap(cx - 58, cy - 44, [("LOCAL", _YEL), "Monomer", "Clasp", "Candida", "Dry mouth", "Clenching"], 16, 10.5, 17, 3) + _wrap(cx + 58, cy - 44, [("SYSTEMIC", _YEL), "Iron, B12", "Diabetes", "Depression", "Low estrogen", "Gastritis"], 16, 10.5, 17, 3)

    return _m12("BURNING MOUTH SYNDROME (TOM p427-428)",
                [("SITES", tongue, ["Tongue, then denture area, cheek, throat, floor", ("Mucosa looks normal", _YEL)]),
                 ("PAIN THROUGH THE DAY", curve, ["Builds up to the evening", ("Eating, sleep, distraction reduce it", _YEL)]),
                 ("CAUSES", cause, ["ACE drugs: scaled mouth syndrome", ("Remove the cause first", _YEL)])],
                [("5.1 percent of people", "#3b82f6"), ("Over 50, females", "#a78bfa"), ("Iron and B vitamins", "#10b981"), ("Chlordiazepoxide, amitriptyline", "#f59e0b")],
                [("Worse with tension, fatigue and hot food", _WHT)])


def _svg_m15_therapy():
    p = _open14(520, "MANAGEMENT OF OROFACIAL PAIN (FLOW CHART 15.2, TOM p428-431)")
    p.append(_box(330, 48, 240, 34, "MANAGEMENT OF PAIN", "#e2e8f0", 12) + _line(450, 82, 450, 98) + _line(130, 98, 770, 98))
    data = [("ANALGESICS", ["Mild: aspirin 650 mg, ibuprofen 200 mg", "Moderate: ibuprofen 400-600 mg, codeine 60-90 mg", "Severe: bupivacaine, narcotics"], "#ef4444"),
            ("ADJUVANT DRUGS", ["Balms, anticonvulsant, antidepressant", "Antihistaminic, tranquilizer", "95 percent alcohol"], "#f59e0b"),
            ("RELAXATION", ["Autosedation, yoga", "EMG biofeedback", "Splints: occlusal disengagement"], "#10b981"),
            ("COUNSELING", ["Explain, reassure", "Coping, distraction", "Hypnotherapy, psychotherapy"], "#38bdf8"),
            ("PHYSIOTHERAPY", ["Massage, exercise, heat", "Spray and stretch: 15-18 inch, 30 degrees", "Compression 20-30 lbs, 1 minute"], "#a78bfa"),
            ("SENSORY STIMULATION", ["TENS 50-100 Hz", "Electro-acupuncture 2 Hz", "Percutaneous 100-300 Hz, 45 minutes"], "#f472b6"),
            ("LOCAL ANESTHESIA", ["Break the pain cycle", "Trigger point injection", "Stellate ganglion block"], "#14b8a6"),
            ("CAUSE-RELATED, NEUROSURGERY", ["Find and eliminate the cause", "Surgery for neuralgia"], "#e2e8f0")]
    for i, (h, ls, c) in enumerate(data):
        x, y = 24 + (i % 4) * 215, 112 + (i // 4) * 168
        if i < 4:
            p.append(_line(x + 103, 98, x + 103, 112, c))
        p.append(f'<rect x="{x}" y="{y}" width="207" height="154" rx="8" fill="{_PANEL}" stroke="{c}" stroke-width="1.5"/>' + _t(x + 103, y + 24, h, c, 10.5, weight="700") + _wrap(x + 103, y + 48, ls, 33, 10, 15, 8))
    _strip(p, 450, [("Aspirin: platelet block is irreversible", "#ef4444"), ("TENS: no opioid peptides", "#f472b6"), ("Acupuncture: endorphin, enkephalin", "#10b981")])
    p.append(_t(450, 506, "Aspirin-intolerant: acetaminophen 600-1000 mg, with codeine 60 mg or oxycodone 5 mg", _WHT, 11) + '</svg>')
    return "".join(p)


REGISTRY.update({
    "om_m15_definitions_types": _svg_m15_types,
    "om_m15_neurophysiology": _svg_m15_neuro,
    "om_m15_theories_measurement": _svg_m15_gate,
    "om_m15_classification_acute_chronic": _svg_m15_class,
    "om_m15_superficial_deep_dental": _svg_m15_dental,
    "om_m15_musculoskeletal_tmj": _svg_m15_muscle,
    "om_m15_vascular_migraine_cluster": _svg_m15_migraine,
    "om_m15_arteritis_tension_cph": _svg_m15_headaches,
    "om_m15_atypical_psychogenic": _svg_m15_atypical,
    "om_m15_trigeminal_neuralgia": _svg_m15_tn,
    "om_m15_glossopharyngeal_geniculate": _svg_m15_ninth,
    "om_m15_eagle_symptomatic": _svg_m15_eagle,
    "om_m15_burning_mouth": _svg_m15_bms,
    "om_m15_therapeutic_modalities": _svg_m15_therapy,
})

LAYMAN_ANALOGIES.update({
    "om_m15_definitions_types": {"title": "The Fire Alarm", "analogy": "Pain is a fire alarm, not the fire. A loud alarm may come from burnt toast, and a quiet one from a burning basement. That is why the loudness never replaces the search."},
    "om_m15_neurophysiology": {"title": "A Crowded Doorway", "analogy": "Sodium waits outside a locked door while a guard (the pump) throws out anyone who slips in. A stimulus unlocks the door and sodium rushes in. Potassium then leaves by the back door and calm returns."},
    "om_m15_theories_measurement": {"title": "The Ticket Gate", "analogy": "Small fibers are passengers pushing to get through. Large fibers are the gatekeeper who closes the gate. The brain is the stationmaster who can phone down and tell the gatekeeper what to do."},
    "om_m15_classification_acute_chronic": {"title": "Alarm That Works, Alarm That Is Stuck", "analogy": "Acute pain rings while there is a burglar. Chronic pain rings for months after the burglar has gone, and nobody in the house can sleep."},
    "om_m15_superficial_deep_dental": {"title": "Doorbell and Rumble", "analogy": "Superficial pain is a doorbell: you know exactly which door. Deep pain is a rumble in the building: you feel it, but you point to the wrong floor."},
    "om_m15_musculoskeletal_tmj": {"title": "Sore Legs After a Climb", "analogy": "Muscle pain behaves like legs after a climb: quiet at rest, sore on use and tender to press. A trigger point is a switch that lights a lamp in another room."},
    "om_m15_vascular_migraine_cluster": {"title": "Hose and Alarm Clock", "analogy": "In migraine the vessel is a hose that is pinched and then swells and throbs. Cluster headache is an alarm clock that goes off behind the same eye at the same hour."},
    "om_m15_arteritis_tension_cph": {"title": "A Blocked Pipe and a Tight Hat", "analogy": "Temporal arteritis is a sore, blocked pipe that also feeds the eye. Tension headache is only a tight hat. The first cannot wait."},
    "om_m15_atypical_psychogenic": {"title": "Smoke Without an Address", "analogy": "The caller reports smoke but gives no street name, and the place keeps changing. Search every likely house before you decide that the trouble is with the caller's worry."},
    "om_m15_trigeminal_neuralgia": {"title": "A Bare Wire", "analogy": "An artery has rubbed the insulation off a wire. A breeze or a touch makes a spark that lasts seconds, then nothing until the next touch."},
    "om_m15_glossopharyngeal_geniculate": {"title": "Three Doorbells", "analogy": "Each nerve has its own bell push. Touch the lip for the fifth, swallow for the ninth, touch the ear for the seventh."},
    "om_m15_eagle_symptomatic": {"title": "A Long Thorn in the Throat", "analogy": "The styloid is a thorn that has grown too long. Painting the skin does nothing; numbing the thorn's base stops the pain; cutting it cures the problem."},
    "om_m15_burning_mouth": {"title": "A Thermometer That Reads Wrong", "analogy": "The room is cool but the thermometer says hot. The mucosa is normal; the sensor or its supply is at fault. It reads worse as the day goes on."},
    "om_m15_therapeutic_modalities": {"title": "Eight Ways to Quiet a Noise", "analogy": "Stop the source, put in earplugs, close the door, play music over it, calm the listener, or cut the wire. Good pain control uses more than one."},
})

FLASHCARDS.update({
    "om_m15_definitions_types": [{"q": "Poine means?", "a": "Payment or penalty (TOM p409)."}, {"q": "Three factors in diagnosis?", "a": "History, examination, knowledge (TOM p409)."}, {"q": "Intractable pain?", "a": "Does not respond to therapy (TOM p409)."}, {"q": "Throbbing follows?", "a": "Cardiac systole (TOM p409)."}, {"q": "Lancinating?", "a": "Momentary cutting exacerbation (TOM p409)."}],
    "om_m15_neurophysiology": [{"q": "Covers each bundle?", "a": "Perineurium (TOM p410)."}, {"q": "Node spacing?", "a": "About 1 mm (TOM p410)."}, {"q": "Cold receptor?", "a": "Krause's corpuscle (TOM p411)."}, {"q": "Oral touch receptor?", "a": "Merkel's corpuscle (TOM p411)."}, {"q": "Depolarization?", "a": "Sodium enters the nerve (TOM p412)."}],
    "om_m15_theories_measurement": [{"q": "Descartes?", "a": "Specificity theory, 1644 (TOM p412)."}, {"q": "Gate location?", "a": "Substantia gelatinosa (TOM p412)."}, {"q": "Large fibers?", "a": "Close the gate (TOM p412)."}, {"q": "McGill?", "a": "20 groups, 78 types (TOM p413)."}, {"q": "VAS length?", "a": "10 cm (TOM p413)."}],
    "om_m15_classification_acute_chronic": [{"q": "Neuropathic nerves?", "a": "V, VII, IX, X (TOM p414)."}, {"q": "Chronic pain duration?", "a": "6 months; nowadays 3 months (TOM p415)."}, {"q": "Allodynia?", "a": "Pain from a normally painless stimulus (TOM p415)."}, {"q": "Human pain gene?", "a": "COMT (TOM p415)."}, {"q": "Causalgia cured by?", "a": "Stellate ganglion block (TOM p414)."}],
    "om_m15_superficial_deep_dental": [{"q": "Deep pain quality?", "a": "Dull, depressing (TOM p416)."}, {"q": "Night toothache?", "a": "Acute pulpitis (TOM p416)."}, {"q": "Relief in late pulpitis?", "a": "Cold water (TOM p416)."}, {"q": "Cracked tooth pain?", "a": "Start or release of the bite (TOM p417)."}, {"q": "Aerodontalgia?", "a": "Altitude, subclinical pulpitis (TOM p417)."}],
    "om_m15_musculoskeletal_tmj": [{"q": "Masseter refers to?", "a": "Ear, TMJ, mandibular teeth (TOM p418)."}, {"q": "Temporalis refers to?", "a": "Temple, orbit, maxillary teeth (TOM p418)."}, {"q": "Splinting?", "a": "Rigidity to avoid pain of movement (TOM p417)."}, {"q": "Spasm?", "a": "Contracted even at rest (TOM p417)."}, {"q": "Retrodiscitis?", "a": "Acute malocclusion (TOM p418)."}],
    "om_m15_vascular_migraine_cluster": [{"q": "Migraine sex ratio?", "a": "Women 4 to 1 (TOM p419)."}, {"q": "Prophylaxis?", "a": "Propranolol (TOM p419)."}, {"q": "Scotoma?", "a": "Loss of light perception (TOM p419)."}, {"q": "Cluster duration?", "a": "15 minutes to 3 hours (TOM p419)."}, {"q": "Oxygen rate?", "a": "9 L/min (TOM p419)."}],
    "om_m15_arteritis_tension_cph": [{"q": "Arteritis age?", "a": "Over 50 (TOM p420)."}, {"q": "Its danger?", "a": "Blindness (TOM p420)."}, {"q": "Commonest headache?", "a": "Tension (TOM p420)."}, {"q": "Paroxysmal hemicrania drug?", "a": "Indomethacin (TOM p421)."}, {"q": "Carotidynia tenderness?", "a": "Bifurcation (TOM p421)."}],
    "om_m15_atypical_psychogenic": [{"q": "Diagnosis by?", "a": "Exclusion (TOM p421)."}, {"q": "Age and sex?", "a": "Sixth decade, women (TOM p421)."}, {"q": "Scan finding?", "a": "Hot spot, technetium 99m MDP (TOM p421)."}, {"q": "Commonest psychogenic pain?", "a": "Intensification (TOM p427)."}, {"q": "Delusional pain?", "a": "Schizophrenia (TOM p427)."}],
    "om_m15_trigeminal_neuralgia": [{"q": "Synonyms?", "a": "Tic douloureux, Fothergill's disease (TOM p422)."}, {"q": "Trigger zones?", "a": "Lip, ala, cheek, eye (TOM p422)."}, {"q": "Carbamazepine limit?", "a": "1200 mg a day (TOM p423)."}, {"q": "Radiofrequency?", "a": "60 to 90 C (TOM p424)."}, {"q": "Rhizotomy recurrence?", "a": "20 percent (TOM p424)."}],
    "om_m15_glossopharyngeal_geniculate": [{"q": "Ninth nerve trigger?", "a": "Swallowing (TOM p424)."}, {"q": "Attack time?", "a": "30 to 60 seconds (TOM p424)."}, {"q": "Nerve of Wrisberg?", "a": "Part of VII (TOM p425)."}, {"q": "Ramsay Hunt?", "a": "Zoster of the geniculate ganglion (TOM p425)."}, {"q": "Occipital tenderness?", "a": "Superior nuchal line (TOM p425)."}],
    "om_m15_eagle_symptomatic": [{"q": "Three types?", "a": "Classic, carotid, traumatic (TOM p425)."}, {"q": "Characteristic sign?", "a": "Slow head rotation (TOM p426)."}, {"q": "Trotter's cause?", "a": "Nasopharyngeal tumor (TOM p426)."}, {"q": "Raeder's other name?", "a": "Paratrigeminal syndrome (TOM p426)."}, {"q": "Sclerosis first symptom?", "a": "Optic neuritis is the commonest (TOM p427)."}],
    "om_m15_burning_mouth": [{"q": "Mucosa?", "a": "No apparent alteration (TOM p427)."}, {"q": "Prevalence?", "a": "5.1 percent (TOM p427)."}, {"q": "Worst time?", "a": "Evening (TOM p427)."}, {"q": "Commonest site?", "a": "Tongue (TOM p427)."}, {"q": "First step?", "a": "Remove the cause (TOM p428)."}],
    "om_m15_therapeutic_modalities": [{"q": "Aspirin for mild pain?", "a": "650 mg every 4 hours (TOM p429)."}, {"q": "Carbamazepine success?", "a": "70 percent (TOM p429)."}, {"q": "TENS frequency?", "a": "50 to 100 Hz (TOM p430-431)."}, {"q": "Vapocoolant distance?", "a": "15 to 18 inches (TOM p430)."}, {"q": "Neurolytic agent?", "a": "95 percent ethyl alcohol (TOM p429)."}],
})


# ---------------------------------------------------------------- TOM Chapter 16 with DMR Chapter 24 (infections)

_PUS, _INK = "#facc15", "#0b1329"


def _tip(cx, cy, under="", over="", tooth="#e2e8f0", dy=0, s=1.5):
    """Tooth in bone with the root tip near the centre of the panel. 'under' is drawn behind the tooth."""
    return _bone(cx - 78, cy - 20, 156, 84) + under + _tooth(cx, cy - 20 + dy, 40, col=tooth, s=s) + over


def _pdl(cx, cy, w=3, col="#0b1329", dash=""):
    """Outline of the periodontal ligament space round the root of _tip."""
    return _path(f"M{cx - 19} {cy - 18} L{cx - 9} {cy + 20} Q{cx} {cy + 30} {cx + 9} {cy + 20} L{cx + 19} {cy - 18}", col, w, "none", dash)


def _arr(x1, y1, x2, y2, col="#fbbf24", w=2.5):
    """Straight arrow with a head at the second point."""
    dx, dy = x2 - x1, y2 - y1
    n = (dx * dx + dy * dy) ** 0.5 or 1
    ux, uy = dx / n, dy / n
    a, b = (x2 - 9 * ux - 5 * uy, y2 - 9 * uy + 5 * ux), (x2 - 9 * ux + 5 * uy, y2 - 9 * uy - 5 * ux)
    return _path(f"M{x1} {y1} L{x2} {y2} M{a[0]:.0f} {a[1]:.0f} L{x2} {y2} L{b[0]:.0f} {b[1]:.0f}", col, w)


def _jaw16(cx, cy, k=1.0, fill="#475569"):
    """Side view of half a mandible, body to the left, ramus to the right."""
    q = lambda x, y: f"{cx + x * k:.0f} {cy + y * k:.0f}"
    return _path(f"M{q(-84, -4)} L{q(34, -4)} Q{q(46, -20)} {q(48, -52)} L{q(60, -40)} L{q(74, -56)} L{q(80, -46)} L{q(74, 30)} Q{q(66, 46)} {q(40, 46)} L{q(-66, 46)} Q{q(-90, 40)} {q(-84, -4)} Z", "#cbd5e1", 1.5, fill)


def _teeth16(cx, y, xs, s=0.75):
    return "".join(_tooth(cx + x, y, 20, s=s) for x in xs)


def _svg_m16_defense():
    p = _open14(470, "HOST DEFENSE AGAINST MICROBES (TOM p434-435)")
    p.append(_path("M450 90 V300 M400 304 H500", "#cbd5e1", 5) + _path("M200 128 L700 104", "#cbd5e1", 5) + _oval(450, 116, 8, 8, "#fbbf24"))
    p.append(_path("M200 128 L120 206 M200 128 L280 206 M700 104 L630 182 M700 104 L770 182", "#94a3b8", 1.5))
    p.append(_path("M100 206 H300 Q290 240 200 240 Q110 240 100 206 Z", "#10b981", 2, "#0f3d33") + _path("M610 182 H790 Q780 216 700 216 Q620 216 610 182 Z", "#ef4444", 2, "#4c1d1d"))
    p.append(_t(200, 196, "HOST RESISTANCE", _GRN, 12, weight="700") + _t(700, 172, "MICROBES", _RED, 12, weight="700") + _t(200, 226, "local, humoral, cellular", "#e2e8f0", 11) + _t(700, 203, "virulence, number", "#e2e8f0", 11))
    p.append(_t(450, 74, "HOST + ENVIRONMENT + MICROBE", _YEL, 12, weight="700"))
    for i, (h, ls, c) in enumerate([("LOCAL", ["Epithelium, saliva and drainage", "Normal flora; mucosal IgA"], "#10b981"), ("HUMORAL", ["Immunoglobulins A, M, D, G, E", "Complement"], "#38bdf8"), ("CELLULAR", ["PMN: first, about one week", "B: extracellular; T: intracellular"], "#a78bfa"), ("MICROBE", ["Enter, multiply, resist, damage", "Exotoxin labile; endotoxin stable"], "#ef4444")]):
        x = 24 + i * 215
        p.append(f'<rect x="{x}" y="326" width="206" height="96" rx="8" fill="{_PANEL}" stroke="{c}" stroke-width="1.5"/>' + _t(x + 103, 350, h, c, 12, weight="700") + _wrap(x + 103, 374, ls, 36, 10.5, 15, 7))
    p.append(_t(450, 450, "Diabetes, steroids, malnutrition, irradiation and burns lighten the host pan", _YEL, 11) + '</svg>')
    return "".join(p)


def _svg_m16_spread():
    p = _open14(520, "WHERE PUS GOES: CORTEX AND MUSCLE DECIDE (TOM p435-436)")
    p.append(_panel(24, 50, 270, 330, "UPPER MOLAR"))
    p.append(_path("M110 110 Q160 80 214 110 L206 224 H118 Z", "#94a3b8", 1.5, "#475569") + _tooth(162, 232, 72, up=True, s=1.7) + _oval(162, 150, 13, 11, _PUS, "#fde68a"))
    p.append(_path("M236 128 Q252 210 236 300", "#ef4444", 9) + _path("M236 160 L208 152", "#ef4444", 6) + _t(262, 318, "buccinator", _RED, 10))
    p.append(_arr(176, 150, 222, 196, _GRN) + _arr(172, 142, 258, 122, _YEL) + _t(150, 344, "Below muscle: vestibule", _GRN, 10.5) + _t(150, 362, "Above muscle: buccal space", _YEL, 10.5))
    p.append(_panel(304, 50, 330, 330, "LOWER SECOND MOLAR: FOUR EXITS"))
    p.append(_path("M432 150 H506 Q520 230 500 300 Q470 322 440 300 Q420 230 432 150 Z", "#94a3b8", 1.5, "#475569") + _tooth(469, 150, 78, s=1.7) + _oval(469, 240, 13, 11, _PUS, "#fde68a"))
    p.append(_path("M428 232 Q380 250 330 244", "#ef4444", 8) + _path("M560 120 Q572 210 558 282 M512 232 L560 226", "#ef4444", 8) + _t(352, 268, "mylohyoid", _RED, 10) + _t(598, 334, "buccinator", _RED, 10))
    p.append(_arr(456, 234, 372, 200, _GRN) + _arr(456, 248, 376, 304, _YEL) + _arr(482, 234, 538, 186, _GRN) + _arr(482, 248, 580, 282, _YEL))
    p.append(_t(362, 188, "1 sublingual", _GRN, 10.5) + _t(366, 322, "2 submandibular", _YEL, 10.5) + _t(596, 176, "3 vestibule", _GRN, 10.5) + _t(598, 306, "4 buccal space", _YEL, 10.5, weight="700") + _t(469, 366, "lingual side on the left, cheek on the right", "#94a3b8", 9.5))
    p.append(_panel(644, 50, 232, 330, "OTHER TEETH"))
    p.append(_wrap(760, 98, [("Upper incisors: base of nose", _WHT), ("Upper canine, above levator anguli oris: canine space", _YEL), ("Upper premolars: vestibule; long root, canine space", _WHT), ("Lower incisors, below mentalis: submental", _YEL), ("Lower canine, premolars, first molar: vestibule", _WHT), ("Vertical lower third molar: submandibular", _YEL), ("Horizontal third molar: pterygomandibular", _YEL)], 34, 10.5, 15, 9))
    _strip(p, 396, [("1 Inoculation: soft, doughy", "#10b981"), ("2 Cellulitis: toxins", "#f59e0b"), ("3 Abscess: PMN, necrosis", "#ef4444"), ("4 Resolution: round cells", "#38bdf8")])
    p.append(_t(450, 462, "Bone: least resistance along the medullary spaces. Maxilla opens buccally, lower molars lingually", _WHT, 11) + _t(450, 486, "Other routes: lymph nodes; blood to heart valves, prostheses and the cavernous sinus", _YEL, 11) + '</svg>')
    return "".join(p)


def _flow16(title, steps, foot, col="#3b82f6", per=3, h=None):
    """Snake of numbered boxes: (heading, text)."""
    rows = (len(steps) + per - 1) // per
    hh = h or 50 + rows * 112 + 24 * len(foot) + 16
    p = _open14(hh, title)
    w = (852 - 26 * (per - 1)) / per
    for i, (a, b, c) in enumerate(steps):
        r, k = divmod(i, per)
        x, y = 24 + k * (w + 26), 50 + r * 112
        p.append(f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="92" rx="8" fill="{_PANEL}" stroke="{c or col}" stroke-width="1.5"/>' + _t(round(x + w / 2), y + 24, f"{i + 1}. {a}", c or col, 12, weight="700") + _wrap(round(x + w / 2), y + 46, [b], int(w / 6), 10.5, 15))
        if k < per - 1 and i < len(steps) - 1:
            p.append(_arr(round(x + w + 3), y + 46, round(x + w + 23), y + 46))
    for i, (t, c) in enumerate(foot):
        p.append(_t(450, 50 + rows * 112 + 14 + 24 * i, t, c, 11))
    p.append('</svg>')
    return "".join(p)


def _svg_m16_principles():
    return _flow16("PRINCIPLES OF MANAGEMENT OF ODONTOGENIC INFECTION (TOM p437-438)",
                   [("AIRWAY", "Mouth opening, tongue, floor of mouth, pharynx, uvula. Intubate awake or tracheostomy", "#ef4444"), ("VITAL SIGNS", "Pulse, temperature, respiration. Over 103 F: blood and urine culture, chest radiograph", "#f59e0b"), ("HYDRATION", "IV fluids by vital signs and urine output; nutrition", "#38bdf8"),
                    ("EXAMINATION", "History, diabetes, tuberculosis; inspect, palpate, percuss", "#a78bfa"), ("EMPIRIC ANTIBIOTIC", "Penicillin; erythromycin in penicillin allergy", "#10b981"), ("INCISION AND DRAINAGE", "At the earliest ripening; hidden, functional site", "#fbbf24")],
                   [("Cardinal signs: rubor, calor, dolor (most universal), swelling, loss of function; and fever", _WHT), ("Bone cannot swell: an infection confined to bone gives pain without swelling", _YEL)])


def _svg_m16_imaging():
    scl = lambda cx, cy: _oval(cx, cy + 22, 34, 26, "#cbd5e1", "none", 0)
    data = [("NORMAL", lambda x, y: _tip(x, y, _pdl(x, y, 2) + _pdl(x, y + 2, 1.2, "#f8fafc")), ["Lamina dura and thin ligament space"]),
            ("EARLY ACUTE", lambda x, y: _tip(x, y, _pdl(x, y, 8)), ["Widened ligament space"]),
            ("EARLY ABSCESS", lambda x, y: _tip(x, y, _pdl(x, y, 5) + _oval(x, y + 24, 13, 10, _INK, "none", 0)), ["Apical lamina dura lost"])]
    two = [("ACUTE SPREAD", lambda x, y: _tip(x, y, _oval(x, y + 24, 34, 28, "#1e293b", "#334155", 5)), ["Diffuse, ill-defined bone loss"]),
           ("LOW GRADE CHRONIC", lambda x, y: _tip(x, y, scl(x, y) + _pdl(x, y, 3)), ["Sclerosing osteitis: dense bone"]),
           ("LONG STANDING", lambda x, y: _tip(x, y, _oval(x, y + 26, 28, 24, _INK, "#f8fafc", 4)), ["Granuloma or radicular cyst"])]
    p = _open14(560, "PERIAPICAL INFLAMMATION ON THE RADIOGRAPH (DMR p483-484, Table 24.1)")
    _cases(p, 50, 206, data, False)
    _cases(p, 266, 206, two, False)
    p.append(_t(450, 500, "30 to 60 percent of bone must be lost before a change is visible (TOM p438)", _YEL, 11.5))
    p.append(_t(450, 526, "CT: contrast, helical, axial, 4-6 mm. Abscess: low density with an enhancing rim; pus does not enhance", _WHT, 11) + '</svg>')
    return "".join(p)


def _svg_m16_periodontitis():
    return _m12("ACUTE APICAL PERIODONTITIS, PHOENIX ABSCESS, CHRONIC FORM (TOM p442-444; DMR p489)",
                [("ACUTE", lambda x, y: _tip(x, y, _pdl(x, y - 2, 10), _arr(x + 40, y - 30, x + 40, y - 58) + _t(x + 74, y - 42, "tooth raised", _YEL, 9.5), dy=-7), ["Edema in the ligament, no frank abscess", ("Very tender to percussion", _YEL)]),
                 ("PHOENIX ABSCESS", lambda x, y: _tip(x, y, _oval(x, y + 28, 36, 28, _INK, "#f8fafc", 2.5) + _oval(x, y + 32, 22, 16, _PUS, "none", 0) + _glow(x, y + 30, 50, 34, "#ef4444", 0.35), "", "#94a3b8"), ["Acute attack in an old lesion; dark tooth", ("Film chronic, chair acute; not vital", _YEL)]),
                 ("CHRONIC", lambda x, y: _tip(x, y, _pdl(x, y + 3, 17, "#e2e8f0") + _pdl(x, y, 8)), ["Widened space with a sclerotic band", ("Dull pain or none", _YEL)])],
                [("Causes: pulp, high filling, wedged object", "#3b82f6"), ("Acute: relieve cause, NSAID", "#10b981"), ("Phoenix: drain, antibiotic", "#ef4444")],
                [("Sclerotic trabeculae are the mark of chronicity", _WHT)])


def _svg_m16_abscess():
    p = _open14(480, "PERIAPICAL ABSCESS, SINUS AND PARULIS (TOM p439-442)")
    p.append(_panel(24, 50, 430, 330, "LOWER MOLAR, CROSS-SECTION"))
    p.append(_path("M176 150 H292 Q316 240 286 340 Q236 366 190 340 Q152 240 176 150 Z", "#e2e8f0", 4, "#475569") + _tooth(234, 152, 100, s=2.6) + _path("M234 118 V240", "#1c1917", 6) + _oval(252, 104, 15, 9, "#1c1917"))
    p.append(_oval(234, 278, 34, 28, _PUS, "#fde68a", 2) + _path("M262 282 Q312 268 330 236", _PUS, 9) + _path("M336 120 Q356 180 332 236 Q344 300 340 350", "#f9a8d4", 8) + _oval(336, 232, 12, 11, "#ef4444", "#fecaca"))
    p.append(_t(392, 236, "parulis", _RED, 11) + _t(388, 280, "sinus track", _YEL, 11) + _t(234, 283, "PUS", _INK, 12, weight="700") + _t(84, 112, "dead pulp", _WHT, 11) + _line(116, 108, 228, 130) + _t(92, 282, "lamina dura lost", _WHT, 11) + _line(140, 279, 200, 279))
    for i, (h, ls, c) in enumerate([("ACUTE", ["Severe throbbing pain; ice relieves, heat worsens", "Tooth elongated, mobile; 99 to 100 F", "Film: ligament space widened only"], "#ef4444"), ("CHRONIC", ["Dull ache; pain drops when the sinus opens", "Not vital; tender to percussion", "Film: lamina dura lost, diffuse rarefaction"], "#f59e0b"), ("TREATMENT", ["Drain through the canal or trephine", "H2O2 3 percent with saline 1:1", "Amoxicillin 250-500 mg 8 hourly; RCT or extract"], "#10b981")]):
        y = 50 + i * 112
        p.append(f'<rect x="466" y="{y}" width="410" height="106" rx="8" fill="{_PANEL}" stroke="{c}" stroke-width="1.5"/>' + _t(671, y + 22, h, c, 12, weight="700") + _wrap(671, y + 44, ls, 66, 10.5, 15, 6))
    _strip(p, 396, [("Palatal sinus: upper lateral incisor, molar", "#a78bfa"), ("Foramen or canal: lamina dura intact", "#38bdf8"), ("Vital tooth, pocket: periodontal abscess", "#94a3b8")])
    p.append(_t(450, 458, "Path of pus: marrow, cortex, under the periosteum, soft tissue, surface", _WHT, 11) + '</svg>')
    return "".join(p)


def _svg_m16_granuloma():
    def hist(x, y):
        s = f'<rect x="{x - 110}" y="{y - 60}" width="220" height="122" rx="8" fill="#3b1f35"/>'
        s += "".join(_oval(x + a, y + b, 11, 7, "#7f1d1d", "#fca5a5") for a, b in ((-84, -38), (-30, 34), (62, -42)))
        s += "".join(_path(f"M{x + a - 12} {y + b} Q{x + a} {y + b - 6} {x + a + 12} {y + b}", "#c4b5fd", 2.5) for a, b in ((-60, 6), (-20, -20), (14, 44), (84, 12), (-88, 44)))
        s += "".join(_oval(x + a, y + b, 8, 8, "#fef3c7", "#fbbf24", 1) for a, b in ((20, -8), (38, 4), (24, 14)))
        return s + _path(f"M{x + 60} {y + 30} l26 -8 M{x + 64} {y + 42} l28 -6 M{x - 66} {y - 12} l24 -10", "#f8fafc", 3) + _dots([(x - 6 + i * 9, y - 48) for i in range(4)], 4, "#38bdf8")
    return _m12("PERIAPICAL GRANULOMA (TOM p451-452; DMR p491-492)",
                [("RADIOGRAPH", lambda x, y: _tip(x, y, _oval(x, y + 24, 22, 19, _INK, "#94a3b8", 2), _line(x - 22, y + 54, x + 22, y + 54, _YEL) + _t(x + 34, y + 47, "1.5 cm", _YEL, 9, "start"), "#94a3b8"), ["Lamina dura lost; dark, non-vital tooth", ("Periapical rarefying osteitis", _YEL)]),
                 ("HISTOLOGY", hist, ["Capillaries, fibroblasts, foam cells (cream)", ("Cholesterol clefts, epithelial nests (blue)", _YEL)]),
                 ("SEAL THE CANAL", lambda x, y: _tip(x, y, _pdl(x, y, 2.5), _path(f"M{x} {y - 40} V{y + 16}", "#fb923c", 5)), ["Root canal therapy: bone returns", ("Fails: poor filling, cyst, periodontal disease", _YEL)])],
                [("Commonest periapical radiolucency", "#3b82f6"), ("IgG raised", "#a78bfa"), ("Vital tooth rules it out", "#ef4444")],
                [("A defense: granulation tissue confines the toxin escaping from the canal", _WHT)])


def _svg_m16_scar():
    fil = lambda x, y: _path(f"M{x} {y - 40} V{y + 16}", "#fb923c", 5)
    return _m12("SCAR, GRANULOMA AND PERIAPICAL CYST COMPARED (TOM p452; DMR p492-494)",
                [("PERIAPICAL SCAR", lambda x, y: _tip(x, y, _oval(x, y + 23, 12, 10, _INK, "#94a3b8", 1.5), fil(x, y)), ["Root-filled tooth, anterior maxilla", ("Small, constant size: leave alone", _YEL)]),
                 ("GRANULOMA", lambda x, y: _tip(x, y, _oval(x, y + 25, 21, 18, _INK, "#94a3b8", 1.5)), ["Under 1.5 cm, border variable", ("Root canal therapy", _YEL)]),
                 ("PERIAPICAL CYST", lambda x, y: _bone(x - 78, y - 20, 156, 84) + _path(f"M{x - 14} {y - 18} L{x - 10} {y - 4} Q{x - 42} {y + 8} {x - 38} {y + 36} Q{x} {y + 78} {x + 38} {y + 36} Q{x + 42} {y + 8} {x + 10} {y - 4} L{x + 14} {y - 18}", "#f8fafc", 3, _INK) + _tooth(x, y - 20, 40, s=1.5) + _tooth(x - 58, y - 20, 30, s=0.9) + _tooth(x + 58, y - 20, 30, s=0.9), ["1.5 to 3 cm, corticated, runs into lamina dura", ("Straw colored fluid; third decade", _YEL)])],
                [("Vital tooth: cementoma, bone cyst", "#38bdf8"), ("Septum: benign tumor", "#ef4444"), ("Darker than scar: surgical defect", "#f59e0b")],
                [("Scar: dense collagen with spindle-shaped fibroblasts, a possible end point of healing", _WHT)])


def _svg_m16_pericoronitis():
    p = _open14(470, "PERICORONITIS AND FOLLICULITIS (TOM p444-445; DMR p508-510)")
    p.append(_panel(24, 50, 500, 320, "") + _t(150, 76, "PARTIALLY ERUPTED THIRD MOLAR", _ACCENT_TEXT, 12, weight="700"))
    p.append(_path("M50 226 H350 Q372 220 384 180 L402 96 H480 V350 H50 Z", "#94a3b8", 1.5, "#475569"))
    p.append(_tooth(120, 224, 84, s=2.4) + _tooth(206, 224, 84, s=2.4) + _path("M340 200 Q384 214 372 284 Q352 262 338 252 Z", "#0b1329", 2, "#0b1329") + _tooth(306, 232, 76, s=2.3))
    p.append(_path("M274 178 Q306 160 344 178 Q378 170 396 128 L382 212 Q360 214 344 196 Q310 180 274 190 Z", "#fecaca", 1.5, "#dc2626") + _oval(330, 188, 16, 5, _PUS, "none", 0) + _tooth(312, 104, 40, up=True, s=2.0) + _arr(352, 118, 336, 158))
    p.append(_t(210, 112, "upper molar bites", _YEL, 11) + _t(210, 128, "on the operculum", _YEL, 11) + _t(432, 166, "operculum", _RED, 11) + _t(434, 262, "semilunar", "#7dd3fc", 11) + _t(434, 278, "bone loss", "#7dd3fc", 11))
    p.append(_panel(536, 50, 340, 180, "FOLLICULITIS") + _bone(560, 120, 292, 96) + _path("M690 104 Q688 84 706 88 Q724 84 722 104 L728 142 L718 132 H694 L684 142 Z", "#64748b", 1, "#e2e8f0") + _oval(686, 150, 10, 9, _PUS, "none", 0))
    p.append(_path("M668 176 Q672 150 700 152", "#0b1329", 4, "none", "4,4") + _path("M668 180 Q672 212 706 212 Q740 212 742 180 Q740 154 716 152", "#f8fafc", 3) + _oval(706, 186, 22, 16, "#e2e8f0") + _t(612, 170, "cortex lost", _RED, 10.5) + _t(796, 172, "premolar germ", _WHT, 10) + _t(796, 188, "Turner's defect", _YEL, 10))
    p.append(_panel(536, 240, 340, 130, "TREATMENT") + _wrap(706, 284, ["Phenoxymethylpenicillin 250 mg four times daily", "Metronidazole 200 mg three times daily, 7 days", "Drain; extract when subacute; operculectomy", ("Remove the offending upper third molar", _YEL)], 56, 10.5, 15, 6))
    _strip(p, 386, [("Pain to throat, ear, floor of mouth", "#3b82f6"), ("Trismus, nodes, cellulitis", "#f59e0b"), ("Peritonsillar abscess, Ludwig's angina", "#ef4444")])
    p.append(_t(450, 446, "Mesial tilt: mesial crescent. Distal tilt: distal crescent. Thick crypt wall: low-grade infection", _WHT, 11) + '</svg>')
    return "".join(p)


def _svg_m16_cellulitis():
    def up(x, y):
        return _face(x, y, 1.0) + _glow(x + 26, y + 2, 26, 24) + _glow(x + 20, y - 14, 12, 7, "#f97316", 0.8)

    def low(x, y):
        return _face(x, y, 1.0) + _glow(x + 26, y + 38, 28, 26)

    def drain(x, y):
        s = _path(f"M{x - 92} {y - 6} H{x - 56} Q{x} {y - 74} {x + 56} {y - 6} H{x + 92} V{y + 56} H{x - 92} Z", "#fca5a5", 2, "#7f1d1d") + _oval(x, y - 4, 44, 26, _PUS, "#fde68a", 1.5)
        return s + _path(f"M{x + 66} {y - 44} L{x + 36} {y + 6} M{x + 78} {y - 38} L{x + 40} {y + 10}", "#e2e8f0", 4) + _t(x - 6, y + 1, "PUS", _INK, 12, weight="700") + _oval(x - 4, y - 38, 12, 6, "#ef4444", "none", 0) + _t(x - 62, y - 48, "red spot", _RED, 10)
    return _m12("CELLULITIS (PHLEGMON) AND ITS DRAINAGE (TOM p445-446)",
                [("MAXILLARY SOURCE", up, ["Above buccinator: upper half of the face", ("Eye may be red", _YEL)]), ("MANDIBULAR SOURCE", low, ["Below buccinator: lower half of the face", ("Spreads up and to the neck", _YEL)]),
                 ("DRAINAGE", drain, ["Ring block, knife at the lowest point, sinus forceps, rubber drain", ("Red spot: pus near the surface", _YEL)])],
                [("Streptokinase + hyaluronidase", "#ef4444"), ("Firm to hard, no localization", "#f59e0b"), ("ESR and white cells raised", "#38bdf8")],
                [("Penicillin VK or cephalexin 500 mg 6 hourly; clindamycin 300 mg four times daily in allergy", _WHT)], cap=76)


def _svg_m16_ludwig():
    p = _open14(490, "LUDWIG'S ANGINA (TOM p446-448; DMR p486-489)")
    p.append(_panel(24, 50, 440, 350, "SAGITTAL VIEW"))
    p.append(_path("M90 150 Q200 112 330 140 Q352 240 344 390", "#cbd5e1", 5) + _path("M102 170 Q210 136 316 162 Q340 206 322 268 Q250 246 170 262 Q118 214 102 170 Z", "#fda4af", 2, "#be5a6e"))
    p.append(_path("M130 262 Q200 236 316 268 L306 306 Q210 296 146 304 Z", "#fca5a5", 1.5, "#dc2626") + _path("M146 308 Q220 300 306 310", "#fbbf24", 5) + _path("M150 314 Q230 306 306 316 Q300 372 220 376 Q160 366 150 314 Z", "#fca5a5", 1.5, "#991b1b"))
    p.append(_path("M96 230 Q126 226 134 262 L142 326 Q112 330 100 296 Z", "#94a3b8", 1.5, "#475569") + _oval(292, 352, 12, 9, "#e2e8f0"))
    p.append(_t(216, 208, "TONGUE raised", "#fff1f2", 12, weight="700") + _t(222, 284, "sublingual", "#fff1f2", 10.5) + _t(222, 340, "submandibular", "#fff1f2", 10.5) + _t(92, 350, "mylohyoid", _YEL, 10.5) + _line(118, 344, 156, 314, _YEL) + _t(400, 200, "airway", _RED, 12, weight="700") + _t(400, 216, "closing", _RED, 12, weight="700") + _arr(372, 206, 340, 206, "#ef4444") + _t(284, 380, "hyoid", _WHT, 10) + _path("M182 390 H252", "#38bdf8", 4) + _t(126, 390, "incision", "#7dd3fc", 10.5))
    for i, (h, ls, c) in enumerate([("THREE APPEARANCES", ["Brawny, board-like, no pitting or fluctuation", "Submandibular, sublingual, submental: both sides", "Open mouth, tongue against the palate"], "#ef4444"), ("NAMED SIGNS", ["Woody tongue: sublingual space", "Bull neck: submandibular space", "Source: lower second and third molars"], "#f59e0b"), ("ORDER OF TREATMENT", ["1 Airway: fiberoptic, tracheostomy, cricothyroidotomy", "2 Horizontal incision between chin and hyoid", "3 Penicillin G + metronidazole; 4 extract the tooth"], "#10b981")]):
        y = 50 + i * 119
        p.append(f'<rect x="476" y="{y}" width="400" height="112" rx="8" fill="{_PANEL}" stroke="{c}" stroke-width="1.5"/>' + _t(676, y + 24, h, c, 12, weight="700") + _wrap(676, y + 48, ls, 64, 10.5, 15, 7))
    _strip(p, 412, [("Respiratory obstruction", "#ef4444"), ("Septicemia", "#ef4444"), ("Carotid erosion", "#ef4444"), ("Cavernous sinus thrombosis", "#ef4444")])
    p.append(_t(450, 472, "Not bilateral: not a typical Ludwig's angina", _YEL, 11) + '</svg>')
    return "".join(p)


def _svg_m16_impetigo():
    def imp(x, y):
        return _face(x, y, 1.0) + "".join(_oval(x + a, y + b, r, r * 0.8, "#f59e0b", "#fde68a", 1.5) for a, b, r in ((18, 36, 7), (27, 28, 5), (10, 18, 5), (30, 44, 6), (-6, 22, 4), (22, 50, 4)))

    def ery(x, y):
        return _face(x, y, 1.0) + _path(f"M{x + 8} {y - 4} Q{x + 22} {y - 14} {x + 42} {y - 6} Q{x + 48} {y + 14} {x + 34} {y + 30} Q{x + 18} {y + 34} {x + 12} {y + 18} Q{x + 2} {y + 8} {x + 8} {y - 4} Z", "#fecaca", 3, "#dc2626")

    def lay(x, y):
        s = "".join(f'<rect x="{x - 100}" y="{y + a}" width="200" height="{h}" fill="{c}"/>' for a, h, c in ((-30, 16, "#f9a8d4"), (-14, 40, "#be5a6e"), (26, 28, "#fde68a")))
        s += _path(f"M{x - 84} {y - 30} Q{x - 60} {y - 50} {x - 36} {y - 30} Z", "#fde68a", 1.5, "#f59e0b") + _path(f"M{x + 10} {y - 12} H{x + 88} V{y + 22} H{x + 10} Z", "#fecaca", 2, "#dc2626")
        return s + _t(x - 60, y - 54, "crust", _YEL, 10) + _t(x + 48, y + 9, "erysipelas", "#fff1f2", 10) + _t(x - 60, y + 9, "dermis", "#fff1f2", 10)
    return _m12("IMPETIGO AND ERYSIPELAS (TOM p448-449)",
                [("IMPETIGO", imp, ["Stuck on, golden yellow crusts; pre-school child", ("Streptococcus pyogenes", _YEL)]), ("ERYSIPELAS", ery, ["Raised, sharp, bright red edge; high fever", ("Beta hemolytic streptococci", _YEL)]), ("DEPTH", lay, ["Impetigo: surface. Erysipelas: dermis", ("Saint Anthony's fire", _YEL)])],
                [("Mupirocin 2 percent, 3 times daily, 3-5 days", "#f59e0b"), ("Penicillin G 2-4 million units IV 6 hourly", "#ef4444")],
                [("Oral erysipelas: edema of tongue, uvula and epiglottis is the danger", _WHT)])


def _svg_m16_pyo():
    def cob(x, y):
        s = f'<rect x="{x - 110}" y="{y - 60}" width="220" height="122" rx="10" fill="#b91c1c"/>'
        s += "".join(_oval(x - 88 + i * 35 + (j % 2) * 16, y - 42 + j * 28, 15, 11, "#f87171", "#7f1d1d") for j in range(4) for i in range(6 - j % 2))
        return s + _dots([(x - 70, y - 30), (x - 20, y - 14), (x + 30, y - 40), (x + 62, y + 12), (x - 48, y + 30), (x + 6, y + 38), (x + 80, y - 26)], 4, _PUS)

    def snail(x, y):
        return f'<rect x="{x - 110}" y="{y - 60}" width="220" height="122" rx="10" fill="#b91c1c"/>' + _path(f"M{x - 90} {y + 24} Q{x - 60} {y - 30} {x - 26} {y} Q{x + 6} {y + 34} {x + 34} {y - 6} Q{x + 60} {y - 36} {x + 88} {y + 6}", "#fde68a", 13) + _path(f"M{x - 90} {y + 24} Q{x - 60} {y - 30} {x - 26} {y} Q{x + 6} {y + 34} {x + 34} {y - 6} Q{x + 60} {y - 36} {x + 88} {y + 6}", "#fef9c3", 5)

    def bowel(x, y):
        return _path(f"M{x - 70} {y + 46} V{y - 34} Q{x - 70} {y - 50} {x - 50} {y - 50} H{x + 50} Q{x + 70} {y - 50} {x + 70} {y - 34} V{y + 30} Q{x + 66} {y + 52} {x + 30} {y + 50}", "#f87171", 20) + _wrap(x, y - 4, [("inflammatory", _WHT), ("bowel disease", _WHT)], 20, 11, 14, 2)
    return _m12("PYOSTOMATITIS VEGETANS (TOM p449-450)",
                [("COBBLESTONE MUCOSA", cob, ["Red papillary folds with tiny pustules", ("Any site except the tongue", _YEL)]), ("SNAIL TRACK ULCERS", snail, ["Ruptured pustules join up", ("Usually painless", _YEL)]), ("THE SOURCE", bowel, ["Oral expression of inflammatory bowel disease", ("Treat the bowel first", _YEL)])],
                [("Sulfasalazine", "#10b981"), ("Prednisone, tapering", "#38bdf8"), ("Chlorhexidine, topical steroid", "#a78bfa"), ("Dapsone for relapse", "#f59e0b")],
                [("Biopsy: papillary projections with micro abscesses in or below the epithelium", _WHT)])


def _svg_m16_polyp():
    crown = lambda x, y, c="#e2e8f0": _path(f"M{x - 44} {y + 4} L{x - 40} {y - 34} L{x - 24} {y - 34} Q{x - 20} {y - 2} {x} {y - 2} Q{x + 20} {y - 2} {x + 24} {y - 34} L{x + 40} {y - 34} L{x + 44} {y + 4} L{x + 30} {y + 58} L{x + 18} {y + 58} L{x + 6} {y + 18} L{x - 6} {y + 18} L{x - 18} {y + 58} L{x - 30} {y + 58} Z", "#64748b", 1.5, c)

    def polyp(x, y):
        return crown(x, y) + _path(f"M{x - 12} {y + 8} Q{x - 32} {y - 34} {x - 18} {y - 46} Q{x} {y - 60} {x + 18} {y - 46} Q{x + 32} {y - 34} {x + 12} {y + 8} Z", "#fecaca", 1.5, "#dc2626") + _arr(x + 80, y - 6, x + 14, y + 4) + _t(x + 88, y - 14, "stalk from pulp", _YEL, 9.5)

    def ging(x, y):
        return crown(x, y) + _path(f"M{x + 62} {y + 56} V{y - 10} Q{x + 58} {y - 54} {x + 10} {y - 44} Q{x - 14} {y - 34} {x - 4} {y - 16} Q{x + 18} {y - 12} {x + 38} {y - 26} L{x + 48} {y + 8} V{y + 56} Z", "#f9a8d4", 1.5, "#be5a6e") + _t(x - 76, y - 48, "stalk from gum", _YEL, 9.5)

    def dead(x, y):
        return _tip(x, y, _pdl(x, y, 3), _path(f"M{x} {y - 40} V{y + 14}", "#1c1917", 6), "#8b7355")
    return _m12("PULP POLYP AND NECROSIS OF PULP (TOM p450-451, p474)",
                [("PULP POLYP", polyp, ["Open cavity, young molar, bleeds easily", ("Extirpate the pulp or extract", _YEL)]), ("GINGIVAL TISSUE", ging, ["Raise it and trace the stalk"]), ("NECROSIS", dead, ["Discolored, silent tooth", ("Severe pain that suddenly stopped", _YEL)])],
                [("Coagulation: solid, cheesy in caseation", "#a78bfa"), ("Liquefaction: enzymes, soft mass", "#38bdf8"), ("Necrosis: root canal treatment", "#10b981")],
                [("Polyp teeth: deciduous molars and first permanent molars, with a large root opening", _WHT)])


def _svg_m16_stones():
    p = _open14(470, "PULP CALCIFICATIONS (TOM p474-475)")
    p.append(_panel(24, 50, 420, 330, "TOOTH SECTION"))
    p.append(_path("M120 190 Q104 100 160 104 Q234 122 308 104 Q364 100 348 190 L318 362 H282 L258 250 H210 L186 362 H150 Z", "#64748b", 2, "#e2e8f0") + _path("M156 190 Q152 150 190 158 Q234 168 278 158 Q316 150 312 190 L304 354 H296 L272 226 H196 L172 354 H164 Z", "#fca5a5", 1.5, "#be3a4a"))
    p.append(_oval(204, 190, 14, 12, "#fef3c7", "#a16207", 2) + _path("M196 190 h16 M198 184 h12 M198 196 h12", "#a16207", 1) + _oval(162, 180, 12, 11, "#fef3c7", "#a16207", 2))
    p.append("".join(_oval(258, 190, r, r * 0.9, "none" if r < 26 else "#fef3c7", "#a16207", 1.6) for r in (26, 19, 12)) + _oval(258, 190, 4, 4, "#a16207") + _oval(303, 194, 9, 15, "#fcd34d", "#a16207", 2))
    p.append(_path("M168 250 V340 M174 262 V346 M298 250 V344", "#fef3c7", 2.5, "none", "9,4"))
    for x, y, n in ((204, 172, "1"), (146, 166, "2"), (258, 158, "3"), (326, 178, "4"), (140, 318, "5")):
        p.append(_oval(x, y, 9, 9, _INK, _YEL, 1.5) + _t(x, y + 4, n, _YEL, 10.5, weight="700"))
    for i, (a, b) in enumerate([("1 True, free", "Tubules, few and irregular; inside the pulp"), ("2 Attached", "Continuous with the dentinal wall"), ("3 False", "Concentric lamellae round a nidus; larger, no tubules"), ("4 Interstitial", "Against the wall, secondary dentin around"), ("5 Diffuse", "Linear strands along vessels and nerves")]):
        y = 50 + i * 67
        p.append(f'<rect x="456" y="{y}" width="420" height="60" rx="8" fill="{_PANEL}" stroke="#3b82f6" stroke-width="1.5"/>' + _t(666, y + 24, a, _ACCENT_TEXT, 12, weight="700") + _t(666, y + 45, b, "#e2e8f0", 10.5))
    p.append(_t(450, 406, "Sundell: metabolic fault, trauma, hyalinized cell, vessel damage, thrombosis, fibrosis, nidus, stone", _WHT, 11) + _t(450, 432, "Radiograph: round or oval radiopacity in the chamber or canal", _WHT, 11) + _t(450, 456, "No treatment; hinders pulp extirpation; rarely pain like tic douloureux", _YEL, 11) + '</svg>')
    return "".join(p)


def _svg_m16_om_path():
    p = _open14(520, "PATHOGENESIS OF OSTEOMYELITIS (TOM p453)")
    p.append(_panel(24, 50, 500, 300, "SECTION OF THE MANDIBLE"))
    p.append(_path("M60 150 H490 V300 Q490 316 470 316 H80 Q60 316 60 300 Z", "#cbd5e1", 9, "#64748b") + _path("M90 178 Q200 162 330 176 Q440 190 452 240 Q400 292 250 290 Q110 290 92 236 Z", "#e2e8f0", 3, "#a16207"))
    p.append(_path("M150 206 L236 196 L268 226 L228 256 L160 246 Z", "#0f172a", 2, "#f8fafc") + _path("M330 210 L388 214 L380 246 L336 242 Z", "#0f172a", 2, "#f8fafc") + _t(206, 232, "sequestrum", _INK, 11, weight="700") + _t(358, 233, "dead", _INK, 10, weight="700"))
    p.append(_path("M300 288 V340", _PUS, 11) + _path("M420 180 V134", _PUS, 11) + _path("M330 142 Q420 96 490 142", "#f9a8d4", 5) + _tooth(120, 148, 46, s=1.4) + _tooth(200, 148, 46, s=1.4) + _oval(120, 196, 9, 8, _PUS))
    p.append(_t(420, 98, "periosteum lifted", "#f9a8d4", 10.5) + _t(110, 306, "involucrum", _WHT, 10.5) + _t(336, 336, "cloaca", _YEL, 10.5) + _t(290, 270, "PUS", "#fef9c3", 11, weight="700"))
    p.append(_panel(536, 50, 340, 300, "ORDER OF EVENTS") + _wrap(706, 92, ["1 Organisms enter the marrow", "2 Pyogenic membrane breaks", "3 Pus: intramedullary pressure rises", ("4 Vessels collapse: ischemia", _RED), "5 Pus through Haversian and Volkmann's canals", ("6 Periosteum stripped: second supply lost", _RED), "7 Bone dies: sequestrum", "8 Fistula to mucosa or skin", ("9 Granulation tissue, involucrum, remodeling", _GRN)], 54, 11, 16, 9))
    _strip(p, 364, [("Initial: local pain", "#38bdf8"), ("Acute: loose teeth, numb lip", "#ef4444"), ("Osteonecrotic: less pain, pus", "#f59e0b"), ("Sequestrum: no symptoms", "#94a3b8")])
    p.append(_t(450, 428, "Mandible: dense cortex, fewer vessels, traumatic extraction. Infant: maxilla, by blood", _WHT, 11) + _t(450, 452, "Staphylococcus aureus and albus, hemolytic streptococci, gram-negative rods, anaerobes", _WHT, 11) + _t(450, 478, "Anaerobes: foul smell, gas or slough, mixed Gram stain, sequestra", _YEL, 11) + '</svg>')
    return "".join(p)


def _svg_m16_om_clin():
    t = (-66, -44, -22, 0, 22)

    def early(x, y):
        return _jaw16(x, y) + _teeth16(x, y - 2, t) + _glow(x - 20, y + 20, 34, 14, "#ef4444", 0.45) + _t(x - 40, y - 46, "film normal", _GRN, 10.5)

    def acute(x, y):
        s = _jaw16(x, y) + "".join(_oval(x + a, y + b, 9, 6, "#1e293b", "none", 0) for a, b in ((-46, 26), (-26, 18), (-8, 30), (10, 22), (28, 30)))
        return s + _teeth16(x, y - 6, t) + _path(f"M{x - 62} {y + 52} Q{x - 10} {y + 60} {x + 40} {y + 52}", "#f8fafc", 2) + _t(x - 40, y - 46, "blurred, 10 days", _YEL, 10.5)

    def chron(x, y):
        s = _jaw16(x, y) + "".join(_oval(x + a, y + b, r, r * 0.8, _INK, "none", 0) for a, b, r in ((-56, 24, 11), (-34, 14, 10), (-32, 34, 9), (18, 14, 12), (36, 30, 11), (52, 8, 9), (0, 34, 8)))
        s += _oval(x - 8, y + 20, 18, 11, _INK, "none", 0) + _path(f"M{x - 18} {y + 18} L{x - 4} {y + 13} L{x + 4} {y + 21} L{x - 10} {y + 26} Z", "#f8fafc", 1, "#f8fafc") + _path(f"M{x + 28} {y + 34} L{x + 34} {y + 58}", _INK, 6)
        return s + _teeth16(x, y - 2, (-66, -44, 22)) + "".join(_path(f"M{x - 60} {y + 51 + k * 5} Q{x - 20} {y + 56 + k * 5} {x + 20} {y + 51 + k * 5}", "#f8fafc", 1.5) for k in (0, 1))
    return _m12("OSTEOMYELITIS: CLINICAL AND RADIOGRAPHIC STAGES (TOM p454-456; DMR p497-501)",
                [("EARLY ACUTE", early, ["Severe pain, numb lip; no swelling or fistula", ("Do not wait for the film", _YEL)]), ("ESTABLISHED ACUTE", acute, ["Loose teeth in 10-14 days, fever, pus", ("Fuzzy trabeculae, thin periosteal line", _YEL)]), ("CHRONIC", chron, ["Moth eaten; dense white sequestrum; fistulous tract", ("Onion peel periosteal bone", _YEL)])],
                [("Tc99: bone activity", "#38bdf8"), ("Gallium: inflammation", "#ef4444"), ("CT: sequestra", "#10b981"), ("Loss needed: 30-60 percent", "#f59e0b")],
                [("Carcinoma: older, continuous destruction, no sequestrum, strong scan uptake", _WHT), ("Fibrous dysplasia: new bone inside a thin cortex. Osteomyelitis: new bone outside", _WHT)], cap=80)


def _svg_m16_om_mgmt():
    def seq(x, y):
        return _bone(x - 88, y - 24, 176, 76) + _oval(x, y + 14, 44, 24, _INK) + _path(f"M{x - 20} {y - 34} L{x + 6} {y - 46} L{x + 22} {y - 32} L{x - 4} {y - 22} Z", "#0f172a", 1, "#f8fafc") + _arr(x, y + 12, x, y - 18)

    def sau(x, y):
        return _path(f"M{x - 88} {y - 24} H{x - 58} Q{x - 30} {y + 34} {x} {y + 34} Q{x + 30} {y + 34} {x + 58} {y - 24} H{x + 88} V{y + 52} H{x - 88} Z", "#94a3b8", 1.5, "#475569") + _path(f"M{x - 58} {y - 24} Q{x - 30} {y + 34} {x} {y + 34} Q{x + 30} {y + 34} {x + 58} {y - 24}", "#fbbf24", 3, "none", "6,4")

    def dec(x, y):
        return _bone(x - 88, y - 34, 176, 88) + f'<rect x="{x - 60}" y="{y - 22}" width="120" height="66" rx="6" fill="#b45309" stroke="#fbbf24" stroke-width="2" stroke-dasharray="6,4"/>' + _path(f"M{x - 86} {y - 50} L{x - 30} {y} H{x + 6} M{x + 86} {y - 50} L{x + 40} {y + 20} H{x - 6}", "#38bdf8", 5) + _t(x - 62, y - 48, "in", "#7dd3fc", 10) + _t(x + 60, y - 48, "suction", "#7dd3fc", 10)

    def res(x, y):
        return _bone(x - 90, y - 20, 52, 66) + _bone(x + 38, y - 20, 52, 66) + _path(f"M{x - 76} {y + 14} H{x + 76}", "#e2e8f0", 8) + _dots([(x - 66, y + 14), (x - 50, y + 14), (x + 50, y + 14), (x + 66, y + 14)], 2.5, _INK)
    p = _open14(500, "SURGICAL LADDER AND HYPERBARIC OXYGEN (TOM p457-458; DMR p507-508)")
    _cases(p, 50, 236, [("SEQUESTRECTOMY", seq, ["Dead bone removed,", "about 2 weeks onward"]), ("SAUCERIZATION", sau, ["Margins of necrotic bone excised"]), ("DECORTICATION", dec, ["Cortex off 1-2 cm beyond; two tubes"]), ("RESECTION", res, ["No involucrum, all else failed"])], False)
    p.append(_panel(24, 298, 420, 144, "ANTIBIOTICS") + _wrap(234, 342, ["I: penicillin 2 million units + oxacillin 1 g IV, 4 hourly", "II: penicillin V 500 mg 6 hourly + dicloxacillin 250 mg", "4 hourly, for 2 to 4 weeks", ("Allergy: clindamycin 600 mg 6 hourly", _YEL)], 64, 10.5, 15, 7))
    p.append(_panel(456, 298, 420, 144, "HYPERBARIC OXYGEN") + _wrap(666, 342, ["100 percent oxygen, 1.5 to 2 hours, 5-6 days a week", "60 treatments; vitamin E against seizures", "Tension: normal 40-45, osteomyelitis 10-20 mm Hg", ("Not in pneumothorax, asthma, COPD, pregnancy", _YEL)], 64, 10.5, 15, 7))
    p.append(_t(450, 470, "Always: drain, debride, extract the cause, fluids, diet and vitamins", _WHT, 11) + '</svg>')
    return "".join(p)


def _svg_m16_sclerosing():
    t = (-66, -44, -22, 0, 22)
    return _m12("THREE KINDS OF DENSE BONE (TOM p459-460; DMR p494-496, p503)",
                [("CONDENSING OSTEITIS", lambda x, y: _jaw16(x, y) + _oval(x, y + 24, 21, 15, "#f1f5f9", "none", 0) + _teeth16(x, y - 2, t) + _oval(x + 5, y - 14, 5, 5, "#1c1917"), ["Carious, non-vital first molar, under 20", ("Endodontic treatment", _YEL)]),
                 ("DIFFUSE SCLEROSING", lambda x, y: _jaw16(x, y) + "".join(_oval(x + a, y + b, 13, 8, c, "none", 0) for a, b, c in ((-62, 14, "#f1f5f9"), (-40, 26, _INK), (-24, 12, "#f1f5f9"), (-10, 32, "#f1f5f9"), (6, 14, _INK), (24, 28, "#f1f5f9"), (44, 14, "#f1f5f9"), (54, 32, _INK))), ["Older woman, edentulous mandible", ("Remove foci; biopsy mosaic", _YEL)]),
                 ("OSTEOSCLEROSIS", lambda x, y: _jaw16(x, y) + _oval(x - 11, y + 28, 12, 9, "#f1f5f9", "none", 0) + _teeth16(x, y - 2, t), ["Healthy vital premolar, 2 mm to 2 cm", ("No symptoms", _YEL)])],
                [("Hypercementosis: inside the ligament space", "#38bdf8"), ("Cemental dysplasia: lucent halo", "#a78bfa"), ("Projected opacity: SLOB", "#f59e0b")],
                [("Bone scar: condensing osteitis left after the infection has gone", _WHT)])


def _svg_m16_garre():
    arch = lambda x, y, k=0: f"M{x - 74 - k} {y - 50} Q{x - 72 - k} {y + 40 + k} {x} {y + 46 + k} Q{x + 72 + k} {y + 40 + k} {x + 74 + k} {y - 50}"

    def onion(x, y):
        s = _path(arch(x, y), "#64748b", 24) + "".join(_path(f"M{x + 34 + k * 6} {y + 38 + k * 5} Q{x + 82 + k * 7} {y + 22} {x + 86 + k * 5} {y - 36}", "#f8fafc", 2.5) for k in range(4))
        return s + "".join(_oval(x + a, y + b, 9, 8, "#e2e8f0", "#475569") for a, b in ((74, -40), (71, -18), (60, 10), (-74, -40), (-71, -18), (-60, 10), (-34, 34), (34, 34), (0, 42))) + _oval(60, 0, 0, 0, "none") + _oval(x + 60, y + 10, 5, 5, "#1c1917") + _t(x, y - 20, "carious molar", _YEL, 10) + _line(x + 34, y - 16, x + 56, y + 4, _YEL)

    def sun(x, y):
        return _bone(x - 90, y + 8, 180, 34) + _path(f"M{x - 60} {y + 8} Q{x} {y - 8} {x + 60} {y + 8}", "#94a3b8", 1.5, "#475569") + "".join(_line(x + a, y + 4 - (6 - abs(a) / 10), x + a * 1.5, y - 44 + abs(a) * 0.35, "#f8fafc") for a in range(-50, 51, 10))

    def infant(x, y):
        return _face(x, y, 1.0) + _glow(x + 20, y + 10, 24, 16) + _glow(x + 18, y - 16, 14, 8, "#f97316", 0.75)
    return _m12("GARRE'S OSTEOMYELITIS AND INFANTILE OSTEOMYELITIS (TOM p459-461; DMR p498, p504)",
                [("GARRE: ONION SKIN", onion, ["Hard, painless, lower border at the first molar", ("Under 30 years, male", _YEL)]), ("EWING: SUN RAY", sun, ["Rapid growth, lip paresthesia", ("Also osteosarcoma", _YEL)]), ("INFANTILE", infant, ["Maxilla, few weeks old; swollen eyelid, fever", ("Blood, finger, mucous bulb, nipple", _YEL)])],
                [("Active periosteum", "#10b981"), ("Mild infection", "#f59e0b"), ("Balance of host and germ", "#38bdf8")],
                [("The three boxes are the conditions for Garre's; endodontics or extraction cures it", _WHT)])


def _svg_m16_specific():
    def act(x, y):
        return _face(x, y, 0.95) + "".join(_oval(x + a, y + b, 10, 8, "#7e22ce", "#fca5a5") for a, b in ((34, 34), (22, 48), (42, 20))) + _dots([(x + 30, y + 64), (x + 38, y + 60), (x + 22, y + 66)], 3, _PUS)

    def orn(x, y):
        s = _jaw16(x, y, 0.95) + _path(f"M{x - 60} {y - 62} L{x - 16} {y + 6} M{x - 36} {y - 62} L{x - 4} {y + 6} M{x - 12} {y - 62} L{x + 8} {y + 6}", _YEL, 2, "none", "6,4")
        return s + _oval(x - 6, y + 20, 30, 14, _INK, "none", 0) + _path(f"M{x - 18} {y + 18} L{x} {y + 14} L{x + 8} {y + 24} L{x - 10} {y + 27} Z", "#f8fafc", 1, "#f8fafc")

    def ten(x, y):
        return _jaw16(x, y, 0.95) + _path(f"M{x + 40} {y - 62} L{x + 72} {y - 62} L{x + 66} {y + 34} L{x + 26} {y + 34} Z", "#fca5a5", 1.5, "#991b1b") + _oval(x + 14, y + 26, 18, 12, "#f1f5f9", "none", 0) + _oval(x + 14, y + 26, 7, 5, _INK, "none", 0) + _t(x - 36, y - 40, "masseter overuse", _RED, 10)

    def sap(x, y):
        return _oval(x, y - 46, 12, 14, "#5b6b86") + _path(f"M{x - 40} {y - 24} H{x + 40} L{x + 30} {y + 56} H{x - 30} Z", "#cbd5e1", 1.5, "#5b6b86") + _path(f"M{x - 34} {y - 18} L{x - 4} {y - 12} M{x + 34} {y - 18} L{x + 4} {y - 12}", "#ef4444", 5) + _path(f"M{x} {y - 10} V{y + 26}", "#ef4444", 6) + "".join(_path(f"M{x - 26} {y + 2 + k * 12} Q{x} {y + 10 + k * 12} {x + 26} {y + 2 + k * 12}", "#e2e8f0", 1.5) for k in range(3))
    return _m12("SPECIFIC AND RELATED BONE LESIONS (TOM p461-463; DMR p505-506)",
                [("ACTINOMYCOSIS", act, ["Lumpy jaw, sulphur granules", ("Penicillin 10-20 million units, 3-4 months", _YEL)]), ("RADIATION", orn, ["40 to 80 Gy; obliterative arteritis", ("Radiation, trauma, infection", _YEL)]), ("TENDOPERIOSTITIS", ten, ["Pain, cheek swelling, trismus", ("Splint, relaxation", _YEL)]), ("SAPHO", sap, ["Chest wall, clavicle, ribs; pustules, acne", ("Anti-inflammatory drugs", _YEL)])],
                [("Tuberculosis: always blood borne, rare in jaws", "#38bdf8"), ("No film sign names the germ", "#f59e0b")],
                [("SAPHO: synovitis, acne, pustulosis, hyperostosis, osteitis", _WHT)], cap=92)


def _svg_m16_sp_max():
    p = _open14(470, "SPACES OF THE UPPER FACE (TOM p463-465)")
    p.append(_panel(24, 50, 400, 330, "PROFILE") + _prof(230, 220, 2.1))
    for x, y, a, b, c, n in [(138, 226, 15, 20, "#facc15", "1"), (192, 256, 32, 30, "#38bdf8", "2"), (278, 262, 22, 34, "#10b981", "3"), (226, 196, 22, 15, "#ef4444", "4")]:
        p.append(_glow(x, y, a, b, c, 0.75) + _t(x, y + 5, n, _INK, 14, weight="700"))
    for i, (a, b, d, c) in enumerate([("1 CANINE", "Canine fossa, under the lip elevators", "Nasolabial fold lost; may reach the orbit", "#facc15"), ("2 BUCCAL", "Buccinator to cheek skin; fat pad, Stensen's duct", "Dome from lower border to zygomatic arch; little trismus", "#38bdf8"), ("3 PAROTID", "Split investing fascia; gland, nodes, external carotid", "Ear lobule everted, no trismus, pus on milking", "#10b981"), ("4 INFRATEMPORAL", "Behind the maxilla; pterygoid plexus, maxillary artery", "Trismus; swelling at sigmoid notch and tuberosity", "#ef4444")]):
        y = 50 + i * 84
        p.append(f'<rect x="436" y="{y}" width="440" height="78" rx="8" fill="{_PANEL}" stroke="{c}" stroke-width="1.5"/>' + _t(656, y + 22, a, c, 12, weight="700") + _t(656, y + 43, b, "#e2e8f0", 10.5) + _t(656, y + 63, d, _YEL, 10.5))
    p.append(_t(450, 410, "Infratemporal to brain: pterygoid plexus, inferior orbital fissure, inferior ophthalmic vein,", _WHT, 11) + _t(450, 428, "superior orbital fissure, cavernous sinus", _WHT, 11) + _t(450, 454, "Parotid breaks into the lateral pharyngeal space, where its deep fascia is thin", _YEL, 11) + '</svg>')
    return "".join(p)


def _svg_m16_sp_man():
    p = _open14(490, "SPACES OF THE FLOOR OF THE MOUTH (TOM p465-467)")
    p.append(_panel(24, 50, 520, 340, "CORONAL SECTION AT THE MOLARS"))
    p.append(_path("M110 210 Q284 96 458 210 L440 238 Q284 220 128 238 Z", "#fda4af", 2, "#be5a6e") + _t(284, 190, "TONGUE", "#fff1f2", 13, weight="700"))
    for k in (-1, 1):
        x = 284 + k * 186
        p.append(_path(f"M{x - 20} 210 H{x + 20} Q{x + 24} 290 {x} 322 Q{x - 24} 290 {x - 20} 210 Z", "#e2e8f0", 3, "#475569") + _tooth(x, 212, 50, s=1.4))
        p.append(_path(f"M{x - k * 24} 238 Q{284 + k * 90} 232 {284 + k * 20} 246 L{284 + k * 22} 294 Q{284 + k * 100} 288 {x - k * 22} 264 Z", "#7dd3fc", 1.5, "#0369a1") + _path(f"M{x - k * 20} 278 Q{284 + k * 110} 304 {284 + k * 22} 310 L{284 + k * 34} 340 Q{284 + k * 120} 360 {x - k * 4} 326 Z", "#fde68a", 1.5, "#a16207"))
        p.append(_t(284 + k * 98, 268, "sublingual", "#e0f2fe", 11) + _t(284 + k * 108, 334, "submandibular", "#fef3c7", 11))
    p.append(_path("M120 270 Q220 304 284 304 Q348 304 448 270", "#ef4444", 7) + _t(284, 330, "mylohyoid", _RED, 10.5) + _t(284, 376, "above: sublingual, below: submandibular", _YEL, 11))
    p.append(_panel(556, 50, 320, 190, "SUBMENTAL, FROM BELOW") + _path("M600 220 Q600 90 716 88 Q832 90 832 220", "#94a3b8", 15) + _path("M700 104 L650 214 H782 L732 104 Z", "#fde68a", 1.5, "#a16207") + _path("M700 104 L648 216 M732 104 L784 216", "#ef4444", 8) + _t(716, 166, "nodes", "#fef3c7", 11) + _dots([(698, 184), (716, 188), (734, 184)], 5, "#a7f3d0") + _t(716, 230, "hyoid; digastric on each side", _WHT, 10))
    p.append(_panel(556, 250, 320, 140, "SOURCE AND SIGN") + _wrap(716, 294, ["Submental: firm swollen chin", "Submandibular: lower 2nd, 3rd molars; near the angle", "Sublingual: floor of mouth; tongue raised late", ("All three on both sides: Ludwig's angina", _YEL)], 56, 10.5, 15, 7))
    _strip(p, 404, [("Body of mandible: outer plate, labial sulcus", "#38bdf8"), ("Inner plate: floor of mouth", "#38bdf8"), ("Below mylohyoid line: skin", "#38bdf8")])
    p.append(_t(450, 466, "Periosteum fixed at the lower border keeps infection of the body out of the neck", _WHT, 11) + '</svg>')
    return "".join(p)


def _svg_m16_sp_phar():
    p = _open14(520, "MASTICATOR AND PHARYNGEAL SPACES, HORIZONTAL SECTION (TOM p467-469)")
    p.append(_panel(24, 50, 470, 390, "RIGHT SIDE, SEEN FROM BELOW"))
    p.append(_oval(420, 196, 46, 62, "#1e293b", "#f9a8d4", 5) + _t(420, 200, "PHARYNX", "#f9a8d4", 11, weight="700") + _path("M364 304 H478 V400 H364 Z", "#94a3b8", 1.5, "#475569") + _t(421, 356, "VERTEBRA", _WHT, 10.5) + _path("M360 290 H480", "#cbd5e1", 4))
    p.append(f'<rect x="366" y="266" width="112" height="18" rx="5" fill="#ef4444"/>' + _path("M128 110 L152 104 L178 290 L148 296 Z", "#e2e8f0", 3, "#64748b") + _path("M60 126 Q42 210 82 290 L120 284 L100 116 Z", "#fca5a5", 1.5, "#991b1b") + _path("M206 122 L262 118 L254 288 L216 280 Z", "#fca5a5", 1.5, "#991b1b"))
    p.append(_path("M106 114 L122 111 L142 296 L126 290 Z", "#fde047", 1, "#ca8a04") + _path("M160 108 L200 122 L210 280 L184 290 Z", "#7dd3fc", 1, "#0284c7") + _path("M270 122 Q330 124 360 150 Q350 210 362 262 L300 330 L262 292 Z", "#86efac", 1, "#15803d"))
    p.append(_oval(300, 296, 11, 11, "#dc2626", "#fecaca") + _oval(322, 278, 11, 11, "#2563eb", "#bfdbfe") + _path("M196 318 Q240 306 262 330 Q250 384 200 380 Q170 352 196 318 Z", "#fde68a", 1.5, "#92704a") + _t(222, 350, "parotid", "#fff7ed", 10))
    p.append(_t(78, 210, "masseter", "#fff1f2", 9.5) + _t(152, 312, "ramus", _WHT, 10) + _t(234, 196, "medial", "#fff1f2", 9.5) + _t(234, 209, "pterygoid", "#fff1f2", 9.5))
    for x, y, n in ((123, 160, "1"), (186, 170, "2"), (312, 190, "3"), (421, 275, "4")):
        p.append(_oval(x, y, 10, 10, _INK, _YEL, 1.5) + _t(x, y + 4, n, _YEL, 11, weight="700"))
    p.append(_t(258, 424, "red: carotid; blue: jugular", "#94a3b8", 10))
    for i, (a, b, c) in enumerate([("1 SUBMASSETERIC", ["Trismus, opening half a centimeter", "Wall behind the tonsil not swollen"], "#facc15"), ("2 PTERYGOMANDIBULAR", ["No external swelling; half of soft palate bulges", "Inferior alveolar nerve inside"], "#38bdf8"), ("3 LATERAL PHARYNGEAL", ["Inverted cone, skull to hyoid; IX, X, XII", "Tonsil to midline; jugular clot, carotid erosion"], "#22c55e"), ("4 RETROPHARYNGEAL", ["Danger space: skull base to mediastinum", "Children under 5; stiff neck"], "#ef4444"), ("TEMPORAL", ["Superficial and deep to temporalis", "With buccal space: dumb-bell shape"], "#a78bfa")]):
        y = 50 + i * 79
        p.append(f'<rect x="506" y="{y}" width="370" height="73" rx="8" fill="{_PANEL}" stroke="{c}" stroke-width="1.5"/>' + _t(691, y + 21, a, c, 11.5, weight="700") + _wrap(691, y + 41, b, 60, 10.5, 15, 3))
    p.append(_t(450, 470, "Medial extension: 3 to 4, then down to the mediastinum", _YEL, 11.5) + _t(450, 496, "Posterior compartment of space 3 presents as septicemia", _WHT, 11) + '</svg>')
    return "".join(p)


def _svg_m16_sp_mgmt():
    def lump(x, y):
        return _path(f"M{x - 100} {y - 52} H{x + 100} V{y - 10} Q{x + 80} {y + 6} {x + 56} {y + 6} Q{x + 40} {y + 58} {x - 6} {y + 58} Q{x - 50} {y + 54} {x - 60} {y + 6} Q{x - 86} {y + 2} {x - 100} {y - 10} Z", "#fca5a5", 2, "#7f1d1d") + _oval(x - 4, y + 16, 40, 28, _PUS, "#fde68a", 1.5)

    def site(x, y):
        return lump(x, y) + _path(f"M{x + 22} {y + 28} L{x + 50} {y + 46} M{x + 50} {y + 26} L{x + 24} {y + 48}", "#ef4444", 3) + _path(f"M{x - 28} {y + 58} H{x + 14}", "#22c55e", 5) + _t(x + 82, y + 40, "points here", _RED, 9.5) + _t(x - 66, y + 60, "cut", _GRN, 10.5)

    def forc(x, y):
        return lump(x, y) + _path(f"M{x - 10} {y + 62} L{x - 24} {y + 14} M{x + 2} {y + 62} L{x + 16} {y + 14}", "#e2e8f0", 4) + _path(f"M{x + 46} {y - 46} L{x + 40} {y + 44}", "#fde047", 4) + _t(x + 74, y - 34, "nerve", "#fde047", 10)

    def root(x, y):
        return _bone(x - 80, y - 56, 160, 64) + _tooth(x, y - 44, 38, s=1.3) + _oval(x, y + 2, 12, 9, _PUS) + _path(f"M{x} {y + 10} V{y + 56}", _PUS, 8) + _t(x + 58, y + 36, "drain", _WHT, 10) + _arr(x + 30, y + 56, x + 30, y + 12)
    return _m12("INCISION AND DRAINAGE OF A SPACE INFECTION (TOM p469)",
                [("1. WHERE TO CUT", site, ["Most dependent part, healthy skin", ("Not at the pointing, necrotic center", _YEL)]), ("2. BLUNT DISSECTION", forc, ["Sinus forceps: enter closed, open, withdraw open", ("Spread parallel to vital structures", _YEL)]), ("3. REACH THE SOURCE", root, ["Up to the alveolar process over the root", ("Extract the offending tooth", _YEL)])],
                [("Antibiotic, usually combined", "#38bdf8"), ("Fluids, nutrition", "#10b981"), ("Ring block, sterile drape", "#a78bfa")],
                [("Drain to stop burrowing and to prevent airway loss or erosion of a great vessel", _WHT)], cap=80)


def _svg_m16_cst():
    p = _open14(520, "CAVERNOUS SINUS AND INTRACRANIAL SPREAD (TOM p469-471)")
    p.append(_panel(24, 50, 440, 260, "CORONAL SECTION OF THE CAVERNOUS SINUS"))
    p.append(_oval(244, 156, 36, 24, "#a78bfa", "#ddd6fe") + _t(244, 160, "pituitary", _INK, 10.5, weight="700") + _path("M196 190 H292 V286 H196 Z", "#94a3b8", 1.5, "#475569") + _t(244, 244, "sphenoid", _WHT, 10.5))
    for k in (-1, 1):
        p.append(_path(f"M{244 + k * 52} 118 L{244 + k * 134} 134 L{244 + k * 138} 276 L{244 + k * 54} 282 Z", "#93c5fd", 2, "#1d4ed8") + _oval(244 + k * 82, 196, 19, 19, "#dc2626", "#fecaca", 2) + _oval(244 + k * 104, 226, 8, 8, "#fde047"))
        p.append("".join(_oval(244 + k * 127, yy, 8, 8, "#fde047") for yy in (148, 178, 222, 256)))
    p.append(_path("M192 122 Q244 100 296 122", "#1d4ed8", 9) + _t(244, 98, "intercavernous: to the other eye", "#93c5fd", 10) + _t(326, 200, "ICA", "#fff1f2", 9.5) + _t(348, 246, "VI", _YEL, 10.5, weight="700"))
    p.append("".join(_t(402, yy + 4, n, _YEL, 10.5, weight="700") for yy, n in ((148, "III"), (178, "IV"), (222, "V1"), (256, "V2"))))
    p.append(_panel(476, 50, 400, 260, "TWO WAYS UP"))
    for i, (a, b) in enumerate([("Anterior teeth", ["canine space", "facial, angular veins", "ophthalmic veins"]), ("Premolars, molars", ["buccal plate, antrum", "pterygopalatine space", "inferior orbital fissure"])]):
        x = 486 + i * 192
        p.append(_box(x, 84, 186, 30, a, "#f59e0b", 11.5) + "".join(_arr(x + 93, 114 + j * 48, x + 93, 132 + j * 48) + _box(x, 132 + j * 48, 186, 28, t, "#38bdf8", 10.5) for j, t in enumerate(b)))
    p.append(_box(526, 272, 300, 30, "CAVERNOUS SINUS THROMBOSIS", "#ef4444", 11.5) + _line(579, 256, 620, 272, "#ef4444") + _line(771, 256, 730, 272, "#ef4444"))
    for i, (h, ls, c) in enumerate([("CAVERNOUS SINUS", ["Spiking fever, proptosis, chemosis", "III, IV, VI palsy; other eye follows", "Chloramphenicol 1 g IV 6 hourly"], "#ef4444"), ("MENINGITIS", ["Kernig (knee), Brudzinski (neck, leg, cheek)", "Lumbar puncture", "Cefotaxime 2 g IV 4 hourly"], "#38bdf8"), ("BRAIN ABSCESS", ["Headache, papilledema, convulsions", "CT, radionuclide scan", "Catheter through a bur hole"], "#a78bfa"), ("ORBIT", ["Swelling, loss of acuity, diplopia", "May end in blindness", "Early antibiotics and surgery"], "#10b981")]):
        x = 24 + i * 215
        p.append(f'<rect x="{x}" y="324" width="206" height="136" rx="8" fill="{_PANEL}" stroke="{c}" stroke-width="1.5"/>' + _t(x + 103, 346, h, c, 12, weight="700") + _wrap(x + 103, 370, ls, 34, 10.5, 15, 6))
    p.append(_t(450, 490, "Commonest organism in cavernous sinus thrombosis: Staphylococcus aureus. CSF: neutrophils, low glucose, high protein", _WHT, 11) + '</svg>')
    return "".join(p)


def _svg_m16_media():
    def path(x, y):
        return _path(f"M{x - 60} {y - 62} H{x + 50} L{x + 36} {y - 10} H{x + 80} V{y + 62} H{x - 80} V{y - 10} H{x - 34} Z", "#cbd5e1", 1.5, "#5b6b86") + _oval(x + 6, y + 34, 30, 22, "#7f1d1d", "#fca5a5") + _path(f"M{x - 30} {y - 46} Q{x + 26} {y - 40} {x + 12} {y + 26}", _PUS, 6) + _arr(x + 13, y + 14, x + 11, y + 30) + _t(x - 72, y - 46, "molar", _WHT, 9.5) + _t(x - 52, y + 38, "mediastinum", "#fecaca", 9)

    def shock(x, y):
        s = ""
        for k, c, h, a, b in ((-1, "#ef4444", "WARM", "dry warm skin", "output normal"), (1, "#38bdf8", "COLD", "clammy, drowsy", "output low")):
            s += f'<rect x="{x + k * 60 - 54}" y="{y - 56}" width="108" height="112" rx="8" fill="{_INK}" stroke="{c}" stroke-width="2"/>' + _t(x + k * 60, y - 34, h, c, 13, weight="700") + _wrap(x + k * 60, y - 10, [a, b, "resistance " + ("low" if k < 0 else "high")], 20, 10.5, 15, 8)
        return s

    def nf(x, y):
        s = "".join(f'<rect x="{x - 110}" y="{y + a}" width="220" height="{h}" fill="{c}"/>' for a, h, c in ((-52, 16, "#f9a8d4"), (-36, 34, "#fde68a"), (-2, 14, "#1c1917"), (12, 44, "#991b1b")))
        s += _path(f"M{x - 60} {y - 36} H{x + 60} V{y - 2} H{x - 60} Z", "none", 0, "#44403c") + f'<rect x="{x - 40}" y="{y - 52}" width="80" height="16" fill="#64748b"/>'
        return s + _t(x, y - 40, "grey skin", "#f8fafc", 9.5) + _t(x, y - 15, "dead fat", "#f8fafc", 10) + _t(x, y + 9, "dead fascia", "#fca5a5", 10) + _t(x, y + 38, "muscle spared", "#fff1f2", 10.5)
    return _m12("MEDIASTINITIS, SEPTIC SHOCK, NECROTIZING FASCIITIS (TOM p472-473)",
                [("DESCENDING INFECTION", path, ["Lateral pharyngeal, then visceral space", ("Chest pain, severe dyspnea", _YEL)]), ("SEPTIC SHOCK", shock, ["Hyperdynamic versus gram-negative", ("Mortality above 50 percent", _YEL)]), ("NECROTIZING FASCIITIS", nf, ["Meleney 1924; red-blue to grey in 36 hours", ("Pain first, then numb skin", _YEL)])],
                [("Airway, drain fully, CT", "#38bdf8"), ("Antibiotics and fluids", "#10b981"), ("Extensive debridement", "#ef4444")],
                [("Bacteremia: bacteria in blood. Septicemia: overwhelming proliferation with toxins", _WHT), ("Commonest cause of death in deep space infection: erosion of the internal carotid artery", _WHT)])


def _svg_m16_focal():
    p = _open14(470, "ORAL FOCI AND FOCAL INFECTION (TOM p475-476)")
    p.append(_panel(300, 50, 300, 330, "ORAL FOCUS") + _bone(330, 200, 240, 150) + _oval(450, 316, 22, 17, _PUS, "#fde68a") + _tooth(450, 202, 100, s=2.6) + _path("M450 170 V290", "#1c1917", 5) + _path("M416 200 L430 262", "#ef4444", 6))
    for x, y, n in ((492, 316, "1"), (468, 176, "2"), (406, 232, "3")):
        p.append(_oval(x, y, 10, 10, _INK, _YEL, 1.5) + _t(x, y + 4, n, _YEL, 11, weight="700"))
    p.append(_t(450, 104, "1 periapical lesion  2 infected canal", _WHT, 10.5) + _t(450, 120, "3 periodontal disease", _WHT, 10.5) + _t(450, 372, "organisms or toxins, by blood or lymph", _YEL, 10.5))
    for i, (h, d, c) in enumerate([("HEART VALVE", "Endocarditis: without doubt related", "#ef4444"), ("JOINT", "Points for and against", "#f59e0b"), ("EYE", "Many observations, also disputed", "#f59e0b"), ("SKIN", "Eczema, urticaria: sensitization", "#f59e0b"), ("STOMACH", "Swallowed organisms: some workers", "#94a3b8"), ("KIDNEY", "Little relationship", "#94a3b8")]):
        left = i < 3
        x, y = (24 if left else 636), 60 + (i % 3) * 108
        p.append(f'<rect x="{x}" y="{y}" width="240" height="88" rx="8" fill="{_PANEL}" stroke="{c}" stroke-width="1.5"/>' + _t(x + 120, y + 32, h, c, 12.5, weight="700") + _t(x + 120, y + 58, d, "#e2e8f0", 10.5) + (_arr(298, y + 44, 268, y + 44, c) if left else _arr(602, y + 44, 632, y + 44, c)))
    _strip(p, 392, [("Streptococcus viridans", "#3b82f6"), ("Extraction pumps organisms into capillaries", "#3b82f6"), ("Antibiotic cover in valve disease", "#10b981")])
    p.append(_t(450, 454, "Most granulomas are sterile, so they are unlikely foci", _WHT, 11) + '</svg>')
    return "".join(p)


def _svg_m16_pits():
    p = _open14(470, "PITS, FISTULAE AND SINUSES (TOM p476)")
    p.append(_panel(24, 50, 420, 330, "PALATE"))
    p.append(_path("M104 350 Q92 96 234 92 Q376 96 364 350 Z", "#fecdd3", 2, "#be5a6e") + "".join(_oval(x, y, 15, 12, "#e2e8f0", "#64748b") for x, y in ((104, 316), (102, 280), (105, 244), (112, 208), (126, 174), (148, 144), (176, 120), (208, 106), (260, 106), (292, 120), (320, 144), (342, 174), (356, 208), (363, 244), (366, 280), (364, 316))))
    p.append(_oval(234, 134, 8, 12, "#fda4af", "#fff1f2") + _dots([(220, 140), (248, 140)], 4, _INK) + _path("M130 292 Q234 270 338 292", "#fff1f2", 1.5, "none", "5,4") + _dots([(226, 306), (242, 306)], 4.5, _INK) + _oval(284, 216, 17, 13, _INK, "#ef4444", 3))
    p.append(_t(234, 168, "patent ducts", "#fff1f2", 10.5) + _t(284, 246, "oronasal fistula", "#fff1f2", 10.5) + _t(234, 328, "foveae palatini", "#fff1f2", 10.5) + _t(234, 266, "junction of hard and soft palate", "#fff1f2", 9))
    p.append(_panel(456, 50, 420, 330, "NECK") + _prof(640, 180, 1.7) + _path("M664 188 L596 366", "#fca5a5", 20) + _path("M560 364 H780", "#e2e8f0", 9) + _dots([(604, 312)], 6, _INK) + _oval(604, 312, 8, 8, "none", _YEL, 2))
    p.append(_line(596, 312, 548, 312, _YEL) + _t(508, 304, "second branchial", _YEL, 10.5) + _t(508, 319, "arch sinus", _YEL, 10.5) + _t(738, 304, "sternocleido-", _RED, 10.5) + _t(738, 319, "mastoid", _RED, 10.5) + _t(824, 369, "clavicle", _WHT, 10))
    _strip(p, 392, [("Foveae: clear mucus on blowing", "#10b981"), ("Fistula: food in nose, nasal speech", "#ef4444"), ("Branchial sinus: familial, first year", "#f59e0b")])
    p.append(_t(450, 454, "Draining cyst: pain stops when it perforates. Post-surgical pit: dead space left at closure", _WHT, 11) + '</svg>')
    return "".join(p)


REGISTRY.update({
    "om_m16_host_defense": _svg_m16_defense,
    "om_m16_spread_anatomy": _svg_m16_spread,
    "om_m16_diagnosis_principles": _svg_m16_principles,
    "om_m16_sequelae_imaging": _svg_m16_imaging,
    "om_m16_apical_periodontitis": _svg_m16_periodontitis,
    "om_m16_periapical_abscess": _svg_m16_abscess,
    "om_m16_granuloma": _svg_m16_granuloma,
    "om_m16_scar_periapical_cyst": _svg_m16_scar,
    "om_m16_pericoronitis": _svg_m16_pericoronitis,
    "om_m16_cellulitis": _svg_m16_cellulitis,
    "om_m16_ludwigs_angina": _svg_m16_ludwig,
    "om_m16_impetigo_erysipelas": _svg_m16_impetigo,
    "om_m16_pyostomatitis": _svg_m16_pyo,
    "om_m16_pulp_polyp_necrosis": _svg_m16_polyp,
    "om_m16_pulp_calcifications": _svg_m16_stones,
    "om_m16_osteomyelitis_pathogenesis": _svg_m16_om_path,
    "om_m16_osteomyelitis_clinical": _svg_m16_om_clin,
    "om_m16_osteomyelitis_management": _svg_m16_om_mgmt,
    "om_m16_sclerosing_osteomyelitis": _svg_m16_sclerosing,
    "om_m16_garre_infantile": _svg_m16_garre,
    "om_m16_specific_osteomyelitis": _svg_m16_specific,
    "om_m16_spaces_maxillary": _svg_m16_sp_max,
    "om_m16_spaces_mandibular": _svg_m16_sp_man,
    "om_m16_spaces_masticator_pharyngeal": _svg_m16_sp_phar,
    "om_m16_space_management": _svg_m16_sp_mgmt,
    "om_m16_intracranial_orbit": _svg_m16_cst,
    "om_m16_mediastinitis_septicemia_nf": _svg_m16_media,
    "om_m16_focal_infection": _svg_m16_focal,
    "om_m16_pits_fistulae": _svg_m16_pits,
})

LAYMAN_ANALOGIES.update({
    "om_m16_host_defense": {"title": "A Weighing Balance", "analogy": "Number and virulence of microbes sit on one pan, host resistance on the other. Take weight off the host pan (diabetes, steroids, malnutrition) and even a few microbes tip it."},
    "om_m16_spread_anatomy": {"title": "Water Behind a Wall", "analogy": "Pus is water behind a wall. It leaks at the thinnest brick (thin cortical plate), and the muscle outside is a shelf: water above the shelf runs one way, water below it runs the other."},
    "om_m16_diagnosis_principles": {"title": "Fire Brigade Order", "analogy": "First keep the exit open (airway), check how big the fire is (vital signs), bring water (fluids), spray early without waiting for the inquiry report (empiric antibiotic), then break the wall to let the smoke out (drainage)."},
    "om_m16_sequelae_imaging": {"title": "Damp in a Wall", "analogy": "A leaking pipe shows no stain on day one. First the paint line lifts (ligament space), then the plaster edge goes (lamina dura), then a hole appears (bone loss). A slow old leak is walled around with cement (sclerosis)."},
    "om_m16_apical_periodontitis": {"title": "Phoenix from the Ashes", "analogy": "The old lesion lay like cold ash at the root tip. A gust of new bacteria sets it alight, and the phoenix rises: old bone loss on the film, fresh fire in the patient."},
    "om_m16_periapical_abscess": {"title": "Pressure Cooker", "analogy": "Pus under pressure in unyielding bone is a sealed cooker, so pain is worst before swelling. When the valve opens (the sinus), the whistle stops and the pain drops."},
    "om_m16_granuloma": {"title": "A Security Cordon", "analogy": "The apex keeps leaking toxins, so the body posts guards around it. The cordon of granulation tissue does not stop the leak; it only holds the crowd. Seal the leak (root canal) and the guards go home."},
    "om_m16_scar_periapical_cyst": {"title": "A Healed Cut", "analogy": "Bone usually heals like new skin. Sometimes the cut heals as a scar: strong and harmless, but it still looks different. On the film the scar is dark because fibrous tissue has no calcium."},
    "om_m16_pericoronitis": {"title": "Food Under a Carpet", "analogy": "The operculum is a loose carpet edge. Crumbs and germs collect beneath, and the upper molar stamps on it at each bite. Lift the carpet, clean below, and stop the stamping."},
    "om_m16_cellulitis": {"title": "Ink on Wet Tissue Paper", "analogy": "An abscess is ink in a bottle: one place, a wall round it. Cellulitis is ink on wet tissue paper: enzymes dissolve the fibers and the stain runs in all directions with no edge."},
    "om_m16_ludwigs_angina": {"title": "A Swelling Floor in a Small Room", "analogy": "The tongue lives in a small room. When the floor swells up, the tongue is pushed against the ceiling and the back door, and the back door is the airway."},
    "om_m16_impetigo_erysipelas": {"title": "Honey and Fire", "analogy": "Impetigo is honey spilt on the skin: golden, sticky, on children. Erysipelas is a grass fire: a sharp raised burning edge that marches outward with fever."},
    "om_m16_pyostomatitis": {"title": "The Mouth as a Window", "analogy": "The bowel is a closed room; the mouth is its window. Smoke at the window (pustules and folds) is put out by treating the fire in the room."},
    "om_m16_pulp_polyp_necrosis": {"title": "A Plant Through a Crack", "analogy": "Give a young, well-watered root an open skylight and it grows out through it: that is the pulp polyp. Cut off the water and it dies and goes brown: that is necrosis."},
    "om_m16_pulp_calcifications": {"title": "Pearls and Sand", "analogy": "A false denticle is a pearl, laid down in layers around a speck. Diffuse calcification is sand settled in streaks along the pipes."},
    "om_m16_osteomyelitis_pathogenesis": {"title": "A Siege", "analogy": "Pus is the besieging army. It cuts the supply roads (vessels inside), then the outer road (periosteum). The starved district dies (sequestrum), a new wall is built around it (involucrum), and rubbish is thrown out through the gates (cloacae)."},
    "om_m16_osteomyelitis_clinical": {"title": "Moths in a Blanket", "analogy": "At first the blanket looks whole though moths are inside. After ten days thin patches show, then ragged holes with islands of good cloth between them, and here and there a loose stiff scrap: the sequestrum."},
    "om_m16_osteomyelitis_management": {"title": "Clearing a Collapsed House", "analogy": "Drain the flood, carry out broken furniture (sequestrectomy), trim the jagged walls so you can see in (saucerization), take the dead front wall off (decortication), and only if nothing stands, pull it down and rebuild (resection)."},
    "om_m16_sclerosing_osteomyelitis": {"title": "Building a Wall Against a Drip", "analogy": "A slow, weak drip makes the owner thicken the wall just there: condensing osteitis. A drip along the whole corridor thickens the whole wall: diffuse sclerosing. A wall built thick for no leak at all: osteosclerosis."},
    "om_m16_garre_infantile": {"title": "Layers of an Onion", "analogy": "A mild irritant tickles the periosteum. Each time it lays down one more thin shell of bone, and the shells stack up like an onion."},
    "om_m16_specific_osteomyelitis": {"title": "A Desert Field", "analogy": "Irradiated bone is a field whose canals have dried up. It looks intact, but one wound (an extraction) and one weed (infection) and nothing grows back."},
    "om_m16_spaces_maxillary": {"title": "Rooms of a House", "analogy": "The fascia are curtains hung flat against each other. No room exists until something pushes them apart. Pus is the uninvited guest that opens one room after another through the doors between them."},
    "om_m16_spaces_mandibular": {"title": "Upstairs and Downstairs", "analogy": "The mylohyoid is the floor between two storeys. Sublingual is upstairs, submandibular downstairs, and submental is the porch in front."},
    "om_m16_spaces_masticator_pharyngeal": {"title": "The Lift Shaft", "analogy": "The lateral pharyngeal space is a lift lobby and the retropharyngeal space the lift shaft: from there infection rides from the skull base down to the chest. That is why it is called the danger space."},
    "om_m16_space_management": {"title": "Draining a Tank", "analogy": "You open the tap at the bottom of the tank, not at the top where it bulges. And you part the pipes with a blunt rod; you never saw through them."},
    "om_m16_intracranial_orbit": {"title": "The Back Stairs to the Brain", "analogy": "The face veins and pterygoid plexus are back stairs leading up to a small room beside the pituitary. Five nerves and an artery pass through that room; when it clots, the eye tells you first."},
    "om_m16_mediastinitis_septicemia_nf": {"title": "Fire Under the Carpet", "analogy": "Necrotizing fasciitis burns along the underlay (fascia) while the carpet (skin) still looks fair. By the time the carpet turns grey, the underlay is gone."},
    "om_m16_focal_infection": {"title": "Seeds from One Weed", "analogy": "The focus is the weed in the corner. Focal infection is its seeds, or its poison, blown to distant beds: joints, heart valves, eyes, skin."},
    "om_m16_pits_fistulae": {"title": "Holes in a Wall", "analogy": "Some are planned windows (fovea palatini), some were never bricked up (patent duct, branchial sinus), and some were broken through by a leak (abscess, cyst, fistula)."},
})

FLASHCARDS.update({
    "om_m16_host_defense": [{"q": "Which three factors interact in infection?", "a": "Host, environment and microbes (TOM p434)."}, {"q": "What are the three major host defenses?", "a": "Local, cellular and humoral defense (TOM p434)."}, {"q": "Which two weapons do microbes use?", "a": "Virulence and number (TOM p434)."}, {"q": "Which cells fight viruses?", "a": "T lymphocytes (TOM p434)."}, {"q": "What is exaltation?", "a": "Enhancement of virulence (TOM p435)."}],
    "om_m16_spread_anatomy": [{"q": "Which muscle decides spread from an upper canine?", "a": "Levator anguli oris (TOM p435)."}, {"q": "Which muscle decides spread from lower incisors?", "a": "Mentalis (TOM p436)."}, {"q": "How many sites are possible for the lower second molar?", "a": "Four (TOM p436)."}, {"q": "Vertical lower third molar infects which space?", "a": "Submandibular space (TOM p436)."}, {"q": "What is the path of least resistance in bone?", "a": "Along the medullary spaces (TOM p436)."}],
    "om_m16_diagnosis_principles": [{"q": "Which sign of infection is most universal?", "a": "Pain (TOM p437)."}, {"q": "What is the first step in management?", "a": "Proper assessment of the airway (TOM p437)."}, {"q": "Which temperature causes concern?", "a": "More than 103 degrees Fahrenheit (TOM p437)."}, {"q": "Which empirical antibiotic is given?", "a": "Penicillin (TOM p438)."}, {"q": "What is given in penicillin allergy?", "a": "Erythromycin (TOM p438)."}],
    "om_m16_sequelae_imaging": [{"q": "How much bone loss is needed for a radiographic change?", "a": "30 to 60 percent (TOM p438)."}, {"q": "What is the earliest radiographic sign of periapical inflammation?", "a": "Widening of the periodontal ligament space, or no change at all (DMR p483)."}, {"q": "Which rests form the radicular cyst?", "a": "Epithelial rests of Malassez (TOM p438)."}, {"q": "Which imaging is chief in head and neck infection?", "a": "Contrast enhanced helical CT (DMR p483)."}, {"q": "Does pus enhance with contrast?", "a": "No, only the abscess wall enhances (DMR p484)."}],
    "om_m16_apical_periodontitis": [{"q": "Why does the tooth feel high?", "a": "Apical edema elevates it in the socket (TOM p443)."}, {"q": "What is the only radiographic sign?", "a": "Widening of the periodontal ligament space (TOM p443)."}, {"q": "What is a phoenix abscess?", "a": "Acute exacerbation of a chronic periapical lesion (TOM p443)."}, {"q": "How does phoenix abscess look on the radiograph?", "a": "Same as chronic periapical infection (TOM p443)."}, {"q": "What is the radiographic mark of chronicity?", "a": "A band of sclerotic trabeculae (DMR p489)."}],
    "om_m16_periapical_abscess": [{"q": "What does coagulase do?", "a": "It causes fibrin deposition and inhibits phagocytosis (TOM p439)."}, {"q": "What do ice and heat do to the pain?", "a": "Ice relieves it and heat intensifies it (TOM p439)."}, {"q": "What does a sudden fall in pain mean?", "a": "Formation of a sinus (TOM p440)."}, {"q": "What is a parulis?", "a": "A mass of inflamed granulation tissue at the opening of a sinus (TOM p440)."}, {"q": "What is used to irrigate the drain?", "a": "A 1:1 mix of 3 percent hydrogen peroxide and normal saline (TOM p442)."}],
    "om_m16_granuloma": [{"q": "What is the commonest pathologic radiolucency in dentistry?", "a": "Periapical granuloma (TOM p451)."}, {"q": "Which immunoglobulin is raised?", "a": "IgG (TOM p451)."}, {"q": "What is the usual size?", "a": "Less than 1.5 cm (TOM p451; DMR p491)."}, {"q": "How does early cementoma differ?", "a": "The tooth is vital (TOM p452)."}, {"q": "What is the treatment of choice?", "a": "Root canal therapy (TOM p452)."}],
    "om_m16_scar_periapical_cyst": [{"q": "What is a periapical scar?", "a": "Dense fibrous tissue at the apex of a pulpless tooth, a possible end point of healing (TOM p452)."}, {"q": "Where is it commonest?", "a": "Anterior maxilla (TOM p452)."}, {"q": "What is the treatment of a scar?", "a": "None (TOM p452; DMR p493)."}, {"q": "What is the size range of periapical cyst?", "a": "More than 1.5 cm and less than 3 cm (DMR p493)."}, {"q": "Its border is continuous with what?", "a": "The lamina dura of the associated teeth (DMR p493)."}],
    "om_m16_pericoronitis": [{"q": "Which tooth is most often affected?", "a": "Mandibular third molar (TOM p444)."}, {"q": "What is the shape of bone loss?", "a": "Semilunar (TOM p444)."}, {"q": "Which drug and dose is commonly used?", "a": "Phenoxymethylpenicillin 250 mg four times daily (TOM p445)."}, {"q": "When is the third molar extracted?", "a": "When symptoms become subacute (TOM p445)."}, {"q": "What is folliculitis?", "a": "Infection of a successor's follicle from a chronic periapical abscess of its primary predecessor (DMR p509)."}],
    "om_m16_cellulitis": [{"q": "What is another name for cellulitis?", "a": "Phlegmon (TOM p445)."}, {"q": "Which enzymes help it spread?", "a": "Streptokinase and hyaluronidase (TOM p445)."}, {"q": "Which muscle decides upper or lower face swelling?", "a": "Buccinator (TOM p445)."}, {"q": "What is pathognomonic of superficial pus?", "a": "A superficial erythematous spot (TOM p446)."}, {"q": "Give the dose of cephalexin.", "a": "500 mg orally every 6 hours (TOM p446)."}],
    "om_m16_ludwigs_angina": [{"q": "Which spaces are involved?", "a": "Submandibular, sublingual and submental, bilaterally (TOM p447)."}, {"q": "Which teeth are commonly responsible?", "a": "Mandibular second and third molars (TOM p447)."}, {"q": "What is woody tongue?", "a": "Elevated, posteriorly enlarged, protruding tongue from sublingual involvement (TOM p447)."}, {"q": "What is bull neck?", "a": "Enlarged tender neck above the hyoid from submandibular involvement (TOM p447)."}, {"q": "What is the first step of treatment?", "a": "Maintenance of the airway (TOM p448)."}],
    "om_m16_impetigo_erysipelas": [{"q": "Which organism causes impetigo?", "a": "Streptococcus pyogenes (TOM p448)."}, {"q": "What is the characteristic appearance of impetigo?", "a": "Stuck on pustular vesicles that form golden yellow crusts (TOM p448)."}, {"q": "What is the topical treatment of choice?", "a": "Mupirocin 2 percent ointment, 3 times daily for 3-5 days (TOM p448)."}, {"q": "What is Saint Anthony's fire?", "a": "Erysipelas (TOM p449)."}, {"q": "Describe the margin of erysipelas.", "a": "Elevated, edematous, sharp border with irregular outline (TOM p449)."}],
    "om_m16_pyostomatitis": [{"q": "Pyostomatitis vegetans is the oral sign of which disease?", "a": "Inflammatory bowel disease (TOM p449)."}, {"q": "Which oral site is spared?", "a": "The tongue (TOM p449)."}, {"q": "What are snail track ulcers?", "a": "Ulcers left by ruptured pustules, which may join into larger areas of necrosis (TOM p449)."}, {"q": "What must be treated first?", "a": "The underlying gastrointestinal disease (TOM p450)."}, {"q": "Which drug controls relapse?", "a": "Dapsone (TOM p450)."}],
    "om_m16_pulp_polyp_necrosis": [{"q": "What is another name for pulp polyp?", "a": "Pulpitis aperta or chronic hyperplastic pulpitis (TOM p450)."}, {"q": "Which teeth are commonly affected?", "a": "Deciduous molars and first permanent molars (TOM p450)."}, {"q": "How is it distinguished from gingival tissue?", "a": "By tracing the stalk to the pulp chamber (TOM p450)."}, {"q": "What is the first sign of a dead pulp?", "a": "Discoloration of the tooth (TOM p474)."}, {"q": "Which pain history suggests necrosis?", "a": "Severe pain for minutes to hours, then complete sudden cessation (TOM p474)."}],
    "om_m16_pulp_calcifications": [{"q": "What are the two groups of pulp calcification?", "a": "Discrete pulp stones and diffuse calcification (TOM p474)."}, {"q": "How does a true denticle differ from a false one?", "a": "It has dentinal tubules (TOM p474)."}, {"q": "What is an interstitial denticle?", "a": "One in apposition with the wall and surrounded by secondary dentin (TOM p474)."}, {"q": "Why is caries not the accepted cause?", "a": "Calcifications are found in unerupted teeth (TOM p474)."}, {"q": "What treatment is needed?", "a": "None (TOM p475)."}],
    "om_m16_osteomyelitis_pathogenesis": [{"q": "What is the critical factor in its pathogenesis?", "a": "Compromised blood supply (TOM p453)."}, {"q": "What is a sequestrum?", "a": "A small avascular piece of necrotic bone that harbors microorganisms (TOM p453)."}, {"q": "What is an involucrum?", "a": "The shell of new bone around necrotic bone (TOM p453, p458)."}, {"q": "What are cloacae?", "a": "Holes in the involucrum through which pus escapes (TOM p453)."}, {"q": "Why is the mandible affected more?", "a": "Dense cortical plate, less vascularity and more damaging extractions (TOM p454)."}],
    "om_m16_osteomyelitis_clinical": [{"q": "What is absent in early acute osteomyelitis?", "a": "Swelling, tooth mobility and fistula (TOM p454)."}, {"q": "When do the teeth become loose?", "a": "Within 10 to 14 days (TOM p454)."}, {"q": "When do radiographic changes appear?", "a": "About 10 days after onset (TOM p455)."}, {"q": "What causes the moth eaten appearance?", "a": "Enlarged medullary spaces and widened Volkmann's canals separated by islands of normal bone (TOM p456)."}, {"q": "Why is a sequestrum radiodense?", "a": "Earlier sclerosis, calcium absorption by dead bone, and demineralization of the bone around it (TOM p456)."}],
    "om_m16_osteomyelitis_management": [{"q": "What is Regimen I?", "a": "Aqueous penicillin 2 million units IV 4 hourly plus oxacillin 1 g IV 4 hourly (TOM p457)."}, {"q": "What is the first alternative in penicillin allergy?", "a": "Clindamycin 600 mg every 6 hours, then 450 mg orally every 4 hours (TOM p457)."}, {"q": "What is saucerization?", "a": "Excision of the margins of necrotic bone (TOM p458)."}, {"q": "What is decortication?", "a": "Removal of infected cortical plates 1-2 cm beyond the area of involvement (TOM p458)."}, {"q": "What is the oxygen tension in osteomyelitis?", "a": "10-20 mm Hg against 40-45 in normal bone (TOM p458)."}],
    "om_m16_sclerosing_osteomyelitis": [{"q": "What is condensing osteitis?", "a": "Circumscribed proliferation of periapical bone from mild, long standing irritation (TOM p459)."}, {"q": "Which tooth is commonly affected?", "a": "Mandibular first molar (TOM p459)."}, {"q": "How is hypercementosis distinguished?", "a": "It lies within the lamina dura and ligament space as part of the root (TOM p460)."}, {"q": "Who gets diffuse sclerosing osteomyelitis?", "a": "Older females with an edentulous mandible (TOM p459; DMR p503)."}, {"q": "What is osteosclerosis?", "a": "Dense bone near healthy vital teeth without symptoms, a response to stress (DMR p495)."}],
    "om_m16_garre_infantile": [{"q": "Who described Garre's osteomyelitis?", "a": "Carl Garre in 1893 (TOM p460)."}, {"q": "What is the commonest jaw site?", "a": "Inferior border of the mandible in the first molar region (TOM p461)."}, {"q": "What is the classic radiographic sign?", "a": "Onion skin appearance (TOM p461)."}, {"q": "How does Ewing's sarcoma differ?", "a": "Rapid growth, sun ray appearance and lip paresthesia (TOM p461)."}, {"q": "Which jaw is affected in infantile osteomyelitis?", "a": "The maxilla (TOM p459)."}],
    "om_m16_specific_osteomyelitis": [{"q": "What is lumpy jaw?", "a": "Actinomycosis with dense bone and scarred soft tissue (TOM p461)."}, {"q": "What are sulphur granules?", "a": "Colonies of bacteria in the discharge of actinomycosis (DMR p505)."}, {"q": "What radiation dose leads to osteoradionecrosis?", "a": "40 to 80 Gy (TOM p462; DMR p505)."}, {"q": "What is the triad of osteoradionecrosis?", "a": "Radiation, trauma and infection (DMR p506)."}, {"q": "Expand SAPHO.", "a": "Synovitis, acne, pustulosis, hyperostosis and osteitis (TOM p463)."}],
    "om_m16_spaces_maxillary": [{"q": "Name the primary maxillary spaces.", "a": "Canine, buccal, infratemporal and parotid (TOM p463)."}, {"q": "What is the sign of canine space infection?", "a": "Obliteration of the nasolabial fold (TOM p463)."}, {"q": "What are the contents of the buccal space?", "a": "Buccal fat pad, Stensen's duct, anterior facial artery, transverse facial artery and vein (TOM p464)."}, {"q": "Which sign points to the parotid space?", "a": "Eversion of the ear lobule without trismus (TOM p464)."}, {"q": "How does infratemporal infection reach the cavernous sinus?", "a": "By the pterygoid plexus, inferior orbital fissure, inferior ophthalmic vein and superior orbital fissure (TOM p465)."}],
    "om_m16_spaces_mandibular": [{"q": "Which muscle separates the sublingual and submandibular spaces?", "a": "Mylohyoid (TOM p466-467)."}, {"q": "Where is the submental space?", "a": "Midline, between the symphysis menti and hyoid bone (TOM p466)."}, {"q": "Which teeth infect the submandibular space?", "a": "Mandibular second and third molars (TOM p466)."}, {"q": "What forms the roof of the sublingual space?", "a": "Mucous membrane of the floor of the mouth (TOM p467)."}, {"q": "What is the late sign of sublingual infection?", "a": "Elevation of the tongue (TOM p467)."}],
    "om_m16_spaces_masticator_pharyngeal": [{"q": "How far can the mouth open in submasseteric infection?", "a": "Only about half a centimeter (TOM p467)."}, {"q": "How is it told from lateral pharyngeal infection?", "a": "The lateral pharyngeal wall behind the tonsil is not swollen (TOM p467)."}, {"q": "What gives a dumb-bell swelling?", "a": "Temporal with buccal space infection, with no swelling over the zygomatic arch (TOM p468)."}, {"q": "What is the external sign of pterygomandibular infection?", "a": "None; half of the soft palate bulges intraorally (TOM p468)."}, {"q": "What is the shape of the lateral pharyngeal space?", "a": "An inverted cone with the base at the skull and apex at the hyoid (TOM p468)."}],
    "om_m16_space_management": [{"q": "Why must pus be evacuated?", "a": "To stop burrowing and avoid airway embarrassment or erosion of major vessels (TOM p469)."}, {"q": "Where should the incision be placed?", "a": "In the most dependent part, on healthy skin or mucosa (TOM p469)."}, {"q": "Which instrument is used for blunt dissection?", "a": "Sinus forceps (TOM p469)."}, {"q": "Why should the beaks not be closed inside?", "a": "They may crush a vital structure (TOM p469)."}, {"q": "What supportive care is given?", "a": "Hydration, nutrition and treatment of pre-existing disease (TOM p469)."}],
    "om_m16_intracranial_orbit": [{"q": "What is the commonest neurologic complication of oral infection?", "a": "Bacterial meningitis (TOM p469)."}, {"q": "Describe Kernig's sign.", "a": "Restricted knee movement when the hips are flexed (TOM p470)."}, {"q": "What is the treatment of choice for brain abscess?", "a": "Catheter drainage through a bur hole (TOM p470)."}, {"q": "Which nerves lie in the lateral wall of the cavernous sinus?", "a": "Oculomotor, trochlear, ophthalmic and maxillary (TOM p470)."}, {"q": "Which nerves are paralyzed in cavernous sinus thrombosis?", "a": "III, IV and VI (TOM p471)."}],
    "om_m16_mediastinitis_septicemia_nf": [{"q": "What is DNM?", "a": "Descending necrotizing mediastinitis, a complication of odontogenic infection (TOM p472)."}, {"q": "Which path leads infection to the mediastinum?", "a": "Lateral pharyngeal space, then the visceral space (TOM p472)."}, {"q": "How does bacteremia differ from septicemia?", "a": "Septicemia has overwhelming proliferation and toxins; bacteremia is only circulating bacteria (TOM p472)."}, {"q": "What is warm shock?", "a": "Hyperdynamic shock with dry warm skin and normal cardiac output (TOM p472)."}, {"q": "Who first recognized necrotizing fasciitis?", "a": "Meleney in 1924 (TOM p472)."}],
    "om_m16_focal_infection": [{"q": "Define focus of infection.", "a": "A circumscribed area infected with exogenous pathogens, usually near a mucous or cutaneous surface (TOM p475)."}, {"q": "Define focal infection.", "a": "Metastasis from a focus of organisms or their products capable of injuring tissue (TOM p475)."}, {"q": "Name the three oral foci.", "a": "Infected periapical lesions, infected root canals and periodontal disease (TOM p475)."}, {"q": "Which heart disease is related to oral foci?", "a": "Subacute bacterial endocarditis (TOM p476)."}, {"q": "Which organ disease has little relation to oral foci?", "a": "Renal disease (TOM p476)."}],
    "om_m16_pits_fistulae": [{"q": "What are the foveae palatini?", "a": "Two indentations formed by coalescence of mucous gland ducts near the midline of the palate (TOM p476)."}, {"q": "What are the complaints in oronasal fistula?", "a": "Food passing into the nose and nasal speech (TOM p476)."}, {"q": "Where does a patent nasopalatine duct open?", "a": "On each side of the palatine papilla (TOM p476)."}, {"q": "Where does the second branchial sinus open?", "a": "Near the anterior border of sternocleidomastoid in the lower neck (TOM p476)."}, {"q": "What is a pustule?", "a": "A small superficial elevation filled with pus (TOM p476)."}],
})


# ---------------------------------------------------------------- TOM Chapter 17 (oral pigmentation)

_GUM, _PIG = "#f9a8d4", "#1c1917"


def _scallop(cx, cy, n=4, tw=40):
    """Scalloped gingival margin over n teeth, papillae between them."""
    x0 = cx - n * tw / 2
    d = f"M{x0:.0f} {cy - 8} "
    for i in range(n):
        d += f"Q{x0 + (i + 0.5) * tw:.0f} {cy + 24} {x0 + (i + 1) * tw:.0f} {cy - 8} "
    return d


def _gum(cx, cy, margin=None, papilla=None, spots=(), n=4, tw=40, dash="", tooth="#f1f5f9", gum=_GUM):
    """Lower labial gingiva with crowns; optional colored margin line, papilla color and pigment spots."""
    x0 = cx - n * tw / 2
    s = "".join(f'<rect x="{x0 + i * tw + 2:.0f}" y="{cy - 46}" width="{tw - 4}" height="62" rx="9" fill="{tooth}" stroke="#64748b"/>' for i in range(n))
    s += _path(_scallop(cx, cy, n, tw) + f"V{cy + 52} H{x0:.0f} Z", "#be185d", 1, gum)
    if margin:
        s += _path(_scallop(cx, cy, n, tw), margin, 6, dash=dash)
    if papilla:
        s += "".join(_path(f"M{x0 + i * tw - 11:.0f} {cy + 6} L{x0 + i * tw:.0f} {cy - 7} L{x0 + i * tw + 11:.0f} {cy + 6} Z", papilla, 1, papilla) for i in range(1, n))
    return s + "".join(_oval(cx + a, cy + b, r, r * 0.65, c, "none", 0) for a, b, r, c in spots)


def _palate17(cx, cy, spots=()):
    s = _path(f"M{cx - 58} {cy + 56} Q{cx - 70} {cy - 62} {cx} {cy - 62} Q{cx + 70} {cy - 62} {cx + 58} {cy + 56} Z", "#be185d", 1.5, _GUM)
    for a, b in [(-56, 34), (-58, 14), (-55, -6), (-47, -26), (-34, -42), (-13, -52), (13, -52), (34, -42), (47, -26), (55, -6), (58, 14), (56, 34)]:
        s += _oval(cx + a, cy + b, 8, 8, "#f1f5f9", "#64748b", 1)
    s += _path(f"M{cx - 48} {cy + 34} Q{cx} {cy + 22} {cx + 48} {cy + 34}", "#9d174d", 1.5, dash="4,3") + _path(f"M{cx} {cy - 40} V{cy + 24}", "#be185d", 1)
    return s + "".join(_oval(cx + a, cy + b, r, r * 0.7, c, "none", 0) for a, b, r, c in spots)


def _lips17(cx, cy, spots=(), s=1.0):
    r = _path(f"M{cx - 70 * s} {cy} Q{cx - 34 * s} {cy - 34 * s} {cx - 10 * s} {cy - 26 * s} Q{cx} {cy - 20 * s} {cx + 10 * s} {cy - 26 * s} Q{cx + 34 * s} {cy - 34 * s} {cx + 70 * s} {cy} Q{cx} {cy + 8 * s} {cx - 70 * s} {cy} Z", "#881337", 1.5, "#e58aa5")
    r += _path(f"M{cx - 70 * s} {cy} Q{cx} {cy + 8 * s} {cx + 70 * s} {cy} Q{cx + 40 * s} {cy + 44 * s} {cx} {cy + 44 * s} Q{cx - 40 * s} {cy + 44 * s} {cx - 70 * s} {cy} Z", "#881337", 1.5, "#e58aa5")
    return r + "".join(_oval(cx + a * s, cy + b * s, q, q * 0.75, c, "none", 0) for a, b, q, c in spots)


def _mel(x, y, s=1.0, col=_PIG):
    """Dendritic melanocyte."""
    return _path(f"M{x} {y} L{x - 9 * s} {y - 12 * s} M{x} {y} L{x + 9 * s} {y - 12 * s} M{x} {y} L{x} {y - 15 * s} M{x} {y} L{x - 13 * s} {y - 3 * s} M{x} {y} L{x + 13 * s} {y - 3 * s}", col, 2) + _oval(x, y, 5 * s, 4 * s, col, "none", 0)


def _epi17(cx, cy, th=44):
    """Epithelium with a basal layer over connective tissue."""
    s = f'<rect x="{cx - 86}" y="{cy - 40}" width="172" height="{th}" fill="#fbcfe8"/><rect x="{cx - 86}" y="{cy - 40 + th}" width="172" height="{100 - th}" fill="#5b3a4a"/>'
    return s + "".join(_oval(cx - 78 + i * 17, cy - 48 + th, 7, 7, "#f472b6", "#9d174d", 1) for i in range(10))


def _svg_m17_melanin():
    def cell(cx, cy):
        s = _epi17(cx, cy, 50) + _mel(cx - 36, cy + 4, 1.5) + _mel(cx + 34, cy + 4, 1.5)
        return s + _t(cx, cy + 40, "melanocytes, neural crest origin", "#fde68a", 9.5)

    def path(cx, cy):
        s = ""
        for i, (a, c) in enumerate([("Tyrosine", "#7dd3fc"), ("Dihydroxyphenylalanine", "#a78bfa"), ("Melanin in melanosome", "#d97706")]):
            s += _box(cx - 90, cy - 62 + i * 48, 180, 28, a, c, 11)
            if i < 2:
                s += _arr(cx, cy - 33 + i * 48, cx, cy - 16 + i * 48)
        return s + _t(cx + 46, cy - 21, "tyrosinase", _YEL, 10)

    def cols(cx, cy):
        s = ""
        for i, (a, c) in enumerate([("Eumelanin: brown-black", "#451a03"), ("Pheomelanin: yellow-red", "#ea580c"), ("Neuromelanin: black", "#020617")]):
            s += _oval(cx - 86, cy - 40 + i * 40, 14, 9 if i == 0 else 14, c) + _t(cx - 62, cy - 36 + i * 40, a, _WHT, 11, "start")
        return s
    return _m12("MELANIN AND THE COLOR CLASSIFICATION OF ORAL PIGMENTATION (TOM p479-481)",
                [("MELANOCYTE", cell, ["Dendritic cell in the basal layer of the epithelium"]), ("PATHWAY", path, ["Tyrosinase is an aerobic oxidase"]), ("THREE MELANINS", cols, ["Ellipsoid melanosomes: eumelanin. Spherical: pheomelanin"])],
                [("Blue or purple: varix, hemangioma, Kaposi", "#a78bfa"), ("Brown: macule, nevus, Addison, melanoma", "#d97706"), ("Gray black: amalgam, graphite, metals", "#94a3b8")],
                [("Hemoglobin gives red or blue, hemosiderin brown, melanin brown to black", _WHT), ("Constitutive color: buttock, inner upper arm. Facultative color: the tan", _YEL)])


def _svg_m17_vascular():
    def slide(cx, cy, y):
        return f'<rect x="{cx - 70}" y="{y}" width="140" height="8" rx="2" fill="#bae6fd" opacity="0.85" stroke="#e0f2fe"/>' + _arr(cx, y - 30, cx, y - 3, _WHT)

    def hem(cx, cy):
        s = _muc(cx, cy + 10, d=48) + _oval(cx, cy + 34, 40, 12, "#fecdd3", "#be185d")
        return s + _path(f"M{cx - 42} {cy + 34} H{cx - 78} M{cx + 42} {cy + 34} H{cx + 78}", "#ef4444", 5) + slide(cx, cy, cy + 1) + _t(cx, cy + 38, "emptied: pale", "#881337", 9.5)

    def thr(cx, cy):
        s = _muc(cx, cy + 24, d=36) + _dome(cx, cy + 27, 36, 26, "#6d28d9") + _oval(cx, cy + 17, 18, 8, "#2e1065", "#a78bfa")
        return s + slide(cx, cy, cy - 8) + _t(cx, cy + 50, "clot: stays purple", "#ddd6fe", 9.5)

    def cav(cx, cy):
        s = _path(f"M{cx - 52} {cy + 56} V{cy - 10} Q{cx - 50} {cy - 60} {cx} {cy - 60} Q{cx + 50} {cy - 60} {cx + 52} {cy - 10} V{cy + 56} Z", "#be185d", 1.5, "#fb9db5") + _path(f"M{cx} {cy - 56} V{cy + 40}", "#be185d", 1.5)
        return s + "".join(_oval(cx + a, cy + b, r, r, "#6d28d9", "#c4b5fd", 1) for a, b, r in [(-20, -26, 6), (-26, -8, 8), (-18, 8, 6), (-28, 24, 8), (-18, 40, 6), (20, -24, 7), (28, -6, 6), (19, 10, 8), (28, 28, 6), (18, 42, 7)])
    return _m12("DIASCOPY AND CAVIAR TONGUE (TOM p481-483)",
                [("HEMANGIOMA: BLANCHES", hem, ["Blood is within vascular spaces and is displaced by pressure"]), ("THROMBUS IN A VARIX: NO CHANGE", thr, ["Firm bluish purple nodule; lower lip and buccal mucosa"]), ("CAVIAR TONGUE", cav, ["Many sublingual veins dilated; seventh decade"])],
                [("Hemangioma: 85 percent regress after puberty", "#ef4444"), ("Varix: 1 percent sodium tetradecyl sulfate", "#a78bfa"), ("Telangiectasia: papules under 0.5 cm", "#f59e0b")],
                [("Hemangioma is congenital and may regress; varix follows trauma and does not regress", _WHT), ("Ranula and mucocele are fluctuant and cannot be emptied; an aneurysm has a pulse", _YEL)])


def _svg_m17_kaposi():
    P, Q = "#7e22ce", "#a21caf"

    def pal(cx, cy):
        return _palate17(cx, cy, [(-26, -10, 13, P), (20, -18, 10, Q), (24, 10, 14, P), (-12, 16, 9, Q), (-4, -34, 7, P)])

    def gin(cx, cy):
        return _gum(cx, cy, spots=[(-40, 18, 16, P), (-14, 30, 10, Q), (38, 14, 18, P), (56, 34, 9, Q)])

    def nose(cx, cy):
        return _face(cx, cy, 0.95) + _oval(cx, cy + 12, 9, 7, P, "#f0abfc", 1) + _oval(cx - 27, cy + 8, 5, 4, Q, "none", 0) + _oval(cx + 29, cy - 34, 6, 4, P, "none", 0)
    return _m12("KAPOSI'S SARCOMA: SITES AND TREATMENT BY CD4 COUNT (TOM p483-484)",
                [("PALATE", pal, ["Red to purple macules and nodules; they do not blanch"]), ("GINGIVA", gin, ["Attached mucosa; pain, bleeding, ulceration in mature lesions"]), ("AIDS: TIP OF THE NOSE", nose, ["Head and neck are common; also face, scalp, conjunctiva"])],
                [("CD4 over 500: excise, cryotherapy", "#10b981"), ("Intermediate: interferon + zidovudine", "#f59e0b"), ("Under 200: chemotherapy + antiretroviral", "#ef4444")],
                [("Four types: classic (legs of elderly men), endemic, iatrogenic, AIDS related", _WHT), ("Radiotherapy 25 to 30 Gy over 1 week; intralesional vinblastine 0.01 to 0.04 mg", _YEL)])


def _svg_m17_nevi():
    def tyn(cx, cy):
        s = _epi17(cx, cy, 34) + _dots([(cx + a, cy + b) for a, b in [(-24, 38), (-10, 42), (4, 37), (16, 43), (28, 38)]], 5, _PIG)
        s += _path(f"M{cx - 64} {cy - 64} L{cx - 14} {cy + 32}", "#f8fafc", 4) + _path(f"M{cx - 8} {cy + 32} L{cx + 6} {cy + 54}", "#ef4444", 3, dash="4,3")
        return s + _arr(cx + 10, cy + 30, cx + 58, cy - 62, "#38bdf8", 3) + _t(cx - 42, cy - 50, "white", "#0f172a", 9) + _t(cx + 66, cy - 26, "blue", "#0369a1", 10) + _t(cx + 40, cy + 56, "red absorbed", "#fca5a5", 9)

    def blue(cx, cy):
        return _muc(cx, cy + 16, d=44) + _path(f"M{cx - 40} {cy + 17} Q{cx} {cy - 6} {cx + 40} {cy + 17} Z", "#93c5fd", 1.5, "#1e40af") + "".join(_path(f"M{cx - 14 + i * 14} {cy + 6} q3 -12 8 -16", "#e2e8f0", 1.2) for i in range(3))

    def types(cx, cy):
        s = _epi17(cx, cy, 44)
        s += _dots([(cx - 64 + i * 10, cy + 6) for i in range(4)], 5, _PIG) + _dots([(cx - 16 + i * 10, cy + 6) for i in range(4)] + [(cx - 12, cy + 22), (cx + 2, cy + 26), (cx + 12, cy + 20)], 5, _PIG)
        return s + _dots([(cx + 44, cy + 20), (cx + 56, cy + 26), (cx + 68, cy + 19), (cx + 52, cy + 38)], 5, _PIG) + _t(cx - 50, cy + 54, "junctional", _YEL, 9.5) + _t(cx + 0, cy + 54, "compound", _YEL, 9.5) + _t(cx + 57, cy + 54, "mucosal", _YEL, 9.5)
    return _m12("BLUE NEVUS, THE TYNDALL EFFECT AND PIGMENTED NEVI (TOM p484-486)",
                [("TYNDALL EFFECT", tyn, ["Melanin absorbs long wavelengths; collagen scatters blue back"]), ("BLUE NEVUS", blue, ["Smooth, gray-blue to bluish black, hair on the surface"]), ("LEVEL OF NEVUS CELLS", types, ["The junctional type may become melanoma in adults"])],
                [("Common: small, flat to slightly raised", "#38bdf8"), ("Cellular: 1 to 3 cm, buttocks, sacrum", "#6366f1"), ("Treatment: excision of every nevus", "#10b981")],
                [("Nevi do not blanch; they reach a given size and stay static", _WHT), ("Oral sites: palate, gingiva, buccal mucosa and lip", _YEL)])


def _svg_m17_macule():
    def mac(cx, cy):
        s = _epi17(cx, cy, 50) + "".join(_oval(cx - 78 + i * 17, cy + 2, 7, 7, "#451a03", "#9d174d", 1) for i in range(2, 8))
        return s + _t(cx, cy + 34, "basal layer dark", "#fde68a", 9.5)

    def aca(cx, cy):
        s = _epi17(cx, cy, 66)
        for a, b in [(-60, 20), (-34, 2), (-8, 18), (20, 0), (46, 20), (66, 4), (-56, -10), (0, -14), (42, -12)]:
            s += _mel(cx + a, cy + b, 0.9)
        return s + _t(cx, cy + 46, "dendritic cells at every level", "#fde68a", 9.5)

    def lip(cx, cy):
        return _lips17(cx, cy - 6, [(26, 22, 12, "#451a03")], 1.1)
    return _m12("MELANOTIC MACULE, MELANOACANTHOMA AND MELANOPLAKIA (TOM p485-487)",
                [("MELANOTIC MACULE: SITE", lip, ["Lower lip vermilion, middle aged female, under 1 cm"]), ("MACULE: HISTOLOGY", mac, ["More melanin, same number of melanocytes"]), ("MELANOACANTHOMA", aca, ["Black female 20 to 40 years, buccal mucosa, fast growth"])],
                [("Macule: excise", "#d97706"), ("Melanoacanthoma: incisional biopsy", "#a78bfa"), ("Melanoplakia: biopsy if it changes", "#ef4444")],
                [("Biopsy a flat brown patch that is recent, elevated, larger, recolored or ulcerated", _WHT), ("Melanoacanthoma is reactive and may vanish after the biopsy", _GRN)])


def _svg_m17_smoker():
    def gum(cx, cy):
        return _gum(cx, cy, spots=[(-58, 24, 12, "#57280b"), (-30, 30, 15, "#451a03"), (0, 22, 10, "#57280b"), (26, 30, 14, "#451a03"), (56, 24, 11, "#57280b")])

    def bars(cx, cy):
        s = _line(cx - 84, cy + 52, cx + 84, cy + 52)
        for i, (v, a, c) in enumerate([(3, "none", "#94a3b8"), (9, "1 to 3", "#f59e0b"), (31, "over 15", "#ef4444")]):
            x, h = cx - 72 + i * 54, v * 3
            s += f'<rect x="{x}" y="{cy + 52 - h}" width="36" height="{h}" fill="{c}"/>' + _t(x + 18, cy + 46 - h, f"{v}%", _WHT, 11, weight="700") + _t(x + 18, cy + 64, a, "#cbd5e1", 10)
        return s

    def mech(cx, cy):
        s = _epi17(cx, cy, 50) + _mel(cx - 30, cy + 6, 1.3) + _mel(cx + 30, cy + 6, 1.3)
        return s + _path(f"M{cx - 60} {cy - 62} q10 -6 20 0 t20 0 t20 0 t20 0", "#94a3b8", 3) + _arr(cx - 30, cy - 52, cx - 30, cy - 20) + _arr(cx + 30, cy - 52, cx + 30, cy - 20) + _t(cx, cy + 40, "nicotine: more melanosomes", "#fde68a", 9.5)
    return _m12("SMOKER'S MELANOSIS (TOM p487-488)",
                [("SITE", gum, ["Labial attached gingiva of the lower front teeth"]), ("CIGARETTES PER DAY", bars, ["Prevalence of pigmented lesions"]), ("MECHANISM", mech, ["Nicotine and benzpyrenes stimulate melanocytes"])],
                [("25 to 31 percent of tobacco users", "#f59e0b"), ("Females: estrogen adds to the effect", "#f472b6"), ("Benign, not precancerous", "#10b981")],
                [("Pipe smoking: palate and buccal mucosa", _WHT), ("Stop smoking: improvement over months to a year; biopsy to rule out melanoma", _YEL)])


def _svg_m17_melanoma():
    def rad(cx, cy):
        s = _epi17(cx, cy, 44) + _dots([(cx - 74 + i * 12, cy + 2 - (i % 3) * 6) for i in range(13)], 5.5, _PIG)
        return s + _arr(cx - 20, cy + 30, cx - 76, cy + 30, _YEL) + _arr(cx + 20, cy + 30, cx + 76, cy + 30, _YEL)

    def ver(cx, cy):
        s = _epi17(cx, cy, 44) + _dome(cx, cy - 34, 40, 24, "#292524")
        pts = [(a, b) for b in range(-26, 44, 12) for a in range(-30 + max(0, b), 31 - max(0, b), 12)]
        return s + _dots([(cx + a, cy + b) for a, b in pts], 5.5, _PIG) + _arr(cx + 58, cy - 10, cx + 58, cy + 48, "#ef4444")

    def abcd(cx, cy):
        s = _path(f"M{cx - 50} {cy + 4} Q{cx - 60} {cy - 36} {cx - 22} {cy - 30} Q{cx - 8} {cy - 60} {cx + 20} {cy - 34} Q{cx + 62} {cy - 40} {cx + 46} {cy - 4} Q{cx + 70} {cy + 30} {cx + 26} {cy + 30} Q{cx + 4} {cy + 58} {cx - 14} {cy + 30} Q{cx - 50} {cy + 44} {cx - 50} {cy + 4} Z", "#0f172a", 1.5, "#451a03")
        return f'<rect x="{cx - 84}" y="{cy - 62}" width="168" height="124" rx="8" fill="#fbcfe8"/>' + s + _oval(cx + 16, cy - 12, 18, 12, "#0c0a09", "none", 0) + _oval(cx - 20, cy + 12, 14, 10, "#b91c1c", "none", 0) + _oval(cx + 22, cy + 18, 9, 7, "#1d4ed8", "none", 0)
    return _m12("MELANOMA: GROWTH PHASES AND THE ABCD SYSTEM (TOM p488-489)",
                [("RADIAL GROWTH", rad, ["Horizontal, within the epidermis; may last many years"]), ("VERTICAL GROWTH", ver, ["Enters the connective tissue; nodular type from the start"]), ("ABCD", abcd, ["Asymmetry, Border irregular, Color varied, Diameter over 0.5 cm"])],
                [("Superficial spreading 65-70 %", "#3b82f6"), ("Nodular 13-15 %", "#ef4444"), ("Lentigo maligna 5-10 %", "#f59e0b"), ("Acral: commonest oral", "#a78bfa")],
                [("Palate and maxillary gingiva: 80 percent of oral lesions; 40 to 70 years, average 55, men", _WHT), ("Bone involvement is rare: moth-eaten, like osteomyelitis", _YEL)])


def _svg_m17_drug():
    def pal(cx, cy):
        return _palate17(cx, cy, [(0, -8, 32, "#64748b"), (-18, 10, 16, "#64748b"), (18, 10, 16, "#64748b")])

    def phy(cx, cy):
        s = _gum(cx, cy) + _path(f"M{cx - 78} {cy + 26} Q{cx} {cy + 40} {cx + 78} {cy + 26}", "#57280b", 16)
        return s + _dots([(cx - 70 + i * 12, cy + 24 + (i % 2) * 6) for i in range(12)], 1.3, "#f9a8d4")

    def lp(cx, cy):
        s = f'<rect x="{cx - 84}" y="{cy - 58}" width="168" height="116" rx="30" fill="#f9a8d4" stroke="#be185d"/>'
        s += "".join(_oval(cx + a, cy + b, 15, 10, "#57280b", "none", 0) for a, b in [(-50, -30), (44, 32), (50, -26), (-44, 34)])
        return s + _path(f"M{cx - 44} {cy} L{cx - 16} {cy - 24} L{cx + 10} {cy - 4} L{cx + 38} {cy - 20} M{cx - 16} {cy - 24} L{cx - 10} {cy + 20} L{cx + 10} {cy - 4} L{cx + 30} {cy + 18} M{cx - 44} {cy} L{cx - 10} {cy + 20}", "#f8fafc", 3)
    return _m12("DRUG-INDUCED, PHYSIOLOGIC AND POSTINFLAMMATORY PIGMENTATION (TOM p489-491)",
                [("DRUG: HARD PALATE", pal, ["Slate-gray after long term antimalarials"]), ("PHYSIOLOGIC: GINGIVA", phy, ["Symmetric band; stippling is preserved"]), ("POSTINFLAMMATORY", lp, ["Brown areas beside reticular lichen planus"])],
                [("Amodiaquine: 10 percent of long term users", "#94a3b8"), ("Minocycline: bones, teeth and soft tissue", "#d97706"), ("HIV melanosis: buccal mucosa first", "#ef4444")],
                [("Drug pigment may persist for one year after the drug is stopped", _YEL), ("Fair and dark skin have equal numbers of melanocytes; only their activity differs", _WHT)])


def _svg_m17_addison():
    p = _open14(490, "ADDISON'S DISEASE: THE BROKEN FEEDBACK LOOP (TOM p491-492)")
    for x, head, bad in [(24, "NORMAL", False), (310, "ADDISON'S DISEASE", True)]:
        cx = x + 138
        p.append(_panel(x, 50, 276, 300, head))
        p.append(_box(x + 68, 84, 140, 34, "Anterior pituitary", "#a78bfa", 11) + _box(x + 68, 176, 140, 34, "Adrenal cortex" if not bad else "Destroyed cortex", "#ef4444" if bad else "#10b981", 11))
        p.append(_arr(cx, 120, cx, 172, "#fbbf24", 6 if bad else 2.5) + _t(cx + 14, 150, "ACTH high" if bad else "ACTH", _YEL, 11, "start"))
        if bad:
            p.append(_path(f"M{x + 66} 193 H{x + 30} V101 H{x + 62}", "#64748b", 2, dash="4,4") + _path(f"M{x + 20} 138 L{x + 40} 158 M{x + 40} 138 L{x + 20} 158", "#ef4444", 3))
            p.append(_arr(cx, 212, cx, 250, "#94a3b8") + _box(x + 40, 252, 196, 32, "Melanocytes stimulated", "#d97706", 11) + _t(cx, 308, "Smoky tan or chestnut brown skin", _YEL, 10.5) + _t(cx, 326, "Dark cheek mucosa", _YEL, 10.5))
        else:
            p.append(_path(f"M{x + 66} 193 H{x + 30} V101", "#10b981", 2.5) + _arr(x + 30, 101, x + 64, 101, "#10b981") + _t(cx, 238, "Glucocorticoid stops ACTH", _GRN, 10.5) + _t(cx, 258, "Melanocytes at rest", _WHT, 10.5))
    p.append(_panel(596, 50, 280, 300, "WHERE THE PIGMENT SHOWS") + _person(668, 180, 1.35, "#7c4a21"))
    p.append(_wrap(790, 100, ["Light-exposed areas", "Body folds, creases of palms and soles", "Pressure and friction sites", "Nipples, armpits, genitals", ("Cheek: the commonest oral site", _YEL), ("Gingiva, tongue, lips", _YEL)], 23, 10.5, 15, 8))
    p.append(_wrap(736, 306, [("Bluish black to pale brown or deep chocolate", _YEL)], 48, 10.5))
    _strip(p, 364, [("1 in 100000", "#3b82f6"), ("Autoimmune; formerly tuberculosis", "#a78bfa"), ("17-ketosteroids low", "#f59e0b"), ("Cortisone 25-40 mg a day", "#10b981")])
    p.append(_t(450, 426, "Weakness, weight loss, nausea, abdominal pain, diarrhea and mood change worsen slowly", _WHT, 11) + _t(450, 450, "Diagnosis: cortisol and aldosterone in blood and urine; changed sodium and chloride", _YEL, 11))
    return "".join(p) + '</svg>'


def _svg_m17_pj():
    D = "#292524"

    def face(cx, cy):
        s = _face(cx, cy, 1.0, "#d6a77a")
        return s + _dots([(cx + a, cy + b) for a, b in [(-24, 24), (-20, 42), (-10, 47), (4, 49), (16, 44), (25, 30), (-6, 35), (4, 37), (11, 34), (-27, 34), (22, 20), (-14, 21)]], 2, D)

    def lips(cx, cy):
        return _lips17(cx, cy - 6, [(-40, 14, 5, D), (-22, 24, 6, D), (-4, 18, 4, D), (8, 32, 6, D), (24, 20, 5, D), (42, 14, 4, D), (-12, 34, 4, D), (-18, -14, 3, D)], 1.1)

    def gut(cx, cy):
        s = _path(f"M{cx - 76} {cy - 30} H{cx + 40} Q{cx + 74} {cy - 30} {cx + 74} {cy} Q{cx + 74} {cy + 30} {cx + 40} {cy + 30} H{cx - 76}", "#f9a8d4", 30) + _path(f"M{cx - 76} {cy - 30} H{cx + 40} Q{cx + 74} {cy - 30} {cx + 74} {cy} Q{cx + 74} {cy + 30} {cx + 40} {cy + 30} H{cx - 76}", "#5b1734", 18)
        return s + "".join(_oval(cx + a, cy + b, 8, 7, "#fb7185", "#fecdd3", 1) for a, b in [(-50, -32), (-14, -27), (22, -33), (70, -4), (30, 32), (-20, 27), (-54, 33)])
    return _m12("PEUTZ-JEGHER'S SYNDROME (TOM p492-493)",
                [("PERIORAL SPOTS", face, ["Freckle like, 1 to 10 mm, about mouth, nose and hands"]), ("LOWER LIP", lips, ["Lower lip and buccal mucosa; rarely the upper lip"]), ("JEJUNAL POLYPS", gut, ["Bleeding, obstruction, intussusception at 10 to 30 years"])],
                [("Autosomal dominant; LKB1, 19p13.3", "#3b82f6"), ("Cancer in 50 percent", "#ef4444"), ("Pigment in 93 percent", "#d97706")],
                [("Skin spots may fade; buccal spots stay", _YEL), ("Oral lesions need no treatment: refer to a gastroenterologist and screen the family", _GRN)])


def _svg_m17_nf():
    def nf(cx, cy):
        s = _person(cx, cy, 1.05, "#d6a77a") + "".join(_oval(cx + a, cy + b, 6, 4, "#92400e", "none", 0) for a, b in [(-8, -22), (9, -8), (-6, 14), (10, 34)])
        return s + _oval(cx - 24, cy - 24, 6, 6, "#f9a8d4") + _oval(cx + 14, cy + 8, 7, 7, "#f9a8d4") + _oval(cx - 11, cy + 36, 6, 8, "#f9a8d4") + _oval(cx + 10, cy - 52, 5, 5, "#f9a8d4")

    def alb(cx, cy):
        s = _person(cx, cy, 1.05, "#d6a77a") + "".join(_oval(cx + a, cy + b, 9, 6, "#92400e", "none", 0) for a, b in [(-6, -20), (6, 4)])
        return s + _path(f"M{cx + 10} {cy + 24} Q{cx + 22} {cy + 40} {cx + 10} {cy + 58}", "#e2e8f0", 7) + _t(cx + 54, cy + 42, "bone lesion", _YEL, 9.5) + _t(cx - 58, cy - 20, "spots", _YEL, 9.5)

    def chl(cx, cy):
        return _face(cx, cy, 1.0, "#d6a77a") + _glow(cx - 22, cy + 26, 14, 9, "#78350f", 0.65) + _glow(cx + 22, cy + 26, 14, 9, "#78350f", 0.65) + _glow(cx, cy + 46, 20, 6, "#78350f", 0.65)
    return _m12("CAFE-AU-LAIT DISEASES AND PREGNANCY PIGMENTATION (TOM p493-494)",
                [("NEUROFIBROMATOSIS", nf, ["Pigmented areas, soft skin tumors, tumors of nerves"]), ("ALBRIGHT'S SYNDROME", alb, ["Fibrous dysplasia, pigmented spots, endocrine disturbance"]), ("CHLOASMA GRAVIDARUM", chl, ["Around the mouth and nipples in the third trimester"])],
                [("Neurofibromatosis: autosomal dominant", "#3b82f6"), ("Oral pigment: the lips in both", "#d97706"), ("Chloasma fades after delivery", "#10b981")],
                [("Intrinsic bone tumor: cyst like radiolucency. Extrinsic: pits, depressions, lost contour", _WHT), ("Pituitary overactivity and pregnancy darken tissue through ACTH and MSH", _YEL)])


def _svg_m17_hematoma():
    def tong(col, bump, txt):
        def f(cx, cy):
            s = _path(f"M{cx - 76} {cy + 48} Q{cx - 84} {cy - 14} {cx - 20} {cy - 22} Q{cx + 60} {cy - 26} {cx + 78} {cy + 20} Q{cx + 60} {cy + 48} {cx + 10} {cy + 48} Z", "#be185d", 1.5, "#fb9db5")
            return s + _oval(cx - 8, cy - 14 + bump, 34, 22 - bump / 2, col, "#e2e8f0", 1.2) + _t(cx - 8, cy - 10 + bump, txt, "#f8fafc", 10)
        return f
    return _m12("ORAL HEMATOMA: THE COLOR AND FEEL CLOCK (TOM p494-496)",
                [("EARLY", tong("#4338ca", 0, "fluctuant"), ["Brown or blue, rubbery, discrete; does not blanch"]), ("24 HOURS", tong("#0c0a09", 2, "hard"), ["Completely clotted: black, hard and painless"]), ("FOLLOWING DAYS", tong("#4d7c0f", 12, "flattening"), ["Black to blue to green to yellow"])],
                [("Petechiae: pinpoint", "#ef4444"), ("Ecchymosis: over 2 cm (p494)", "#a78bfa"), ("Observe 2 weeks, then biopsy", "#f59e0b")],
                [("Floor of mouth or tongue: watch the airway; hospitalize if respiration is affected", _RED), ("Cold packs first; aspirate and bandage if expanding; no trauma means look for a blood dyscrasia", _WHT)])


def _svg_m17_hemochromatosis():
    p = _open14(480, "HEMOCHROMATOSIS AND OTHER SYSTEMIC COLORS (TOM p491, p495)")
    p.append(_panel(24, 50, 560, 290, "WHY BRONZE DIABETES IS BRONZE"))
    p.append(_box(214, 84, 180, 34, "Excess iron deposited", "#d97706", 12))
    for i, (o, r, c) in enumerate([("Liver", "Cirrhosis", "#f59e0b"), ("Pancreas", "Diabetes", "#38bdf8"), ("Heart", "Cardiac failure", "#ef4444"), ("Adrenal", "ACTH rises", "#a78bfa")]):
        x = 40 + i * 134
        p.append(_arr(304, 120, x + 62, 158, c, 2) + _box(x, 160, 124, 32, o, c, 11.5) + _arr(x + 62, 194, x + 62, 220, c, 2) + _box(x, 222, 124, 32, r, c, 11.5))
    p.append(_arr(504, 256, 504, 284, "#a78bfa", 2) + _box(330, 286, 238, 36, "Melanin rises: bronze skin", "#d97706", 12) + _t(180, 300, "The tan is melanin,", _YEL, 11.5) + _t(180, 318, "not hemosiderin", _YEL, 11.5))
    p.append(_panel(598, 50, 278, 290, "HARD AND SOFT PALATE JUNCTION") + _palate17(737, 164, [(0, 28, 34, "#451a03"), (-26, 30, 18, "#451a03"), (26, 30, 18, "#451a03")]) + _wrap(737, 252, ["Diffuse black brown pigmentation", "Blue gray skin of face, arms and genitals", ("80 percent are men", _YEL)], 44, 10.5, 15, 5))
    _strip(p, 356, [("Carotenemia: orange; palms, soles, soft palate", "#f97316"), ("Jaundice: yellow; coated tongue", "#eab308"), ("Cyanosis: bluish; reduced hemoglobin", "#3b82f6")])
    p.append(_t(450, 420, "Carotenemia follows long use of carrots, sweet potatoes and egg", _WHT, 11) + _t(450, 444, "Clubbing accompanies cyanosis of congenital heart defect; cold weather gives a blue lip", _WHT, 11))
    return "".join(p) + '</svg>'


def _svg_m17_amalgam():
    def tat(cx, cy):
        s = _gum(cx, cy, spots=[(22, 26, 20, "#1e293b"), (34, 32, 13, "#334155")])
        return s + _path(f"M{cx + 8} {cy - 44} h26 v14 q-13 8 -26 0 Z", "#475569", 1, "#94a3b8")

    def his(cx, cy):
        s = _epi17(cx, cy, 36)
        for i in range(16):
            s += _oval(cx - 64 + (i * 37) % 130, cy + 12 + (i * 17) % 40, 3 + i % 3, 2.4 + i % 2, "#0c0a09", "#94a3b8", 0.8)
        return s

    def film(cx, cy):
        s = _bone(cx - 80, cy - 14, 160, 74) + _tooth(cx - 34, cy - 10, 44, s=1.5) + _tooth(cx + 30, cy - 10, 44, s=1.5) + _oval(cx + 30, cy - 34, 12, 6, "#ffffff", "#ffffff")
        return s + _dots([(cx - 4, cy + 4), (cx + 2, cy + 12), (cx - 8, cy + 18), (cx + 4, cy + 24)], 2.6, "#ffffff")
    return _m12("AMALGAM TATTOO OR LOCALIZED ARGYROSIS (TOM p496-497)",
                [("BLUE BLACK MACULE", tat, ["Gingiva near an amalgam filling; mandible more than maxilla"]), ("METAL IN CONNECTIVE TISSUE", his, ["Silver, mercury, tin, zinc and copper"]), ("RADIOGRAPH", film, ["Opaque flecks confirm the metal; biopsy not needed"])],
                [("Incidence 8 percent", "#3b82f6"), ("Females 1.8 to 1", "#f472b6"), ("Rare under 12 years", "#f59e0b"), ("No malignant potential", "#10b981")],
                [("Entry: filling work, removal of old fillings, extraction, retrograde filling", _WHT), ("Graphite tattoo: pencil point, palate, gray or black; the history confirms it", _YEL)])


def _svg_m17_lines():
    def bis(cx, cy):
        return _gum(cx, cy, papilla="#1e1b4b")

    def lead(cx, cy):
        return _gum(cx, cy, margin="#475569") + _path(_scallop(cx, cy + 6), "#64748b", 5, dash="2,2")

    def pap(cx, cy):
        s = _gum(cx, cy, n=3, tw=52, papilla="#1e1b4b")
        return s + _path(f"M{cx + 10} {cy + 2} L{cx + 22} {cy - 58} H{cx + 48} L{cx + 38} {cy + 6} Z", "#64748b", 1, "#ffffff") + _t(cx + 32, cy - 26, "paper", "#0f172a", 9.5)
    return _m12("BISMUTH LINE, LEAD LINE AND THE PAPER TEST (TOM p497-498)",
                [("BISMUTH LINE", bis, ["Blue black, sharp, on the gingival papillae"]), ("BURTONIAN LEAD LINE", lead, ["Gray black, more diffuse, along the gingival margin"]), ("PAPER TEST", pap, ["Color persists over white paper: it is in the gingiva"])],
                [("Bismuth + hydrogen sulfide of bacteria", "#a78bfa"), ("Lead: parotid swelling, wrist drop", "#94a3b8"), ("Chelate lead: EDTA, DMSA, DMPS", "#10b981")],
                [("Both lines need poor oral hygiene", _YEL), ("Bismuth: ulcerative gingivostomatitis, lignocaine gel. Lead: anemia, ashen face, colic", _WHT)])


def _svg_m17_mercury():
    p = _open14(470, "MERCURIALISM: PINK DISEASE OR ACRODYNIA (TOM p498-499)")
    p.append(_panel(310, 50, 280, 300, "INFANT UNDER 2 YEARS") + _person(450, 205, 1.6, "#d6b59a"))
    for a, b, r in [(-36, 20, 11), (36, 20, 11), (-15, 100, 11), (15, 100, 11), (-7, -70, 5), (7, -70, 5), (0, -76, 3)]:
        p.append(_oval(450 + a, 205 + b, r, r * 0.8, "#f43f5e", "none", 0))
    p.append(_t(450, 338, "Pink, cold, clammy: raw beef", _YEL, 11))
    p.append(_panel(24, 50, 276, 300, "MOUTH") + _wrap(162, 96, ["Profuse, ropy, viscid saliva with dribbling", "Painful, ulcerated gingiva, blue gray to black", "Enlarged, trembling tongue", "Dry, cracked, swollen lips", ("Sound teeth fall out: periostitis", _YEL), "Sequestra after tooth loss", "Bruxism"], 42, 10.8, 16, 9))
    p.append(_panel(600, 50, 276, 300, "BODY") + _wrap(738, 96, ["Severe sweating, extreme irritability", "Photophobia with lacrimation", "Alopecia; nails shed", "Itching maculopapular rash, peeling skin", "Colic, diarrhea; tremors, insomnia", "Tachycardia and hypertension", ("Kidney damage may be fatal", _RED)], 42, 10.8, 16, 9))
    _strip(p, 364, [("Teething powder, cathartics, fumes", "#f59e0b"), ("Atropine or belladonna for saliva", "#38bdf8"), ("BAL earlier; DMSA, DMPS now", "#10b981")])
    p.append(_t(450, 430, "Jaw radiograph: like osteomyelitis, with loss of the cortex of the tooth follicle", _WHT, 11))
    return "".join(p) + '</svg>'


def _svg_m17_metals():
    p = _open14(500, "HEAVY METALS BY GINGIVAL COLOR (TOM p497-500)")
    data = [("BISMUTH", "#1e1b4b", "Blue black, papillae", "Ulcerative gingivostomatitis"), ("LEAD: BURTONIAN", "#475569", "Gray black, margin", "Parotid hypertrophy, wrist drop"), ("SILVER: ARGYRIA", "#5b7fa6", "Slate blue, margin", "Pigmented nail-beds"),
            ("COPPER: CLAPTON", "#0d9488", "Bluish green", "Etched enamel, anemia"), ("ZINC", "#7c93b0", "Bluish gray", "Chills, fever, suppurating gingiva"), ("CHROMIUM", None, "Deep orange teeth", "Perforated nasal septum")]
    for i, (h, c, a, b) in enumerate(data):
        x, y = 24 + (i % 3) * 287, 50 + (i // 3) * 190
        p.append(_panel(x, y, 278, 180, h))
        p.append(_gum(x + 139, y + 80, papilla=c) if h == "BISMUTH" else _gum(x + 139, y + 80, margin=c, tooth="#f1f5f9" if c else "#f97316"))
        p.append(_t(x + 139, y + 150, a, _YEL, 11) + _t(x + 139, y + 168, b, _WHT, 10))
    p.append(_t(450, 452, "Arsenic: deep red tissue, arsenical keratosis (premalignant). Gold: chrysiasis, slate blue skin; auric stomatitis", _WHT, 11))
    p.append(_t(450, 478, "Remove the source; chelate arsenic with DMSA or DMPS; alkaline mouthwash for auric stomatitis", _GRN, 11))
    return "".join(p) + '</svg>'


def _svg_m17_eval():
    p = _open14(480, "EVALUATING A PIGMENTED LESION; HYPOPIGMENTATION (TOM p500-501)")
    p.append(_box(24, 56, 560, 34, "History (onset, drugs, smoking, malaise, weight loss), then extraoral and intraoral examination", "#e2e8f0", 11))
    steps = [("Does it blanch?", "Diascopy", "Vascular lesion", "#ef4444"), ("Metal on the film?", "Radiograph", "Amalgam tattoo", "#94a3b8"), ("Diffuse, systemic signs?", "Blood tests", "Addison, metals, drugs", "#d97706"), ("Focal and unexplained?", "Early melanoma possible", "BIOPSY", "#a78bfa")]
    for i, (q, t, r, c) in enumerate(steps):
        y = 108 + i * 62
        p.append(_box(24, y, 190, 42, q, c, 11.5) + _arr(216, y + 21, 246, y + 21, c) + _box(248, y, 150, 42, t, "#64748b", 11) + _arr(400, y + 21, 430, y + 21, c) + _box(432, y, 152, 42, r, c, 11.5))
        if i < 3:
            p.append(_arr(119, y + 43, 119, y + 61, "#64748b", 2))
    p.append(_panel(598, 50, 278, 142, "ALBINISM") + _wrap(737, 94, ["Little or no melanin in eyes, skin, hair", "Low vision defines the diagnosis", ("Test: eye examination", _YEL), "Protect from the sun: skin cancer"], 44, 10.5, 15, 6))
    p.append(_panel(598, 202, 278, 146, "VITILIGO") + _oval(680, 284, 46, 46, "#8b5e3c") + _oval(680, 304, 24, 15, "#fdf6ec", "none", 0) + _path("M668 304 Q680 298 692 304 Q680 311 668 304 Z", "#881337", 1, "#c08497") + _wrap(800, 256, ["Chalk white", "Mouth, lip, nose, nipples, anus", ("Steroid, PUVA", _YEL)], 20, 10.5, 15, 6))
    _strip(p, 364, [("Benign: regular, small, symmetric, uniform", "#10b981"), ("Suspect: irregular, varied color, ulcerated", "#ef4444")])
    p.append(_t(450, 430, "Most oral pigmentation is physiologic, but it can be the first sign of a severe disease", _WHT, 11))
    return "".join(p) + '</svg>'


REGISTRY.update({
    "om_m17_definitions_classification": _svg_m17_melanin,
    "om_m17_vascular_lesions": _svg_m17_vascular,
    "om_m17_kaposi_sarcoma": _svg_m17_kaposi,
    "om_m17_nevi": _svg_m17_nevi,
    "om_m17_macule_melanoacanthoma": _svg_m17_macule,
    "om_m17_smokers_melanosis": _svg_m17_smoker,
    "om_m17_melanoma": _svg_m17_melanoma,
    "om_m17_drug_physiologic": _svg_m17_drug,
    "om_m17_addisons_disease": _svg_m17_addison,
    "om_m17_peutz_jegher": _svg_m17_pj,
    "om_m17_neurofibromatosis_albright": _svg_m17_nf,
    "om_m17_ecchymosis_hematoma": _svg_m17_hematoma,
    "om_m17_hemochromatosis": _svg_m17_hemochromatosis,
    "om_m17_amalgam_tattoo": _svg_m17_amalgam,
    "om_m17_bismuth_lead": _svg_m17_lines,
    "om_m17_mercurialism": _svg_m17_mercury,
    "om_m17_silver_arsenic_gold": _svg_m17_metals,
    "om_m17_hypopigmentation_evaluation": _svg_m17_eval,
})

LAYMAN_ANALOGIES.update({
    "om_m17_definitions_classification": {"title": "Three Paints", "analogy": "Hemoglobin is wet paint still in the pipe (blue or red), hemosiderin is paint that leaked and rusted (brown), and melanin is ink made by the wall itself. Ask which paint you are looking at before naming the lesion."},
    "om_m17_vascular_lesions": {"title": "A Wet Sponge", "analogy": "Press a wet sponge and it goes pale; let go and it fills. A hemangioma is the sponge. A thrombosed varix is a sponge full of set jelly: press as hard as you like, the color stays."},
    "om_m17_kaposi_sarcoma": {"title": "Weeds When the Gardener Leaves", "analogy": "The immune system is the gardener. When it leaves, purple weeds appear in many beds at once. With the gardener half present, pull single weeds; with none, treat the whole garden."},
    "om_m17_nevi": {"title": "Why the Sky Is Blue", "analogy": "Brown pigment lying deep looks blue for the same reason that the sky does: short blue wavelengths are scattered back to the eye and long ones are lost."},
    "om_m17_macule_melanoacanthoma": {"title": "More Ink, Same Pens", "analogy": "In a melanotic macule the number of pens is unchanged but each writes with more ink. In melanoacanthoma the pens themselves wander through the whole page."},
    "om_m17_smokers_melanosis": {"title": "A Curtain Against Smoke", "analogy": "The gingiva draws a dark curtain to trap the toxins of smoke. Stop the smoke and the curtain is slowly taken down."},
    "om_m17_melanoma": {"title": "Oil Spill, Then Drill", "analogy": "In the radial phase melanoma spreads like an oil film on the surface. In the vertical phase it becomes a drill. The drill, not the film, kills."},
    "om_m17_drug_physiologic": {"title": "Birthmark or Spill", "analogy": "Physiologic pigment is woven into the cloth: even, symmetric, texture intact. Drug pigment is a spill that needs a year to wash out after the bottle is closed."},
    "om_m17_addisons_disease": {"title": "A Shouting Manager", "analogy": "The pituitary manager shouts louder (ACTH) because the adrenal worker does not answer. The melanocytes next door hear the shouting and start working overtime."},
    "om_m17_peutz_jegher": {"title": "Dots on the Door", "analogy": "Small dots painted on the front door (the lips) warn that there are growths deep inside the house (the jejunum)."},
    "om_m17_neurofibromatosis_albright": {"title": "Same Coffee, Different Cafe", "analogy": "Both serve coffee-with-milk spots. One cafe also serves soft lumps on nerves; the other serves weak bones and hormone trouble."},
    "om_m17_ecchymosis_hematoma": {"title": "A Ripening Fruit in Reverse", "analogy": "A bruise goes black, blue, green, then yellow, like a fruit ripening backwards. If it refuses to change in two weeks, it was never a bruise."},
    "om_m17_hemochromatosis": {"title": "Rust in Every Room", "analogy": "Iron is stored in every room until each rusts and fails: liver, pancreas, heart. The brown outside wall is not rust, it is paint ordered by a panicking pituitary."},
    "om_m17_amalgam_tattoo": {"title": "Ink Under the Skin", "analogy": "A skin tattoo is ink pushed under the surface; an amalgam tattoo is silver filling dust pushed under the gingiva by the dentist's bur."},
    "om_m17_bismuth_lead": {"title": "Tarnished Silver", "analogy": "Silverware turns black where sulfur touches it. Bacteria in plaque make the sulfur, so the metal in the blood tarnishes only where the mouth is dirty."},
    "om_m17_mercurialism": {"title": "The Pink, Wet Baby", "analogy": "Think of a baby who is pink, wet with sweat and saliva, cannot bear light, cannot sleep and leaves teeth on the pillow."},
    "om_m17_silver_arsenic_gold": {"title": "A Paint Shade Card", "analogy": "Read the gingiva like a shade card: slate blue is silver, bluish green is copper, bluish gray is zinc, and orange teeth are chromium."},
    "om_m17_hypopigmentation_evaluation": {"title": "No Ink or Erased Ink", "analogy": "In albinism the printer never had ink. In vitiligo the page was printed and patches have been erased."},
})

FLASHCARDS.update({
    "om_m17_definitions_classification": [{"q": "Name the endogenous pigments.", "a": "Melanin, hemoglobin, hemosiderin and carotene (TOM p479)."}, {"q": "Where are melanocytes found?", "a": "Skin, mucous membrane and uveal tract (TOM p480)."}, {"q": "Define constitutive skin color.", "a": "The genetically determined color of healthy unexposed skin (TOM p480)."}, {"q": "Define amelanosis.", "a": "Total lack of melanin (TOM p481)."}, {"q": "Size of petechiae?", "a": "1 to 2 mm in diameter (TOM p481)."}],
    "om_m17_vascular_lesions": [{"q": "Define hemangioma.", "a": "A benign proliferation of the endothelial cells that line vascular channels (TOM p481)."}, {"q": "Who gave the simple classification of hemangioma?", "a": "Watson and McCarthy (TOM p481)."}, {"q": "How many childhood hemangiomas regress?", "a": "About 85 percent, after puberty (TOM p482)."}, {"q": "What is caviar tongue?", "a": "Varices of many sublingual veins (TOM p482)."}, {"q": "Which varix does not blanch?", "a": "One that contains a thrombus (TOM p483)."}],
    "om_m17_kaposi_sarcoma": [{"q": "Who described Kaposi's sarcoma and when?", "a": "Moritz Kaposi in 1872 (TOM p483)."}, {"q": "Name the four clinical presentations.", "a": "Classic, endemic, iatrogenic and AIDS related (TOM p484)."}, {"q": "Who gets the lymphadenopathic type?", "a": "Primarily young black children (TOM p484)."}, {"q": "Does the lesion blanch?", "a": "No, which separates it from hemangioma (TOM p484)."}, {"q": "Commonest chemotherapy regimen?", "a": "Alternating weekly vinblastine and vincristine (TOM p484)."}],
    "om_m17_nevi": [{"q": "Define nevus.", "a": "A congenital, developmental tumor-like malformation of the skin or mucous membrane (TOM p484)."}, {"q": "Name its two variants.", "a": "Common and cellular (TOM p484-485)."}, {"q": "Sex predilection of blue nevus?", "a": "Twice more common in women (TOM p485)."}, {"q": "Differential diagnosis of blue nevus?", "a": "Traumatic tattoo, pigmented basal cell carcinoma and melanoma (TOM p485)."}, {"q": "Do nevi blanch?", "a": "No (TOM p486)."}],
    "om_m17_macule_melanoacanthoma": [{"q": "What is the most common oral pigmentation in light skinned people?", "a": "The melanotic macule (TOM p485)."}, {"q": "Give synonyms of melanotic macule.", "a": "Ephelis, melanosis, lentigo, solitary labial lentigo (TOM p485)."}, {"q": "What is a melanotic macule in a child usually?", "a": "Racial or physiologic pigmentation, needing no treatment (TOM p485)."}, {"q": "What is alarming about it?", "a": "Rapid increase to several centimeters within a few weeks (TOM p486)."}, {"q": "Which metal does tyrosinase contain?", "a": "Copper (TOM p487)."}],
    "om_m17_smokers_melanosis": [{"q": "How common is smoker's melanosis?", "a": "25 to 31 percent of tobacco users (TOM p487)."}, {"q": "Which sites are linked to pipe smoking?", "a": "Palate and buccal mucosa (TOM p487)."}, {"q": "Which sex is affected more?", "a": "Females, from the additive effect of estrogen (TOM p487)."}, {"q": "Prevalence in non-smokers?", "a": "3 percent (TOM p488)."}, {"q": "Is it precancerous?", "a": "No, it is benign (TOM p488)."}],
    "om_m17_melanoma": [{"q": "Define melanoma.", "a": "A malignant neoplasm of melanocytic origin arising from a benign melanocytic lesion or de novo from melanocytes (TOM p488)."}, {"q": "What is the radial growth phase?", "a": "The initial phase, with the neoplasm confined to the epidermis and spreading horizontally (TOM p488)."}, {"q": "Commonest oral melanoma?", "a": "Acral lentiginous (TOM p488)."}, {"q": "Most frequent oral sites?", "a": "Palate and maxillary gingiva, 80 percent (TOM p488)."}, {"q": "Which disease does it mimic on a radiograph?", "a": "Osteomyelitis, by moth-eaten destruction (TOM p489)."}],
    "om_m17_drug_physiologic": [{"q": "Which antimalarials cause oral pigmentation?", "a": "Quinacrine, chloroquine and hydroxychloroquine (TOM p489)."}, {"q": "How often does amodiaquine pigment the mouth?", "a": "10 percent of long term users (TOM p489)."}, {"q": "How long can drug pigment persist?", "a": "As long as one year after stopping the drug (TOM p490)."}, {"q": "What did Dummett suggest?", "a": "The degree is partly related to mechanical, chemical and physical stimulation (TOM p490)."}, {"q": "Advantages of cryotherapy?", "a": "Quick, simple, no bleeding and no scar (TOM p490)."}],
    "om_m17_addisons_disease": [{"q": "Define Addison's disease.", "a": "A hormonal disorder from severe or total deficiency of the hormones made in the adrenal cortex (TOM p491)."}, {"q": "Leading cause before antibiotics?", "a": "Tuberculosis (TOM p491)."}, {"q": "Which hormone resembles ACTH in structure?", "a": "Melanocyte stimulating hormone (TOM p491)."}, {"q": "Color of oral pigment?", "a": "Bluish black to pale brown or deep chocolate (TOM p492)."}, {"q": "Which tests give a definitive diagnosis?", "a": "Cortisol and aldosterone levels in blood and urine (TOM p492)."}],
    "om_m17_peutz_jegher": [{"q": "Inheritance of Peutz-Jegher's syndrome?", "a": "Autosomal dominant (TOM p492)."}, {"q": "Which gene and chromosome?", "a": "LKB1 (STK11) on chromosome 19p13.3 (TOM p492)."}, {"q": "Commonest site of the polyps?", "a": "Small bowel, especially the jejunum (TOM p492)."}, {"q": "Name three intestinal complications.", "a": "Bleeding, obstruction and intussusception (TOM p492)."}, {"q": "Which oral sites are typical?", "a": "Lower lip and buccal mucosa (TOM p493)."}],
    "om_m17_neurofibromatosis_albright": [{"q": "Other name of neurofibromatosis?", "a": "Von Recklinghausen's disease (TOM p493)."}, {"q": "Give the clinical triad.", "a": "Pigmentation, tumors of skin and mucous membrane, and tumors of nerves (TOM p493)."}, {"q": "Radiographic picture of an intrinsic bone tumor?", "a": "Central cyst like radiolucency, subperiosteal bone blister, irregular destruction (TOM p493)."}, {"q": "How does basal cell syndrome differ?", "a": "No pigmentation; tumors on face, neck and chest (TOM p494)."}, {"q": "Which hormone causes it?", "a": "Raised ACTH (TOM p494)."}],
    "om_m17_ecchymosis_hematoma": [{"q": "Define hematoma.", "a": "A localized collection of blood, usually clotted, in a tissue or organ (TOM p495)."}, {"q": "Why does an ecchymosis turn brown?", "a": "Hemoglobin is degraded to hemosiderin (TOM p494)."}, {"q": "Name causes of lingual hematoma.", "a": "Trauma, extraction, severe hypertension, anticoagulants, implant surgery (TOM p495)."}, {"q": "Danger of a sublingual hematoma?", "a": "Airway obstruction (TOM p495)."}, {"q": "How long do you observe?", "a": "2 weeks, then biopsy if unresolved (TOM p496)."}],
    "om_m17_hemochromatosis": [{"q": "Give the tetrad of hemochromatosis.", "a": "Liver cirrhosis, diabetes, cardiac failure and bronze skin (TOM p495)."}, {"q": "Why does ACTH rise?", "a": "Heavy iron deposits destroy the adrenal cortex (TOM p495)."}, {"q": "Where is the oral pigment?", "a": "At the junction of hard and soft palate (TOM p495)."}, {"q": "Where is its color most intense?", "a": "Palms, soles and soft palate (TOM p495)."}, {"q": "Which pigment stains in jaundice?", "a": "Bile pigments (TOM p495)."}],
    "om_m17_amalgam_tattoo": [{"q": "Define exogenous pigmentation.", "a": "Pigmentation arising from introduction of metal or drugs via mucous membrane, intestinal tract and skin (TOM p496)."}, {"q": "Usual site of a graphite tattoo?", "a": "Palate (TOM p496)."}, {"q": "Estimated incidence?", "a": "8 percent (TOM p496)."}, {"q": "Why is it rare below 12 years?", "a": "Amalgam restorations are not used before that age, according to the book (TOM p496)."}, {"q": "Why may the tattoo enlarge?", "a": "Amalgam-laden histiocytes try to move the material out (TOM p496)."}],
    "om_m17_bismuth_lead": [{"q": "Define bismuthism.", "a": "Systemic metallic intoxication due to bismuth compound (TOM p497)."}, {"q": "Where is the bismuth line?", "a": "On the gingival papillae (TOM p497)."}, {"q": "What was bismuth used for?", "a": "Venereal disease (TOM p497)."}, {"q": "To which group does lead bind?", "a": "Reactive sulfhydryl groups of proteins (TOM p497)."}, {"q": "Which salivary gland enlarges in plumbism?", "a": "The parotid, bilaterally (TOM p498)."}],
    "om_m17_mercurialism": [{"q": "Give synonyms of mercurialism.", "a": "Pink disease, Swift's disease, dermatopolyneuritis and acrodynia (TOM p498)."}, {"q": "Name medicinal sources of mercury.", "a": "Teething powder, cathartics and anthelmintics (TOM p498)."}, {"q": "Why do sound teeth exfoliate?", "a": "Marked periostitis loosens them (TOM p498)."}, {"q": "What happens to nails and hair?", "a": "Nails are shed and there is alopecia (TOM p498)."}, {"q": "What reduces salivary flow?", "a": "Atropine or belladonna (TOM p499)."}],
    "om_m17_silver_arsenic_gold": [{"q": "What is argyria?", "a": "Pigmentation from chronic exposure to silver compounds (TOM p499)."}, {"q": "Which nails sign occurs in argyria?", "a": "Deeply pigmented nail-beds (TOM p499)."}, {"q": "Tongue change after arsenic for syphilis?", "a": "Dorsal hyperkeratosis (TOM p499)."}, {"q": "Commonest complaint in gold poisoning?", "a": "Dermatitis on the skin and stomatitis in the mouth (TOM p499-500)."}, {"q": "What does chromic acid do to the nose?", "a": "Ulcerates and perforates the septum (TOM p500)."}],
    "om_m17_hypopigmentation_evaluation": [{"q": "What is albinism?", "a": "A group of inherited conditions with little or no pigment in eyes, skin or hair (TOM p500)."}, {"q": "Main test for albinism?", "a": "An eye examination (TOM p500)."}, {"q": "Define vitiligo.", "a": "Progressive symmetric areas of complete pigment loss (TOM p501)."}, {"q": "Treatment of vitiligo?", "a": "Topical glucocorticoids and PUVA therapy (TOM p501)."}, {"q": "Which three tests help in a pigmented lesion?", "a": "Diascopy, radiography and blood tests (TOM p500)."}],
})


# ---------------------------------------------------------------- TOM Chapter 18 (dental caries, with DMR Chapter 21)

_ENA, _DEN, _PUL, _CAR = "#f8fafc", "#d9c08c", "#ef4444", "#451a03"


def _crown18(cx, cy, over="", ena=_ENA, den=_DEN):
    """Crown and neck in section: enamel cap, dentin, pulp. 'over' is drawn on top."""
    s = _path(f"M{cx - 34} {cy + 28} Q{cx - 52} {cy} {cx - 41} {cy - 34} Q{cx - 31} {cy - 50} {cx - 18} {cy - 43} L{cx} {cy - 30} L{cx + 18} {cy - 43} Q{cx + 31} {cy - 50} {cx + 41} {cy - 34} Q{cx + 52} {cy} {cx + 34} {cy + 28} Z", "#64748b", 1.2, ena)
    s += _path(f"M{cx - 26} {cy + 62} L{cx - 33} {cy + 28} Q{cx - 38} {cy + 2} {cx - 28} {cy - 20} Q{cx - 21} {cy - 32} {cx - 12} {cy - 26} L{cx} {cy - 15} L{cx + 12} {cy - 26} Q{cx + 21} {cy - 32} {cx + 28} {cy - 20} Q{cx + 38} {cy + 2} {cx + 33} {cy + 28} L{cx + 26} {cy + 62} Z", "#a16207", 1, den)
    s += _path(f"M{cx - 7} {cy + 62} L{cx - 10} {cy + 20} Q{cx - 16} {cy + 2} {cx - 9} {cy + 2} L{cx} {cy + 9} L{cx + 9} {cy + 2} Q{cx + 16} {cy + 2} {cx + 10} {cy + 20} L{cx + 7} {cy + 62} Z", "#991b1b", 1, _PUL)
    return s + over


def _tri18(cx, cy, x, y, w, h, col=_CAR):
    """Triangle with its base at x (height h) and its tip w away, relative to the tooth centre."""
    return _path(f"M{cx + x} {cy + y - h} L{cx + x + w} {cy + y} L{cx + x} {cy + y + h} Z", col, 1, col)


def _svg_m18_path():
    def ph(cx, cy):
        s = _line(cx - 80, cy - 56, cx - 80, cy + 48) + _line(cx - 80, cy + 48, cx + 84, cy + 48)
        s += _path(f"M{cx - 80} {cy + 4} H{cx + 84}", "#ef4444", 1.5, dash="5,4") + _t(cx + 62, cy - 2, "pH 5.5", _RED, 10)
        s += _path(f"M{cx - 78} {cy - 36} H{cx - 58} Q{cx - 46} {cy + 38} {cx - 26} {cy + 34} Q{cx + 6} {cy + 26} {cx + 24} {cy - 14} Q{cx + 40} {cy - 36} {cx + 82} {cy - 38}", "#38bdf8", 3)
        return s + _t(cx - 58, cy - 44, "sugar", _YEL, 10) + _t(cx - 14, cy + 20, "loss", _RED, 10) + _t(cx + 44, cy - 46, "repair", _GRN, 10) + _t(cx + 2, cy + 62, "time: recovery begins at 30 minutes", "#cbd5e1", 9)

    def spot(cx, cy):
        s = f'<rect x="{cx - 84}" y="{cy - 30}" width="168" height="62" fill="{_ENA}"/><rect x="{cx - 84}" y="{cy + 32}" width="168" height="28" fill="{_DEN}"/>'
        s += _path(f"M{cx - 60} {cy - 30} Q{cx} {cy - 60} {cx + 60} {cy - 30} Z", "#a16207", 1, "#fde68a") + _t(cx, cy - 36, "plaque", "#451a03", 10)
        s += _path(f"M{cx - 44} {cy - 21} H{cx + 44} L{cx} {cy + 26} Z", "#94a3b8", 1, "#94a3b8")
        return s + _t(cx, cy - 6, "subsurface loss", "#0f172a", 10) + _t(cx, cy + 50, "dentin", "#451a03", 10) + _t(cx + 60, cy + 24, "enamel", "#334155", 9.5)

    def ions(cx, cy):
        s = _box(cx - 88, cy - 14, 70, 32, "Tooth", "#f8fafc", 11) + _box(cx + 18, cy - 14, 70, 32, "Saliva", "#38bdf8", 11)
        s += _path(f"M{cx - 52} {cy - 18} Q{cx} {cy - 58} {cx + 48} {cy - 20}", "#ef4444", 2.5) + _arr(cx + 40, cy - 28, cx + 52, cy - 17, "#ef4444") + _path(f"M{cx + 52} {cy + 22} Q{cx} {cy + 62} {cx - 48} {cy + 24}", "#10b981", 2.5) + _arr(cx - 40, cy + 32, cx - 52, cy + 21, "#10b981")
        return s + _t(cx, cy - 46, "acid: Ca, PO4 leave", _RED, 10) + _t(cx, cy + 58, "buffer, fluoride: return", _GRN, 10)
    return _m12("PATHOGENESIS OF DENTAL CARIES (TOM p505)",
                [("PLAQUE pH", ph, ["Fermentation to lactic, acetic and formic acid"]), ("WHITE SPOT LESION", spot, ["The surface layer stays intact"]), ("BALANCE", ions, ["Net loss after repeated attacks is caries"])],
                [("2 x 10^8 bacteria per mg of plaque", "#a78bfa"), ("S. mutans: sticky polysaccharide", "#f59e0b"), ("Bicarbonate and ammonia raise pH", "#10b981")],
                [("Mineral loss before the film shows it: 20-30 percent (TOM p510), about 40 percent (DMR p422)", _YEL)])


def _svg_m18_theories():
    def lane(top, mid, col, extra):
        def f(cx, cy):
            s = _box(cx - 88, cy - 62, 176, 28, top, col, 10.5) + _arr(cx, cy - 32, cx, cy - 14, col) + _box(cx - 88, cy - 12, 176, 28, mid, col, 10.5) + _arr(cx, cy + 18, cx, cy + 32, col)
            return s + f'<rect x="{cx - 88}" y="{cy + 34}" width="176" height="28" fill="{_ENA}"/>' + extra(cx, cy + 34)
        return f

    def acid(cx, y):
        return "".join(_path(f"M{cx - 60 + i * 40 - 13} {y} Q{cx - 60 + i * 40} {y + 26} {cx - 60 + i * 40 + 13} {y} Z", "#64748b", 1, "#0b1329") for i in range(4))

    def lam(cx, y):
        return "".join(_path(f"M{cx - 66 + i * 33} {y} l4 9 l-5 8 l3 11", "#ca8a04", 3.5) for i in range(5))

    def claw(cx, y):
        return "".join(_oval(cx - 54 + i * 54, y + 15, 6, 6, "#38bdf8", "#0369a1", 1) + _path(f"M{cx - 66 + i * 54} {y + 4} q-4 20 12 21 q16 -1 12 -21", "#16a34a", 3) for i in range(3))
    return _m12("THREE ROUTES INTO ENAMEL (TOM p506)",
                [("CHEMOPARASITIC: MILLER", lane("Bacteria + carbohydrate", "Acid", "#ef4444", acid), ["Mineral goes first, then the softened residue"]), ("PROTEOLYTIC: GOTTLIEB", lane("Proteolytic bacteria", "Hydrolytic enzymes", "#eab308", lam), ["Organic pathways go first; yellow pigment"]), ("PROTEOLYSIS-CHELATION: SCHATZ", lane("Keratin breakdown", "Chelates grip calcium", "#10b981", claw), ["Both lost together at neutral or alkaline pH"])],
                [("Worms: 5000 BC", "#64748b"), ("Humors: Greeks", "#64748b"), ("Vital: 18th century", "#64748b"), ("Chemical: Parmly 1819", "#64748b"), ("Parasitic: Erdl 1843", "#64748b")],
                [("Sucrose-chelation: Eggers-Lura 1967. Autoimmune: Burch and Jackson 1966. Sulfatase: Pincus", _WHT), ("Generally agreed: the acidogenic theory", _GRN)])


def _svg_m18_class():
    def tooth(cx, cy):
        o = _oval(cx, cy - 32, 7, 5, _CAR, "none", 0) + _tri18(cx, cy, -45, -10, 12, 7) + _path(f"M{cx + 36} {cy + 22} q-9 5 -3 12 q4 -4 3 -12 Z", _CAR, 1, _CAR) + _path(f"M{cx - 31} {cy + 38} q14 6 3 16 Z", _CAR, 1, _CAR)
        o += _path(f"M{cx + 18} {cy - 43} L{cx + 13} {cy - 24} H{cx + 27} L{cx + 32} {cy - 46} Z", "#64748b", 1, "#94a3b8") + _path(f"M{cx + 31} {cy - 44} L{cx + 27} {cy - 23}", _CAR, 4)
        s = _crown18(cx, cy, o)
        for a, b, c, d, txt, an in [(-3, -38, -70, -58, "Pit and fissure", "end"), (-46, -10, -72, -10, "Proximal", "end"), (-32, 46, -72, 46, "Root", "end"), (30, -42, 70, -52, "Recurrent", "start"), (38, 28, 70, 28, "Cervical", "start")]:
            s += _line(cx + a, cy + b, cx + c, cy + d) + _t(cx + c + (-4 if an == "end" else 4), cy + d + 4, txt, _YEL, 11, an)
        return s

    def grid(cx, cy):
        s = ""
        for i, (a, b) in enumerate([("Site 1", "Pits, fissures, grooves"), ("Site 2", "Contact areas"), ("Site 3", "Gingival third")]):
            s += _box(cx - 195, cy - 62 + i * 27, 60, 23, a, "#38bdf8", 11) + _t(cx - 124, cy - 46 + i * 27, b, _WHT, 11, "start")
        for i, (a, b, r) in enumerate([("1 mild", "just past repair", 4), ("2 moderate", "supports filling", 8), ("3 enlarged", "may fracture", 12), ("4 severe", "mostly destroyed", 16)]):
            x = cx - 150 + i * 100
            s += _oval(x, cy + 34, r, r * 0.8, _CAR, "#fbbf24", 1) + _t(x, cy + 60, a, _YEL, 10.5) + _t(x, cy + 74, b, _WHT, 9.5)
        return s
    return _m12("CLASSIFICATION OF DENTAL CARIES (TOM p507-508; DMR p423)",
                [("BY LOCATION", tooth, ["Smooth surface: proximal, buccal, lingual"]), ("MOUNT, 1997: SITE AND SIZE", grid, [""])],
                [("Tissue: enamel, dentin, cementum", "#a78bfa"), ("Virginity: primary, secondary", "#f59e0b"), ("Progress: rapid, slow, arrested", "#10b981")],
                [("On the film (DMR p423): incipient, moderate, advanced, severe", _WHT), ("Teeth are most susceptible in the first 2 years after eruption", _YEL)], cap=48)


def _svg_m18_clinical():
    def dry(cx, cy):
        s = ""
        for x, lab, op, n, c in [(cx - 46, "wet", 0.25, "1.33 to 1.62", "#38bdf8"), (cx + 46, "dry", 1, "1.0 to 1.62", "#e2e8f0")]:
            s += _tooth(x, cy - 2, 40, col="#e7dcc0", s=1.7) + f'<ellipse cx="{x - 5}" cy="{cy - 18}" rx="9" ry="6" fill="#ffffff" stroke="#94a3b8" opacity="{op}"/>' + _t(x, cy - 50, lab, c, 11) + _t(x, cy + 60, n, c, 10)
        return s

    def foti(cam):
        def f(cx, cy):
            s = _crown18(cx - 6, cy + 6, _tri18(cx - 6, cy + 6, 46, -8, -26, 11, "#1c1917"))
            s += f'<rect x="{cx - 92}" y="{cy - 6}" width="36" height="10" rx="4" fill="#64748b"/>' + "".join(_path(f"M{cx - 54} {cy - 1} L{cx - 14} {cy - 20 + i * 18}", "#fde047", 2) for i in range(3)) + _arr(cx + 4, cy - 40, cx + 32, cy - 58)
            if cam:
                return s + _box(cx + 38, cy - 66, 50, 24, "CCD", "#38bdf8", 10) + _arr(cx + 70, cy - 40, cx + 70, cy - 14, "#38bdf8") + _box(cx + 50, cy - 12, 40, 26, "PC", "#38bdf8", 10)
            return s + _path(f"M{cx + 38} {cy - 58} Q{cx + 56} {cy - 74} {cx + 74} {cy - 58} Q{cx + 56} {cy - 44} {cx + 38} {cy - 58} Z", "#0f172a", 1, "#f8fafc") + _oval(cx + 56, cy - 58, 6, 6, "#1d4ed8", "none", 0)
        return f
    return _m12("CLINICAL METHODS, FOTI AND DIFOTI (TOM p508-509)",
                [("DRY THE WHITE SPOT", dry, ["Air is further from enamel in refractive index than water is"]), ("FOTI", foti(False), ["Cold light from the side, viewed from the occlusal; caries is dark"]), ("DIFOTI", foti(True), ["CCD camera and computer; no measure of depth"])],
                [("Visual: low sensitivity, high specificity", "#3b82f6"), ("Explorer: lightly or not at all", "#ef4444"), ("FOTI: 70-90 % of dentinal lesions", "#10b981")],
                [("Separators for a few days open the contact for a blunt probe", _WHT), ("DIFOTI can mistake a white spot for a cavity", _YEL)])


def _svg_m18_aids():
    def meter(cx, cy):
        s = ""
        for i, (c, a) in enumerate([("#22c55e", "no caries"), ("#facc15", "enamel"), ("#f97316", "dentin"), ("#ef4444", "pulp")]):
            y = cy - 48 + i * 32
            s += _oval(cx - 44, y, 12, 12, c) + _t(cx - 20, y + 4, a, _WHT, 12, "start")
        return s

    def echo(cx, cy):
        s = _t(cx - 46, cy - 50, "sound", _GRN, 11) + _t(cx + 46, cy - 50, "carious", _RED, 11)
        s += _path(f"M{cx - 84} {cy + 6} H{cx - 10}", "#22c55e", 2.5) + _path(f"M{cx + 10} {cy + 6} H{cx + 26} L{cx + 34} {cy - 36} L{cx + 44} {cy + 40} L{cx + 54} {cy - 24} L{cx + 62} {cy + 6} H{cx + 86}", "#ef4444", 2.5)
        return s + _t(cx - 46, cy + 56, "no echo", "#cbd5e1", 10) + _t(cx + 46, cy + 56, "high echo", "#cbd5e1", 10)

    def blue(cx, cy):
        s = _tooth(cx - 50, cy + 2, 46, s=2.0) + _oval(cx - 50, cy - 18, 8, 8, "#38bdf8", "#0369a1", 1.5)
        s += "".join(_path(f"M{cx - 34 + i * 12} {cy - 28 - i * 4} q8 10 0 {20 + i * 8}", "#38bdf8", 2) for i in range(3))
        return s + f'<rect x="{cx + 24}" y="{cy - 48}" width="54" height="92" rx="8" fill="#1e293b" stroke="#e2e8f0"/>' + _t(cx + 51, cy - 12, "pH &lt; 5.5", _RED, 10) + _t(cx + 51, cy + 8, "at risk", _YEL, 10)
    return _m12("OTHER AIDS TO DETECT CARIES (TOM p509-511; DMR p422-423)",
                [("CARIES METER", meter, ["Conductance rises with demineralization"]), ("ULTRASOUND, 13.5 MHz", echo, ["Sound enamel absorbs the beam"]), ("BLUETOOTH pH NODE", blue, ["pH meter, power supply, wireless device"])],
                [("Smooth: QLF", "#38bdf8"), ("Occlusal: Diagnodent, conductance", "#a78bfa"), ("Proximal: FOTI", "#fbbf24"), ("D-Carie mini: green to red", "#10b981")],
                [("Enamel dyes: procion, calcein, brilliant blue. Dentin dyes: basic fuchsin 0.5 percent, acid red 52, methylene blue", _WHT), ("Dermatoglyphics: ridges and teeth form together at 6 to 9 weeks", _YEL)])


def _svg_m18_radiographic():
    def plan(shift):
        def f(cx, cy):
            s = "".join(f'<rect x="{x}" y="{cy - 34}" width="62" height="52" rx="18" fill="{_ENA}" stroke="#64748b"/><rect x="{x + 11}" y="{cy - 25}" width="40" height="34" rx="11" fill="{_DEN}"/>' for x in (cx - 64, cx + 2))
            s += _oval(cx - 6, cy - 8, 4, 9, _CAR, "none", 0) + f'<rect x="{cx - 80}" y="{cy + 42}" width="160" height="10" rx="3" fill="#1e293b" stroke="#e2e8f0"/>'
            d = 26 if shift else 0
            s += _arr(cx - 6 + d, cy - 62, cx - 6 - d * 0.65, cy + 40, "#fde047", 2)
            return s + f'<rect x="{cx - 11 - round(d * 0.65)}" y="{cy + 43}" width="10" height="8" fill="#ef4444"/>' + _t(cx - 44, cy + 32, "shadow", _RED, 9.5)
        return f

    def deep(cx, cy):
        s = ""
        for x, w, lab in [(cx - 46, 10, "shallow"), (cx + 46, 30, "deep")]:
            s += f'<rect x="{x - 28}" y="{cy - 34}" width="56" height="52" rx="16" fill="{_ENA}" stroke="#64748b"/><rect x="{x - 19}" y="{cy - 25}" width="38" height="34" rx="10" fill="{_DEN}"/><rect x="{x - 7}" y="{cy - 34}" width="14" height="{w}" fill="{_CAR}"/>'
            s += _arr(x, cy - 62, x, cy - 38, "#fde047", 2) + f'<rect x="{x - 28}" y="{cy + 42}" width="56" height="10" rx="3" fill="#1e293b" stroke="#e2e8f0"/><rect x="{x - 7}" y="{cy + 43}" width="14" height="8" fill="#ef4444"/>' + _t(x, cy + 34, lab, _YEL, 10)
        return s
    return _m12("WHY THE FILM CAN MISLEAD (TOM p510; DMR p430-433)",
                [("CORRECT ANGULATION", plan(False), ["The lesion lies within the enamel"]), ("ALTERED ANGULATION", plan(True), ["The same lesion appears to enter dentin"]), ("BUCCAL LESIONS", deep, ["Shallow and deep give the same shadow"])],
                [("Bitewing: interproximal", "#3b82f6"), ("Periapical: gross and root caries", "#a78bfa"), ("OPG: rampant caries", "#f59e0b")],
                [("Lesions are larger in the mouth than on the film; pulp exposure cannot be read from it", _YEL), ("Xeroradiography: selenium on aluminium, edge enhancement, process within 15 minutes", _WHT)])


def _svg_m18_interproximal():
    def st(o):
        return lambda cx, cy: _crown18(cx, cy, o(cx, cy))
    inc = st(lambda x, y: _tri18(x, y, 46, -6, -6, 5))
    mod = st(lambda x, y: _tri18(x, y, 46, -6, -11, 9))
    adv = st(lambda x, y: _tri18(x, y, 46, -6, -12, 9) + _tri18(x, y, 34, -5, -14, 13))
    sev = st(lambda x, y: _path(f"M{x + 46} {y - 10} L{x + 34} {y - 8} Q{x + 31} {y - 24} {x + 24} {y - 20} Q{x + 10} {y - 10} {x + 12} {y + 4} Q{x + 14} {y + 18} {x + 33} {y + 18} L{x + 35} {y - 3} L{x + 46} {y - 1} Z", _CAR, 1, _CAR))
    return _m12("FOUR STAGES OF INTERPROXIMAL CARIES (TOM p512-513; DMR p423)",
                [("INCIPIENT", inc, ["Notch; not over half of the enamel"]), ("MODERATE", mod, ["Over half of the enamel, not into the DEJ"]), ("ADVANCED", adv, ["Second triangle in dentin, base at the DEJ"]), ("SEVERE", sev, ["Over half of the dentin, near the pulp"])],
                [("Triangle 67 %", "#3b82f6"), ("Diffuse 16 %", "#a78bfa"), ("Both 17 %", "#f59e0b"), ("Susceptible zone 1.0-1.5 mm", "#10b981")],
                [("Starts between the contact point and the free gingival margin, never below the margin", _YEL), ("The white spot takes 3 to 4 years to appear", _WHT)])


def _svg_m18_occlusal():
    def st(o):
        return lambda cx, cy: _crown18(cx, cy, o(cx, cy))
    inc = st(lambda x, y: _path(f"M{x - 3} {y - 29} L{x - 4} {y - 19}", _CAR, 2.5) + _path(f"M{x - 15} {y - 22} L{x} {y - 11} L{x + 15} {y - 22}", "#64748b", 3.5))
    mod = st(lambda x, y: _path(f"M{x} {y - 30} V{y - 14}", _CAR, 2.5) + _path(f"M{x - 20} {y - 24} L{x} {y - 13} L{x + 20} {y - 24} Q{x + 14} {y - 8} {x} {y - 7} Q{x - 14} {y - 8} {x - 20} {y - 24} Z", _CAR, 1, _CAR) + _path(f"M{x - 17} {y - 8} Q{x} {y + 6} {x + 17} {y - 8}", "#ffffff", 4))
    sev = st(lambda x, y: _path(f"M{x - 26} {y - 50} L{x - 22} {y - 14} Q{x} {y + 12} {x + 22} {y - 14} L{x + 26} {y - 50} Z", "#fbbf24", 1.2, "#0b1329") + _path(f"M{x - 22} {y - 14} Q{x} {y + 12} {x + 22} {y - 14}", _CAR, 5))

    def buc(cx, cy):
        s = _path(f"M{cx - 34} {cy + 28} Q{cx - 52} {cy} {cx - 41} {cy - 34} Q{cx - 31} {cy - 50} {cx - 18} {cy - 43} L{cx} {cy - 34} L{cx + 18} {cy - 43} Q{cx + 31} {cy - 50} {cx + 41} {cy - 34} Q{cx + 52} {cy} {cx + 34} {cy + 28} L{cx + 26} {cy + 62} H{cx - 26} Z", "#64748b", 1.2, "#e2e8f0")
        return s + _oval(cx, cy - 12, 9, 9, _CAR, "#ffffff", 4) + _path(f"M{cx - 25} {cy + 16} Q{cx} {cy + 34} {cx + 25} {cy + 16} Q{cx} {cy + 24} {cx - 25} {cy + 16} Z", _CAR, 1, _CAR)
    return _m12("OCCLUSAL, BUCCAL AND CERVICAL CARIES (TOM p514-516; DMR p424-425)",
                [("INCIPIENT", inc, ["Fine gray shadow just under the DEJ"]), ("MODERATE", mod, ["Broad thin zone; opaque band before the pulp"]), ("SEVERE", sev, ["Large cavity; the enamel has collapsed"]), ("BUCCAL PIT, CERVICAL", buc, ["Round with an enamel ring; crescent at the neck"])],
                [("Fissure side wall is attacked first", "#3b82f6"), ("Tiny opening, wide base", "#ef4444"), ("Mach band: optical illusion", "#a78bfa")],
                [("Errors: cuspal enamel hides it; the thin line is missed; it is confused with buccal caries", _WHT), ("A Mach band is present in unaffected teeth too, and is usually less broad", _YEL)])


def _svg_m18_root():
    am = lambda x, y: _path(f"M{x - 20} {y - 45} L{x - 17} {y - 18} H{x + 17} L{x + 20} {y - 45} L{x} {y - 34} Z", "#475569", 1.2, "#94a3b8")

    def root(cx, cy):
        return _crown18(cx, cy - 8, _path(f"M{cx + 32} {cy + 22} Q{cx + 8} {cy + 34} {cx + 27} {cy + 48} L{cx + 34} {cy + 36} Z", _CAR, 1, _CAR)) + _path(f"M{cx - 78} {cy + 62} V{cy + 50} Q{cx - 40} {cy + 44} {cx - 28} {cy + 58} M{cx + 28} {cy + 58} Q{cx + 40} {cy + 44} {cx + 78} {cy + 50} V{cy + 62}", _GUM, 5) + _t(cx + 62, cy + 26, "crater", _YEL, 10)

    def rec(cx, cy):
        o = _path(f"M{cx + 12} {cy - 38} V{cy + 2} H{cx + 47} L{cx + 44} {cy - 28} L{cx + 32} {cy - 48} Z", "#475569", 1.2, "#94a3b8") + _path(f"M{cx + 18} {cy + 4} H{cx + 45} L{cx + 38} {cy + 16} Q{cx + 24} {cy + 18} {cx + 18} {cy + 4} Z", _CAR, 1, _CAR)
        return _crown18(cx, cy, o) + _line(cx + 42, cy + 12, cx + 60, cy + 30) + _t(cx + 66, cy + 44, "gingival margin", _YEL, 9.5)

    def zone(cx, cy):
        o = am(cx, cy) + "".join(_path(f"M{cx + k * 15} {cy - 16} q{k * 9} 8 {k * 2} 15 q{-k * 7} 8 {k * 1} 16", "#ffffff", 5) for k in (-1, 1)) + _path(f"M{cx - 10} {cy + 3} L{cx} {cy + 10} L{cx + 10} {cy + 3}", "#fde68a", 4)
        return _crown18(cx, cy, o) + _t(cx + 66, cy - 2, "Sn, Zn", _YEL, 11) + _line(cx + 46, cy - 4, cx + 22, cy)
    return _m12("ROOT CARIES, RECURRENT CARIES AND THE ZONE UNDER AMALGAM (TOM p516-517; DMR p425-430)",
                [("ROOT CARIES", root, ["Ill-defined saucer or notch after recession"]), ("RECURRENT CARIES", rec, ["Mesiogingival and distogingival margins show best"]), ("OPAQUE S-SHAPED ZONE", zone, ["Beside it, normal dentin looks falsely dark"])],
                [("Root: buccal, lingual, then proximal", "#f59e0b"), ("Recurrent: 16 % of restored teeth", "#ef4444"), ("Amalgam: mercury with other metals", "#94a3b8")],
                [("Exposed root is vulnerable: higher porosity and smaller crystals", _WHT), ("Reparative secondary dentin makes the pulp chamber smaller", _YEL)])


def _svg_m18_rampant():
    def arches(up, lo):
        def f(cx, cy):
            s = ""
            for y, bad, u in [(cy - 24, up, True), (cy + 24, lo, False)]:
                s += f'<rect x="{cx - 88}" y="{y - 26 if u else y - 6}" width="176" height="32" rx="8" fill="{_GUM}"/>'
                for i in range(10):
                    x, d = cx - 77 + i * 17.1, 1 if u else -1
                    w = 15 if i in (0, 1, 8, 9) else 12
                    s += f'<rect x="{x - w / 2:.1f}" y="{y if u else y - 20}" width="{w}" height="20" rx="4" fill="{_ENA}" stroke="#64748b"/>'
                    if i in bad:
                        s += f'<rect x="{x - w / 2 + 1:.1f}" y="{y + 3 if u else y - 19}" width="{w - 2}" height="16" rx="3" fill="{_CAR}"/>'
            return s + _t(cx, cy - 56, "upper", "#cbd5e1", 9.5) + _t(cx, cy + 63, "lower", "#cbd5e1", 9.5)
        return f

    def rad(cx, cy):
        s = ""
        for x in (cx - 58, cx, cx + 58):
            s += _tooth(x, cy + 4, 50, s=1.9) + _path(f"M{x - 21} {cy - 6} Q{x} {cy + 8} {x + 21} {cy - 6} L{x + 19} {cy + 10} Q{x} {cy + 20} {x - 19} {cy + 10} Z", _CAR, 1, _CAR)
        return s
    return _m12("NURSING BOTTLE, RADIATION AND RAMPANT CARIES (TOM p518-520; DMR p426-427)",
                [("NURSING BOTTLE", arches({0, 3, 4, 5, 6, 9}, {0, 2, 7, 9}), ["Upper anteriors, first molars, lower canines"]), ("RADIATION", rad, ["Encircles the necks; xerostomia is the cause"]), ("RAMPANT", arches({0, 1, 3, 4, 6, 8}, {1, 3, 4, 5, 6, 8}), ["Even the immune lower anteriors"])],
                [("Stop the bottle at 12-15 months", "#10b981"), ("Radiation: three clinical types", "#f59e0b"), ("Rampant: 10 or more new a year", "#ef4444")],
                [("Radiation types: widespread superficial, circumferential, pigmentation of the crown", _WHT), ("Tranquilizers and sedatives reduce saliva and impair remineralization", _YEL)])


def _svg_m18_arrested():
    def ac(cx, cy):
        return _crown18(cx, cy, _path(f"M{cx} {cy - 30} V{cy - 16}", _CAR, 3) + _path(f"M{cx - 4} {cy - 18} Q{cx - 28} {cy - 24} {cx - 24} {cy - 4} Q{cx - 14} {cy + 10} {cx} {cy + 10} Q{cx + 14} {cy + 10} {cx + 24} {cy - 4} Q{cx + 28} {cy - 24} {cx + 4} {cy - 18} Z", _CAR, 1, "#a8673a"))

    def ch(cx, cy):
        return _crown18(cx, cy, _path(f"M{cx - 26} {cy - 50} L{cx - 19} {cy - 18} Q{cx} {cy - 6} {cx + 19} {cy - 18} L{cx + 26} {cy - 50} Z", "#64748b", 1, "#0b1329") + _path(f"M{cx - 19} {cy - 17} Q{cx} {cy - 5} {cx + 19} {cy - 17}", "#78350f", 6))

    def ar(cx, cy):
        o = f'<rect x="{cx - 56}" y="{cy - 56}" width="112" height="44" fill="{_PANEL}"/>' + _path(f"M{cx - 42} {cy - 14} Q{cx} {cy + 6} {cx + 42} {cy - 14}", "#78350f", 6) + _path(f"M{cx - 36} {cy - 6} Q{cx} {cy + 12} {cx + 36} {cy - 6}", "#ffffff", 3)
        return _crown18(cx, cy, o) + _t(cx, cy - 34, "crown lost", "#cbd5e1", 10) + _t(cx + 68, cy + 14, "sclerotic", _YEL, 9.5) + _t(cx + 68, cy + 27, "line", _YEL, 9.5)
    return _m12("ACUTE, CHRONIC AND ARRESTED CARIES (TOM p520)",
                [("ACUTE", ac, ["Small opening: little saliva, no buffering; constant pain"]), ("CHRONIC", ch, ["Large opening, brown dentin, late pulp involvement"]), ("ARRESTED", ar, ["Eburnation: brown, polished, hard dentin"])],
                [("Pre-eruptive: developing permanent crown", "#38bdf8"), ("Linear enamel: neonatal line", "#a78bfa"), ("Acute: young adults", "#f59e0b")],
                [("Pre-eruptive caries: uncover the tooth as soon as the lesion is accessible", _WHT), ("Linear enamel caries: deciduous upper front teeth, metabolic disturbance or trauma", _YEL)])


def _svg_m18_burnout():
    def base(cx, cy, o):
        return _bone(cx - 84, cy + 36, 168, 30) + _crown18(cx, cy, o)

    def burn(cx, cy):
        o = "".join(_path(f"M{cx + k * 35} {cy + 26} L{cx + k * 14} {cy + 32} L{cx + k * 31} {cy + 40} Z", "#334155", 1, "#334155") for k in (-1, 1)) + _path(f"M{cx - 34} {cy + 27} L{cx - 30} {cy + 42} M{cx + 34} {cy + 27} L{cx + 30} {cy + 42}", "#f8fafc", 1.5)
        return base(cx, cy, o)

    def car(cx, cy):
        return base(cx, cy, _path(f"M{cx + 40} {cy + 16} L{cx + 27} {cy + 14} L{cx + 19} {cy + 22} L{cx + 17} {cy + 31} L{cx + 22} {cy + 41} L{cx + 34} {cy + 44} Z", _PANEL, 1, _PANEL) + _path(f"M{cx + 38} {cy + 16} L{cx + 27} {cy + 14} L{cx + 19} {cy + 22} L{cx + 17} {cy + 31} L{cx + 22} {cy + 41} L{cx + 30} {cy + 44}", _CAR, 4))

    def beam(cx, cy):
        s = ""
        for i, (a, segs, sh) in enumerate([("Crown", [(16, _ENA), (52, _DEN), (16, _ENA)], "#f8fafc"), ("Neck", [(52, _DEN)], "#1e293b"), ("Root", [(16, "#94a3b8"), (46, _DEN), (16, "#94a3b8")], "#cbd5e1")]):
            y, x = cy - 50 + i * 42, cx - 12 - sum(w for w, _ in segs) / 2
            s += _t(cx - 90, y + 4, a, _YEL, 10, "start") + _path(f"M{cx - 62} {y} H{cx + 46}", "#fde047", 1.5)
            for w, c in segs:
                s += f'<rect x="{x}" y="{y - 13}" width="{w}" height="26" fill="{c}" stroke="#475569"/>'
                x += w
            s += _arr(cx + 32, y, cx + 50, y, "#fde047", 1.5) + f'<rect x="{cx + 54}" y="{y - 13}" width="28" height="26" fill="{sh}" stroke="#e2e8f0"/>'
        return s
    return _m12("CERVICAL BURNOUT VERSUS CERVICAL CARIES (TOM p521; DMR p427-429)",
                [("BURNOUT", burn, ["Triangle between enamel cap and bone; edge intact"]), ("CARIES", car, ["Saucer, ragged, cavitated; localized"]), ("WHAT THE BEAM CROSSES", beam, ["Neck: dentin only, so no opaque shadow"])],
                [("Burnout: all teeth, mostly premolars", "#3b82f6"), ("More with higher exposure", "#f59e0b"), ("More beside metal", "#94a3b8")],
                [("Other mimics: erosion, non-opaque filling, internal and external resorption, enamel hypoplasia", _WHT), ("Internal resorption effaces the pulp outline and may show a pink tinge", _YEL)])


def _svg_m18_control():
    p = _open14(470, "CONTROL OF DENTAL CARIES (TOM p522-523)")
    p.append(_panel(310, 50, 280, 300, "THREE SITES OF FLUORIDE ACTION"))
    p.append(f'<rect x="324" y="226" width="252" height="110" rx="10" fill="{_GUM}"/>' + _tooth(385, 226, 80, s=2.4) + _path("M352 206 Q385 238 418 206", "#fde68a", 5) + _path("M478 330 Q470 276 492 262 L506 272 L520 262 Q542 276 534 330 Z", "#64748b", 1.2, _ENA) + _path("M488 330 Q484 288 506 284 Q528 288 524 330 Z", "#a16207", 1, _DEN))
    p.append(_t(385, 100, "2. Newly erupted enamel", _YEL, 10.5) + _t(385, 115, "calcification improves", _WHT, 10) + _arr(385, 122, 385, 172, "#38bdf8") + _t(512, 150, "3. Plaque", _YEL, 10.5) + _t(512, 165, "less acid, more repair", _WHT, 10) + _arr(480, 176, 424, 208, "#38bdf8") + _t(510, 206, "1. Unerupted tooth", _YEL, 10.5) + _arr(506, 212, 506, 256, "#38bdf8"))
    p.append(_panel(24, 50, 276, 300, "MECHANICAL AND DIETARY") + _wrap(162, 96, [("First: excavate and restore active lesions", _YEL), "Low carbohydrate, sugar free, phosphate", "Toothbrush after each meal", "Floss: gingival to the contact", "Mouth rinse, irrigator, chewing gum", "Fibrous food acts as a detergent", "Fissure sealant after acid pretreatment"], 42, 10.8, 16, 14))
    p.append(_panel(600, 50, 276, 300, "OTHER CHEMICAL AGENTS") + _wrap(738, 96, [("Chlorhexidine, alexidine: antiplaque", _YEL), "Silver nitrate plugs enamel lamellae", "Zinc chloride: little value", "Vitamin K: less acid", "Sarcosinate: pH stays above 5.5", "Urea: ammonia neutralizes acid", "Chlorophyllin, nitrofurans", "Penicillin: inhibits lactobacilli"], 42, 10.8, 16, 10))
    _strip(p, 364, [("Water fluoridation: most effective", "#10b981"), ("Rinse: care under 4 years", "#f59e0b"), ("Supplement: birth to second molars", "#38bdf8")])
    p.append(_t(450, 430, "Chlorhexidine: bitter taste, brown discoloration, painful desquamation of the mucosa", _RED, 11))
    return "".join(p) + '</svg>'


REGISTRY.update({
    "om_m18_definition_pathogenesis": _svg_m18_path,
    "om_m18_theories": _svg_m18_theories,
    "om_m18_classification": _svg_m18_class,
    "om_m18_clinical_diagnosis": _svg_m18_clinical,
    "om_m18_other_aids": _svg_m18_aids,
    "om_m18_radiographic_methods": _svg_m18_radiographic,
    "om_m18_interproximal": _svg_m18_interproximal,
    "om_m18_occlusal_cervical": _svg_m18_occlusal,
    "om_m18_root_recurrent": _svg_m18_root,
    "om_m18_nursing_radiation_rampant": _svg_m18_rampant,
    "om_m18_arrested_other": _svg_m18_arrested,
    "om_m18_radiographic_dd_burnout": _svg_m18_burnout,
    "om_m18_control": _svg_m18_control,
})

LAYMAN_ANALOGIES.update({
    "om_m18_definition_pathogenesis": {"title": "A Bank Account", "analogy": "Acid withdraws calcium, saliva deposits it. One withdrawal does no harm. Snack all day and the account goes into debt: that debt is the cavity."},
    "om_m18_theories": {"title": "Breaking Into a Brick Wall", "analogy": "Miller's burglar dissolves the bricks, Gottlieb's digs out the mortar, and Schatz's burglar turns the mortar into hooks that pull the bricks out."},
    "om_m18_classification": {"title": "Address and Damage Report", "analogy": "Mount's site is the address of the fire, his size is the damage report. The repair crew needs both."},
    "om_m18_clinical_diagnosis": {"title": "Frosted Glass", "analogy": "Wet frosted glass looks clear; dry it and the frost shows. A dried white spot is the same trick with porous enamel."},
    "om_m18_other_aids": {"title": "Traffic Light", "analogy": "The caries meter is a traffic light with an extra lamp: green go, yellow enamel, orange dentin, red pulp."},
    "om_m18_radiographic_methods": {"title": "Shadow on a Wall", "analogy": "Move the lamp sideways and your shadow shifts though you stood still. Move the tube head and an enamel lesion jumps into dentin."},
    "om_m18_interproximal": {"title": "Woodpecker Hole", "analogy": "The hole in the bark is small, but under the bark the wood is eaten sideways. The bark is enamel, the wood is dentin."},
    "om_m18_occlusal_cervical": {"title": "A Cave With a Tiny Mouth", "analogy": "You can step over the mouth of a cave without noticing the hall below. Occlusal caries is that hall under a stained fissure."},
    "om_m18_root_recurrent": {"title": "A Patch on a Tire", "analogy": "Recurrent caries is the leak at the edge of the patch. Root caries is wear on the side wall that was never built to touch the road."},
    "om_m18_nursing_radiation_rampant": {"title": "Three Ways to Dry a River", "analogy": "Saliva is the river that washes the teeth. Sleep slows it, radiation stops it, sedatives thin it out. In all three the banks rot."},
    "om_m18_arrested_other": {"title": "Closed and Open Rooms", "analogy": "Acute caries burns in a closed room where no firefighter (saliva) can enter. Open the door wide and the fire slows, and may go out."},
    "om_m18_radiographic_dd_burnout": {"title": "A Thin Part of the Curtain", "analogy": "Light shines through the thin part of every curtain in the row: that is burnout. Light through one curtain only means that one has a hole."},
    "om_m18_control": {"title": "Guard, Broom and Armor", "analogy": "Diet keeps the enemy hungry, brush and floss are the broom, fluoride is the armor and sealant is the lid on the trench."},
})

FLASHCARDS.update({
    "om_m18_definition_pathogenesis": [{"q": "Define dental caries.", "a": "A microbial disease of the calcified tissues with demineralization of the inorganic portion and destruction of the organic substance (TOM p505)."}, {"q": "What is the critical pH?", "a": "5.5 (TOM p505)."}, {"q": "Which organism is of primary concern?", "a": "Streptococcus mutans (TOM p505)."}, {"q": "When does remineralization begin?", "a": "After about 30 minutes (TOM p505)."}, {"q": "Which form of food is most cariogenic?", "a": "Sticky food (TOM p505)."}],
    "om_m18_theories": [{"q": "Who proposed the chemoparasitic theory?", "a": "W.D. Miller, from 1889 (TOM p506)."}, {"q": "At what temperature did Miller incubate food with saliva?", "a": "37 degrees C (TOM p506)."}, {"q": "Who proposed the proteolytic theory?", "a": "Gottlieb, 1944 (TOM p506)."}, {"q": "At what pH does chelation act?", "a": "Neutral or even alkaline (TOM p506)."}, {"q": "Why is the sulfatase theory unlikely?", "a": "Sulfated polysaccharides in enamel are few and not accessible (TOM p507)."}],
    "om_m18_classification": [{"q": "Why are newly erupted teeth susceptible?", "a": "Calcification needs a further 2 years to be completed (TOM p507)."}, {"q": "Which pits are vulnerable?", "a": "Lingual of maxillary first molars, buccal of mandibular first molars, lingual of maxillary incisors (TOM p507)."}, {"q": "What is virginity of the lesion?", "a": "Whether it is primary or secondary (TOM p507)."}, {"q": "Who gave the site and size classification?", "a": "Mount, 1997 (TOM p508)."}, {"q": "What is size 1?", "a": "A lesion just beyond remineralization (TOM p508)."}],
    "om_m18_clinical_diagnosis": [{"q": "What are the qualities of an ideal caries test?", "a": "Accurate, sensitive, specific, reproducible, reliable and not transferring bacteria (TOM p508)."}, {"q": "Why is a white spot clearer when dried?", "a": "Air replaces water, and its refractive index is further from enamel (TOM p508)."}, {"q": "Why avoid a sharp explorer?", "a": "It may cavitate a superficial lesion or inoculate a sterile fissure (TOM p508)."}, {"q": "Expand FOTI.", "a": "Fiberoptic transilluminator (TOM p509)."}, {"q": "What does DIFOTI add?", "a": "A digital CCD camera and computer analysis (TOM p509)."}],
    "om_m18_other_aids": [{"q": "Give the four lights of the caries meter.", "a": "Green no caries, yellow enamel, orange dentin, red pulp (TOM p509)."}, {"q": "What happens to fluorescence in caries?", "a": "It decreases locally (TOM p509)."}, {"q": "Ultrasound frequency used?", "a": "13.5 MHz (TOM p510)."}, {"q": "What is a videoscope?", "a": "A camera integrated with an endoscope that records a magnified image (TOM p510)."}, {"q": "Who coined dermatoglyphics?", "a": "Harold Cummins and Midlo in 1926 (TOM p511)."}],
    "om_m18_radiographic_methods": [{"q": "Which film is best for proximal caries?", "a": "Bitewing (TOM p510; DMR p422)."}, {"q": "How much mineral loss is needed to see caries?", "a": "20 to 30 percent in TOM, about 40 percent in DMR (TOM p510; DMR p422)."}, {"q": "Why may an OPG show occlusal caries well?", "a": "The lesion is in the focused slice and the buccal and lingual surfaces are blurred (DMR p422)."}, {"q": "How fast must it be processed?", "a": "Within 15 minutes (TOM p510)."}, {"q": "Disadvantage of a digital sensor?", "a": "Smaller, stiffer and thicker, so fewer surfaces and more retakes (DMR p422)."}],
    "om_m18_interproximal": [{"q": "Where does interproximal caries start?", "a": "Between the contact point and the free gingival margin (TOM p512; DMR p423)."}, {"q": "How long does a white spot take to appear?", "a": "3 to 4 years (TOM p511)."}, {"q": "Vertical size of the susceptible zone?", "a": "1.0 to 1.5 mm (TOM p512)."}, {"q": "Percentages of its three appearances?", "a": "Triangle 67, diffuse 16, combined 17 (TOM p512; DMR p423)."}, {"q": "Define a severe lesion.", "a": "Penetrates more than half of the dentin (TOM p513; DMR p423)."}],
    "om_m18_occlusal_cervical": [{"q": "Another name for pit and fissure caries?", "a": "Occlusal caries (TOM p514)."}, {"q": "First radiographic sign of occlusal caries?", "a": "Fine gray shadow just under the DEJ (TOM p515; DMR p424)."}, {"q": "What is the Mach band effect?", "a": "An optical illusion at boundaries of sharp contrast (DMR p424)."}, {"q": "Name the three errors in reading occlusal caries.", "a": "Cuspal superimposition, missed thin line, confusion with buccal caries (TOM p514-515; DMR p425)."}, {"q": "Can the film separate buccal from lingual caries?", "a": "It is difficult; clinical examination decides (TOM p514; DMR p425)."}],
    "om_m18_root_recurrent": [{"q": "Which tissues are involved in root caries?", "a": "Cementum and dentin (TOM p516; DMR p425)."}, {"q": "Why is exposed root vulnerable?", "a": "Higher porosity and smaller crystals (TOM p516)."}, {"q": "Radiographic appearance?", "a": "Ill-defined saucer-like crater (TOM p516; DMR p425)."}, {"q": "What percentage of restored teeth have it?", "a": "16 percent (TOM p516)."}, {"q": "What shape has the zone?", "a": "S-shaped, following the tubules (TOM p517; DMR p429-430)."}],
    "om_m18_nursing_radiation_rampant": [{"q": "Which teeth are affected in nursing bottle caries?", "a": "Maxillary anteriors, first permanent molars and mandibular canines (TOM p519; DMR p427)."}, {"q": "Can human milk be cariogenic?", "a": "Yes, its lactose can be, if it stagnates (TOM p518)."}, {"q": "Causative factor in radiation caries?", "a": "Xerostomia from loss of salivary gland function (DMR p427)."}, {"q": "Name its three clinical types.", "a": "Widespread superficial, circumferential and pigmentation of the crown (TOM p519)."}, {"q": "Which drugs contribute?", "a": "Tranquilizers and sedatives (TOM p519)."}],
    "om_m18_arrested_other": [{"q": "Define arrested caries.", "a": "Caries that becomes static or stationary with no tendency for further progression (TOM p520)."}, {"q": "On which surfaces does arrested caries occur?", "a": "Exclusively occlusal surfaces (TOM p520)."}, {"q": "What is pre-eruptive caries?", "a": "A defect on the crown of a developing permanent tooth without infection of the primary tooth (TOM p520; DMR p427)."}, {"q": "Its cause?", "a": "Metabolic disturbances or trauma (TOM p520)."}, {"q": "Who gets acute caries?", "a": "Young adults most commonly (TOM p520)."}],
    "om_m18_radiographic_dd_burnout": [{"q": "Define cervical burnout.", "a": "An artefactual radiolucency created by tooth anatomy and variable penetration of the beam (DMR p428)."}, {"q": "What bounds burnout above and below?", "a": "Enamel cap or restoration above, alveolar bone level below (TOM p521; DMR p428)."}, {"q": "What makes burnout more obvious?", "a": "Increased exposure and metallic restorations (DMR p429)."}, {"q": "How is a non-opaque filling recognized?", "a": "By its sharp, prepared margins (TOM p520; DMR p427)."}, {"q": "How does hypoplasia appear?", "a": "Several small dark spots across the tooth (TOM p521; DMR p428)."}],
    "om_m18_control": [{"q": "What is the first step in caries control?", "a": "Treat all active lesions by excavation and restoration (TOM p522)."}, {"q": "What does floss reach that a brush cannot?", "a": "Plaque gingival to the contact areas on proximal surfaces (TOM p522)."}, {"q": "Most effective public measure?", "a": "Communal water fluoridation (TOM p523)."}, {"q": "How long are fluoride supplements given?", "a": "From shortly after birth to eruption of the second permanent molars (TOM p523)."}, {"q": "How does urea act?", "a": "Urease releases ammonia, which neutralizes acid (TOM p523)."}],
})


# ---------------------------------------------------------------- TOM Chapter 21 (gingival and periodontal diseases, with DMR Chapter 22)

_INF, _BON, _PUS = "#dc2626", "#64748b", "#fde047"


def _perio21(cx, cy, bl=4, br=4, gl=-22, gr=-22, gum=_GUM, over="", tooth="#e2e8f0"):
    """Single tooth in section. bl, br: bone crest; gl, gr: gingival margin, all relative to cy."""
    s = ""
    for k, b, g in ((-1, bl, gl), (1, br, gr)):
        i = max(11, 24 - 13.4 * (b + 14) / 64)
        s += _path(f"M{cx + k * 10} {cy + 62} L{cx + k * 21} {cy + g} Q{cx + k * 40} {cy + g - 2} {cx + k * 54} {cy + g + 30} L{cx + k * 56} {cy + 62} Z", "#be185d", 1, gum)
        s += _path(f"M{cx + k * 10} {cy + 62} L{cx + k * i:.0f} {cy + b} L{cx + k * 40} {cy + b} L{cx + k * 46} {cy + 62} Z", "#cbd5e1", 1, _BON)
    return s + _tooth(cx, cy - 14, 64, col=tooth, s=1.9) + over


def _molar21(x, y, col="#e2e8f0"):
    return _path(f"M{x - 20} {y} Q{x - 27} {y - 30} {x - 12} {y - 30} L{x} {y - 24} L{x + 12} {y - 30} Q{x + 27} {y - 30} {x + 20} {y} L{x + 16} {y + 44} Q{x + 12} {y + 51} {x + 8} {y + 44} L{x} {y + 14} L{x - 8} {y + 44} Q{x - 12} {y + 51} {x - 16} {y + 44} Z", "#94a3b8", 1, col)


def _film21(cx, cy, pts, over="", w=84, under=""):
    """Film-like view: bone below the crest line through pts (relative x, y), two molars in front."""
    d = " L".join(f"{cx + a} {cy + b}" for a, b in pts)
    return f'<rect x="{cx - w}" y="{cy - 62}" width="{2 * w}" height="124" rx="6" fill="#020617"/>' + _path(f"M{cx - w} {cy + 60} L{d} L{cx + w} {cy + 60} Z", "#cbd5e1", 1.5, _BON) + under + _molar21(cx - 40, cy - 12) + _molar21(cx + 40, cy - 12) + over


def _gum21(cx, cy, rise=0, gum=_GUM, n=4, tw=40, over=""):
    """Teeth with the gingiva raised over the crowns by 'rise'."""
    x0 = cx - n * tw / 2
    s = "".join(f'<rect x="{x0 + i * tw + 2:.0f}" y="{cy - 50}" width="{tw - 4}" height="70" rx="9" fill="#f1f5f9" stroke="#64748b"/>' for i in range(n))
    return s + _path(_scallop(cx, cy - rise, n, tw) + f"V{cy + 54} H{x0:.0f} Z", "#be185d", 1, gum) + over


def _svg_m21_normal():
    def gin(cx, cy):
        s = _perio21(cx - 26, cy)
        for y, a, x in [(-22, "free gingiva", 14), (0, "attached gingiva", 26), (26, "alveolar mucosa", 30), (48, "alveolar bone", 8)]:
            s += _line(cx + x - 6, cy + y, cx + 34, cy + y) + _t(cx + 36, cy + y + 4, a, _YEL, 8.5, "start")
        return s

    def fib(cx, cy):
        s = _bone(cx - 84, cy + 2, 56, 62) + _bone(cx + 28, cy + 2, 56, 62) + _tooth(cx, cy - 14, 58, s=1.9)
        for k in (-1, 1):
            for a, b, c, e, col in [(17, -6, 34, 6, "#f472b6"), (17, 8, 29, 8, "#38bdf8"), (13, 28, 29, 16, "#fbbf24"), (10, 40, 29, 28, "#fbbf24"), (5, 48, 18, 60, "#a78bfa")]:
                s += _path(f"M{cx + k * a} {cy + b} L{cx + k * c} {cy + e}", col, 2.5)
        return s + _t(cx - 56, cy - 14, "crest", "#f472b6", 9.5) + _t(cx + 58, cy - 8, "horizontal", "#38bdf8", 9.5) + _t(cx + 57, cy + 28, "oblique", _YEL, 9.5) + _t(cx - 56, cy + 56, "apical", "#ddd6fe", 9.5)

    def fre(cx, cy):
        s = ""
        for i, (y, a) in enumerate([(30, "I"), (14, "II"), (-3, "III"), (-22, "IV")]):
            x = cx - 63 + i * 42
            s += f'<rect x="{x - 19}" y="{cy - 40}" width="17" height="40" rx="5" fill="#f1f5f9"/><rect x="{x + 2}" y="{cy - 40}" width="17" height="40" rx="5" fill="#f1f5f9"/>' + _path(f"M{x - 20} {cy + 60} V{cy - 6} Q{x - 10} {cy + 6} {x} {cy - 14} Q{x + 10} {cy + 6} {x + 20} {cy - 6} V{cy + 60} Z", "#be185d", 1, _GUM)
            s += _path(f"M{x - 20} {cy + 34} H{x + 20}", "#9d174d", 1, dash="3,3") + _path(f"M{x - 5} {cy + 60} L{x} {cy + y} L{x + 5} {cy + 60} Z", "#7f1d1d", 1, "#b91c1c") + _t(x, cy - 48, a, _YEL, 11)
        return s
    return _m12("NORMAL PERIODONTIUM (TOM p561-563)",
                [("GINGIVA AND BONE", gin, ["Pale coral pink, firm, stippled; child: redder, not stippled"]), ("PRINCIPAL FIBERS", fib, ["Also transseptal and, in furcated teeth, interradicular"]), ("FRENUM TYPES I TO IV", fre, ["Junction; attached gingiva; papilla; across the papilla"])],
                [("Ligament 0.25-0.40 mm", "#38bdf8"), ("Epithelial attachment 0.2 cm", "#f472b6"), ("Crest 1-1.5 mm from the CEJ", "#fbbf24")],
                [("Col: concavity below the contact, lined by remnants of the enamel organs", _WHT), ("Lymph: anterior lower gingiva to submental nodes, the rest to submandibular nodes", _YEL)])


def _svg_m21_class():
    p = _open14(500, "CLASSIFICATION OF PERIODONTAL DISEASES AND CONDITIONS, 1999 (TOM p563)")
    data = [("1. GINGIVAL DISEASES", "Plaque-induced; non-plaque-induced", "#f472b6"), ("2. CHRONIC PERIODONTITIS", "Localized; generalized", "#38bdf8"), ("3. AGGRESSIVE PERIODONTITIS", "Localized; generalized", "#ef4444"), ("4. SYSTEMIC DISEASE", "Periodontitis as a manifestation", "#a78bfa"),
            ("5. NECROTIZING", "NUG; NUP", "#94a3b8"), ("6. ABSCESSES", "Gingival; periodontal; pericoronal", "#fde047"), ("7. ENDODONTIC LESION", "Endo-perio; perio-endo; combined", "#f59e0b"), ("8. DEFORMITIES", "Tooth-related; mucogingival; occlusal trauma", "#10b981")]
    for i, (a, b, c) in enumerate(data):
        x, y = 24 + (i % 4) * 215, 50 + (i // 4) * 104
        p.append(f'<rect x="{x}" y="{y}" width="207" height="92" rx="8" fill="{_PANEL}" stroke="{c}" stroke-width="1.5"/>' + _t(x + 103, y + 28, a, c, 11, weight="700") + _wrap(x + 103, y + 52, [b], 32, 10.5))
    p.append(_t(230, 288, "SEVERITY: CLINICAL ATTACHMENT LOSS", _TITLE, 12, weight="700") + _t(670, 288, "EXTENT: SITES INVOLVED", _TITLE, 12, weight="700"))
    for i, (a, b, w, c) in enumerate([("Slight", "1-2 mm", 60, "#10b981"), ("Moderate", "3-4 mm", 130, "#f59e0b"), ("Severe", "5 mm or more", 210, "#ef4444")]):
        y = 304 + i * 34
        p.append(_t(100, y + 17, a, _WHT, 11, "end") + f'<rect x="110" y="{y}" width="{w}" height="24" rx="4" fill="{c}"/>' + _t(118 + w, y + 17, b, _WHT, 11, "start"))
    p.append(f'<rect x="490" y="312" width="108" height="34" fill="#38bdf8"/><rect x="598" y="312" width="252" height="34" fill="#1d4ed8"/>' + _t(544, 334, "Localized", "#0f172a", 11) + _t(724, 334, "Generalized", _WHT, 11) + _line(598, 304, 598, 360) + _t(598, 378, "30 percent", _YEL, 11))
    p.append(_t(450, 440, "Gingivitis has no attachment loss, or a stable one; periodontitis has clinically detectable loss", _YEL, 11) + _t(450, 466, "DMR p438: acute and chronic gingivitis; acute, chronic and early onset periodontitis; systemic conditions", _WHT, 11))
    return "".join(p) + '</svg>'


def _svg_m21_fibro():
    def mouth(cx, cy):
        s = _gum21(cx, cy, 30, "#fbcfe8")
        return s + _dots([(cx - 70 + (i * 23) % 142, cy - 12 + (i * 17) % 60) for i in range(26)], 3, "#f9a8d4")

    def his(cx, cy):
        s = f'<rect x="{cx - 86}" y="{cy - 60}" width="172" height="122" fill="#fce7f3"/>' + _path(f"M{cx - 86} {cy - 60} H{cx + 86} V{cy - 30} " + " ".join(f"L{cx + 74 - i * 24} {cy - 30} L{cx + 70 - i * 24} {cy + 12} L{cx + 64 - i * 24} {cy - 30}" for i in range(6)) + f" H{cx - 86} Z", "#9d174d", 1, "#c084a8")
        return s + "".join(_path(f"M{cx - 82} {cy + 26 + i * 10} q22 -9 42 0 t42 0 t42 0 t38 0", "#be185d", 2.5) for i in range(4))

    def syn(cx, cy):
        return "".join(_box(cx - 80, cy - 60 + i * 42, 160, 32, a, c, 11.5) for i, (a, c) in enumerate([("Hypertrichosis", "#a78bfa"), ("Epilepsy", "#f59e0b"), ("Mental retardation", "#38bdf8")]))
    return _m12("HEREDITARY GINGIVAL FIBROMATOSIS (TOM p563-565)",
                [("PEBBLED, PALE, FIRM", mouth, ["Covers the crowns and may prevent eruption; no pain or bleeding"]), ("HISTOLOGY", his, ["Long rete pegs over dense, coarse collagen; few cells or vessels"]), ("COMMONEST SYNDROME", syn, ["Also hearing loss, growth retardation, limb abnormalities"])],
                [("Autosomal dominant", "#3b82f6"), ("Not related to plaque control", "#f59e0b"), ("At birth or tooth eruption", "#10b981")],
                [("Synonyms: elephantiasis gingivae, congenital macrogingivae", _WHT), ("Surgery exposes the teeth but recurrence is common; extraction gives dramatic improvement", _YEL)])


def _svg_m21_gingivitis():
    def st(gum, g, b, dots):
        def f(cx, cy):
            o = "".join(_path(f"M{cx + k * 28} {cy - 6 + i * 9} q{k * 5} -5 {k * 12} 0", "#7f1d1d", 1 + dots * 0.7) for k in (-1, 1) for i in range(dots))
            return _perio21(cx, cy, b, b, g, g, gum) + o
        return f
    return _m12("STAGES OF GINGIVITIS AND THE AGE OF PLAQUE (TOM p566)",
                [("I: 2-4 DAYS", st("#f9a8d4", -22, 14, 1), ["Dilated capillaries; no clinical sign"]), ("II: 4-7 DAYS", st("#fb7185", -24, 14, 1), ["Erythema; bleeding on probing"]), ("III: 14-21 DAYS", st("#e11d48", -30, 14, 2), ["Engorged vessels, sluggish flow"]), ("IV: ADVANCED", st("#9f1239", -20, 32, 2), ["Bone involved: periodontal destruction"])],
                [("First signs: more fluid, bleeding", "#ef4444"), ("Color starts in the papilla", "#f472b6"), ("Reversible", "#10b981")],
                [("Collagenase, hyaluronidase, protease and endotoxin open the spaces of the junctional epithelium", _WHT), ("Chlorhexidine 0.2 percent for 2 weeks; follow-up every 6 months", _GRN)])


def _svg_m21_systemic():
    def pl(cx, cy):
        return _gum(cx, cy, margin="#dc2626")

    def pc(cx, cy):
        return _gum(cx, cy, gum="#ef2b2b") + _dots([(cx - 70 + (i * 29) % 142, cy + 18 + (i * 13) % 30) for i in range(20)], 2, "#fecaca")

    def lst(cx, cy):
        s = ""
        for i, (a, b) in enumerate([("Puberty", "sex hormones"), ("Pregnancy", "2nd trimester"), ("Diabetes", "type I, children"), ("Leukemia", "acute myeloid"), ("Neutropenia", "14-36 day cycle"), ("Scurvy", "vitamin C")]):
            s += _t(cx - 90, cy - 50 + i * 21, a, _YEL, 11, "start") + _t(cx + 90, cy - 50 + i * 21, b, _WHT, 10.5, "end")
        return s
    return _m12("MODIFIED GINGIVITIS AND PLASMA CELL GINGIVITIS (TOM p566-568)",
                [("PLAQUE GINGIVITIS", pl, ["Begins at the papilla and margin"]), ("PLASMA CELL GINGIVITIS", pc, ["Whole free and attached gingiva bright red, granular, friable"]), ("SYSTEMIC FACTORS", lst, ["They exaggerate the response to plaque"])],
                [("Allergen: gum, dentifrice, diet", "#f59e0b"), ("Burning mouth, angular cheilitis", "#ef4444"), ("Stop the allergen", "#10b981")],
                [("Local factors: enamel pearl, cemental tear, subgingival margin, root fracture, deep bite, palatogingival groove", _WHT), ("Ovulation: gingival fluid rises by 20 percent in 75 percent of women", _YEL)])


def _svg_m21_enlarge():
    def ab(cx, cy):
        s = _gum(cx, cy) + _dome(cx + 2, cy + 34, 24, 44, "#e11d48", "#fecdd3") + _oval(cx + 2, cy + 4, 6, 5, _PUS, "#b45309", 1)
        return s + _path(f"M{cx + 30} {cy - 34} L{cx + 10} {cy + 18}", "#38bdf8", 3) + _t(cx + 58, cy - 54, "bristle", "#bae6fd", 10)

    def life(cx, cy):
        s = _gum(cx, cy)
        return s + "".join(_path(f"M{cx - 78 + i * 40} {cy - 2} Q{cx - 60 + i * 40} {cy + 24} {cx - 42 + i * 40} {cy - 2}", "#be123c", 13) + _path(f"M{cx - 76 + i * 40} {cy - 4} Q{cx - 60 + i * 40} {cy + 19} {cx - 44 + i * 40} {cy - 4}", "#fb7185", 2) for i in range(4))

    def mass(cx, cy):
        return _gum(cx, cy) + _path(f"M{cx - 5} {cy + 4} Q{cx - 34} {cy - 2} {cx - 28} {cy - 26} Q{cx} {cy - 46} {cx + 28} {cy - 26} Q{cx + 34} {cy - 2} {cx + 5} {cy + 4} Z", "#fecdd3", 1.2, "#be123c")
    return _m12("INFLAMMATORY GINGIVAL ENLARGEMENT (TOM p568-570)",
                [("GINGIVAL ABSCESS", ab, ["Foreign body; red and shiny, fluctuant in 24 to 48 hours"]), ("LIFE PRESERVER BULGE", life, ["Chronic type: soft, deep red, painless, bleeds easily"]), ("DISCRETE MASS", mass, ["Sessile or pedunculated; may shrink and flare"])],
                [("Inflammatory", "#ef4444"), ("Drug induced", "#a78bfa"), ("Combined", "#f59e0b"), ("Systemic disease", "#38bdf8"), ("Neoplastic", "#94a3b8")],
                [("Mouth breathing: anterior gingiva. Abscess: incise, drain, rinse every 2 hours", _WHT), ("Residual enlargement: gingivoplasty, gingivectomy or flap surgery", _GRN)])


def _svg_m21_drug():
    P = "#fda4c4"

    def bead(cx, cy):
        return _gum(cx, cy) + "".join(_oval(cx + a, cy - 4, 10, 12, P, "#be185d", 1.2) for a in (-40, 0))

    def lob(cx, cy):
        s = _gum21(cx, cy, 14)
        s += "".join(_oval(cx + a, cy - 14, 17, 22, P, "#be185d", 1.2) for a in (-80, -40, 0, 40, 80))
        return s + _dots([(cx - 84 + (i * 19) % 170, cy - 26 + (i * 11) % 30) for i in range(30)], 1.4, "#be185d")

    def peg(cx, cy):
        s = f'<rect x="{cx - 86}" y="{cy - 60}" width="172" height="122" fill="#fce7f3"/><rect x="{cx - 86}" y="{cy - 60}" width="172" height="30" fill="#c084a8"/><rect x="{cx - 86}" y="{cy - 60}" width="172" height="5" fill="#fef3c7"/>'
        return s + "".join(_path(f"M{cx - 76 + i * 25} {cy - 32} V{cy + (34 if i % 2 else 50)}", "#c084a8", 9) + _oval(cx - 76 + i * 25, cy + (34 if i % 2 else 50), 4.5, 5, "#c084a8", "none", 0) for i in range(7))
    return _m12("DRUG-INFLUENCED GINGIVAL ENLARGEMENT (TOM p570-571)",
                [("BEAD LIKE START", bead, ["One or two papillae; dilantin from two weeks"]), ("LOBULES AND CLEFTS", lob, ["Pink, firm, pebbled or warty; little bleeding"]), ("TEST-TUBE RETE PEGS", peg, ["Thick epithelium, thin keratin, few mitoses"])],
                [("Dilantin to sodium valproate", "#a78bfa"), ("Cyclosporine to tacrolimus", "#38bdf8"), ("Nifedipine to another antihypertensive", "#f59e0b")],
                [("Nifedipine: 20 percent of cases. Worst site: anterior region", _WHT), ("Plaque does not seem to start it; hygiene limits it but cannot reverse it alone", _YEL)])


def _svg_m21_hormone():
    def mush(cx, cy):
        s = _gum(cx, cy) + _path(f"M{cx - 5} {cy + 8} Q{cx - 8} {cy - 4} {cx - 34} {cy - 8} Q{cx - 42} {cy - 34} {cx} {cy - 34} Q{cx + 42} {cy - 34} {cx + 34} {cy - 8} Q{cx + 8} {cy - 4} {cx + 5} {cy + 8} Z", "#fecdd3", 1.2, "#a21caf")
        return s + _dots([(cx - 24 + (i * 13) % 50, cy - 28 + (i * 7) % 18) for i in range(14)], 1.6, "#7f1d1d")

    def bulb(cx, cy):
        return _gum(cx, cy) + "".join(_oval(cx + a, cy - 6, 13, 17, "#fb7185", "#be123c", 1.2) for a in (-40, 0, 40))

    def line(cx, cy):
        s = _line(cx - 84, cy, cx + 84, cy)
        for x, a, b, c in [(-66, "3rd month", "tumor appears", "#ef4444"), (-6, "2nd trimester", "scaling", "#38bdf8"), (58, "1 month after", "subsides", "#10b981")]:
            up = x == -6
            s += _oval(cx + x, cy, 7, 7, c) + _t(cx + x, cy + (-32 if up else 26), a, _WHT, 10) + _t(cx + x, cy + (-18 if up else 40), b, c, 10)
        return s
    return _m12("PREGNANCY AND PUBERTY ENLARGEMENT (TOM p571-573)",
                [("PREGNANCY TUMOR", mush, ["Mushroom like, flattened by tongue and cheek; pinpoint dots"]), ("PUBERTY", bulb, ["Bulbous papillae, often on the facial side only"]), ("PREGNANCY CALENDAR", line, ["Excise only what remains after delivery"])],
                [("Reaction to local irritants", "#f59e0b"), ("Bright red or magenta", "#e879f9"), ("Chlorhexidine 0.2 %, 2 weeks", "#10b981")],
                [("Histology: engorged capillaries lined by cuboidal endothelial cells", _WHT), ("Puberty enlargement shrinks later, but only after irritants are removed", _YEL)])


def _svg_m21_nug():
    def st(k):
        def f(cx, cy):
            s = _gum(cx, cy)
            if k >= 3:
                s += _path(f"M{cx - 80} {cy + 2} Q{cx} {cy + 60} {cx + 80} {cy + 2} L{cx + 80} {cy - 8} H{cx - 80} Z", "#dc2626", 1.5, "#cbd5e1")
                s += "".join(f'<rect x="{cx - 78 + i * 40}" y="{cy - 46}" width="36" height="{66 if k == 4 else 58}" rx="9" fill="#f1f5f9" stroke="#64748b"/>' for i in range(4))
            if k == 4:
                s += _path(f"M{cx - 60} {cy + 34} Q{cx} {cy + 16} {cx + 60} {cy + 34} Q{cx} {cy + 48} {cx - 60} {cy + 34} Z", "#a16207", 1.2, "#fef3c7") + _t(cx, cy + 36, "bone", "#451a03", 10)
            if k == 2:
                s += _path(_scallop(cx, cy + 4), "#dc2626", 13) + _path(_scallop(cx, cy + 2), "#cbd5e1", 8)
            if k <= 2:
                s += "".join(_path(f"M{cx - 40 + i * 40 - 12} {cy + 9} Q{cx - 40 + i * 40} {cy + 22} {cx - 40 + i * 40 + 12} {cy + 9} L{cx - 40 + i * 40} {cy - 8} Z", "#dc2626", 2, "#cbd5e1") for i in range(3))
            return s
        return f
    return _m12("NECROTIZING ULCERATIVE GINGIVITIS: STAGES I TO IV (TOM p573-574)",
                [("STAGE I", st(1), ["Tips of the papillae; bleeds on probing"]), ("STAGE II", st(2), ["Marginal gingiva, punched out"]), ("STAGE III", st(3), ["Attached gingiva as well"]), ("STAGE IV", st(4), ["Bone is denuded"])],
                [("Fusiform bacilli + spirochetes", "#a78bfa"), ("16 to 30 years", "#38bdf8"), ("Metallic taste, fetid odor", "#f59e0b"), ("Stress, smoking, AIDS", "#ef4444")],
                [("Slough: ANUG peels easily, diphtheria with difficulty, syphilis not at all", _YEL), ("3 percent peroxide with warm water 2 hourly; penicillin or erythromycin with metronidazole 400 mg 8 hourly, 7 days", _GRN)])


def _svg_m21_nonplaque():
    def ulc(xs):
        def f(cx, cy):
            return _gum(cx, cy) + "".join(_oval(cx + a, cy + b, r + 3, r + 2, "#dc2626", "none", 0) + _oval(cx + a, cy + b, r, r - 1, "#fef9c3", "none", 0) for a, b, r in xs)
        return f

    def lge(cx, cy):
        return _gum(cx, cy, margin="#ef1414")
    z = ulc([(14, 26, 5), (28, 34, 6), (40, 22, 5), (54, 32, 6), (68, 22, 5), (22, 44, 4)])

    def zos(cx, cy):
        return z(cx, cy) + _path(f"M{cx} {cy - 58} V{cy + 58}", "#fbbf24", 1.5, dash="5,4") + _t(cx, cy + 66, "midline", _YEL, 9.5)
    return _m12("NON-PLAQUE-INDUCED GINGIVAL DISEASES (TOM p574-576)",
                [("HERPES SIMPLEX", ulc([(-64, 24, 5), (-44, 40, 4), (-20, 22, 6), (4, 38, 5), (24, 22, 4), (46, 36, 6), (66, 22, 4)]), ["Vesicles rupture in 24 hours; red halo; heals in 10-14 days"]), ("HERPES ZOSTER", zos, ["Unilateral with severe pain; heals in 1 to 2 weeks"]), ("LINEAR GINGIVAL ERYTHEMA", lge, ["Free gingiva only; plaque control does not cure it"])],
                [("Candida: red, granular attached gingiva", "#f472b6"), ("Histoplasmosis may look malignant", "#a78bfa"), ("Allergy: type IV more than type I", "#f59e0b")],
                [("Desquamative gingivitis: lichen planus, pemphigoid, pemphigus, erythema multiforme, lupus", _WHT), ("Leukemia: swelling, ulcers, petechiae and spontaneous bleeding from thrombocytopenia", _YEL)])


def _svg_m21_recession():
    def cl(depth, loss):
        def f(cx, cy):
            s = "".join(_tooth(cx + a, cy - 14, 58, col="#f1f5f9", s=2.0) for a in (-48, 0, 48))
            j = cy + 28
            L, R = (8 if loss == 1 else 30 if loss == 2 else -14), (8 if loss == 1 else 30 if loss == 2 else -14)
            s += _path(f"M{cx - 84} {cy - 8} Q{cx - 48} {cy + 6} {cx - 24} {cy + L} Q{cx - 14} {cy + depth} {cx} {cy + depth} Q{cx + 14} {cy + depth} {cx + 24} {cy + R} Q{cx + 48} {cy + 6} {cx + 84} {cy - 8} V{cy + 62} H{cx - 84} Z", "#be185d", 1.2, _GUM)
            return s + _path(f"M{cx - 84} {j} H{cx + 84}", "#7f1d1d", 1.8, dash="5,4")
        return f
    return _m12("MILLER'S CLASSES OF GINGIVAL RECESSION (TOM p576)",
                [("CLASS I", cl(14, 0), ["Short of the mucogingival junction"]), ("CLASS II", cl(36, 0), ["To or beyond it; papillae intact"]), ("CLASS III", cl(36, 1), ["Interdental loss or malposition"]), ("CLASS IV", cl(44, 2), ["Severe interdental loss"])],
                [("I and II: complete root coverage", "#10b981"), ("III and IV: partial or none", "#ef4444"), ("Dashed line: mucogingival junction", "#f59e0b")],
                [("Trauma: hard horizontal brushing, fingernail or pin, piercing, toothpick, aspirin burn, hot pizza", _WHT)])


def _svg_m21_carcinoma():
    def jaw(kind):
        def f(cx, cy):
            s = _bone(cx - 90, cy - 26, 180, 86) + _path(f"M{cx - 88} {cy + 40} H{cx + 88}", "#0b1329", 6)
            if kind == "perm":
                s += _path(f"M{cx - 50} {cy - 28} l8 20 l-9 14 l14 10 l-6 22 l16 -6 l8 18 l12 -14 l10 16 l8 -20 l14 4 l-4 -20 l14 -10 l-10 -14 l10 -20 Z", "#0b1329", 1, "#0b1329")
            if kind == "moth":
                s += _path(f"M{cx - 54} {cy - 28} q-4 26 10 34 q16 24 40 18 q34 6 48 -20 q14 -10 8 -32 Z", "#0b1329", 1, "#0b1329") + "".join(_oval(cx + a, cy + b, r, r * 0.7, "#94a3b8", "none", 0) for a, b, r in [(-30, -10, 6), (-8, 6, 7), (16, -8, 5), (30, 6, 6), (4, -18, 4)])
            if kind == "press":
                s += _path(f"M{cx - 58} {cy - 28} Q{cx} {cy + 50} {cx + 58} {cy - 28} Z", "#e2e8f0", 1.5, "#0b1329")
            return s + _teeth16(cx, cy - 20, [-74, 74] if kind != "press" else [-76, 76], 0.9)
        return f

    def per(cx, cy):
        return _film21(cx, cy, [(-84, 14), (-60, 14), (-18, 15), (18, 15), (60, 14), (84, 14)])
    return _m12("CARCINOMA OF THE GINGIVA VERSUS PERIODONTITIS (TOM p577-578)",
                [("PERMEATED", jaw("perm"), ["Ragged, like water into sand; canal destroyed"]), ("MOTH-EATEN", jaw("moth"), ["Remnants of bony fragments"]), ("PRESSURE", jaw("press"), ["Dished out, fairly smooth margin"]), ("PERIODONTITIS", per, ["Smooth, defined margin; no fragments"])],
                [("Mandible, premolar-molar", "#38bdf8"), ("Edentulous, fixed gingiva", "#f472b6"), ("5th and 6th decades", "#a78bfa"), ("Tobacco", "#ef4444")],
                [("Loosening of teeth may be the first symptom; bone is invaded early", _YEL), ("Localized lesions under 3 cm: 80 percent cured by surgical excision", _GRN)])


def _svg_m21_pocket():
    probe = lambda x, a, b: _path(f"M{x} {a} V{b}", "#fbbf24", 3)

    def nor(cx, cy):
        return _perio21(cx, cy, over=probe(cx + 23, cy - 58, cy - 14))

    def gin(cx, cy):
        return _perio21(cx, cy, gl=-44, gr=-44, gum="#fb7185", over=probe(cx + 25, cy - 62, cy - 14))

    def sup(cx, cy):
        return _perio21(cx, cy, bl=30, br=30, gl=-18, gr=-18, gum="#fb7185", over=probe(cx + 19, cy - 58, cy + 20))

    def inf(cx, cy):
        o = _path(f"M{cx + 17} {cy + 5} L{cx + 38} {cy + 5} L{cx + 12} {cy + 42} Z", "#fb7185", 1, "#fb7185") + _path(f"M{cx + 22} {cy - 58} L{cx + 14} {cy + 32}", "#fbbf24", 3)
        return _perio21(cx, cy, bl=6, br=4, gl=-18, gr=-18, gum="#fb7185", over=o)
    return _m12("TYPES OF PERIODONTAL POCKET (TOM p578-579)",
                [("NORMAL SULCUS", nor, ["Shallow; attachment at the neck"]), ("GINGIVAL (FALSE)", gin, ["Gingiva has grown up; no destruction"]), ("SUPRABONY", sup, ["Base coronal to the bone"]), ("INFRABONY", inf, ["Base apical to the adjacent bone"])],
                [("1. Collagen destroyed", "#ef4444"), ("2. Epithelium migrates", "#f59e0b"), ("3. Coronal part detaches", "#a78bfa"), ("4. Sulcus base shifts apically", "#38bdf8")],
                [("A pocket is soft tissue and is not seen on the film: use a probe, or a guttapercha or silver point", _YEL), ("Yellow line: the periodontal probe", _WHT)])


def _svg_m21_abscess():
    def a1(cx, cy):
        return _perio21(cx, cy, br=34, gr=-24, gum="#fb7185", over=_path(f"M{cx + 21} {cy - 18} L{cx + 12} {cy + 30}", "#7f1d1d", 4) + _dots([(cx + 23, cy - 24)], 5, "#a16207")) + _t(cx + 62, cy - 34, "plugged", _YEL, 10)

    def a2(cx, cy):
        return _perio21(cx, cy, br=44, gr=-24, gum="#e11d48", over=_path(f"M{cx + 20} {cy - 14} Q{cx + 66} {cy} {cx + 44} {cy + 40} Q{cx + 24} {cy + 52} {cx + 11} {cy + 42} Z", "#b45309", 1.5, _PUS)) + _t(cx + 36, cy + 20, "pus", "#451a03", 11)

    def a3(cx, cy):
        return a2(cx, cy) + _path(f"M{cx + 46} {cy + 44} L{cx + 34} {cy - 32}", "#ffffff", 3, dash="6,4") + _arr(cx + 38, cy - 10, cx + 33, cy - 40, "#ffffff")
    return _m12("PERIODONTAL ABSCESS (TOM p579-580; DMR p444)",
                [("PLUGGED POCKET", a1, ["5 to 8 mm deep; the orifice closes"]), ("PUS ALONG THE ROOT", a2, ["Extreme pain, swelling, mobile tender tooth"]), ("DRAINAGE", a3, ["Incise from the depth to the gingiva"])],
                [("Pus from the gingival crevice", "#fde047"), ("Cortical plate may be destroyed", "#ef4444"), ("Think of diabetes", "#a78bfa")],
                [("Keep the tooth and debride the root if the surrounding tissue is normal", _GRN), ("Extract if the root is denuded beyond its apical third", _RED)])


def _svg_m21_chronic():
    lv = lambda y, a=0: [(-84, y), (-62, y), (-18, y + a), (18, y - a), (62, y), (84, y)]

    def c4(cx, cy):
        return _film21(cx, cy, [(-84, 0), (-66, 6), (-60, 52), (60, 52), (66, 48), (84, 44)])
    return _m12("CHRONIC PERIODONTITIS: PROGRESS ON THE FILM (TOM p580-582)",
                [("HEALTHY", lambda x, y: _film21(x, y, lv(-8)), ["Corticated crest, sharp angle"]), ("EARLY", lambda x, y: _film21(x, y, lv(-1, 2)), ["Crest blunted, edges irregular"]), ("MODERATE", lambda x, y: _film21(x, y, lv(14, 4)), ["Horizontal and vertical loss, furcation"]), ("SEVERE", c4, ["Floating teeth appearance"])],
                [("Mild: 1-2 mm", "#10b981"), ("Moderate: 3-4 mm", "#f59e0b"), ("Severe: over 5 mm", "#ef4444"), ("Smoking risk 2.5-7.0", "#94a3b8")],
                [("Extent: 1-10 sites low, 11-20 medium, over 20 high", _WHT), ("Scaling for mild to moderate; flap surgery for moderate to severe disease and furcations", _GRN)])


def _svg_m21_aggressive():
    p = _open14(490, "AGGRESSIVE PERIODONTITIS (TOM p582-584; DMR p444-445)")
    p.append(_panel(24, 50, 560, 270, "LOCALIZED FORM: MIRROR-IMAGE DEFECTS AT FIRST MOLARS AND INCISORS"))
    xs = [60, 104, 146, 180, 212, 246, 284, 324, 362, 396, 428, 462, 504, 548]
    for y0, d in ((128, -1), (252, 1)):
        c, e = y0 + d * 6, y0 + d * 52
        s = f"M40 {e} V{c} "
        for i, x in enumerate(xs):
            if i in (1, 12):
                s += f"L{x - 22} {c} Q{x} {c + d * 66} {x + 22} {c} "
            elif i == 6:
                s += f"L{x - 16} {c} Q{(xs[6] + xs[7]) // 2} {c + d * 56} {xs[7] + 16} {c} "
        p.append(_path(s + f"L568 {c} V{e} Z", "#cbd5e1", 1.2, _BON))
        p.append("".join(_tooth(x, y0, 34, up=d < 0, s=1.5 if i in (0, 1, 12, 13) else 1.05) for i, x in enumerate(xs)))
    p.append(_t(304, 194, "gap between the incisors", _YEL, 10))
    p.append(_panel(598, 50, 278, 270, "LOCALIZED OR GENERALIZED") + _wrap(737, 96, [("LOCALIZED", "#38bdf8"), "Around puberty", "First molars and incisors", "Robust antibody response", ("GENERALIZED", "#ef4444"), "Usually under 30 years", "At least three other teeth", "Poor antibody response, episodic"], 40, 11, 17, 8))
    _strip(p, 334, [("Healthy patient", "#10b981"), ("Rapid destruction", "#ef4444"), ("Runs in families", "#a78bfa"), ("Little plaque for the damage", "#f59e0b")])
    p.append(_t(450, 400, "A. actinomycetemcomitans in the localized form; P. gingivalis and B. forsythus in the generalized form", _WHT, 11) + _t(450, 424, "Pink gingiva may hide deep pockets: probe", _YEL, 11) + _t(450, 448, "Tetracycline 250 mg four times daily for 1 week with scaling; refractory: amoxicillin with metronidazole", _GRN, 11))
    return "".join(p) + '</svg>'


def _svg_m21_papillon():
    def palm(cx, cy):
        s = "".join(f'<rect x="{cx + a}" y="{cy + b}" width="15" height="{h}" rx="7" fill="#e8b48a" stroke="#92400e"/>' for a, b, h in [(-34, -52, 60), (-16, -62, 70), (2, -58, 66), (20, -44, 52)])
        s += f'<rect x="{cx - 36}" y="{cy - 4}" width="74" height="64" rx="18" fill="#e8b48a" stroke="#92400e"/>' + _path(f"M{cx + 32} {cy + 36} Q{cx + 60} {cy + 24} {cx + 62} {cy - 2} Q{cx + 50} {cy - 6} {cx + 34} {cy + 14} Z", "#92400e", 1, "#e8b48a")
        return s + "".join(_path(f"M{cx - 28 + (i * 17) % 52} {cy + 6 + (i * 11) % 46} l8 -4 l6 6 l-8 5 Z", "#b91c1c", 1, "#fca5a5") for i in range(12))

    def jaw(cx, cy):
        return f'<rect x="{cx - 88}" y="{cy + 34}" width="176" height="28" rx="8" fill="{_BON}" stroke="#cbd5e1"/>' + "".join(_tooth(cx + a, cy - 10, 40, s=1.35) for a in (-66, -33, 0, 33, 66)) + _t(cx, cy - 50, "teeth without bone", _YEL, 10)

    def skull(cx, cy):
        s = _path(f"M{cx - 40} {cy + 50} Q{cx - 74} {cy + 10} {cx - 56} {cy - 30} Q{cx} {cy - 84} {cx + 56} {cy - 30} Q{cx + 74} {cy + 10} {cx + 40} {cy + 50} Z", "#cbd5e1", 4, "#1e293b")
        s += _path(f"M{cx} {cy - 54} V{cy + 4}", "#ffffff", 5) + _oval(cx - 24, cy + 22, 13, 10, "#0b1329", "#cbd5e1", 2) + _oval(cx + 24, cy + 22, 13, 10, "#0b1329", "#cbd5e1", 2)
        return s + _line(cx + 4, cy - 26, cx + 60, cy - 50) + _t(cx + 70, cy - 54, "dura", _YEL, 10)
    return _m12("PAPILLON-LEFEVRE SYNDROME: THE TRIAD (TOM p585; DMR p447-448)",
                [("1. PALMS AND SOLES", palm, ["Reddened, scaly, rough hyperkeratosis"]), ("2. PERIODONTAL BONE", jaw, ["Prepubertal, generalized horizontal loss"]), ("3. CALCIFIED DURA", skull, ["Seen on the skull radiograph"])],
                [("Primary teeth lost by 5 years", "#f59e0b"), ("Permanent teeth lost by 20", "#ef4444"), ("Recessive (TOM), dominant (DMR)", "#a78bfa")],
                [("Prepubertal periodontitis: generalized form resists antibiotics; localized form responds", _WHT), ("NUP: interdental bony craters without deep pockets, after repeated NUG or with AIDS", _YEL)])


def _svg_m21_mobility():
    def hour(cx, cy):
        s = _bone(cx - 80, cy - 14, 160, 78) + _path(f"M{cx - 30} {cy - 14} Q{cx - 8} {cy + 18} {cx - 22} {cy + 54} H{cx + 22} Q{cx + 8} {cy + 18} {cx + 30} {cy - 14} Z", "#0b1329", 1, "#0b1329") + _tooth(cx, cy - 14, 54, s=1.35)
        return s + _arr(cx - 6, cy - 50, cx - 40, cy - 50) + _arr(cx + 6, cy - 50, cx + 40, cy - 50)

    def mol(cx, cy):
        s = _bone(cx - 80, cy - 10, 160, 74) + "".join(_oval(cx + a, cy + 40, 13, 13, "#0b1329", "none", 0) for a in (-15, 15)) + _oval(cx, cy + 14, 9, 14, "#0b1329", "none", 0)
        return s + _path(f"M{cx - 23} {cy - 12} L{cx - 20} {cy + 36} M{cx + 23} {cy - 12} L{cx + 20} {cy + 36}", "#0b1329", 5) + _molar21(cx, cy - 12)

    def cau(cx, cy):
        s = ""
        for i, (a, c) in enumerate([("Trauma from occlusion", "#f59e0b"), ("Loss of support", "#ef4444"), ("Inflammation", "#f472b6"), ("Surgery, pregnancy", "#a78bfa"), ("Osteomyelitis, tumor", "#94a3b8")]):
            s += _box(cx - 88, cy - 64 + i * 26, 176, 22, a, c, 11)
        return s
    return _m12("TOOTH MOBILITY AND OCCLUSAL TRAUMA (TOM p585; DMR p446)",
                [("SINGLE ROOT", hour, ["Hourglass shape of the widened space"]), ("MULTIROOTED", mol, ["Wide at the apices and in the furcation"]), ("CAUSES", cau, ["Slight physiologic mobility is normal"])],
                [("Wear facets, odd percussion", "#f59e0b"), ("Lamina dura less definite", "#38bdf8"), ("Hypercementosis, root fracture", "#a78bfa")],
                [("Open contacts, uneven marginal ridges and tipped teeth favor early and excessive bone loss", _WHT), ("Malalignment does not cause periodontal disease; it provides the environment", _YEL)])


def _svg_m21_assess():
    def ant(cx, cy):
        s = f'<rect x="{cx - 84}" y="{cy - 62}" width="168" height="124" rx="6" fill="#020617"/>' + _path(f"M{cx - 84} {cy + 60} V{cy + 4} L{cx - 63} {cy - 8} L{cx - 42} {cy + 14} L{cx - 21} {cy - 8} L{cx} {cy + 14} L{cx + 21} {cy - 8} L{cx + 42} {cy + 14} L{cx + 63} {cy - 8} L{cx + 84} {cy + 4} V{cy + 60} Z", "#f8fafc", 1.5, _BON)
        return s + "".join(_tooth(cx + a, cy - 14, 62, s=1.35) for a in (-42, 0, 42))

    def post(cx, cy):
        o = _path(f"M{cx - 18} {cy - 7} H{cx + 18}", "#ffffff", 3) + _path(f"M{cx - 20} {cy - 14} H{cx + 20}", "#fbbf24", 1.5, dash="3,3")
        return _film21(cx, cy, [(-84, -7), (-62, -7), (-18, -7), (18, -7), (62, -7), (84, -7)], o) + _t(cx, cy - 46, "CEJ line", _YEL, 9.5)

    def opg(cx, cy):
        s = ""
        for i, (a, r, f) in enumerate([("minor loss", 24, 10), ("major loss", 60, 84)]):
            y = cy - 40 + i * 54
            s += _t(cx - 86, y - 8, a, _YEL, 10.5, "start") + f'<rect x="{cx - 86}" y="{y}" width="{r * 2}" height="12" fill="#ef4444"/><rect x="{cx - 86}" y="{y + 15}" width="{f * 2}" height="12" fill="#38bdf8"/>'
        return s + _t(cx - 40, cy + 62, "real", _RED, 10) + _t(cx + 40, cy + 62, "as seen on the OPG", "#7dd3fc", 10)
    return _m12("RADIOGRAPHIC ASSESSMENT OF THE PERIODONTIUM (TOM p586; DMR p435-437)",
                [("HEALTHY: ANTERIOR", ant, ["Thin, even, pointed crest; cortex not always seen"]), ("HEALTHY: POSTERIOR", post, ["Corticated crest, sharp angle with the lamina dura"]), ("PANORAMIC ERROR", opg, ["Bars are schematic, not measurements"])],
                [("80 kVp or more, slightly light", "#38bdf8"), ("Crest: 1-1.5 mm; 2-3 mm (DMR p437)", "#f59e0b"), ("Loss shows after 6-8 months", "#ef4444")],
                [("Films show less destruction than is present, no pockets, and not the present activity", _YEL), ("Bitewing and paralleling periapical films; digital subtraction for small changes", _WHT)])


def _svg_m21_defects():
    def hor(cx, cy):
        return _film21(cx, cy, [(-74, 16), (-60, 16), (-18, 16), (18, 16), (60, 16), (74, 16)], w=74)

    def cra(cx, cy):
        return _film21(cx, cy, [(-74, -8), (-58, -8), (-20, -8), (-14, 10), (14, 10), (20, -8), (58, -8), (74, -8)], w=74)

    def intr(cx, cy):
        return _film21(cx, cy, [(-74, -8), (-58, -8), (-20, -8), (2, -8), (24, 34), (58, -8), (74, -8)], w=74)

    def fur(cx, cy):
        s = f'<rect x="{cx - 74}" y="{cy - 62}" width="148" height="124" rx="6" fill="#020617"/>' + _path(f"M{cx - 74} {cy + 60} V{cy - 4} L{cx - 26} {cy + 10} L{cx - 20} {cy + 28} H{cx + 20} L{cx + 26} {cy + 10} L{cx + 74} {cy - 4} V{cy + 60} Z", "#cbd5e1", 1.5, _BON)
        return s + _molar21(cx, cy - 12) + _oval(cx, cy + 14, 7, 11, "#020617", "#fbbf24", 1.5)

    def tri(cx, cy):
        s = f'<rect x="{cx - 74}" y="{cy - 62}" width="148" height="124" rx="6" fill="#020617"/>' + _path(f"M{cx - 74} {cy - 60} V{cy + 6} H{cx + 74} V{cy - 60} Z", "#cbd5e1", 1.5, _BON)
        s += _path(f"M{cx - 24} {cy + 14} Q{cx - 30} {cy + 46} {cx - 12} {cy + 44} L{cx} {cy + 38} L{cx + 12} {cy + 44} Q{cx + 30} {cy + 46} {cx + 24} {cy + 14} L{cx + 22} {cy - 34} Q{cx + 16} {cy - 42} {cx + 12} {cy - 32} L{cx + 7} {cy - 46} Q{cx} {cy - 54} {cx - 7} {cy - 46} L{cx - 12} {cy - 32} Q{cx - 16} {cy - 42} {cx - 22} {cy - 34} Z", "#94a3b8", 1, "#e2e8f0")
        return s + _path(f"M{cx - 24} {cy + 12} L{cx - 23} {cy - 14} L{cx - 6} {cy + 8} Z", "#fbbf24", 1.5, "#020617")
    return _m12("PATTERNS OF BONE LOSS (TOM p586-588; DMR p439-444)",
                [("HORIZONTAL", hor, ["Both plates and the septum lost; crest level"]), ("CRATER", cra, ["Trough between two teeth; seen at 1 mm"]), ("ANGULAR DEFECT", intr, ["V-shaped at the root; one, two or three walls"]), ("LOWER FURCATION", fur, ["Widened space comes first"]), ("UPPER FURCATION", tri, ["Triangular mesial shadow"])],
                [("Early: blunted crest, lost angle", "#10b981"), ("Hemiseptum: one wall left", "#f59e0b"), ("Histiocytosis: midroot scoop, crest intact", "#a78bfa")],
                [("A dense corticated crest after treatment suggests a stable state; bone loss alone does not show activity", _WHT), ("The external oblique ridge can hide craters and furcation loss at the lower third molar", _YEL)], cap=84)


REGISTRY.update({
    "om_m21_normal_periodontium": _svg_m21_normal,
    "om_m21_classification": _svg_m21_class,
    "om_m21_fibromatosis": _svg_m21_fibro,
    "om_m21_gingivitis": _svg_m21_gingivitis,
    "om_m21_systemic_gingivitis": _svg_m21_systemic,
    "om_m21_inflammatory_enlargement": _svg_m21_enlarge,
    "om_m21_drug_enlargement": _svg_m21_drug,
    "om_m21_pregnancy_puberty": _svg_m21_hormone,
    "om_m21_nug": _svg_m21_nug,
    "om_m21_nonplaque": _svg_m21_nonplaque,
    "om_m21_recession_trauma": _svg_m21_recession,
    "om_m21_carcinoma_gingiva": _svg_m21_carcinoma,
    "om_m21_pocket": _svg_m21_pocket,
    "om_m21_periodontal_abscess": _svg_m21_abscess,
    "om_m21_chronic_periodontitis": _svg_m21_chronic,
    "om_m21_aggressive_periodontitis": _svg_m21_aggressive,
    "om_m21_papillon_prepubertal": _svg_m21_papillon,
    "om_m21_mobility_occlusal": _svg_m21_mobility,
    "om_m21_radiographic_assessment": _svg_m21_assess,
    "om_m21_bone_loss_patterns": _svg_m21_defects,
})

LAYMAN_ANALOGIES.update({
    "om_m21_normal_periodontium": {"title": "A Tent Pole", "analogy": "The tooth is the pole, the ligament fibers are the guy ropes, the bone is the ground and the gingiva is the skirt that keeps rain out."},
    "om_m21_classification": {"title": "How Many, How Deep", "analogy": "Describe a flood by how many houses are wet (extent) and how deep the water is (severity). Periodontitis is recorded the same way."},
    "om_m21_fibromatosis": {"title": "Snow Over the Fence", "analogy": "The teeth are fence posts and the gingiva is snow that never stops falling. Sweeping (plaque control) does not help; shoveling (surgery) works until the next fall."},
    "om_m21_gingivitis": {"title": "Smoke Before Fire", "analogy": "Redness and bleeding are smoke. Put the match out in time and the house is untouched. Reach stage IV and the beams (bone) are burning."},
    "om_m21_systemic_gingivitis": {"title": "Volume Knob", "analogy": "Plaque plays the music; hormones, diabetes and leukemia only turn the volume up. Plasma cell gingivitis is a different song: an allergy."},
    "om_m21_inflammatory_enlargement": {"title": "Splinter and Swim Ring", "analogy": "A gingival abscess is a splinter that festers. Chronic enlargement is a swim ring inflating slowly around each tooth."},
    "om_m21_drug_enlargement": {"title": "Fertilizer on the Lawn", "analogy": "The drug is fertilizer: the lawn grows thick and green, not sick. Mowing (hygiene) keeps it down, but only a change of fertilizer stops it."},
    "om_m21_pregnancy_puberty": {"title": "Mushroom After Rain", "analogy": "Hormones are the rain and calculus the rotten log. Remove the log and the mushroom does not grow; when the rain stops, it shrinks."},
    "om_m21_nug": {"title": "Punched Tickets", "analogy": "The papillae look like tickets punched by a conductor: a clean hole with a gray edge, a bad smell and a passenger under stress."},
    "om_m21_nonplaque": {"title": "Not Every Leak Is Rain", "analogy": "A wet ceiling can come from a pipe. When cleaning the roof (plaque control) does not help, look for viruses, fungi, allergy or blood disease."},
    "om_m21_recession_trauma": {"title": "A Shrinking Sweater", "analogy": "If only the hem has crept up, you can pull it down (class I and II). If the sides have shrunk too, it will never cover fully (class III and IV)."},
    "om_m21_carcinoma_gingiva": {"title": "Tide or Termites", "analogy": "Periodontitis lowers the beach evenly like a tide. Carcinoma is termites in one plank: ragged holes with splinters left behind."},
    "om_m21_pocket": {"title": "Deeper Pocket, Two Ways", "analogy": "A trouser pocket gets deeper if you sew cloth on top (gingival) or if the bottom rips lower (periodontal)."},
    "om_m21_periodontal_abscess": {"title": "Blocked Drain", "analogy": "A deep pocket drains quietly for years. Block the mouth of the drain and pressure builds overnight."},
    "om_m21_chronic_periodontitis": {"title": "River and Bridge", "analogy": "A slow river washes sand from around the bridge pillars. Nothing hurts and nothing moves until the pillars stand free."},
    "om_m21_aggressive_periodontitis": {"title": "Termites in a New House", "analogy": "The house is new and freshly painted, yet the same two corner posts on each side are hollow. Check the houses of the relatives too."},
    "om_m21_papillon_prepubertal": {"title": "Rough Hands, Empty Gums", "analogy": "Shake hands with the child who has lost all the milk teeth by five: the rough palm gives you the diagnosis."},
    "om_m21_mobility_occlusal": {"title": "Loose Fence Post", "analogy": "Rock a post and the hole widens at the top and bottom and stays narrow in the middle: that is the hourglass."},
    "om_m21_radiographic_assessment": {"title": "An Old Photograph", "analogy": "A radiograph is a photograph of the shoreline. It tells how much land has gone, not whether the sea is still eating it today."},
    "om_m21_bone_loss_patterns": {"title": "Sand Castle Walls", "analogy": "Count the walls that still stand around the hole. Three walls can hold new sand; one wall can hold very little."},
})

FLASHCARDS.update({
    "om_m21_normal_periodontium": [{"q": "What makes up the periodontium?", "a": "Gingiva, periodontal ligament, cementum and alveolar bone (TOM p561)."}, {"q": "What is stippling compared to?", "a": "An orange peel surface (TOM p562)."}, {"q": "What do circular fibers do?", "a": "Maintain the position of the free gingiva (TOM p562)."}, {"q": "Direction of oblique fibers?", "a": "From bone coronally to cementum apically (TOM p562)."}, {"q": "Where does the anterior lower gingiva drain?", "a": "Submental nodes (TOM p562)."}],
    "om_m21_classification": [{"q": "After which age is a majority of adults affected?", "a": "35 to 40 years (TOM p561)."}, {"q": "Who organized the 1999 workshop?", "a": "American Academy of Periodontology (TOM p563)."}, {"q": "Define generalized periodontitis.", "a": "More than 30 percent of sites involved (TOM p563)."}, {"q": "Name the necrotizing periodontal diseases.", "a": "NUG and NUP (TOM p563)."}, {"q": "Which region had the widest range of deep pockets?", "a": "Africa, 1 to 74 percent (TOM p561)."}],
    "om_m21_fibromatosis": [{"q": "Give two synonyms.", "a": "Elephantiasis gingivae and congenital macrogingivae (TOM p563)."}, {"q": "Does plaque control prevent it?", "a": "No, it develops irrespective of plaque removal (TOM p563)."}, {"q": "When does it appear?", "a": "At birth or with eruption of teeth (TOM p564)."}, {"q": "Is it painful?", "a": "No, and it does not tend to bleed (TOM p564)."}, {"q": "Radiographic finding?", "a": "Significant bone loss can be present (TOM p564)."}],
    "om_m21_gingivitis": [{"q": "Define gingivitis.", "a": "Inflammation of the gingiva (TOM p565)."}, {"q": "What is diffuse gingivitis?", "a": "Involves the margin, interdental papilla and attached gingiva (TOM p566)."}, {"q": "When does bleeding on probing appear?", "a": "Stage II, at 4 to 7 days (TOM p566)."}, {"q": "What is stage IV?", "a": "Extension into alveolar bone, the phase of periodontal destruction (TOM p566)."}, {"q": "Why is gingiva sometimes blue?", "a": "Venous stasis (TOM p566)."}],
    "om_m21_systemic_gingivitis": [{"q": "Which tooth most often has enamel pearls?", "a": "Maxillary second molar (TOM p566)."}, {"q": "Which hormones act at puberty?", "a": "Estrogens and testosterone (TOM p567)."}, {"q": "Which leukemia most often affects the gingiva?", "a": "Acute myeloid leukemia (TOM p567)."}, {"q": "Which vitamin deficiency causes scurvy?", "a": "Vitamin C (TOM p567)."}, {"q": "Its cause?", "a": "Allergy to chewing gum, dentifrice or diet components (TOM p568)."}],
    "om_m21_inflammatory_enlargement": [{"q": "Classify gingival enlargement.", "a": "Inflammatory, drug induced, combined, systemic and neoplastic (TOM p568)."}, {"q": "Site of a gingival abscess?", "a": "Marginal gingiva or interdental papilla (TOM p568)."}, {"q": "How often does the patient rinse after drainage?", "a": "Every 2 hours (TOM p568)."}, {"q": "Color of chronic inflammatory enlargement?", "a": "Deep red or bluish red (TOM p569)."}, {"q": "When are antibiotics given?", "a": "With lymphadenopathy, localized abscess or suppuration, after scaling (TOM p570)."}],
    "om_m21_drug_enlargement": [{"q": "Name three drugs causing gingival enlargement.", "a": "Dilantin sodium, cyclosporine and nifedipine (TOM p568)."}, {"q": "First sign with dilantin?", "a": "Painless bead like enlargement of the papillae (TOM p570)."}, {"q": "Does plaque initiate it?", "a": "It does not seem to (TOM p570)."}, {"q": "Incidence with nifedipine?", "a": "20 percent of cases (TOM p571)."}, {"q": "Replacement for dilantin?", "a": "Sodium valproate (TOM p571)."}],
    "om_m21_pregnancy_puberty": [{"q": "When does a pregnancy tumor appear?", "a": "After the 3rd month (TOM p572)."}, {"q": "Describe its shape.", "a": "Discrete, mushroom like, flattened spherical mass (TOM p572)."}, {"q": "What marks its surface?", "a": "Numerous deep red pinpoint markings (TOM p572)."}, {"q": "When does the enlargement subside?", "a": "One month postpartum (TOM p572)."}, {"q": "Typical sign in puberty?", "a": "Prominent bulbous interproximal papillae (TOM p572)."}],
    "om_m21_nug": [{"q": "Why is it called trench mouth?", "a": "It was prevalent in combat trenches (TOM p573)."}, {"q": "Commonest age?", "a": "16 to 30 years (TOM p573)."}, {"q": "How do the teeth feel?", "a": "Slightly extruded, with a woody sensation (TOM p573)."}, {"q": "Which rinse is used?", "a": "Equal warm water and 3 percent hydrogen peroxide every 2 hours (TOM p574)."}, {"q": "How does ANUG differ from diphtheria in site?", "a": "ANUG affects marginal gingiva, diphtheria the throat, fauces and tonsil (TOM p575)."}],
    "om_m21_nonplaque": [{"q": "Name bacteria causing non-plaque gingival infection.", "a": "Neisseria gonorrhoeae, Treponema pallidum, streptococci and Mycobacterium chelonae (TOM p574)."}, {"q": "When do the vesicles rupture?", "a": "After about 24 hours (TOM p574)."}, {"q": "Which antivirals are used?", "a": "Acyclovir or valacyclovir (TOM p575)."}, {"q": "What is linear gingival erythema?", "a": "A distinct red band limited to the free gingiva, a sign of immunosuppression (TOM p575)."}, {"q": "Name three causes of desquamative gingivitis.", "a": "Lichen planus, pemphigoid and pemphigus vulgaris (TOM p575)."}],
    "om_m21_recession_trauma": [{"q": "Whose classification of recession is used?", "a": "Miller's (TOM p576)."}, {"q": "Define class II.", "a": "Recession to or beyond the junction with no interdental loss (TOM p576)."}, {"q": "Which classes allow complete root coverage?", "a": "I and II (TOM p576)."}, {"q": "Which brushing motion is harmful?", "a": "Horizontal movement (TOM p577)."}, {"q": "Which sites suffer thermal burns?", "a": "Palatal and labial mucosa (TOM p577)."}],
    "om_m21_carcinoma_gingiva": [{"q": "Commonest cancer of the gingiva?", "a": "Squamous cell carcinoma (TOM p577)."}, {"q": "Age group?", "a": "5th and 6th decades (TOM p577)."}, {"q": "Which area of the arch?", "a": "Edentulous premolar-molar area (TOM p577)."}, {"q": "Name the three radiographic types.", "a": "Permeated, moth-eaten and pressure (TOM p577)."}, {"q": "How does the bone margin differ in periodontitis?", "a": "Smooth and well defined with sclerosis (TOM p577)."}],
    "om_m21_pocket": [{"q": "Define periodontitis.", "a": "Inflammatory disease of the supporting tissues with progressive destruction of ligament and bone, with pocket, recession or both (TOM p578)."}, {"q": "Which bacteria are mainly responsible?", "a": "Anaerobic bacteria (TOM p578)."}, {"q": "What is a false pocket?", "a": "Sulcus deepened by enlarged gingiva without tissue destruction (TOM p578)."}, {"q": "Which enzymes are responsible?", "a": "Collagenase and lysosomal enzymes of PMNs and macrophages (TOM p579)."}, {"q": "Can a pocket be seen on a radiograph?", "a": "No, it is a soft tissue change (TOM p579)."}],
    "om_m21_periodontal_abscess": [{"q": "What usually precedes a periodontal abscess?", "a": "A long period of chronic periodontitis (TOM p579)."}, {"q": "What event triggers it?", "a": "Occlusion of the pocket orifice (TOM p579)."}, {"q": "Main symptom?", "a": "Sudden extreme pain (TOM p579)."}, {"q": "Histology?", "a": "Pus cavity between the root and a connective tissue wall (TOM p579)."}, {"q": "When is the tooth extracted?", "a": "When the root is denuded beyond its apical third (TOM p580)."}],
    "om_m21_chronic_periodontitis": [{"q": "Most common form of periodontitis?", "a": "Chronic periodontitis (TOM p580)."}, {"q": "What is moderate severity?", "a": "3 to 4 mm clinical attachment loss (TOM p580)."}, {"q": "Is it painful?", "a": "Usually painless (TOM p581)."}, {"q": "First radiographic sign?", "a": "Blunting of the alveolar crest (TOM p581)."}, {"q": "Primary goal of treatment?", "a": "Removal of local irritants and prevention of their accumulation (TOM p582)."}],
    "om_m21_aggressive_periodontitis": [{"q": "Former name of aggressive periodontitis?", "a": "Early onset periodontitis (TOM p582)."}, {"q": "Organisms of the generalized form?", "a": "Porphyromonas gingivalis, Bacteroides forsythus and A. actinomycetemcomitans (TOM p582)."}, {"q": "Antibody response in LAP and GAP?", "a": "Robust in LAP, poor in GAP (TOM p583)."}, {"q": "What cell defect is important?", "a": "Reduced PMN migration and function (TOM p582)."}, {"q": "Tetracycline dose?", "a": "250 mg four times daily for at least 1 week (TOM p584)."}],
    "om_m21_papillon_prepubertal": [{"q": "When does prepubertal periodontitis start?", "a": "During or just after eruption of the primary teeth (TOM p584)."}, {"q": "Which form resists antibiotics?", "a": "Generalized (TOM p584)."}, {"q": "Which disease is associated with NUP?", "a": "AIDS (TOM p584)."}, {"q": "Its inheritance?", "a": "Autosomal recessive in TOM, autosomal dominant in DMR (TOM p585; DMR p447)."}, {"q": "Type of bone loss?", "a": "Extensive generalized horizontal loss (TOM p585; DMR p447)."}],
    "om_m21_mobility_occlusal": [{"q": "What is pathologic mobility?", "a": "Mobility beyond the physiologic range (TOM p585)."}, {"q": "First change in trauma from occlusion?", "a": "Resorption of the cortical layer of bone (TOM p585)."}, {"q": "Name two bone diseases causing mobility.", "a": "Osteomyelitis and jaw tumor (TOM p585)."}, {"q": "Clinical signs of occlusal trauma?", "a": "Mobility, wear facets and unusual response to percussion (DMR p446)."}, {"q": "What root changes occur?", "a": "Hypercementosis and root fracture (DMR p446)."}],
    "om_m21_radiographic_assessment": [{"q": "Define bone loss.", "a": "Difference between the present septal bone height and the assumed normal height for that patient (TOM p586)."}, {"q": "Recommended kilovoltage?", "a": "80 kVp or more (DMR p436)."}, {"q": "What does digital subtraction detect?", "a": "Small bone loss between films taken at different times (DMR p436)."}, {"q": "What cannot be seen at all?", "a": "Soft tissue to hard tissue relationship (TOM p586; DMR p436)."}, {"q": "Angle between crest and lamina dura?", "a": "Sharp (TOM p586; DMR p437)."}],
    "om_m21_bone_loss_patterns": [{"q": "Earliest radiographic sign of periodontitis?", "a": "Localized erosion or blunting of the alveolar crest (TOM p586; DMR p439)."}, {"q": "Commonest bony deformity?", "a": "Interproximal crater (TOM p587)."}, {"q": "What is a hemiseptum?", "a": "The part of the interdental septum left on the adjacent tooth, a one wall defect (TOM p587; DMR p444)."}, {"q": "Sign of maxillary molar furcation loss?", "a": "Triangular radiolucency (TOM p588; DMR p443)."}, {"q": "What is an unfavorable crown to root ratio?", "a": "Length out of the bone exceeds the root length in bone (DMR p447)."}],
})


# ---------------------------------------------------------------- TOM Chapter 19 (diseases of tongue)

_TNG = "#e58aa0"


def _tng(cx, cy, s=1.0, fill=_TNG, v=True, mid=True, over=""):
    """Dorsal view of the tongue, base above and tip below, about 120 units tall at s=1."""
    q = lambda x, y: f"{cx + x * s:.0f} {cy + y * s:.0f}"
    r = _path(f"M{q(-34, -56)} Q{q(-60, -40)} {q(-50, 0)} Q{q(-44, 58)} {q(0, 60)} Q{q(44, 58)} {q(50, 0)} Q{q(60, -40)} {q(34, -56)} Q{q(0, -66)} {q(-34, -56)} Z", "#881337", 1.5, fill)
    if v:
        r += "".join(_oval(round(cx + x * s), round(cy + y * s), 3.6 * s, 3 * s, "#be185d", "#fbcfe8", 0.8) for x, y in ((-38, -18), (-28, -24), (-18, -30), (-8, -35), (8, -35), (18, -30), (28, -24), (38, -18)))
        r += _oval(cx, round(cy - 42 * s), 2.5 * s, 2 * s, "#4c0519", "none", 0)
    if mid:
        r += _path(f"M{q(0, -26)} L{q(0, 46)}", "#9f1239", 1.2)
    return r + over


def _pat(cx, cy, pts, col="#dc2626", stroke="none", sw=0):
    """Closed smooth patch through relative points."""
    n = len(pts)
    m = [((pts[i][0] + pts[(i + 1) % n][0]) / 2, (pts[i][1] + pts[(i + 1) % n][1]) / 2) for i in range(n)]
    d = f"M{cx + m[-1][0]:.0f} {cy + m[-1][1]:.0f} " + " ".join(f"Q{cx + pts[i][0]} {cy + pts[i][1]} {cx + m[i][0]:.0f} {cy + m[i][1]:.0f}" for i in range(n))
    return _path(d + " Z", stroke, sw, col)


def _mouth19(cx, cy, tongue, w=62):
    """Front view of an open mouth with a tongue drawing inside."""
    return _oval(cx, cy, w, 48, "#3b0a18", "#e58aa5", 7) + "".join(f'<rect x="{cx - 33 + i * 11}" y="{cy - 43}" width="10" height="13" rx="3" fill="#f8fafc"/>' for i in range(6)) + tongue


def _sag19(cx, cy, over="", tongue=_TNG):
    """Midline section, facing left: palate above, tongue, mandible, pharynx on the right."""
    r = _path(f"M{cx - 74} {cy - 30} Q{cx - 50} {cy - 56} {cx + 10} {cy - 54} L{cx + 40} {cy - 46} Q{cx + 52} {cy - 38} {cx + 48} {cy - 22}", "#fbcfe8", 6)
    r += _path(f"M{cx - 62} {cy + 14} Q{cx - 60} {cy - 24} {cx - 20} {cy - 32} Q{cx + 30} {cy - 34} {cx + 40} {cy + 2} Q{cx + 42} {cy + 26} {cx + 20} {cy + 32} L{cx - 40} {cy + 30} Z", "#881337", 1.5, tongue)
    r += _oval(cx - 62, cy + 34, 10, 15, "#64748b", "#cbd5e1", 1.2) + _path(f"M{cx + 70} {cy - 60} L{cx + 70} {cy + 62}", "#fbcfe8", 4)
    return r + _oval(cx + 18, cy + 44, 8, 5, "#94a3b8", "#cbd5e1", 1) + over


def _svg_m19_develop():
    def emb(cx, cy):
        r = _oval(cx - 26, cy - 8, 27, 34, "#f9a8d4", "#881337", 1.2) + _oval(cx + 26, cy - 8, 27, 34, "#f9a8d4", "#881337", 1.2)
        r += _oval(cx, cy + 14, 13, 11, "#f472b6", "#881337", 1.2) + _oval(cx, cy + 46, 30, 15, "#c084fc", "#4c1d95", 1.2) + _oval(cx, cy + 28, 3, 3, "#0b1329", "none", 0)
        return r + _t(cx - 28, cy - 12, "lateral", _INK, 9) + _t(cx + 28, cy - 12, "lateral", _INK, 9) + _t(cx, cy + 17, "TI", _INK, 9) + _t(cx, cy + 50, "copula", _INK, 9)

    def dor(cx, cy):
        o = _path(f"M{cx - 40} {cy - 24} L{cx} {cy - 44} L{cx + 40} {cy - 24}", "#fde047", 2)
        o += "".join(_oval(cx + x, cy + y, 3, 3, "#dc2626", "none", 0) for x, y in ((-20, 10), (-28, 28), (-10, 40), (12, 38), (26, 26), (20, 6), (-14, 24), (14, 20)))
        for k in (-1, 1):
            o += "".join(_path(f"M{cx + k * 50} {cy - 14 + 6 * i} L{cx + k * 42} {cy - 14 + 6 * i}", "#881337", 1.6) for i in range(4))
        return _tng(cx, cy, 1, over=o)

    def pap(cx, cy):
        b = _path(f"M{cx - 120} {cy + 40} H{cx + 120}", "#fbcfe8", 3)
        b += "".join(_path(f"M{cx - 112 + i * 13} {cy + 40} L{cx - 106 + i * 13} {cy + 6} L{cx - 100 + i * 13} {cy + 40} Z", "#cbd5e1", 1, "#f8fafc") for i in range(3))
        b += _path(f"M{cx - 52} {cy + 40} L{cx - 50} {cy + 22} Q{cx - 64} {cy + 2} {cx - 42} {cy} Q{cx - 20} {cy + 2} {cx - 34} {cy + 22} L{cx - 32} {cy + 40} Z", "#7f1d1d", 1, "#ef4444")
        b += _path(f"M{cx - 6} {cy + 6} V{cy + 40} H{cx + 6} V{cy + 12} H{cx + 48} V{cy + 40} H{cx + 60} V{cy + 6}", "#fbcfe8", 2, "#e58aa0") + _dots([(cx + 9, cy + 26), (cx + 45, cy + 26), (cx + 9, cy + 34), (cx + 45, cy + 34)], 2.6, "#fde047")
        b += "".join(_path(f"M{cx + 76 + i * 14} {cy + 40} V{cy + 12} Q{cx + 81 + i * 14} {cy + 4} {cx + 86 + i * 14} {cy + 12} V{cy + 40}", "#881337", 1, "#f472b6") for i in range(3))
        return b + _t(cx - 94, cy + 56, "filiform") + _t(cx - 42, cy + 56, "fungiform") + _t(cx + 27, cy + 56, "vallate") + _t(cx + 94, cy + 56, "foliate")
    return _m12("DEVELOPMENT AND SURFACE OF THE TONGUE (TOM p525-526)",
                [("SWELLINGS OF THE FLOOR", emb, ["Lateral swellings and tuberculum impar (TI): anterior two-thirds; copula: posterior third"]), ("DORSUM", dor, ["Yellow V: sulcus terminalis, foramen cecum at its apex; vallate row in front"]), ("PAPILLAE", pap, ["Yellow dots: taste buds on the sides of the vallate papillae"])],
                [("Vallate: 8 to 12, 1-3 mm", "#f472b6"), ("Fungiform: 100/cm2 at tip", "#ef4444"), ("Filiform: 500/cm2, smallest", "#e2e8f0"), ("Foliate: lateral margin", "#c084fc")],
                [("4th week: lateral lingual swellings; 5th to 7th week: occipital myotomes bring the muscle", _YEL)])


def _svg_m19_muscles():
    p = _open14(470, "MUSCLES, NERVES AND LYMPH NODES OF THE TONGUE (TOM p526-527)")
    p.append(_panel(24, 50, 440, 400, "EXTRINSIC MUSCLES, SIDE VIEW"))
    p.append(_path("M96 230 Q90 150 190 140 Q320 130 336 210 Q340 260 300 280 L150 290 Z", "#881337", 1.5, _TNG))
    p.append(_path("M70 260 Q60 330 110 340 L140 336 Q112 300 108 262 Z", "#cbd5e1", 1.5, "#64748b") + _path("M250 352 Q290 340 322 352 L318 364 Q288 356 254 364 Z", "#cbd5e1", 1.5, "#94a3b8"))
    p.append(_path("M390 110 L352 176", "#e2e8f0", 6) + _path("M300 98 Q360 92 392 104", "#fbcfe8", 6))
    p.append("".join(_path(f"M116 296 Q{x - 30} {y + 30} {x} {y}", "#7dd3fc", 2.2) for x, y in ((112, 220), (150, 176), (200, 160), (250, 164), (292, 196), (304, 240))))
    p.append("".join(_path(f"M{x} 350 L{x - 8} 236", "#fbbf24", 2.6) for x in (268, 282, 296, 310)))
    p.append(_path("M354 174 Q318 214 210 224", "#a7f3d0", 4) + _path("M334 100 Q338 150 312 178", "#f9a8d4", 4))
    p.append(_t(110, 366, "Genioglossus", "#7dd3fc", 11) + _t(110, 382, "forward, flattens", "#7dd3fc", 9.5) + _t(290, 384, "Hyoglossus: depresses", "#fbbf24", 11))
    p.append(_t(408, 160, "Styloglossus", "#a7f3d0", 11) + _t(408, 175, "up and back", "#a7f3d0", 9.5) + _t(262, 90, "Palatoglossus", "#f9a8d4", 11))
    p.append(_wrap(244, 412, [("Intrinsic: superior longitudinal (concave), inferior longitudinal (convex), transverse (narrow, long), vertical (broad, flat)", "#e2e8f0")], 74, 10.5, 16))
    p.append(_panel(474, 50, 402, 400, "NERVES AND NODES"))
    p.append(_tng(675, 210, 1.9))
    p.append(_path("M590 176 L675 130 L760 176", "#fde047", 2.5, dash="6,4"))
    p.append(_t(675, 122, "IX: sensation and taste", "#0b1329", 10, weight="700") + _t(675, 226, "Lingual (V3): sensation", "#0b1329", 10, weight="700") + _t(675, 244, "Chorda tympani (VII): taste", "#0b1329", 10, weight="700"))
    p.append(_arr(676, 326, 676, 346) + _t(676, 362, "Tip: submental, both sides", _YEL, 10.5) + _arr(764, 236, 790, 236) + _t(832, 232, "Submandibular", _YEL, 10) + _t(832, 246, "same side", _YEL, 10))
    p.append(_arr(764, 130, 790, 120) + _t(832, 112, "Jugulo-", _YEL, 10) + _t(832, 126, "omohyoid,", _YEL, 10) + _t(832, 140, "both sides", _YEL, 10))
    p.append(_wrap(675, 392, [("Motor: XII to all except palatoglossus (pharyngeal plexus)", _GRN), ("Most posterior part: vagus, internal laryngeal nerve", _WHT)], 62, 10.5, 16) + '</svg>')
    return "".join(p)


def _svg_m19_functions():
    def taste(cx, cy):
        o = _glow(cx, cy + 46, 20, 11, "#fde047", 0.85) + _glow(cx - 40, cy + 8, 8, 24, "#4ade80", 0.85) + _glow(cx + 40, cy + 8, 8, 24, "#4ade80", 0.85) + _glow(cx, cy - 50, 26, 9, "#a78bfa", 0.9)
        return _tng(cx, cy, 1, over=o) + _t(cx, cy + 50, "sweet", _INK, 9) + _t(cx - 72, cy + 10, "sour", "#4ade80") + _t(cx + 72, cy + 10, "sour", "#4ade80") + _t(cx, cy - 47, "bitter", _INK, 9)

    def quad(cx, cy):
        o = _path(f"M{cx} {cy - 58} V{cy + 58} M{cx - 46} {cy - 14} L{cx} {cy - 40} L{cx + 46} {cy - 14}", "#fde047", 2, dash="5,3")
        return _tng(cx, cy, 1, mid=False, over=o) + _t(cx - 22, cy + 16, "V, VII", _INK) + _t(cx + 22, cy + 16, "V, VII", _INK) + _t(cx - 20, cy - 46, "IX", _INK) + _t(cx + 20, cy - 46, "IX", _INK)

    def swal(cx, cy):
        return _sag19(cx, cy, _oval(cx + 34, cy - 28, 13, 8, "#fbbf24", "#92400e", 1) + _arr(cx - 6, cy - 42, cx + 22, cy - 38, "#ffffff") + _arr(cx + 52, cy - 14, cx + 56, cy + 34, "#ffffff"))
    return _m12("FUNCTIONS AND TASTE TESTING (TOM p527-528)",
                [("TASTE MAP", taste, ["Salty is widespread, greatest at the tip"]), ("FOUR TEST QUADRANTS", quad, ["Pipette drops; tongue held out; rinse between tastes"]), ("DEGLUTITION", swal, ["Back of the tongue rises; negative pressure sucks the bolus into the pharynx"])],
                [("Cineradiography: motion", "#38bdf8"), ("CT: deep base lesion", "#a78bfa"), ("Ultrasound: cyst, flow", "#10b981"), ("Isotope: thyroid tissue", "#f59e0b")],
                [("Speech, mastication, deglutition, digestion (lipase), taste, barrier, jaw shape, hygiene, sucking, defense", _WHT)])


def _svg_m19_class():
    g = [("CONGENITAL", "Aglossia, macroglossia, ankyloglossia, cleft, lingual thyroid, varices", "#38bdf8"), ("LOCAL", "Fissured, median rhomboid, geographic, hairy, crenated, foliate papillitis", "#f472b6"),
         ("DEPAPILLATION: LOCAL", "Eosinophilic granuloma, trauma, allergy, arteritis, candidiasis", "#fb923c"), ("DEPAPILLATION: SYSTEMIC", "Anemias, niacin, folate, diabetes, syphilis, zoster, tuberculosis", "#f59e0b"),
         ("NEUROLOGICAL", "Glossodynia, dyskinesia, paralysis, oropharyngeal dysphagia", "#a78bfa"), ("CYST", "Anterior median, epidermoid, dermoid, gastric mucosal, thyroglossal", "#22d3ee"),
         ("BENIGN TUMOR", "Fibroma, granular cell tumor, leiomyoma, rhabdomyoma, glomus", "#10b981"), ("PREMALIGNANT", "Leukoplakia, lichen planus, OSMF", "#eab308"),
         ("MALIGNANT", "Squamous cell carcinoma, lymphoma, melanoma, sarcoma, metastatic", "#ef4444"), ("MISCELLANEOUS", "Pigmentation, phlebectasia", "#94a3b8")]
    p = _open14(470, "CLASSIFICATION OF TONGUE DISORDERS (TABLE 19.3, TOM p530)")
    p.append(_tng(450, 236, 1.5))
    for i, (h, c, col) in enumerate(g):
        k, r = i % 2, i // 2
        x, y = (24, 54 + r * 80) if k == 0 else (556, 54 + r * 80)
        p.append(_line(344 if k == 0 else 556, y + 34, 384 if k == 0 else 516, 210 + r * 14, col))
        p.append(f'<rect x="{x}" y="{y}" width="320" height="70" rx="8" fill="{_PANEL}" stroke="{col}" stroke-width="1.5"/>' + _t(x + 160, y + 22, f"{i + 1}. {h}", col, 12, weight="700") + _wrap(x + 160, y + 42, [c], 54, 10.5, 15))
    p.append('</svg>')
    return "".join(p)


def _svg_m19_macro():
    def m(w, h, wid, note=""):
        def f(cx, cy):
            t = _pat(cx, cy + 14, [(-w, -h), (0, -h - 4), (w, -h), (w + 3, 4), (w * 0.6, h), (0, h + 6), (-w * 0.6, h), (-w - 3, 4)], _TNG, "#881337", 1.5)
            if note == "cren":
                t += "".join(_path(f"M{cx + k * (w + 3)} {cy - 2 + 11 * i} q{-k * 8} 5 0 10", "#881337", 2, "#3b0a18") for k in (-1, 1) for i in range(3))
            return _mouth19(cx, cy, t, wid)
        return f
    return _m12("TONGUE SIZE: MICROGLOSSIA AND MACROGLOSSIA (TOM p528-530)",
                [("MICROGLOSSIA", m(14, 12, 60), ["Small rudimentary tongue; narrow mandible"]), ("TRUE", m(46, 34, 62, "cren"), ["Increased bulk; crenated border"]), ("RELATIVE", m(28, 26, 38), ["Normal tongue, small oral cavity"]), ("APPARENT", m(44, 12, 62), ["Poor muscle control, no added bulk"])],
                [("Hemangioma, lymphangioma", "#ef4444"), ("Down syndrome, cretinism", "#38bdf8"), ("Amyloidosis, myxedema", "#f59e0b"), ("Beckwith's syndrome", "#a78bfa")],
                [("Airway obstruction, speech, dysphagia, cosmetics: partial glossectomy", _GRN), ("Most prominent in infants; may improve as the hyoid descends", _YEL)])


def _svg_m19_ankylo():
    def tie(cx, cy):
        t = _pat(cx, cy - 4, [(-30, -22), (-14, -26), (0, -10), (14, -26), (30, -22), (32, 10), (14, 26), (-14, 26), (-32, 10)], "#f0a3b3", "#881337", 1.5)
        return _mouth19(cx, cy, t + _path(f"M{cx - 4} {cy - 12} L{cx - 9} {cy + 38} H{cx + 9} L{cx + 4} {cy - 12} Z", "#881337", 1, "#fecdd3"))

    def cleft(cx, cy):
        return _tng(cx, cy, 1, mid=False, over=_path(f"M{cx} {cy - 22} L{cx - 7} {cy + 66} H{cx + 7} Z", "#4c0519", 1.5, "#101a33"))

    def sup(cx, cy):
        return _sag19(cx, cy, _pat(cx - 24, cy - 40, [(-16, -8), (16, -10), (18, 10), (-14, 14)], "#fda4af", "#881337", 1.5)) + _arr(cx - 24, cy - 2, cx - 24, cy - 26)
    return _m12("TONGUE-TIE, CLEFT TONGUE AND ANKYLOGLOSSUM SUPERIUS (TOM p530-532)",
                [("ANKYLOGLOSSIA", tie, ["Short or anterior frenum; V-shaped notch at the tip"]), ("CLEFT (BIFID) TONGUE", cleft, ["Lateral lingual swellings failed to merge; keep it clean"]), ("ANKYLOGLOSSUM SUPERIUS", sup, ["Tongue joined to the hard palate; limb malformation; separate surgically"])],
                [("Lisping: t, d, n, l", "#38bdf8"), ("Midline diastema", "#f472b6"), ("Feeding problems", "#f59e0b"), ("Orofacial digital syndrome", "#a78bfa")],
                [("Frenectomy: complete fusion, feeding problem, poor speech at 2-4 years, recurrence after snipping", _GRN), ("Newborn: injudicious cutting risks hemorrhage and asphyxia", _RED)])


def _svg_m19_thyroid():
    p = _open14(450, "THYROID DESCENT: LINGUAL THYROID AND THYROGLOSSAL CYST (TOM p532-533)")
    p.append(_panel(24, 50, 420, 380, "PATH OF THE THYROID, MIDLINE SECTION"))
    p.append(_path("M70 200 Q80 124 180 116 Q290 110 306 190 Q310 236 270 250 L110 246 Z", "#881337", 1.5, _TNG) + _path("M344 90 V400", "#fbcfe8", 5) + _path("M60 250 Q56 288 96 292 L104 252 Z", "#cbd5e1", 1.2, "#64748b"))
    p.append(_oval(236, 284, 16, 9, "#94a3b8", "#e2e8f0") + _t(196, 288, "hyoid", "#e2e8f0", 10))
    p.append(_path("M288 146 Q262 200 254 270 Q250 310 262 356", "#fde047", 2.5, dash="6,4") + _oval(288, 146, 4, 4, "#0b1329", "#fde047", 1.5))
    p.append(_oval(292, 160, 19, 14, "#dc2626", "#fecaca", 1.5) + _oval(256, 318, 17, 14, "#facc15", "#fef9c3", 1.5) + _oval(256, 366, 14, 9, "#b91c1c", "#fecaca", 1.2) + _oval(276, 366, 14, 9, "#b91c1c", "#fecaca", 1.2))
    p.append(_t(226, 164, "lingual thyroid", "#0b1329", 10.5, weight="700") + _t(188, 322, "thyroglossal cyst", "#facc15", 10.5) + _t(190, 370, "normal thyroid", "#fca5a5", 10.5) + _t(262, 104, "foramen cecum", "#fde047", 10) + _line(276, 108, 287, 142, "#fde047") + _t(234, 412, "Dotted line: thyroglossal tract", "#fde047", 10.5))
    p.append(_panel(454, 50, 206, 380, "LINGUAL THYROID") + _panel(670, 50, 206, 380, "THYROGLOSSAL CYST"))
    p.append(_wrap(557, 100, [("Females 7:1; peak 2nd decade", "#f9a8d4"), "Dysphagia, dysphonia, dyspnea, bleeding", "Smooth thin mucosa, prominent vessels", ("131I and 99Tc scintigraphy", "#7dd3fc"), ("CT without contrast", "#7dd3fc"), ("Thyroxin 6 months", _GRN), ("Then excision or radioiodine", _GRN), ("No neck gland: reimplant", _RED)], 30, 10.5, 15, 14))
    p.append(_wrap(773, 100, [("Young; no sex predilection", "#f9a8d4"), "Midline, near the hyoid", "Firm, compressible; fistula may form", ("Aspirate: yellow fluid", "#fde047"), ("Columnar, respiratory or squamous lining", "#7dd3fc"), ("Excision or enucleation", _GRN)], 30, 10.5, 15, 14) + '</svg>')
    return "".join(p)


def _svg_m19_minor():
    def var(cx, cy):
        t = _pat(cx, cy - 2, [(-32, -28), (0, -36), (32, -28), (34, 10), (16, 30), (-16, 30), (-34, 10)], "#f0a3b3", "#881337", 1.5) + _path(f"M{cx} {cy - 10} V{cy + 34}", "#fecdd3", 4)
        return _mouth19(cx, cy, t + "".join(_oval(cx + x, cy + y, 4, 3.4, "#6d28d9", "none", 0) for x, y in ((-20, -10), (-16, -2), (-22, 6), (-14, 10), (20, -8), (15, 0), (22, 8), (14, 14), (-24, -18), (24, -16))))

    def curl(cx, cy):
        return _mouth19(cx, cy, _path(f"M{cx - 26} {cy - 14} Q{cx - 30} {cy + 30} {cx} {cy + 32} Q{cx + 30} {cy + 30} {cx + 26} {cy - 14} Q{cx + 8} {cy - 18} {cx + 12} {cy + 4} Q{cx} {cy + 16} {cx - 12} {cy + 4} Q{cx - 8} {cy - 18} {cx - 26} {cy - 14} Z", "#881337", 1.5, _TNG))

    def thr(cx, cy):
        r = _path(f"M{cx + 60} {cy - 40} Q{cx} {cy - 60} {cx - 24} {cy - 34}", "#fbcfe8", 6) + _tooth(cx - 26, cy - 22, 30, up=True, s=0.9) + _tooth(cx - 26, cy + 26, 30, s=0.9)
        return r + _path(f"M{cx + 62} {cy + 22} Q{cx + 40} {cy - 24} {cx} {cy - 6} L{cx - 50} {cy - 3} Q{cx - 58} {cy + 3} {cx - 48} {cy + 8} L{cx - 4} {cy + 16} Q{cx + 30} {cy + 34} {cx + 62} {cy + 22} Z", "#881337", 1.5, _TNG) + _arr(cx + 10, cy + 4, cx - 34, cy + 3, "#ffffff")

    def cyst(cx, cy):
        return _tng(cx, cy, 1, over=_oval(cx, cy + 26, 15, 13, "#fde68a", "#92400e", 1.5) + _oval(cx - 26, cy - 50, 8, 5, "#fbcfe8", "none", 0) + _oval(cx + 26, cy - 50, 8, 5, "#fbcfe8", "none", 0) + _oval(cx, cy - 53, 8, 4, "#fbcfe8", "none", 0))
    return _m12("MINOR DEVELOPMENTAL VARIATIONS (TOM p532-533)",
                [("LINGUAL VARICES", var, ["Purple shot-like clusters on the ventral surface"]), ("CURLED TONGUE", curl, ["65 percent of Caucasians; autosomal dominant"]), ("TONGUE THRUST", thr, ["Between the anterior teeth; open bite"]), ("CYST AND LYMPHOID", cyst, ["Yellow: midline lingual cyst; pale: lingual tonsil"])],
                [("Trefoil: clover leaf", "#38bdf8"), ("Gorlin sign: nose to pharynx", "#f472b6"), ("No link with leg varices", "#a78bfa"), ("Lingual cyst: excise", "#10b981")],
                [("Lingual cyst: epithelium trapped as the lateral lingual processes fuse", _YEL)])


def _svg_m19_fissured():
    L = lambda cx, cy, *segs: "".join(_path(f"M{cx + a} {cy + b} L{cx + c} {cy + d}", "#4c0519", 2.4) for a, b, c, d in segs)
    side = [(k * 4, y, k * 34, y - 8) for y in (-8, 6, 20, 34) for k in (-1, 1)]
    ART = [("PLICATION", lambda x, y: _tng(x, y, 0.9, mid=False, over="".join(_path(f"M{x - 30} {y - 8 + 13 * i} q8 -8 15 0 t15 0 t15 0 t15 0", "#4c0519", 2) for i in range(4)))),
           ("CENTRAL LONGITUDINAL", lambda x, y: _tng(x, y, 0.9, mid=False, over=L(x, y, (0, -18, 0, 44)))),
           ("DOUBLE", lambda x, y: _tng(x, y, 0.9, mid=False, over=L(x, y, (-11, -14, -9, 42), (11, -14, 9, 42)))),
           ("TRANSVERSE FROM CENTER", lambda x, y: _tng(x, y, 0.9, mid=False, over=L(x, y, (0, -18, 0, 44), *[(0, b, c, d) for a, b, c, d in side]))),
           ("TRANSVERSE + CENTRAL", lambda x, y: _tng(x, y, 0.9, mid=False, over=L(x, y, (0, -18, 0, 44), *[(k * 12, yy, k * 36, yy) for yy in (-6, 8, 22) for k in (-1, 1)]))),
           ("LATERAL LONGITUDINAL", lambda x, y: _tng(x, y, 0.9, mid=False, over=L(x, y, (-32, -8, -28, 26), (-20, -12, -18, 34), (32, -8, 28, 26), (20, -12, 18, 34))))]
    p = _open14(480, "SIX PATTERNS OF FISSURED TONGUE (TOM p534)")
    for i, (h, f) in enumerate(ART):
        x, y = 24 + (i % 3) * 287, 50 + (i // 3) * 158
        p.append(_panel(x, y, 278, 150, f"{i + 1}. {h}") + f(x + 139, y + 88))
    _strip(p, 374, [("Scrotal, plicated, lingua dissecta", "#38bdf8"), ("Foliaceus, cribriform, plicated", "#f472b6"), ("Deepens with age", "#f59e0b"), ("Brush out the debris", "#10b981")])
    p.append(_t(450, 440, "Melkersson-Rosenthal syndrome: cheilitis granulomatosa, facial paralysis, fissured tongue, painless facial edema", _YEL, 11) + '</svg>')
    return "".join(p)


def _svg_m19_rhomboid():
    dia = lambda x, y, c="#b91c1c": _path(f"M{x} {y - 30} L{x + 17} {y - 10} L{x} {y + 14} L{x - 17} {y - 10} Z", "#7f1d1d", 1.5, c)

    def dev(cx, cy):
        return _oval(cx - 27, cy, 27, 46, "#f9a8d4", "#881337", 1.2) + _oval(cx + 27, cy, 27, 46, "#f9a8d4", "#881337", 1.2) + _oval(cx, cy - 6, 12, 17, "#b91c1c", "#fecaca", 1.2) + _t(cx - 32, cy + 24, "half", _INK) + _t(cx + 32, cy + 24, "half", _INK) + _t(cx, cy - 3, "TI", "#fff")

    def les(cx, cy):
        return _tng(cx, cy, 1, over=dia(cx, cy))

    def kiss(cx, cy):
        return _sag19(cx, cy, _path(f"M{cx + 6} {cy - 35} Q{cx + 20} {cy - 38} {cx + 30} {cy - 26}", "#b91c1c", 7) + _path(f"M{cx + 8} {cy - 50} L{cx + 38} {cy - 44}", "#b91c1c", 6) + _arr(cx - 14, cy - 12, cx + 10, cy - 28))

    def his(cx, cy):
        s = f'<rect x="{cx - 86}" y="{cy - 40}" width="172" height="98" fill="#5b3a4a"/><rect x="{cx - 86}" y="{cy - 48}" width="172" height="14" fill="#fecdd3"/>'
        s += _path(f"M{cx - 86} {cy - 34} H{cx + 86} V{cy - 4} L{cx + 70} {cy + 34} L{cx + 56} {cy - 2} L{cx + 40} {cy + 12} L{cx + 30} {cy + 42} L{cx + 16} {cy - 2} L{cx - 2} {cy + 24} L{cx - 14} {cy + 44} L{cx - 26} {cy + 18} L{cx - 36} {cy - 2} L{cx - 54} {cy + 38} L{cx - 70} {cy - 2} L{cx - 86} {cy + 18} Z", "#9d174d", 1.2, "#f472b6")
        return s + _t(cx, cy - 38, "parakeratin", _INK, 9)
    return _m12("MEDIAN RHOMBOID GLOSSITIS (TOM p535)",
                [("ORIGIN", dev, ["Tuberculum impar trapped between the halves"]), ("LESION", les, ["Red bald rhomboid before the foramen cecum"]), ("KISSING LESION", kiss, ["Erythema of the soft palate at contact"]), ("BIOPSY", his, ["No papillae; long branching rete pegs"])],
                [("Males 3:1", "#38bdf8"), ("15 to 84 years", "#a78bfa"), ("Candida albicans", "#f59e0b"), ("Commoner in diabetes", "#ef4444")],
                [("Antifungal if Candida is found; cryosurgery or excisional biopsy only in long-standing cases", _GRN)])


def _svg_m19_geographic():
    P1 = [[(-14, -16), (4, -20), (8, -4), (-4, 6), (-18, 0)], [(-10, -8), (10, -12), (14, 4), (0, 12), (-12, 6)]]

    def isl(cx, cy, k, f=1.0):
        pts = [(round(a * f), round(b * f)) for a, b in P1[k]]
        dots = "".join(_oval(cx + a, cy + b, 1.8, 1.8, "#7f1d1d", "none", 0) for a, b in ((-6, -6), (2, 0), (-3, 4), (4, -8)))
        return _pat(cx, cy, pts, "#ef4444", "#fef9c3", 3.5) + dots

    def v1(cx, cy):
        return _tng(cx, cy, 1, over=isl(cx - 18, cy + 4, 0) + isl(cx + 22, cy + 28, 1))

    def v2(cx, cy):
        return _tng(cx, cy, 1, over=isl(cx + 26, cy - 2, 0) + isl(cx - 20, cy + 32, 1) + isl(cx - 34, cy - 4, 1, 0.7))

    def sec(cx, cy):
        s = f'<rect x="{cx - 86}" y="{cy + 14}" width="172" height="40" fill="#5b3a4a"/>' + _path(f"M{cx - 86} {cy + 16} V{cy - 10} H{cx - 40} Q{cx - 30} {cy + 2} {cx} {cy + 2} Q{cx + 30} {cy + 2} {cx + 40} {cy - 10} H{cx + 86} V{cy + 16} Z", "#9d174d", 1, "#f472b6")
        s += "".join(_path(f"M{cx + x - 5} {cy - 10} L{cx + x} {cy - 40} L{cx + x + 5} {cy - 10} Z", "#cbd5e1", 1, "#f8fafc") for x in (-78, -64, -50, 50, 64, 78))
        return s + _oval(cx, cy + 6, 12, 4, "#fde047", "#a16207", 1) + _t(cx, cy - 14, "bald area", _RED) + _t(cx, cy + 34, "Monro's abscess", "#fde047")
    return _m12("GEOGRAPHIC TONGUE: SAME PATIENT, TWO VISITS (TOM p536-537)",
                [("FIRST VISIT", v1, ["Red bald areas with a raised whitish-yellow rim"]), ("LATER VISIT", v2, ["Old areas have healed; new ones appear: migration"]), ("SECTION", sec, ["Filiform papillae lost in the center; fungiform stay as red dots"])],
                [("I: tongue only", "#38bdf8"), ("II: tongue + mouth", "#a78bfa"), ("III: fixed, abortive", "#f59e0b"), ("IV: mouth, no tongue", "#f472b6")],
                [("Asthma, eczema, hay fever; burning with spicy or citrus food; females", _WHT), ("Reassure; topical lidocaine, dyclonine or diphenhydramine; topical steroid; zinc", _GRN)])


def _svg_m19_hairy():
    def fil(cx, cy, h, col, top):
        return "".join(_path(f"M{cx - 60 + i * 24} {cy + 40} L{cx - 57 + i * 24} {cy + 40 - h} Q{cx - 51 + i * 24} {cy + 34 - h} {cx - 45 + i * 24} {cy + 40 - h} L{cx - 42 + i * 24} {cy + 40} Z", "#cbd5e1", 1, col) for i in range(5)) + _path(f"M{cx - 76} {cy + 42} H{cx + 76}", "#f472b6", 7) + top

    def nor(cx, cy):
        return fil(cx, cy, 24, "#f8fafc", "")

    def lon(cx, cy):
        d = [(cx - 63 + 24 * i, cy + y) for i in range(6) for y in (-30, -12, 8, 24)]
        return fil(cx, cy, 82, "#a16207", _dots(d, 2.6, "#22c55e") + _dots([(a + 3, b + 8) for a, b in d[::3]], 2.4, "#1c1917"))

    def dor(cx, cy):
        h = "".join(_path(f"M{cx + x} {cy + y} q3 6 1 11", "#1c1917", 1.8) for x in range(-32, 33, 7) for y in (-24, -13, -2, 9))
        return _tng(cx, cy, 1, mid=False, over=_glow(cx, cy - 6, 38, 24, "#78350f", 0.75) + h)
    return _m12("HAIRY TONGUE (TOM p537-538)",
                [("NORMAL FILIFORM", nor, ["Short cones, regular shedding"]), ("HAIRY TONGUE", lon, ["Up to 2 cm; keratin with bacteria and debris"]), ("DORSUM", dor, ["Middle and posterior third; green, brown, black or yellow"])],
                [("Candida, bacteria", "#22c55e"), ("Penicillin, aureomycin", "#38bdf8"), ("Perborate, peroxide", "#a78bfa"), ("Radiation, poor hygiene", "#f59e0b")],
                [("Brush twice daily for 2 minutes; remove the cause; podophyllum in acetone and alcohol", _GRN), ("Earthy or encrusted tongue: dehydrated, debilitated, terminally ill", _YEL)])


def _svg_m19_crenated():
    def cre(cx, cy):
        o = "".join(_path(f"M{cx + k * 52} {cy - 22 + 15 * i} q{-k * 11} 7 0 14", "#881337", 1.5, "#101a33") for k in (-1, 1) for i in range(4))
        t = "".join(f'<rect x="{cx + (k * 62) - 8}" y="{cy - 21 + 15 * i}" width="16" height="12" rx="4" fill="#f8fafc"/>' for k in (-1, 1) for i in range(4))
        return _tng(cx, cy, 1, over=o) + t

    def fol(cx, cy):
        r = _path(f"M{cx - 80} {cy + 40} Q{cx - 70} {cy - 40} {cx + 80} {cy - 36} V{cy + 40} Z", "#881337", 1.5, _TNG) + _glow(cx + 34, cy + 4, 34, 32, "#dc2626", 0.75)
        return r + "".join(_path(f"M{cx + 12 + i * 9} {cy - 18} q-5 20 0 42", "#7f1d1d", 4) for i in range(6)) + _t(cx - 40, cy + 26, "tip side", _INK, 9)

    def golf(cx, cy):
        return _tng(cx, cy, 1, "#f1f5f9", mid=False, over=_dots([(cx + x + (4 if j % 2 else 0), cy + y) for j, y in enumerate(range(-12, 48, 10)) for x in range(-32 + max(0, j - 3) * 8, 33 - max(0, j - 3) * 8, 9)], 2.4, "#64748b"))
    return _m12("CRENATED TONGUE, FOLIATE PAPILLITIS, SMOKER'S TONGUE (TOM p538)",
                [("CRENATED", cre, ["Tooth indentations on the lateral margins; harmless"]), ("FOLIATE PAPILLITIS", fol, ["Red swollen folds at the back of the lateral border"]), ("SMOKER'S TONGUE", golf, ["Even pinpoint dimples: golf ball appearance"])],
                [("Pressure habit, thrust", "#38bdf8"), ("4 to 8 leaves each side", "#f472b6"), ("Women, later half of life", "#a78bfa"), ("Heavy smoking", "#94a3b8")],
                [("Foliate papillitis: smooth sharp edges of teeth and dentures", _GRN)])


def _svg_m19_dep_local():
    def tra(cx, cy):
        return _tng(cx - 14, cy, 1, over=_oval(cx + 28, cy + 6, 10, 15, "#fde68a", "#dc2626", 2)) + _path(f"M{cx + 46} {cy - 16} L{cx + 40} {cy + 4} L{cx + 47} {cy + 8} L{cx + 41} {cy + 22} H{cx + 74} V{cy - 16} Z", "#64748b", 1.2, "#f8fafc")

    def eos(cx, cy):
        return _tng(cx, cy, 1, over=_oval(cx + 6, cy + 12, 22, 18, "#dc2626", "#7f1d1d", 1.5) + _oval(cx + 6, cy + 12, 16, 12, "#fef3c7", "#d6d3d1", 1))

    def hem(cx, cy):
        return _path(f"M{cx - 34} {cy - 56} Q{cx - 60} {cy - 40} {cx - 50} {cy} Q{cx - 44} {cy + 58} {cx} {cy + 60} L{cx} {cy - 60} Z", "#881337", 1.5, _TNG) + _path(f"M{cx} {cy - 60} Q{cx + 26} {cy - 52} {cx + 24} {cy - 6} Q{cx + 20} {cy + 44} {cx} {cy + 60} Z", "#881337", 1.5, "#fda4af") + _t(cx + 52, cy, "atrophied", _YEL, 10)

    def art(cx, cy):
        return _tng(cx, cy, 1, over=_glow(cx - 20, cy + 14, 19, 26, "#f8fafc", 0.85) + _oval(cx + 24, cy + 28, 10, 10, "#1c1917", "#7f1d1d", 1.5))
    return _m12("DEPAPILLATION: LOCAL CAUSES (TOM p538-539)",
                [("TRAUMATIC ULCER", tra, ["Beside a jagged edge; yellowish, not indurated"]), ("EOSINOPHILIC", eos, ["Fibrin-covered ulcer; heals in weeks"]), ("HEMIATROPHY", hem, ["Half the face and half the tongue"]), ("CRANIAL ARTERITIS", art, ["Blanching, ulcer, gangrene; steroid 40 to 60 mg daily"])],
                [("Automutilation: self biting", "#a78bfa"), ("Allergy: drugs, monomer", "#f59e0b"), ("Candida: scrape, cytology", "#10b981"), ("Phenol, eugenol burns", "#38bdf8")],
                [("Soft base: trauma. Indurated base: think of carcinoma", _YEL), ("Arteritis untreated: blindness", _RED)])


def _svg_m19_dep_sys():
    def iron(cx, cy):
        return _tng(cx, cy, 1, "#f3b6c0", over=_path(f"M{cx - 47} {cy + 4} Q{cx - 40} {cy + 56} {cx} {cy + 57} Q{cx + 40} {cy + 56} {cx + 47} {cy + 4} L{cx + 34} {cy + 6} Q{cx + 28} {cy + 38} {cx} {cy + 40} Q{cx - 28} {cy + 38} {cx - 34} {cy + 6} Z", "none", 0, "#ef4444"))

    def per(cx, cy):
        return _tng(cx, cy, 1.04, "#dc2626", mid=False, over=_glow(cx - 14, cy + 14, 9, 22, "#fecaca", 0.6))

    def pel(cx, cy):
        return _tng(cx, cy, 1.04, "#b91c1c", mid=False, over="".join(_path(f"M{cx + k * 53} {cy - 20 + 15 * i} q{-k * 10} 7 0 14", "#450a0a", 1.5, "#101a33") for k in (-1, 1) for i in range(4)) + _dots([(cx - 16, cy + 6), (cx + 14, cy + 16), (cx - 6, cy + 32), (cx + 22, cy - 4)], 3.5, "#fca5a5"))

    def syp(cx, cy):
        return _tng(cx, cy, 1, "#d97a90", mid=False, over=_path(f"M{cx - 30} {cy - 10} Q{cx - 8} {cy + 4} {cx - 20} {cy + 36} M{cx + 4} {cy - 20} Q{cx + 22} {cy + 6} {cx - 2} {cy + 44} M{cx + 16} {cy + 8} L{cx + 40} {cy + 2}", "#4c0519", 3) + _oval(cx + 24, cy + 26, 11, 9, "#fde68a", "#7f1d1d", 1.5))
    return _m12("DEPAPILLATION: SYSTEMIC CAUSES (TOM p539-540)",
                [("IRON DEFICIENCY", iron, ["Tip and borders first; pale or fiery red"]), ("PERNICIOUS ANEMIA", per, ["Smooth, fiery red, flabby"]), ("PELLAGRA", pel, ["Red, swollen, tooth marks; fungiform enlarge"]), ("TERTIARY SYPHILIS", syp, ["Asymmetric grooves, induration, gumma"])],
                [("Folate: small cracks", "#f59e0b"), ("Scleroderma: small, stiff", "#a78bfa"), ("Diabetes: central atrophy", "#38bdf8"), ("Tuberculosis: undermined ulcer", "#10b981")],
                [("Filiform papillae are the most sensitive and go first", _YEL), ("Zoster: vesicles on the ventral surface. Plummer-Vinson: dysphagia, cheilitis, nail dystrophy", _WHT)])


def _svg_m19_glossodynia():
    return _flow16("PAINFUL OR BURNING TONGUE (TOM p540)",
                   [("LISTEN", "Pain: glossalgia. Burning: glossopyrosis. Whole mouth: stomatodynia", "#f472b6"), ("LOOK", "Geographic, plicated, lichen planus, median rhomboid; or no visible change", "#38bdf8"), ("LOCAL CAUSE", "Denture, clasp, new bridge, dissimilar metals, peppermint oil, tobacco, allergy", "#f59e0b"),
                    ("SYSTEMIC CAUSE", "Anemia, pellagra, diabetes, vitamin B, hypothyroidism, xerostomia, myeloma", "#ef4444"), ("NERVE CAUSE", "Trigeminal or glossopharyngeal neuralgia, lingual nerve damage", "#a78bfa"), ("IDIOPATHIC", "Nothing found: depression, cancerophobia, neurosis", "#94a3b8")],
                   [("Best treatment: remove the local cause. Muscle relaxant: diazepam. Neuropathy: surgical exploration", _GRN), ("Topical: 0.5 percent diphenhydramine alone or with 0.5 percent dyclonine or lidocaine", _YEL)])


def _svg_m19_dyskinesia():
    base = lambda cx, cy, w=20, l=52: _path(f"M{cx - w} {cy - 6} Q{cx - w - 2} {cy + l} {cx} {cy + l + 4} Q{cx + w + 2} {cy + l} {cx + w} {cy - 6} Z", "#881337", 1.5, _TNG)

    def wor(cx, cy):
        return _mouth19(cx, cy, _pat(cx, cy + 10, [(-34, -14), (0, -20), (34, -14), (30, 18), (0, 26), (-30, 18)], _TNG, "#881337", 1.5) + "".join(_path(f"M{cx - 24} {cy + 2 + 9 * i} q6 -7 12 0 t12 0 t12 0 t12 0", "#7f1d1d", 1.8) for i in range(3)))

    def fly(cx, cy):
        return _mouth19(cx, cy - 6, base(cx, cy - 4)) + _arr(cx + 40, cy + 4, cx + 40, cy + 54, "#ffffff") + _arr(cx + 54, cy + 54, cx + 54, cy + 4, "#ffffff")

    def rab(cx, cy):
        return _lips17(cx, cy, s=1.0) + base(cx, cy + 6, 14, 40) + "".join(_path(f"M{cx + k * 76} {cy - 20 + 12 * i} q{k * 6} 4 0 9", "#fbbf24", 2) for k in (-1, 1) for i in range(4))

    def cho(cx, cy):
        return _face(cx, cy - 4, 0.88) + _path(f"M{cx - 9} {cy + 24} Q{cx - 9} {cy + 50} {cx} {cy + 50} Q{cx + 9} {cy + 50} {cx + 9} {cy + 24} Z", "#881337", 1.2, _TNG) + _arr(cx + 26, cy + 52, cx + 26, cy + 22, "#fbbf24")
    return _m12("DYSKINESIA OF THE TONGUE (TOM p540-541)",
                [("VERMICULAR", wor, ["Fine tremors and fasciculations"]), ("FLY-CATCHER'S", fly, ["Bon-bon sign: rapid darting"]), ("RABBIT SYNDROME", rab, ["Bon-bon sign, lip smacking and tremor"]), ("CHOREA MINOR", cho, ["Out quickly, then rapidly withdrawn"])],
                [("Huntington's: hereditary", "#a78bfa"), ("Tourette's: tics, echolalia", "#38bdf8"), ("ALS: atrophy, fasciculation", "#ef4444"), ("Spontaneous: jaw, lips", "#10b981")],
                [("ALS: early flaccid and weak; middle spastic; late unintelligible speech", _YEL)])


def _svg_m19_paralysis():
    def out(k, atro=False):
        def f(cx, cy):
            t = _path(f"M{cx - 22} {cy - 8} Q{cx - 24} {cy + 20} {cx + k * 22 - 14} {cy + 42} Q{cx + k * 28} {cy + 56} {cx + k * 22 + 12} {cy + 38} Q{cx + 26} {cy + 16} {cx + 22} {cy - 8} Z", "#881337", 1.5, _TNG)
            if atro:
                t += _path(f"M{cx - 20} {cy - 6} Q{cx - 24} {cy + 18} {cx - 34} {cy + 40} Q{cx - 16} {cy + 26} {cx - 4} {cy - 6} Z", "#881337", 1, "#fda4af") + _path(f"M{cx - 18} {cy + 2} L{cx - 10} {cy + 4} M{cx - 20} {cy + 12} L{cx - 12} {cy + 14} M{cx - 26} {cy + 24} L{cx - 18} {cy + 25}", "#881337", 1.6)
            return _mouth19(cx, cy - 8, t) + _t(cx - 62, cy + 56, "paralyzed", _RED, 9.5) + _t(cx + 60, cy + 56, "healthy", _GRN, 9.5)
        return f

    def rest(cx, cy):
        t = _path(f"M{cx - 34} {cy + 28} Q{cx - 40} {cy - 8} {cx} {cy - 12} Q{cx + 40} {cy - 6} {cx + 38} {cy + 16} Q{cx + 24} {cy + 6} {cx + 14} {cy + 28} Z", "#881337", 1.5, _TNG)
        return _mouth19(cx, cy - 8, t + _arr(cx - 6, cy + 6, cx + 24, cy + 4, "#ffffff")) + _t(cx - 62, cy + 56, "paralyzed", _RED, 9.5) + _t(cx + 60, cy + 56, "healthy", _GRN, 9.5)
    return _m12("PARALYSIS OF THE TONGUE (TOM p541)",
                [("PROTRUDED", out(-1), ["Deviates to the paralyzed side"]), ("AT REST IN THE FLOOR", rest, ["May curl slightly to the healthy side"]), ("WITH ATROPHY", out(-1, True), ["Paralyzed side small; sickle-shaped deformity"])],
                [("Hypoglossal nerve or nucleus", "#38bdf8"), ("Syringobulbia, polio", "#a78bfa"), ("Tortuous internal carotid", "#ef4444"), ("Tapia, Collet-Sicard", "#f59e0b")],
                [("Dysphagia: aspiration, nasal regurgitation; contrast retained in the valleculae", _YEL), ("Dysgeusia: persistent abnormal taste, metallic, foul, rancid. Hypogeusia: diminished taste (TOM p542)", _WHT)])


def _svg_m19_leuko():
    def s1(cx, cy):
        return _tng(cx, cy, 1, over=_glow(cx, cy + 16, 36, 30, "#e2e8f0", 0.45))

    def s2(cx, cy):
        return _tng(cx, cy, 1, over=_pat(cx, cy + 14, [(-34, -22), (0, -28), (34, -20), (30, 16), (0, 34), (-30, 18)], "#f8fafc", "#cbd5e1", 1) + _path(f"M{cx - 18} {cy} L{cx - 8} {cy + 14} L{cx - 14} {cy + 30} M{cx + 10} {cy - 4} L{cx + 16} {cy + 14} L{cx + 6} {cy + 30}", "#475569", 2))

    def s3(cx, cy):
        return s2(cx, cy) + "".join(_oval(cx + x, cy + y, 6, 5, "#fff", "#94a3b8", 1.5) for x, y in ((-24, 6), (0, 4), (24, 10), (-4, 34))) + _glow(cx + 22, cy + 28, 10, 8, "#dc2626", 0.9) + _glow(cx - 24, cy + 22, 8, 7, "#dc2626", 0.9)

    def s4(cx, cy):
        return s2(cx, cy) + _pat(cx + 12, cy + 14, [(-14, -14), (12, -18), (18, 4), (6, 18), (-14, 12)], "#7f1d1d", "#fca5a5", 4)
    return _m12("LEUKOPLAKIA OF THE TONGUE: FOUR STAGES (TOM p542)",
                [("STAGE I", s1, ["Thin gray transparent film"]), ("STAGE II", s2, ["Opaque white; cracks and fissures"]), ("STAGE III", s3, ["Warty nodules; red shiny areas"]), ("STAGE IV", s4, ["Carcinoma, usually in a fissure"])],
                [("Smoking, Syphilis", "#94a3b8"), ("Sharp tooth, Sepsis", "#38bdf8"), ("Spirits, Spices", "#f59e0b"), ("Anterior two-thirds", "#f472b6")],
                [("Also called chronic superficial glossitis", _WHT), ("Local thickening, bleeding or pain: suspect carcinoma", _RED)])


def _svg_m19_carcinoma():
    def ulc(cx, cy):
        return _tng(cx, cy, 1, over=_pat(cx + 38, cy + 6, [(-14, -20), (8, -22), (14, 0), (6, 22), (-12, 18)], "#ca8a04", "#fda4af", 6))

    def war(cx, cy):
        return _tng(cx, cy, 1, over=_blob(cx + 40, cy + 6, 22, "#7f1d1d", "#fecaca", 1.5) + _dots([(cx + 34, cy), (cx + 46, cy + 4), (cx + 38, cy + 14)], 3, "#b91c1c"))

    def pla(cx, cy):
        return _path(f"M{cx - 80} {cy - 20} H{cx + 80} V{cy + 46} H{cx - 80} Z", "#881337", 1.2, _TNG) + _path(f"M{cx - 80} {cy - 20} Q{cx} {cy - 32} {cx + 80} {cy - 20}", "#fbcfe8", 6) + _rag(cx, cy + 10, 40, 16, "#7f1d1d", "#fca5a5") + _t(cx, cy + 14, "hard", "#fff")

    def fis(cx, cy):
        return _tng(cx, cy, 1, over=_glow(cx + 30, cy + 10, 12, 26, "#fecaca", 0.7) + _path(f"M{cx + 32} {cy - 12} L{cx + 26} {cy + 6} L{cx + 32} {cy + 18} L{cx + 24} {cy + 34}", "#450a0a", 4))
    return _m12("CARCINOMA OF THE TONGUE (TOM p542-544)",
                [("ULCERATIVE", ulc, ["Raised everted edge, gray slough, hard base"]), ("WARTY", war, ["Broad indurated base"]), ("INDURATED PLAQUE", pla, ["Submucous; felt, not seen"]), ("FISSURE", fis, ["Chronic crack that does not heal"])],
                [("Tip: submental", "#38bdf8"), ("Body: submandibular", "#10b981"), ("Base: jugulodigastric, both sides", "#ef4444"), ("Blood: rare, late", "#94a3b8")],
                [("Under 1 cm: excise with 1 cm margin. Within 2 cm of the jaw: hemimandibulectomy may be needed", _GRN), ("Over 1 cm, anterior: interstitial radiotherapy first. 5-year survival not over 25 percent", _YEL)])


REGISTRY.update({
    "om_m19_development_anatomy": _svg_m19_develop,
    "om_m19_muscles_supply": _svg_m19_muscles,
    "om_m19_functions_examination": _svg_m19_functions,
    "om_m19_classification": _svg_m19_class,
    "om_m19_macroglossia": _svg_m19_macro,
    "om_m19_ankyloglossia_cleft": _svg_m19_ankylo,
    "om_m19_lingual_thyroid": _svg_m19_thyroid,
    "om_m19_minor_developmental": _svg_m19_minor,
    "om_m19_fissured_tongue": _svg_m19_fissured,
    "om_m19_median_rhomboid": _svg_m19_rhomboid,
    "om_m19_geographic_tongue": _svg_m19_geographic,
    "om_m19_hairy_tongue": _svg_m19_hairy,
    "om_m19_crenated_foliate": _svg_m19_crenated,
    "om_m19_depapillation_local": _svg_m19_dep_local,
    "om_m19_depapillation_systemic": _svg_m19_dep_sys,
    "om_m19_glossodynia": _svg_m19_glossodynia,
    "om_m19_dyskinesia": _svg_m19_dyskinesia,
    "om_m19_paralysis_taste": _svg_m19_paralysis,
    "om_m19_leukoplakia_tongue": _svg_m19_leuko,
    "om_m19_carcinoma_pigmentation": _svg_m19_carcinoma,
})

LAYMAN_ANALOGIES.update({
    "om_m19_development_anatomy": {"title": "Two Rivers Meet", "analogy": "The front and the back of the tongue come from different springs and meet at a V-shaped confluence. That is why different nerves serve each side of the V."},
    "om_m19_muscles_supply": {"title": "Tent and Guy Ropes", "analogy": "The outside muscles are ropes that move the tent around. The inside muscles are the poles that change its shape."},
    "om_m19_functions_examination": {"title": "A Hand in the Mouth", "analogy": "The tongue picks up, sorts, pushes and cleans like a hand, and it tastes what it touches."},
    "om_m19_classification": {"title": "Filing Cabinet", "analogy": "Ten drawers, always in the same order. Name the drawer first, then pull out the disease."},
    "om_m19_macroglossia": {"title": "Sofa and Room", "analogy": "A sofa looks huge because it is huge (true), because the room is small (relative), or because the cushions have slumped (apparent)."},
    "om_m19_ankyloglossia_cleft": {"title": "Boat on a Short Rope", "analogy": "Tie the boat too close to the dock and it cannot leave. Cut the rope carelessly and it drifts away."},
    "om_m19_lingual_thyroid": {"title": "The Passenger Who Stayed", "analogy": "The thyroid boards at the foramen cecum and should get off in the neck. The lingual thyroid never left the station; the cyst is luggage left on the way."},
    "om_m19_minor_developmental": {"title": "Party Tricks", "analogy": "Curling, folding and touching the nose are party tricks of the tongue: inherited, harmless and good for an examiner's question."},
    "om_m19_fissured_tongue": {"title": "Dry Riverbed", "analogy": "The cracks do no harm by themselves. Trouble starts when rubbish collects in them, and the cracks deepen with the years."},
    "om_m19_median_rhomboid": {"title": "A Tile From an Old Floor", "analogy": "When the new floor was laid from both sides, one old tile stayed in the middle. It has no carpet (papillae) and fungus likes to grow on it."},
    "om_m19_geographic_tongue": {"title": "Moving Map", "analogy": "Red islands with white beaches that change place each week. The map changes, the sea stays calm."},
    "om_m19_hairy_tongue": {"title": "Uncut Lawn", "analogy": "The grass (filiform papillae) is not mowed, grows long and catches leaves and dirt. Mow it twice a day with a brush."},
    "om_m19_crenated_foliate": {"title": "Print in Dough", "analogy": "Press dough against a comb and it keeps the marks. The tongue keeps the print of the teeth in the same way."},
    "om_m19_depapillation_local": {"title": "A Bald Patch on a Carpet", "analogy": "One worn patch means something rubs there: a sharp tooth, a bite or a burn. Find what rubs."},
    "om_m19_depapillation_systemic": {"title": "The Whole Lawn Is Dying", "analogy": "When all the grass goes, do not blame a footprint. The soil lacks something: iron, B12, folate or niacin."},
    "om_m19_glossodynia": {"title": "Alarm Without Smoke", "analogy": "The alarm rings. Check the kitchen (local), the wiring (nerves) and the power supply (systemic) before you call the alarm faulty."},
    "om_m19_dyskinesia": {"title": "Puppet With Tangled Strings", "analogy": "The puppet moves, but not as the hand intended. The tongue darts, trembles or jerks because the strings are crossed."},
    "om_m19_paralysis_taste": {"title": "One Oar Rowing", "analogy": "With one working oar the boat turns to the side of the dead oar. The protruded tongue does the same."},
    "om_m19_leukoplakia_tongue": {"title": "Paint on a Wall", "analogy": "First a thin wash, then thick white paint, then blisters and cracks, and at last the wall itself rots in a crack."},
    "om_m19_carcinoma_pigmentation": {"title": "Iceberg", "analogy": "Little may show on the surface while the mass spreads below. Your finger finds what your eye misses."},
})

FLASHCARDS.update({
    "om_m19_development_anatomy": [{"q": "Which branchial arches form the tongue?", "a": "First, second and third, with the occipital myotomes (TOM p525)."}, {"q": "What is the copula?", "a": "A central mound formed by fusion of the 3rd branchial arches (TOM p526)."}, {"q": "What is the foramen cecum?", "a": "A depression at the apex of the sulcus terminalis (TOM p526)."}, {"q": "Which papillae are the smallest and most numerous?", "a": "Filiform (TOM p526)."}, {"q": "Which duct opens beside the lingual frenulum?", "a": "The submandibular duct (TOM p526)."}],
    "om_m19_muscles_supply": [{"q": "Name the extrinsic muscles.", "a": "Genioglossus, hyoglossus, styloglossus and palatoglossus (TOM p526)."}, {"q": "Origin of genioglossus?", "a": "Upper mental spine (TOM p526)."}, {"q": "Which muscle makes the dorsum convex?", "a": "Inferior longitudinal (TOM p527)."}, {"q": "Main artery of the tongue?", "a": "Lingual artery, a branch of the external carotid (TOM p527)."}, {"q": "Where does the tip drain?", "a": "Bilaterally to the submental nodes (TOM p527)."}],
    "om_m19_functions_examination": [{"q": "Which enzyme do lingual glands secrete?", "a": "Salivary lipase (TOM p527)."}, {"q": "Where is sour taste best felt?", "a": "Lateral margins (TOM p527)."}, {"q": "How is the bolus sucked into the pharynx?", "a": "By negative pressure from rapid relaxation of tongue and pharynx with the airways closed (TOM p527)."}, {"q": "Which test studies the tongue in motion?", "a": "Cineradiography (TOM p528)."}, {"q": "Why use a pipette for taste testing?", "a": "Drops are best applied with it rather than a cotton swab (TOM p528)."}],
    "om_m19_classification": [{"q": "How many classification tables does the book give?", "a": "Three, Tables 19.1 to 19.3 (TOM p528)."}, {"q": "Name the local tongue disorders.", "a": "Fissured, median rhomboid, geographic, hairy and crenated tongue, foliate papillitis, leukokeratosis nicotina glossi (TOM p530)."}, {"q": "Which mouthwash causes papillary hypertrophy?", "a": "Hydrogen peroxide (TOM p529)."}, {"q": "Name the premalignant entries.", "a": "Leukoplakia, lichen planus and oral submucous fibrosis (TOM p530)."}, {"q": "What stands under miscellaneous?", "a": "Pigmentation of the tongue and phlebectasia (TOM p530)."}],
    "om_m19_macroglossia": [{"q": "Define aglossia.", "a": "Complete absence of the tongue at birth (TOM p528)."}, {"q": "What happens to the palate and mandible in microglossia?", "a": "High arched palate and narrow constricted mandible (TOM p528)."}, {"q": "What is apparent macroglossia?", "a": "Tongue looks large from poor muscular control without increased bulk (TOM p529)."}, {"q": "Why may macroglossia improve with age?", "a": "The hyoid descends (TOM p530)."}, {"q": "Indications for surgery?", "a": "Airway obstruction, speech difficulty, dysphagia and cosmetics (TOM p530)."}],
    "om_m19_ankyloglossia_cleft": [{"q": "What is tongue-tie called?", "a": "Ankyloglossia (TOM p530)."}, {"q": "What sign appears on protrusion?", "a": "V-shaped notch at the tip (TOM p531)."}, {"q": "Name syndromes with ankyloglossia.", "a": "Ankyloglossum superius, Rainbow, Fraser's and orofacial digital syndromes (TOM p531)."}, {"q": "Which muscle attachment is involved in familial cases?", "a": "Genioglossus (TOM p530-531)."}, {"q": "Which bowel defects go with ankyloglossum superius?", "a": "Jejunal and ileal atresias (TOM p532)."}],
    "om_m19_lingual_thyroid": [{"q": "What is ectopic thyroid?", "a": "Thyroid tissue in any region other than normal (TOM p532)."}, {"q": "Sex ratio of lingual thyroid?", "a": "Females to males 7:1 (TOM p532)."}, {"q": "Name its three Ds.", "a": "Dysphagia, dysphonia and dyspnea (TOM p532)."}, {"q": "What does Doppler show?", "a": "Low resistance arterial blood flow (TOM p532)."}, {"q": "What lines the thyroglossal cyst?", "a": "Columnar, respiratory or stratified squamous epithelium (TOM p533)."}],
    "om_m19_minor_developmental": [{"q": "What is a varix?", "a": "A dilated tortuous vessel, most commonly a vein (TOM p532)."}, {"q": "Where are lingual varices seen?", "a": "Ventral surface, lateral borders and floor of the mouth (TOM p532)."}, {"q": "Inheritance of tongue curling?", "a": "Autosomal dominant (TOM p533)."}, {"q": "What is tongue thrusting?", "a": "Tongue between the anterior teeth in swallowing, speaking or rest (TOM p533)."}, {"q": "Treatment of a lingual cyst?", "a": "Surgical excision (TOM p533)."}],
    "om_m19_fissured_tongue": [{"q": "Give three synonyms of fissured tongue.", "a": "Scrotal tongue, plicated tongue and lingua dissecta (TOM p534)."}, {"q": "Name the etiological factors.", "a": "Genetic, psychological, trauma and nutritional deficiency (TOM p534)."}, {"q": "How many patterns are described?", "a": "Six (TOM p534)."}, {"q": "Name the parts of that syndrome.", "a": "Cheilitis granulomatosa, facial paralysis, fissured tongue and painless facial edema (TOM p534)."}, {"q": "Management?", "a": "Cleaning the debris with a brush (TOM p534)."}],
    "om_m19_median_rhomboid": [{"q": "Give the synonym of median rhomboid glossitis.", "a": "Central papillary atrophy of the tongue (TOM p535)."}, {"q": "Which fungus is found?", "a": "Candida albicans (TOM p535)."}, {"q": "Sex ratio?", "a": "Males to females 3:1 (TOM p535)."}, {"q": "What is a kissing lesion?", "a": "Erythema of the soft palate where the lesion touches it (TOM p535)."}, {"q": "Treatment of long-standing cases?", "a": "Cryosurgery or excisional biopsy (TOM p535)."}],
    "om_m19_geographic_tongue": [{"q": "Give synonyms of geographic tongue.", "a": "Wandering rash, glossitis areata exfoliativa, erythema migrans (TOM p536)."}, {"q": "Which papillae are lost?", "a": "Filiform (TOM p536)."}, {"q": "What is type IV?", "a": "No tongue lesion, but geographic areas elsewhere in the mouth (TOM p536)."}, {"q": "What makes the burning worse?", "a": "Spicy or citrus food (TOM p536)."}, {"q": "Which supplement may help?", "a": "Zinc (TOM p537)."}],
    "om_m19_hairy_tongue": [{"q": "Give synonyms of hairy tongue.", "a": "Lingua villosa, lingua nigra, black hairy tongue (TOM p537)."}, {"q": "What are the two keratin mechanisms?", "a": "Delayed shedding of the horny layer or increased keratin formation (TOM p537)."}, {"q": "How does lowered pH act?", "a": "It blocks normal desquamation over the filiform papillae (TOM p537)."}, {"q": "Why does the patient gag?", "a": "Long papillae brush the palate (TOM p537)."}, {"q": "Which keratolytic is used?", "a": "Podophyllum in acetone and alcohol suspension (TOM p538)."}],
    "om_m19_crenated_foliate": [{"q": "What is a crenated tongue?", "a": "Indentations of the teeth on the lateral margins (TOM p538)."}, {"q": "Is it harmful?", "a": "No, usually asymptomatic and harmless (TOM p538)."}, {"q": "What causes foliate papillitis?", "a": "Lymphoid hypertrophy followed by trauma (TOM p538)."}, {"q": "Which infection contributes?", "a": "Upper respiratory tract infection (TOM p538)."}, {"q": "What appearance does it show?", "a": "Golf ball appearance (TOM p538)."}],
    "om_m19_depapillation_local": [{"q": "Name the local causes of depapillation.", "a": "Eosinophilic granuloma, trauma, automutilation, allergy, facial hemiatrophy, cranial arteritis, chronic candidiasis (TOM p538-539)."}, {"q": "Is it related to eosinophilic granuloma of bone?", "a": "No (TOM p538)."}, {"q": "Management of the granuloma?", "a": "Spontaneous healing is expected in weeks (TOM p538)."}, {"q": "What is automutilation?", "a": "Self-inflicted biting, usually in mentally handicapped persons (TOM p539)."}, {"q": "How is chronic candidiasis diagnosed?", "a": "Scraping and cytological examination (TOM p539)."}],
    "om_m19_depapillation_systemic": [{"q": "Where does atrophy begin in iron deficiency?", "a": "Tip and lateral borders (TOM p539)."}, {"q": "Why is the tongue flabby in pernicious anemia?", "a": "Muscle tone is reduced (TOM p539)."}, {"q": "Tongue in folic acid deficiency?", "a": "Fiery red, swollen, with small cracks on the dorsum (TOM p539)."}, {"q": "How does the tongue change in dermatomyositis?", "a": "Swollen, then harder, then atrophic (TOM p540)."}, {"q": "Describe the tuberculous ulcer.", "a": "Dorsum, irregular, undermined borders, yellowish gray cover, painful (TOM p540)."}],
    "om_m19_glossodynia": [{"q": "Define glossalgia.", "a": "Painful tongue (TOM p540)."}, {"q": "What is stomatodynia?", "a": "The same symptom involving the entire oral cavity (TOM p540)."}, {"q": "Which glossitis may refer pain?", "a": "Moeller's glossitis (TOM p540)."}, {"q": "When is it called idiopathic?", "a": "When no local, systemic or neurological cause is found (TOM p540)."}, {"q": "Give the topical mixture.", "a": "0.5 percent diphenhydramine alone or with 0.5 percent dyclonine or lidocaine (TOM p540)."}],
    "om_m19_dyskinesia": [{"q": "Define dyskinesia.", "a": "Impairment of voluntary motion causing incomplete or partial movements (TOM p540)."}, {"q": "What are echolalia and coprolalia part of?", "a": "Gilles de la Tourette's syndrome (TOM p540)."}, {"q": "Which muscles are commonly affected in it?", "a": "Palate, pharynx and tongue (TOM p541)."}, {"q": "What is the speed of buccolingual masticatory movements?", "a": "That of normal voluntary movements (TOM p541)."}, {"q": "What is rabbit syndrome?", "a": "Bon-bon sign with lip smacking and constant lip tremor (TOM p541)."}],
    "om_m19_paralysis_taste": [{"q": "What is glossoplegia?", "a": "Paralysis of the tongue (TOM p541)."}, {"q": "To which side does the protruded tongue deviate?", "a": "The paralyzed side (TOM p541)."}, {"q": "How can an artery paralyze the tongue?", "a": "A tortuous internal carotid compresses the nerve (TOM p541)."}, {"q": "Radiographic sign of oropharyngeal dysphagia?", "a": "Contrast retained in the valleculae (TOM p541)."}, {"q": "What is the outcome after the cause is removed?", "a": "Taste returns to normal (TOM p542)."}],
    "om_m19_leukoplakia_tongue": [{"q": "What is leukoplakia of the tongue called?", "a": "Chronic superficial glossitis (TOM p542)."}, {"q": "Which part of the tongue is affected?", "a": "Anterior two-thirds (TOM p542)."}, {"q": "What happens in course of time?", "a": "Atrophy; the surface becomes smooth and red (TOM p542)."}, {"q": "What is stage III?", "a": "Small nodules and warty outgrowths with desquamation (TOM p542)."}, {"q": "When do you suspect carcinoma?", "a": "Local thickening, bleeding and pain (TOM p542)."}],
    "om_m19_carcinoma_pigmentation": [{"q": "Which is the most common oral carcinoma?", "a": "Squamous cell carcinoma of the tongue (TOM p542)."}, {"q": "Mean age at presentation?", "a": "About 60 years (TOM p543)."}, {"q": "Name the four varieties.", "a": "Ulcerative, warty, indurated plaque or mass, and fissure (TOM p543)."}, {"q": "How do patients die?", "a": "Cachexia, starvation, bronchopneumonia, asphyxia and hemorrhage (TOM p543-544)."}, {"q": "Why is endogenous pigment rarely seen on the dorsum?", "a": "The epithelium is thick (TOM p545)."}],
})


# ---------------------------------------------------------------- TOM Chapter 20 (diseases of lip)

_SKN = "#c9a58c"


def _lip20(cx, cy, s=1.0, over="", skin=True):
    """Closed lips on a patch of skin, about 150 units wide at s=1."""
    b = f'<rect x="{cx - 86 * s:.0f}" y="{cy - 60 * s:.0f}" width="{172 * s:.0f}" height="{120 * s:.0f}" rx="12" fill="{_SKN}"/>' if skin else ""
    return b + _lips17(cx, cy, s=s) + over


def _nose20(cx, cy, s=1.0, cleft="", over=""):
    """Upper lip with nostrils. cleft: list drawn by the caller."""
    r = f'<rect x="{cx - 86 * s:.0f}" y="{cy - 62 * s:.0f}" width="{172 * s:.0f}" height="{124 * s:.0f}" rx="12" fill="{_SKN}"/>'
    r += _path(f"M{cx - 34 * s:.0f} {cy - 62 * s:.0f} Q{cx - 44 * s:.0f} {cy - 24 * s:.0f} {cx - 20 * s:.0f} {cy - 24 * s:.0f} Q{cx:.0f} {cy - 14 * s:.0f} {cx + 20 * s:.0f} {cy - 24 * s:.0f} Q{cx + 44 * s:.0f} {cy - 24 * s:.0f} {cx + 34 * s:.0f} {cy - 62 * s:.0f}", "#7c5a45", 1.5, "#d9b8a0")
    r += "".join(_oval(round(cx + k * 17 * s), round(cy - 29 * s), 8 * s, 5 * s, "#3b1f12", "none", 0) for k in (-1, 1))
    return r + _lips17(cx, round(cy + 30 * s), s=0.9 * s) + cleft + over


def _pal20(cx, cy, soft="", over=""):
    """Palate from below: teeth arch in front (top), soft palate behind."""
    r = _path(f"M{cx - 52} {cy + 34} Q{cx - 56} {cy - 58} {cx} {cy - 60} Q{cx + 56} {cy - 58} {cx + 52} {cy + 34} Z", "#881337", 1.5, "#fda4af")
    r += _path(f"M{cx - 44} {cy + 30} Q{cx - 46} {cy - 44} {cx} {cy - 47} Q{cx + 46} {cy - 44} {cx + 44} {cy + 30}", "#fecdd3", 1.5)
    r += _path(f"M{cx - 52} {cy + 30} Q{cx - 30} {cy + 46} {cx - 8} {cy + 44} Q{cx} {cy + 66} {cx + 8} {cy + 44} Q{cx + 30} {cy + 46} {cx + 52} {cy + 30} Z", "#881337", 1.2, "#e11d48")
    return r + _path(f"M{cx - 50} {cy + 12} H{cx + 50}", "#9f1239", 1, "none", "4,3") + over + _oval(cx, cy - 34, 3, 3, "#fde047", "#713f12", 1)


def _svg_m20_anatomy():
    p = _open14(440, "LIP: DEVELOPMENT, LANDMARKS AND DRAINAGE (TOM p547-548)")
    p.append(_panel(24, 50, 300, 370, "FACIAL PROCESSES, 6TH WEEK"))
    p.append(_oval(174, 190, 104, 112, _SKN, "#7c5a45", 1.5) + _oval(150, 172, 17, 28, "#fbbf24", "#92400e", 1.2) + _oval(198, 172, 17, 28, "#fbbf24", "#92400e", 1.2) + _oval(120, 160, 13, 22, "#a7f3d0", "#065f46", 1.2) + _oval(228, 160, 13, 22, "#a7f3d0", "#065f46", 1.2))
    p.append(_oval(106, 214, 32, 22, "#7dd3fc", "#0c4a6e", 1.2) + _oval(242, 214, 32, 22, "#7dd3fc", "#0c4a6e", 1.2) + _path("M112 246 Q174 222 236 246 Q174 262 112 246 Z", "#4c0519", 1.5, "#4c0519") + _oval(174, 278, 48, 15, "#c4b5fd", "#4c1d95", 1.2))
    p.append(_t(174, 176, "medial nasal", _INK, 9.5) + _t(106, 218, "maxillary", _INK, 9.5) + _t(242, 218, "maxillary", _INK, 9.5) + _t(174, 282, "mandibular", _INK, 9.5) + _t(174, 138, "lateral nasal: green", _INK, 9.5))
    p.append(_wrap(174, 334, [("Upper lip: one-third medial nasal, two-thirds maxillary", _YEL), "Merged medial nasal processes: intermaxillary segment, later the philtrum"], 44, 10.5, 16))
    p.append(_panel(334, 50, 542, 370, "LANDMARKS AND LYMPH NODES"))
    p.append(f'<rect x="440" y="84" width="330" height="216" rx="16" fill="{_SKN}"/>' + _path("M562 84 Q550 118 580 122 Q605 134 630 122 Q660 118 648 84", "#7c5a45", 1.5, "#d9b8a0") + _path("M596 128 L590 152 M614 128 L620 152", "#7c5a45", 2))
    p.append(_lips17(605, 190, s=1.35) + _path("M556 262 Q605 246 654 262", "#7c5a45", 2.5) + _path("M540 112 Q500 150 490 186 M670 112 Q710 150 720 186", "#7c5a45", 2.5))
    p.append(_line(790, 108, 612, 142) + _t(824, 111, "philtrum", _WHT, 10))
    p.append(_line(506, 190, 432, 190) + _t(390, 186, "commissure", _WHT, 10) + _line(496, 160, 432, 136) + _t(388, 132, "nasolabial groove", _WHT, 10) + _line(560, 262, 432, 262) + _t(388, 260, "labiomental", _WHT, 10) + _t(388, 273, "groove", _WHT, 10) + _line(690, 206, 782, 176) + _t(826, 174, "vermilion zone", _WHT, 10))
    p.append(_arr(605, 236, 605, 322) + _t(605, 340, "Center of lower lip: submental node", _YEL, 11) + _arr(676, 226, 786, 262, "#7dd3fc") + _t(822, 262, "Rest:", "#7dd3fc", 10.5) + _t(822, 276, "submandibular", "#7dd3fc", 10.5))
    p.append(_wrap(605, 366, [("Orbicularis oris inside; no hair or sweat glands in the vermilion; Fordyce's spots at its border", _WHT), ("Groups: developmental, cheilitis (nine types), carcinoma, miscellaneous", _GRN)], 90, 10.5, 16) + '</svg>')
    return "".join(p)


def _svg_m20_pits():
    pit = lambda x, y: _oval(x, y, 5, 4, "#3b0a18", "#fecdd3", 1.5)

    def con(cx, cy):
        return _lip20(cx, cy, over=pit(cx - 14, cy + 22) + pit(cx + 14, cy + 22) + _path(f"M{cx + 14} {cy + 27} q4 8 0 13 q-5 -5 0 -13", "#7dd3fc", 1, "#bae6fd"))

    def com(cx, cy):
        return _lip20(cx, cy, over=pit(cx - 66, cy) + pit(cx + 66, cy))

    def dou(cx, cy):
        o = _path(f"M{cx - 52} {cy + 2} Q{cx - 28} {cy + 20} {cx} {cy + 6} Q{cx + 28} {cy + 20} {cx + 52} {cy + 2} Q{cx + 24} {cy - 8} {cx} {cy - 4} Q{cx - 24} {cy - 8} {cx - 52} {cy + 2} Z", "#881337", 1.5, "#fda4af")
        return f'<rect x="{cx - 86}" y="{cy - 60}" width="172" height="120" rx="12" fill="{_SKN}"/>' + _path(f"M{cx - 70} {cy} Q{cx - 34} {cy - 38} {cx - 10} {cy - 30} Q{cx} {cy - 24} {cx + 10} {cy - 30} Q{cx + 34} {cy - 38} {cx + 70} {cy} Q{cx} {cy + 2} {cx - 70} {cy} Z", "#881337", 1.5, "#e58aa5") + _path(f"M{cx - 62} {cy + 6} Q{cx} {cy + 30} {cx + 62} {cy + 6} Q{cx + 36} {cy + 52} {cx} {cy + 52} Q{cx - 36} {cy + 52} {cx - 62} {cy + 6} Z", "#881337", 1.5, "#e58aa5") + o
    return _m12("LIP PITS AND DOUBLE LIP (TOM p548-549)",
                [("CONGENITAL LIP PITS", con, ["Beside the midline of the lower lip; mucus on pressure; females"]), ("COMMISSURAL PITS", com, ["At the corners; males; right side if single"]), ("DOUBLE LIP", dou, ["Extra inner fold: cupid bow when the lip is tensed"])],
                [("3-4 mm wide, 2 cm deep", "#f472b6"), ("Dimple to 4 mm tract", "#38bdf8"), ("Autosomal dominant pits", "#a78bfa"), ("Treatment: excision", "#10b981")],
                [("Van der Woude: lip pits, cleft lip, cleft palate. Popliteal pterygium: webbing, clefts, syngnathia", _YEL), ("Ascher: double lip, blepharochalasis, non-toxic thyroid enlargement", _WHT)])


def _svg_m20_cleft_dev():
    def fac(cx, cy):
        r = _oval(cx, cy, 76, 62, _SKN, "#7c5a45", 1.2) + _oval(cx - 13, cy - 14, 11, 18, "#fbbf24", "#92400e", 1) + _oval(cx + 13, cy - 14, 11, 18, "#fbbf24", "#92400e", 1) + _oval(cx - 44, cy + 8, 23, 15, "#7dd3fc", "#0c4a6e", 1) + _oval(cx + 44, cy + 8, 23, 15, "#7dd3fc", "#0c4a6e", 1) + _oval(cx, cy + 44, 36, 11, "#c4b5fd", "#4c1d95", 1)
        r += _path(f"M{cx - 26} {cy - 16} L{cx - 18} {cy + 18} M{cx + 26} {cy - 16} L{cx + 18} {cy + 18}", "#dc2626", 3.5, "none", "5,3") + _path(f"M{cx} {cy - 34} V{cy + 6}", "#7c3aed", 3, "none", "4,3")
        return r

    def pal(cx, cy):
        o = _path(f"M{cx} {cy - 34} L{cx - 22} {cy - 58} M{cx} {cy - 34} L{cx + 22} {cy - 58}", "#fbbf24", 3, "none", "5,3") + _path(f"M{cx} {cy - 30} V{cy + 58}", "#38bdf8", 3, "none", "5,3")
        return _pal20(cx, cy, over=o) + _t(cx - 26, cy - 20, "shelf", _INK, 9) + _t(cx + 26, cy - 20, "shelf", _INK, 9)

    def why(cx, cy):
        it = [("Heredity, polygenic", "#f472b6"), ("Riboflavin deficiency", "#fbbf24"), ("Large tongue in the way", "#fb923c"), ("Ischemia, infection", "#ef4444"), ("Steroid, alcohol, toxins", "#a78bfa")]
        return "".join(_box(cx - 104, cy - 62 + i * 26, 208, 22, a, c, 10) for i, (a, c) in enumerate(it))
    return _m12("HOW CLEFTS FORM (TOM p549-550)",
                [("LIP: FAILED FUSION LINES", fac, ["Red: maxillary with medial nasal (common). Violet: median cleft"]), ("PALATE FROM BELOW", pal, ["Yellow dot: incisive foramen. Yellow lines: primary palate. Blue: secondary palate"]), ("ETIOLOGY", why, ["Tissue is deficient, not merely displaced"])],
                [("Yellow: medial nasal", "#fbbf24"), ("Blue: maxillary", "#7dd3fc"), ("Violet: mandibular", "#c4b5fd"), ("Lower lip cleft: 5 weeks", "#94a3b8")],
                [("Secondary palate closes one week later in females: isolated cleft palate is commoner in them", _YEL)])


def _svg_m20_cleft_class():
    p = _open14(500, "VEAU'S CLASSIFICATION OF CLEFT LIP AND CLEFT PALATE (TOM p550)")
    G = "#101a33"
    lips = [("LIP I", "Vermilion notch", lambda x, y: _path(f"M{x + 18} {y + 4} L{x + 25} {y + 18} L{x + 11} {y + 18} Z", "#7f1d1d", 1, G)),
            ("LIP II", "Into the lip, not the nose", lambda x, y: _path(f"M{x + 17} {y - 10} L{x + 27} {y + 24} L{x + 9} {y + 24} Z", "#7f1d1d", 1.2, G)),
            ("LIP III", "Into the floor of the nose", lambda x, y: _path(f"M{x + 13} {y - 26} L{x + 21} {y - 26} L{x + 29} {y + 26} L{x + 7} {y + 26} Z", "#7f1d1d", 1.2, G)),
            ("LIP IV", "Any bilateral cleft", lambda x, y: "".join(_path(f"M{x + k * 13} {y - 26} L{x + k * 21} {y - 26} L{x + k * 29} {y + 26} L{x + k * 9} {y + 26} Z", "#7f1d1d", 1.2, G) for k in (-1, 1)))]
    pals = [("PALATE I", "Soft palate only", lambda x, y: _path(f"M{x} {y + 34} L{x + 10} {y + 66} L{x - 10} {y + 66} Z", "#7f1d1d", 1, G)),
            ("PALATE II", "Soft and hard, not alveolus", lambda x, y: _path(f"M{x} {y - 28} L{x + 11} {y + 66} L{x - 11} {y + 66} Z", "#7f1d1d", 1, G)),
            ("PALATE III", "And alveolus of one side", lambda x, y: _path(f"M{x + 18} {y - 62} L{x + 28} {y - 60} L{x + 6} {y - 26} L{x + 11} {y + 66} L{x - 11} {y + 66} L{x - 4} {y - 30} Z", "#7f1d1d", 1, G)),
            ("PALATE IV", "And alveolus on both sides", lambda x, y: _path(f"M{x + 18} {y - 62} L{x + 28} {y - 60} L{x + 6} {y - 26} L{x + 11} {y + 66} L{x - 11} {y + 66} L{x - 6} {y - 26} L{x - 28} {y - 60} L{x - 18} {y - 62} L{x} {y - 38} Z", "#7f1d1d", 1, G))]
    for r, row in enumerate((lips, pals)):
        for i, (h, c, f) in enumerate(row):
            x, y = 24 + i * 216, 50 + r * 200
            p.append(_panel(x, y, 204, 190, h) + (_nose20(x + 102, y + 92, 0.92) if r == 0 else _pal20(x + 102, y + 96)) + f(x + 102, y + (92 if r == 0 else 96)) + _t(x + 102, y + 180, c, _WHT, 10))
    p.append(_t(450, 466, "Left side in 70 percent; males; isolated cleft palate in females. Letters B, F, M, P, V are defective", _YEL, 11))
    p.append(_t(450, 486, "Pierre Robin syndrome: micrognathia, cleft palate, glossoptosis (TOM p552)", _GRN, 11) + '</svg>')
    return "".join(p)


def _svg_m20_cleft_mgmt():
    return _flow16("CLEFT LIP AND PALATE: TREATMENT TIME LINE (TOM p553)",
                   [("FEEDING PLATE", "First weeks: acts as an obturator, stops nasal reflux", "#38bdf8"), ("CHEILOPLASTY", "Rule of tens: 10 weeks, 10 pounds, 10 g Hb. Obturator impression at the same time", "#f472b6"), ("OBTURATOR", "3rd to 9th month: cross-arch stability, prevents collapse of the arch", "#fbbf24"),
                    ("PALATOPLASTY", "About 1 year: one stage, or soft palate first and hard palate later", "#ef4444"), ("BONE GRAFT AND ORTHODONTICS", "Close the bony cleft; correct the malocclusion", "#10b981"), ("CLEFT RHINOPLASTY", "Improves nasal function and distortion", "#a78bfa")],
                   [("Speech therapy and psychotherapy run alongside", _GRN), ("Film: missing maxillary lateral incisor, supernumerary teeth, extent of the bony defect (TOM p552)", _YEL)])


def _svg_m20_glandular():
    def lip(cx, cy):
        r = f'<rect x="{cx - 86}" y="{cy - 60}" width="172" height="120" rx="12" fill="{_SKN}"/>' + _path(f"M{cx - 62} {cy - 26} Q{cx} {cy - 58} {cx + 62} {cy - 26} Q{cx} {cy - 14} {cx - 62} {cy - 26} Z", "#881337", 1.5, "#e58aa5")
        r += _path(f"M{cx - 70} {cy - 18} Q{cx} {cy - 4} {cx + 70} {cy - 18} Q{cx + 70} {cy + 48} {cx} {cy + 50} Q{cx - 70} {cy + 48} {cx - 70} {cy - 18} Z", "#881337", 1.5, "#fb7185")
        pts = [(-44, 4), (-22, 10), (0, 12), (22, 10), (44, 4), (-34, 24), (-11, 29), (12, 29), (34, 24)]
        return r + "".join(_oval(cx + a, cy + b, 3.6, 3, "#991b1b", "#fecaca", 1) for a, b in pts) + "".join(_path(f"M{cx + a} {cy + b + 3} q4 7 0 11 q-4 -4 0 -11", "#7dd3fc", 0.8, "#e0f2fe") for a, b in pts[5:])

    def sec(kind):
        def f(cx, cy):
            r = f'<rect x="{cx - 78}" y="{cy - 40}" width="156" height="96" fill="#5b3a4a"/><rect x="{cx - 78}" y="{cy - 48}" width="156" height="11" fill="#fda4af"/>'
            w = 9 if kind == 1 else 5
            r += "".join(_oval(cx + x, cy + 16, 15, 11, "#a78bfa", "#4c1d95", 1) + _path(f"M{cx + x} {cy + 6} V{cy - 48}", "#e0f2fe", w) for x in (-44, 0, 44))
            if kind == 2:
                r += _path(f"M{cx - 70} {cy - 48} L{cx - 50} {cy - 62} L{cx - 30} {cy - 50} L{cx - 6} {cy - 62} L{cx + 16} {cy - 50} L{cx + 40} {cy - 62} L{cx + 66} {cy - 48} Z", "#92400e", 1, "#ca8a04") + _glow(cx, cy - 34, 60, 9, "#ef4444", 0.6)
            if kind == 3:
                r += _oval(cx + 4, cy + 24, 34, 22, _PUS, "#dc2626", 2) + _path(f"M{cx + 22} {cy + 6} Q{cx + 40} {cy - 20} {cx + 26} {cy - 48}", _PUS, 6)
            return r
        return f
    return _m12("GLANDULAR CHEILITIS (TOM p553-554)",
                [("EVERTED LOWER LIP", lip, ["Red dilated duct openings; mucus on pressure"]), ("SIMPLE", sec(1), ["Dilated canals, pinhead lesions"]), ("SUPERFICIAL", sec(2), ["Baelz's disease: crust and shallow ulcer"]), ("DEEP", sec(3), ["Myxadenitis labialis: abscess, fistula, scar"])],
                [("Sun, tobacco, dust", "#f59e0b"), ("Familial", "#a78bfa"), ("Volkmann's: severe form", "#ef4444"), ("Carcinoma: 18 to 35 percent", "#dc2626")],
                [("Vermilionectomy (lip shave); elliptical excision if the lip is grossly enlarged", _GRN)])


def _svg_m20_granulomatous():
    def pro(cx, cy):
        return _prof(cx + 8, cy, 0.95) + _path(f"M{cx - 38} {cy + 20} Q{cx - 72} {cy + 16} {cx - 64} {cy + 34} Q{cx - 58} {cy + 44} {cx - 36} {cy + 40} Z", "#881337", 1.5, "#fb7185")

    def tri(cx, cy):
        f = _path(f"M{cx - 24} {cy - 26} V{cy + 20} M{cx - 24} {cy - 12} l-12 -5 M{cx - 24} {cy - 12} l12 -5 M{cx - 24} {cy + 4} l-12 -5 M{cx - 24} {cy + 4} l12 -5", "#4c0519", 2)
        return _tng(cx - 24, cy - 6, 0.62, v=False, mid=False, over=f) + _face(cx + 54, cy, 0.7) + _path(f"M{cx + 44} {cy + 23} Q{cx + 60} {cy + 18} {cx + 70} {cy + 32}", "#1e293b", 3) + _t(cx - 24, cy + 54, "fissured tongue", _WHT, 9.5) + _t(cx + 56, cy + 60, "facial palsy", _WHT, 9.5)

    def inj(cx, cy):
        return _lip20(cx, cy + 6, 0.9, over=_path(f"M{cx + 78} {cy - 58} L{cx + 24} {cy + 18}", "#e2e8f0", 2) + _path(f"M{cx + 82} {cy - 62} L{cx + 50} {cy - 18}", "#7dd3fc", 9))
    return _m12("GRANULOMATOUS CHEILITIS, OROFACIAL GRANULOMATOSIS (TOM p554)",
                [("DIFFUSE LIP SWELLING", pro, ["Soft, no pitting; later like hard rubber"]), ("MELKERSSON-ROSENTHAL", tri, ["Swollen lip with fissured tongue and facial paralysis"]), ("TREATMENT", inj, ["0.1 percent triamcinolone acetonide, weekly for 7 to 10 weeks"])],
                [("Gland openings: cheilitis glandularis", "#f472b6"), ("Antihistaminic works: angioedema", "#38bdf8"), ("Bowel symptoms: Crohn's", "#f59e0b"), ("Fatigue: sarcoidosis", "#a78bfa")],
                [("Miescher, 1945; females; dental infection, allergy, tuberculosis, chronic granulomatous disease", _YEL)])


def _svg_m20_angular():
    def les(cx, cy):
        o = "".join(_path(f"M{cx + k * 56} {cy} L{cx + k * 84} {cy - 18} L{cx + k * 84} {cy + 20} Z", "none", 0, "#dc2626") + _path(f"M{cx + k * 60} {cy} L{cx + k * 80} {cy - 6} M{cx + k * 60} {cy + 2} L{cx + k * 80} {cy + 10}", "#450a0a", 2.2) for k in (-1, 1))
        return _lip20(cx, cy, over=o)

    def ver(cx, cy):
        r = _prof(cx - 40, cy, 0.72) + _prof(cx + 52, cy, 0.72)
        r += _path(f"M{cx + 20} {cy + 16} Q{cx + 30} {cy + 20} {cx + 26} {cy + 30}", "#dc2626", 4)
        return r + _t(cx - 40, cy + 62, "normal height", _GRN, 9.5) + _t(cx + 52, cy + 62, "overclosed: fold", _RED, 9.5)

    def rx(cx, cy):
        it = [("Correct the denture height", "#38bdf8"), ("Vitamin B and iron", "#f59e0b"), ("Staphylococci: fusidic acid", "#10b981"), ("Candida: miconazole", "#a78bfa"), ("Gentian violet", "#7c3aed")]
        return "".join(_box(cx - 104, cy - 62 + i * 26, 208, 22, a, c, 10) for i, (a, c) in enumerate(it))
    return _m12("ANGULAR CHEILITIS, PERLECHE (TOM p554-555)",
                [("TRIANGULAR ERYTHEMA", les, ["Both angles; fissures (rhagades) radiate outward"]), ("MECHANICAL CAUSE", ver, ["Saliva collects in the fold; skin macerates and is infected"]), ("TREATMENT", rx, ["Swab first; fusidic acid at least four times a day"])],
                [("Candida albicans", "#a78bfa"), ("Staphylococci, streptococci", "#ef4444"), ("Riboflavin, folate, iron", "#f59e0b"), ("Atopic dermatitis", "#38bdf8")],
                [("Dryness and burning; fissures do not tend to bleed; tendency to spontaneous remission", _YEL)])


def _svg_m20_contact():
    it = [("LIPSTICK", "Lanolin, castor oil, azo dyes, eosin, perfume, sunscreen", "#f472b6"), ("LIP SALVES", "Lanolin, phenyl salicylates, antibiotics", "#fb923c"), ("MOUTHWASH, DENTIFRICE", "Peppermint, cinnamon, clove, spearmint, propolis", "#22d3ee"),
          ("DENTAL MATERIALS", "Mercury, eugenol, epimine", "#94a3b8"), ("FOODS", "Orange, mango, artichoke", "#facc15"), ("OBJECTS", "Metal hair clip, metal pencil, cobalt blue paint", "#60a5fa")]
    p = _open14(440, "CONTACT CHEILITIS: WHAT TOUCHES THE LIP (TOM p555-556)")
    p.append(_lip20(450, 190, 1.05, over=_glow(450, 196, 84, 34, "#dc2626", 0.35) + _dots([(420, 206), (446, 214), (476, 208), (430, 176), (470, 176)], 4, "#fef3c7")) + _t(450, 276, "edema, scaling, vesicles", _WHT, 10.5))
    for i, (h, c, col) in enumerate(it):
        x, y = (24 if i % 2 == 0 else 606), 54 + (i // 2) * 86
        p.append(f'<rect x="{x}" y="{y}" width="270" height="74" rx="8" fill="{_PANEL}" stroke="{col}" stroke-width="1.5"/>' + _t(x + 135, y + 22, h, col, 12, weight="700") + _wrap(x + 135, y + 42, [c], 44, 10.5, 15))
        p.append(_arr(298, y + 37, 352, 150 + 34 * (i // 2), col) if i % 2 == 0 else _arr(602, y + 37, 548, 150 + 34 * (i // 2), col))
    _strip(p, 322, [("Patch test if allergy is suspected", "#38bdf8"), ("Trace and avoid the substance", "#10b981"), ("1 percent triamcinolone acetonide", "#a78bfa")])
    p.append(_t(450, 384, "Eczematous cheilitis: atopic eczema; emollient and topical steroid", _YEL, 11) + _t(450, 408, "Drug-induced: retinoids dry and crack the lips; hemorrhagic crusts mean Stevens-Johnson syndrome (TOM p557)", _RED, 11) + '</svg>')
    return "".join(p)


def _svg_m20_actinic():
    p = _open14(440, "ACTINIC CHEILITIS (TOM p556-557)")
    p.append(_panel(24, 50, 420, 300, "LOWER LIP: NORMAL HALF AND SUN-DAMAGED HALF"))
    p.append(f'<rect x="50" y="86" width="368" height="180" rx="14" fill="{_SKN}"/>' + _path("M70 130 Q234 96 398 130 Q360 226 234 226 Q108 226 70 130 Z", "none", 0, "#e58aa5") + _path("M70 130 Q108 226 234 226", "#881337", 4) + _path("M70 130 Q234 96 398 130", "#881337", 2))
    p.append(_glow(330, 196, 76, 40, "#d6b3a0", 0.75) + "".join(_path(f"M{x} {y} l10 -5 l9 6 l-8 6 Z", "#a8a29e", 1, "#f5f5f4") for x, y in ((262, 150), (290, 170), (322, 148), (350, 166), (270, 192), (306, 204))) + _path("M284 136 L280 178 M340 140 L338 170", "#7f1d1d", 2.4) + _oval(326, 186, 14, 9, "#991b1b", "#fecaca", 2) + _oval(366, 146, 13, 7, "#f8fafc", "#94a3b8", 1))
    p.append(_line(234, 86, 234, 266, "#0b1329", True) + _t(140, 250, "sharp vermilion line", _INK, 10.5) + _t(330, 250, "blurred line", _INK, 10.5))
    p.append(_wrap(234, 288, ["Scales that bleed in tiny points, vertical fissures, grayish white plaque, erosion", ("Alarm: ulcer, induration, blotchy red and white, atrophy, persistent crust", _RED)], 70, 10.5, 16))
    p.append(_panel(454, 50, 422, 300, "TREATMENT"))
    it = [("5 percent fluorouracil", "Three times daily, 10 days; heals in 3 weeks", "#10b981"), ("CO2 snow or liquid nitrogen", "Superficial lesions, on a swab stick", "#38bdf8"), ("CO2 laser", "No paresthesia or significant scar", "#a78bfa"), ("Vermilionectomy", "Mucosa advanced to skin; paresthesia, itching, scar tension", "#f59e0b"), ("Sunscreen salve", "Para-aminobenzoic acid prevents recurrence", "#f472b6")]
    for i, (h, c, col) in enumerate(it):
        y = 84 + i * 52
        p.append(f'<rect x="470" y="{y}" width="390" height="44" rx="7" fill="#0b1329" stroke="{col}" stroke-width="1.5"/>' + _t(665, y + 18, h, col, 11.5, weight="700") + _t(665, y + 34, c, _WHT, 10))
    _strip(p, 362, [("Farmer's lip, sailor's lip", "#f59e0b"), ("Lower lip, fair skin", "#38bdf8"), ("Lipstick and melanin protect", "#10b981"), ("Premalignant", "#ef4444")])
    p.append('</svg>')
    return "".join(p)


def _svg_m20_exfoliative():
    def exf(cx, cy):
        o = _glow(cx, cy + 6, 82, 50, "#ef4444", 0.28) + "".join(_path(f"M{cx + x} {cy + y} l8 -4 l8 5 l-7 5 Z", "#a8a29e", 1, "#fafaf9") for x, y in ((-10, 22), (-34, 20), (14, 20), (-20, 34), (6, 34), (-52, 12), (36, 12), (-22, -18), (12, -18)))
        return _lip20(cx, cy, over=o + _arr(cx - 14, cy + 50, cx - 52, cy + 38, "#ffffff") + _arr(cx + 14, cy + 50, cx + 52, cy + 38, "#ffffff"))

    def pla(cx, cy):
        return _lip20(cx, cy, over=_oval(cx + 10, cy + 24, 28, 12, "#b91c1c", "#fecaca", 1))

    def cel(cx, cy):
        r = f'<rect x="{cx - 100}" y="{cy - 56}" width="200" height="112" fill="#fbcfe8"/><rect x="{cx - 100}" y="{cy - 56}" width="200" height="24" fill="#f472b6"/>'
        for j, y in enumerate(range(-20, 52, 18)):
            for x in range(-84 + (j % 2) * 12, 92, 25):
                r += _oval(cx + x, cy + y, 9, 6.5, "#a5b4fc", "#4338ca", 1) + _oval(cx + x - 4, cy + y, 3.6, 3.6, "#1e1b4b", "none", 0)
        return r
    return _m12("EXFOLIATIVE AND PLASMA CELL CHEILITIS (TOM p557)",
                [("EXFOLIATIVE", exf, ["Starts in the middle of the lower lip and spreads; red perioral skin"]), ("PLASMA CELL", pla, ["Circumscribed red patch, elderly"]), ("PLASMA CELL HISTOLOGY", cel, ["Dense plasma cells with eccentric nuclei (nuclear detail is extra)"])],
                [("Young girls", "#f472b6"), ("Lip sucking, stress", "#f59e0b"), ("Histology is essential", "#38bdf8"), ("Idiopathic, benign", "#a78bfa")],
                [("Exfoliative: reassurance, psychotherapy, hydrocortisone with iodoquinol", _GRN), ("Plasma cell: powerful topical steroid or intradermal triamcinolone", _GRN)])


def _svg_m20_carcinoma():
    def cra(cx, cy):
        return _lip20(cx, cy, over=_oval(cx + 28, cy + 20, 21, 14, "#b91c1c", "#fecdd3", 5) + _path(f"M{cx} {cy - 58} V{cy + 58}", "#0b1329", 1, "none", "4,4"))

    def pap(cx, cy):
        return _muc(cx, cy + 4, 160, 50) + _blob(cx, cy - 16, 28, "#7f1d1d", "#fca5a5", 1.5) + _path(f"M{cx - 20} {cy + 10} Q{cx} {cy + 24} {cx + 20} {cy + 10}", "#7f1d1d", 1, "#fca5a5")

    def ulc(cx, cy):
        return _muc(cx, cy - 20, 160, 74) + _path(f"M{cx - 34} {cy - 22} Q{cx - 26} {cy - 34} {cx - 18} {cy - 18} Q{cx} {cy + 6} {cx + 18} {cy - 18} Q{cx + 26} {cy - 34} {cx + 34} {cy - 22} L{cx + 24} {cy + 30} L{cx + 8} {cy + 18} L{cx} {cy + 46} L{cx - 12} {cy + 20} L{cx - 26} {cy + 32} Z", "#7f1d1d", 1.2, "#fca5a5")

    def nod(cx, cy):
        r = _face(cx, cy - 12, 0.85) + _oval(cx + 6, cy + 18, 5, 4, "#dc2626", "#fecdd3", 1)
        r += "".join(_oval(cx + x, cy + y, 5, 5, c, "#0b1329", 1) for x, y, c in ((0, 46, "#fbbf24"), (28, 38, "#fbbf24"), (44, 50, "#fb923c")))
        return r + _path(f"M{cx + 8} {cy + 22} L{cx + 1} {cy + 42} M{cx + 10} {cy + 20} L{cx + 25} {cy + 35} M{cx + 32} {cy + 40} L{cx + 41} {cy + 47}", "#fde047", 1.6)
    return _m12("CARCINOMA OF THE LIP (TOM p558-559)",
                [("USUAL SITE", cra, ["Lower lip, to one side of the midline; rolled border"]), ("PAPILLARY", pap, ["Slow; deep invasion late"]), ("ULCERATIVE", ulc, ["Invades early"]), ("NODES", nod, ["Submental and submaxillary, then deep cervical; same side"])],
                [("6th and 7th decades", "#38bdf8"), ("Males, fair skin, sun", "#f59e0b"), ("Preceded by actinic cheilitis", "#f472b6"), ("Well differentiated", "#10b981")],
                [("Upper lip carcinoma metastasizes earlier and more often", _RED), ("Early lesion: remove the entire lip mucosal field", _GRN)])


def _svg_m20_misc():
    def cha(cx, cy):
        return _lip20(cx, cy, over="".join(_path(f"M{cx + x} {cy + 8} l3 10 l-4 9 l3 10", "#7f1d1d", 2.4) for x in (-32, -8, 18, 38)) + "".join(_path(f"M{cx + x} {cy + 16} l7 -3 l6 5 Z", "#a8a29e", 1, "#fafaf9") for x in (-24, 6, 26)))

    def ela(cx, cy):
        return f'<rect x="{cx - 86}" y="{cy - 58}" width="172" height="116" rx="12" fill="#b08968"/>' + "".join(_path(f"M{cx - 86} {cy - 28 + 28 * i} L{cx + 86} {cy - 54 + 28 * i} M{cx - 86} {cy - 54 + 28 * i} L{cx + 86} {cy - 28 + 28 * i}", "#6b4226", 1.8) for i in range(4))

    def nar(cx, cy):
        r = _muc(cx, cy - 40, 172, 96)
        return r + _path(f"M{cx - 86} {cy + 40} H{cx - 20}", "#dc2626", 14) + _path(f"M{cx - 20} {cy + 40} L{cx + 14} {cy + 18} M{cx - 20} {cy + 40} L{cx + 20} {cy + 44}", "#dc2626", 7) + _path(f"M{cx + 14} {cy + 18} L{cx + 36} {cy - 14} M{cx + 14} {cy + 18} L{cx + 54} {cy + 12} M{cx + 20} {cy + 44} L{cx + 66} {cy + 36}", "#dc2626", 3)

    def per(cx, cy):
        r = _muc(cx, cy - 40, 172, 96) + _path(f"M{cx - 86} {cy + 42} Q{cx - 50} {cy + 40} {cx - 40} {cy + 6} Q{cx - 34} {cy - 14} {cx} {cy - 14} H{cx + 86}", "#dc2626", 14)
        return r + _path(f"M{cx - 16} {cy - 42} Q{cx + 4} {cy - 18} {cx + 24} {cy - 42} Z", "#7f1d1d", 1.5, "#fde68a") + _arr(cx - 16, cy + 14, cx - 46, cy + 14, "#ffffff") + _arr(cx + 22, cy + 14, cx + 52, cy + 14, "#ffffff")
    return _m12("CHAPPING, ACTINIC ELASTOSIS, CALIBER PERSISTENT ARTERY (TOM p559-560)",
                [("CHAPPED LIP", cha, ["Cold or hot dry wind; petroleum jelly"]), ("CUTIS RHOMBOIDALIS", ela, ["Rhomboidal furrows of actinic elastosis"]), ("NORMAL ARTERY", nar, ["Branches and narrows toward the surface"]), ("CALIBER PERSISTENT", per, ["Stays wide under the surface; ulcer; lateral pulsation"])],
                [("Do not lick or pick", "#f59e0b"), ("UV: collagen degenerates", "#a78bfa"), ("Dubreuilh's: plaque", "#38bdf8"), ("Mimics carcinoma", "#ef4444")],
                [("Caliber persistent artery needs no treatment; biopsy only to avoid misdiagnosis", _GRN)])


REGISTRY.update({
    "om_m20_lip_anatomy": _svg_m20_anatomy,
    "om_m20_lip_pits_double_lip": _svg_m20_pits,
    "om_m20_cleft_development": _svg_m20_cleft_dev,
    "om_m20_cleft_classification": _svg_m20_cleft_class,
    "om_m20_cleft_management": _svg_m20_cleft_mgmt,
    "om_m20_glandular_cheilitis": _svg_m20_glandular,
    "om_m20_granulomatous_cheilitis": _svg_m20_granulomatous,
    "om_m20_angular_cheilitis": _svg_m20_angular,
    "om_m20_contact_cheilitis": _svg_m20_contact,
    "om_m20_actinic_cheilitis": _svg_m20_actinic,
    "om_m20_exfoliative_plasma": _svg_m20_exfoliative,
    "om_m20_carcinoma_lip": _svg_m20_carcinoma,
    "om_m20_chapping_artery": _svg_m20_misc,
})

LAYMAN_ANALOGIES.update({
    "om_m20_lip_anatomy": {"title": "Three-piece Curtain", "analogy": "A short middle curtain (medial nasal) and two wide side curtains (maxillary) are sewn together. The seams are where clefts open."},
    "om_m20_lip_pits_double_lip": {"title": "Pockets and Pleats", "analogy": "Pits are tiny pockets the tailor forgot to close. A double lip is an extra pleat that shows when the cloth is stretched."},
    "om_m20_cleft_development": {"title": "Zip That Stops Halfway", "analogy": "The face closes like zips. If the cloth is short or something is caught in the teeth of the zip, the gap below stays open."},
    "om_m20_cleft_classification": {"title": "Tear in a Page", "analogy": "Veau asks how far the tear runs: the edge, into the page, right through, or on both sides."},
    "om_m20_cleft_management": {"title": "Repairing a House", "analogy": "Close the front door first (lip), prop the walls (obturator), then the ceiling (palate), and at last the paint and windows (nose and teeth)."},
    "om_m20_glandular_cheilitis": {"title": "Leaking Taps", "analogy": "Rows of small taps on the inner lip have widened. Press the pipe and each one drips mucus."},
    "om_m20_granulomatous_cheilitis": {"title": "Sponge Turning to Rubber", "analogy": "At first the lip is a soft sponge, but it does not dent. After many attacks it is a piece of hard rubber."},
    "om_m20_angular_cheilitis": {"title": "Wet Fold in a Shoe", "analogy": "Leather cracks where it folds and stays damp, and then mould grows. Fix the fold, or the mould returns."},
    "om_m20_contact_cheilitis": {"title": "Detective Work", "analogy": "The lip is the scene of the crime. The culprit touched it: go through the handbag, the bathroom shelf and the fruit bowl."},
    "om_m20_actinic_cheilitis": {"title": "Sun-bleached Fence", "analogy": "Years of sun make the paint flake and the edge fade. Repaint and shade it, or the wood itself will rot."},
    "om_m20_exfoliative_plasma": {"title": "Picking at Wallpaper", "analogy": "The wall would be fine if the hand stopped picking. Calm the hand and the wall heals."},
    "om_m20_carcinoma_lip": {"title": "Slow Below, Fast Above", "analogy": "The common thief works slowly on the lower floor. The rare one on the upper floor is gone over the roof before you notice."},
    "om_m20_chapping_artery": {"title": "Main Pipe Under Thin Plaster", "analogy": "Pipes should get narrower before they reach the wall surface. A main pipe just under the plaster shakes it until it cracks."},
})

FLASHCARDS.update({
    "om_m20_lip_anatomy": [{"q": "Which processes merge to form the intermaxillary segment?", "a": "The two medial nasal processes (TOM p547)."}, {"q": "What does the center of the upper lip become?", "a": "The philtrum (TOM p547)."}, {"q": "What is the labiomental groove?", "a": "The groove between the lower lip and chin, convex superiorly (TOM p547)."}, {"q": "Lymph drainage of the central lower lip?", "a": "Submental node (TOM p548)."}, {"q": "How many types of cheilitis are listed?", "a": "Nine (TOM p547)."}],
    "om_m20_lip_pits_double_lip": [{"q": "Give synonyms of congenital lip pits.", "a": "Paramedian lip pit and congenital fistula (TOM p548)."}, {"q": "Where are they usually seen?", "a": "Vermilion border of the lower lip, beside the midline (TOM p548)."}, {"q": "What is syngnathia?", "a": "Congenital bands connecting the upper and lower jaws (TOM p548)."}, {"q": "What is double lip?", "a": "A fold of excess tissue on the inner mucosal surface of the lip (TOM p549)."}, {"q": "Treatment of double lip?", "a": "Surgical excision (TOM p549)."}],
    "om_m20_cleft_development": [{"q": "Define cleft lip.", "a": "A birth defect with a unilateral or bilateral opening in the upper lip between mouth and nose (TOM p549)."}, {"q": "Which processes fail to fuse in unilateral cleft lip?", "a": "Maxillary process and medial nasal process (TOM p549)."}, {"q": "What causes median cleft of the upper lip?", "a": "The medial nasal processes fail to merge (TOM p549)."}, {"q": "Why is isolated cleft palate commoner in females?", "a": "Their secondary palate closes one week later (TOM p550)."}, {"q": "Name a mechanical cause.", "a": "Size of the tongue preventing union (TOM p550)."}],
    "om_m20_cleft_classification": [{"q": "What is Veau class I cleft lip?", "a": "Unilateral notching of the vermilion border not extending into the lip (TOM p550)."}, {"q": "What is Veau class IV cleft lip?", "a": "Any bilateral cleft, complete or incomplete (TOM p550)."}, {"q": "Which side is commoner?", "a": "Left, 70 percent (TOM p550)."}, {"q": "How does a complete cleft lip differ?", "a": "It extends into the nostril, often with the palate (TOM p550)."}, {"q": "Name associated anomalies.", "a": "Congenital heart disease, polydactyly, hydrocephalus, clubfoot, spina bifida (TOM p552)."}],
    "om_m20_cleft_management": [{"q": "State the rule of tens.", "a": "10 weeks of age, 10 pounds of weight and 10 g of hemoglobin (TOM p553)."}, {"q": "When is the obturator worn?", "a": "Between the 3rd and 9th months (TOM p553)."}, {"q": "Which part is closed first in two stages?", "a": "Soft palate (TOM p553)."}, {"q": "What may be completely separated on the film?", "a": "Premaxilla and maxilla (TOM p552)."}, {"q": "Which therapies continue alongside?", "a": "Speech therapy and psychotherapy (TOM p553)."}],
    "om_m20_glandular_cheilitis": [{"q": "Define cheilitis.", "a": "Inflammation of the lip (TOM p553)."}, {"q": "Name the three types.", "a": "Simple, superficial suppurative and deep suppurative (TOM p553)."}, {"q": "What is Volkmann's cheilitis?", "a": "A more severe suppurative form with permanent enlargement (TOM p553)."}, {"q": "Is it premalignant?", "a": "Yes, epidermoid carcinoma in 18 to 35 percent (TOM p553)."}, {"q": "What if the lip is grossly enlarged?", "a": "Excision of an elongated ellipse of tissue (TOM p554)."}],
    "om_m20_granulomatous_cheilitis": [{"q": "Give synonyms of granulomatous cheilitis.", "a": "Orofacial granulomatosis, Miescher's syndrome, cheilitis granulomatosa (TOM p554)."}, {"q": "Name the systemic causes.", "a": "Chronic granulomatous disease, Crohn's disease, sarcoidosis and tuberculosis (TOM p554)."}, {"q": "What does it feel like later?", "a": "Hard rubber (TOM p554)."}, {"q": "How is angioedema separated?", "a": "It subsides with an antihistaminic (TOM p554)."}, {"q": "What is applied before the injection?", "a": "Topical anesthetic gel (TOM p554)."}],
    "om_m20_angular_cheilitis": [{"q": "Give synonyms of angular cheilitis.", "a": "Perleche, angular cheilosis and cheilocandidiasis (TOM p554)."}, {"q": "Which bacteria may be involved?", "a": "Staphylococci and streptococci (TOM p554)."}, {"q": "Which skin disease is associated?", "a": "Atopic dermatitis of the face (TOM p554)."}, {"q": "Do the fissures bleed?", "a": "They do not tend to bleed (TOM p555)."}, {"q": "Which supplements are given?", "a": "Vitamin B and iron (TOM p555)."}],
    "om_m20_contact_cheilitis": [{"q": "Define contact cheilitis.", "a": "Inflammatory reaction of the lips to irritants or sensitizers in direct contact (TOM p555)."}, {"q": "What is lanolin for in lipstick?", "a": "Emollient preservative (TOM p555)."}, {"q": "Which dental materials may cause it?", "a": "Mercury, eugenol and epimine containing materials (TOM p555)."}, {"q": "Which topical steroid is named?", "a": "1 percent triamcinolone acetonide (TOM p556)."}, {"q": "Which drugs dry and crack the lips?", "a": "Etretinate and isotretinoin (TOM p557)."}],
    "om_m20_actinic_cheilitis": [{"q": "Give other names of actinic cheilitis.", "a": "Actinic cheilosis, farmer's lip and sailor's lip (TOM p556)."}, {"q": "Why is the lower lip affected more?", "a": "It receives more solar radiation (TOM p556)."}, {"q": "What is seen when scales are removed?", "a": "Tiny bleeding points (TOM p556)."}, {"q": "Fluorouracil regimen?", "a": "5 percent, three times daily for 10 days (TOM p556)."}, {"q": "Which sunscreen agent is preferred?", "a": "Para-aminobenzoic acid (TOM p557)."}],
    "om_m20_exfoliative_plasma": [{"q": "Synonym of exfoliative cheilitis?", "a": "Factitious cheilitis (TOM p557)."}, {"q": "Which habits cause it?", "a": "Lip sucking and chewing (TOM p557)."}, {"q": "What is seen on the perioral skin?", "a": "Erythema (TOM p557)."}, {"q": "Define plasma cell cheilitis.", "a": "Idiopathic benign inflammation with dense plasma cell infiltrate near a body orifice (TOM p557)."}, {"q": "How is it treated?", "a": "Powerful topical steroids or intradermal triamcinolone (TOM p557)."}],
    "om_m20_carcinoma_lip": [{"q": "Commonest malignancy of the vermilion zone?", "a": "Squamous cell carcinoma (TOM p558)."}, {"q": "Commoner sex?", "a": "Males (TOM p558)."}, {"q": "Which lesion precedes it?", "a": "Actinic cheilitis (TOM p558)."}, {"q": "Which form invades early?", "a": "Ulcerative (TOM p558)."}, {"q": "What gives the best result in early lesions?", "a": "Removal of the entire lip mucosal field (TOM p559)."}],
    "om_m20_chapping_artery": [{"q": "What causes chapping?", "a": "Freezing cold or hot dry wind (TOM p559)."}, {"q": "What makes chapping worse?", "a": "Licking the lips and picking the scales (TOM p559)."}, {"q": "Which tissue degenerates?", "a": "Collagen in the dermis (TOM p559)."}, {"q": "Why is it seen in adults?", "a": "Loss of tone in the connective tissue (TOM p559)."}, {"q": "In which direction does it pulsate?", "a": "Lateral (TOM p560)."}],
})


# ---------------------------------------------------------------- TOM Chapter 22 with DMR Chapter 30 (TMJ disorders)

def _pt22(d, cx, cy):
    """Shift a path written around 0,0 (absolute commands, space separated numbers) to cx, cy."""
    out, i = [], 0
    for tok in d.split():
        if tok[0].isalpha():
            out.append(tok)
            i = 0
        else:
            out.append(f"{float(tok) + (cx if i % 2 == 0 else cy):.1f}")
            i += 1
    return " ".join(out)


_CON22 = {
    "normal": "M 20 62 L 4 24 Q -10 8 -8 -8 Q -2 -22 10 -22 Q 26 -20 27 -4 Q 26 10 30 22 L 44 62 Z",
    "small": "M 22 62 L 14 26 Q 4 14 6 4 Q 10 -5 17 -4 Q 25 -2 24 8 Q 24 18 28 26 L 42 62 Z",
    "large": "M 18 62 L 0 26 Q -26 12 -24 -8 Q -16 -31 10 -31 Q 36 -30 37 -4 Q 36 14 32 26 L 46 62 Z",
    "flat": "M 20 62 L 4 24 Q -14 10 -18 -4 L -12 -12 L 24 -14 Q 32 -4 29 8 L 30 22 L 44 62 Z",
    "beak": "M 20 62 L 4 24 Q -10 16 -16 8 L -32 4 L -18 -7 L 22 -16 Q 30 -4 28 8 L 30 22 L 44 62 Z",
    "pencil": "M 20 62 L 6 24 L 4 8 L 11 -12 L 20 6 L 30 22 L 44 62 Z",
    "eroded": "M 20 62 L 4 24 L -8 12 L -4 4 L -9 -5 L 0 -8 L 3 -16 L 11 -10 L 17 -17 L 21 -6 L 28 -3 L 24 8 L 30 22 L 44 62 Z",
    "toad": "M 24 62 L 18 30 L 8 14 Q -10 14 -12 6 L -10 0 L 38 -4 Q 44 4 34 12 L 34 30 L 44 62 Z",
    "cup": "M 20 62 L 4 24 Q -4 12 4 4 Q -8 0 -8 -10 Q -2 -22 10 -22 Q 26 -20 27 -4 Q 26 10 30 22 L 44 62 Z",
}
_DISC22 = "M -26 8 Q -32 -4 -21 -9 Q -12 -14 -4 -27 Q 6 -37 19 -31 Q 23 -25 14 -24 Q 2 -24 -7 -13 Q -12 -2 -16 8 Q -21 13 -26 8 Z"


def _skull22(cx, cy):
    """Temporal bone from the side: eminence on the left, meatus on the right."""
    return (_path(_pt22("M -88 -60 L 88 -60 L 88 14 Q 70 26 48 10 Q 42 -40 9 -40 Q -18 -40 -28 -10 Q -36 14 -52 10 Q -68 2 -88 -6 Z", cx, cy), "#cbd5e1", 1.5, "#475569")
            + _oval(cx + 68, cy - 14, 9, 10, "#0b1329", "#cbd5e1", 1.2))


def _con22(cx, cy, kind="normal", dx=0, dy=0, fill="#94a3b8", bot=84):
    d = _CON22[kind].replace(" 62", f" {min(62, bot - dy)}")
    return _path(_pt22(d, cx + dx, cy + dy), "#e2e8f0", 1.8, fill)


# Disc under the summit of the eminence (mouth open) and disc slipped in front of the condyle.
_OPEN22 = "M -84 16 Q -88 8 -76 7 Q -54 15 -36 6 Q -26 0 -24 9 Q -32 20 -54 20 Q -72 23 -84 16 Z"
_SLIP22 = "M -34 24 Q -42 14 -31 8 Q -19 3 -15 -9 Q -9 -17 -5 -11 Q -7 3 -15 13 Q -22 26 -34 24 Z"


def _scl22(cx, cy, k, art, up=0):
    """Draw art(0, 0) at cx, cy with scale k."""
    return f'<g transform="translate({cx} {cy - up}) scale({k})">' + art(0, 0) + '</g>'


def _odisc22(cx, cy, d, col="#38bdf8"):
    return _path(_pt22(d, cx, cy), "#0c4a6e", 1, col)


def _disc22(cx, cy, dx=0, dy=0, col="#38bdf8"):
    return _path(_pt22(_DISC22, cx + dx, cy + dy), "#0c4a6e", 1, col)


def _tmj22(cx, cy, kind="normal", dx=0, dy=0, disc=(0, 0), over=""):
    """Sagittal TMJ, about 176 by 122 units."""
    r = _skull22(cx, cy) + (_con22(cx, cy, kind, dx, dy) if kind else "")
    return r + (_disc22(cx, cy, *disc) if disc is not None else "") + over


def _mand22(cx, cy, ch=54, cw=10, cor=48, notch=False, body=0, cond=True, over=""):
    """Side view of half a mandible with adjustable condyle and coronoid."""
    ante = "Q 34 26 14 46" if notch else "L 14 46"
    d = f"M {-84 + body} -2 L 30 -2 Q 38 -14 40 {-cor} Q 48 {-cor + 14} 54 -18 L 62 {-ch if cond else -20} L 74 {-ch if cond else -18} L 76 28 Q 70 46 48 46 {ante} L {-64 + body} 46 Q {-88 + body} 40 {-84 + body} -2 Z"
    r = _path(_pt22(d, cx, cy), "#cbd5e1", 1.5, "#475569")
    if cond:
        r += _oval(cx + 68, cy - ch, cw, round(cw * 0.75), "#94a3b8", "#e2e8f0", 1.5)
    return r + _teeth16(cx, cy - 4, [x for x in (-70, -52, -34, -16, 2, 20) if x > -80 + body], 0.7) + over


def _shift22(cx, cy, k, full=None, col="#fbbf24"):
    """Face with the chin pulled to side k (-1 left of the picture, 1 right)."""
    r = _face(cx, cy) + _line(cx, cy - 64, cx, cy + 66, "#e2e8f0", True) + (_arr(cx, cy + 50, cx + 26 * k, cy + 50, col, 3) if k else "")
    return r + (_glow(cx + 36 * full, cy + 22, 13, 20, "#ef4444", 0.55) if full else "")


def _svg_m22_anatomy():
    p = _open14(470, "TEMPOROMANDIBULAR JOINT IN SAGITTAL SECTION (TOM p590-591, DMR p716-717)")
    p.append(_panel(24, 50, 560, 360, "RIGHT SIDE OF THE PICTURE IS BEHIND"))
    q = lambda d: " ".join((t if t[0].isalpha() else str(float(t) * 2.3)) for t in d.split())
    p.append(_path(_pt22(q("M -88 -52 L 88 -52 L 88 14 Q 70 26 48 10 Q 42 -40 9 -40 Q -18 -40 -28 -10 Q -36 14 -52 10 Q -68 2 -88 -6 Z"), 300, 220), "#cbd5e1", 2, "#475569") + _oval(456, 188, 20, 22, "#0b1329", "#cbd5e1", 1.5))
    p.append(_path(_pt22(q("M 14 -30 Q 38 -34 46 2 Q 40 16 28 10 Q 28 -14 14 -24 Z"), 300, 220), "#be185d", 1, "#f9a8d4"))
    p.append(_path(_pt22(q("M 20 62 L 4 24 Q -10 8 -8 -8 Q -2 -22 10 -22 Q 26 -20 27 -4 Q 26 10 30 22 L 44 62 Z"), 300, 220), "#e2e8f0", 2, "#94a3b8") + _path(_pt22(q(_DISC22), 300, 220), "#0c4a6e", 1.5, "#38bdf8"))
    p.append(_path("M242 240 L120 262 M246 252 L128 286 M286 264 L140 318", "#f87171", 6))
    lab = [("glenoid fossa roof: thin", 322, 122, 322, 92), ("articular eminence", 186, 236, 120, 214), ("condyle", 330, 230, 330, 260), ("bilaminar zone", 392, 200, 520, 262), ("post-glenoid process", 416, 238, 510, 300), ("meatus", 476, 188, 540, 192)]
    for s, x1, y1, x2, y2 in lab:
        p.append(("" if s == "condyle" else _line(x1, y1, 514 if s == "meatus" else x2, 188 if s == "meatus" else y2 + (6 if y2 < y1 else -12), "#fde047")) + _t(x2, y2, s, "#0b1329" if s == "condyle" else _WHT, 10.5, weight="700"))
    p.append(_t(96, 336, "lateral pterygoid", _RED, 10.5) + _line(238, 236, 226, 346, "#38bdf8") + _t(226, 362, "disc: thin intermediate zone", "#38bdf8", 10.5))
    p.append(_panel(594, 50, 282, 360, "SAY THIS"))
    p.append(_wrap(735, 88, [("Ginglymodiarthrodial synovial joint", _YEL), "Fibrocartilage, rigid end point of closure, two joints work as one", ("Condyle: 15 to 20 mm long, 8 to 10 mm thick; medial pole more prominent", _GRN), "Eminence radius 5 to 15 mm", ("Disc: no vessels, no nerves; posterior border thickest", "#38bdf8"), "Upper cavity 1.2 mL: sliding. Lower cavity 0.8 mL: hinge", ("DMR: condylar axis 15 to 33 degrees; fossa mature by 4 years", _YEL)], 40, 11, 17, 10))
    p.append(_t(450, 440, "The roof is not stress bearing: load passes through the thin center of the disc to the eminence", _GRN, 11) + '</svg>')
    return "".join(p)


def _svg_m22_ligaments():
    def lat(x, y):
        return _skull22(x, y) + _con22(x, y) + _path(_pt22("M -56 8 L 20 26 L 34 40 L -46 18 Z", x, y), "#92400e", 1, "#fbbf24") + _path(_pt22("M -52 4 L 16 -10 L 20 0 L -50 12 Z", x, y), "#065f46", 1, "#34d399")

    def front(x, y):
        return (_path(_pt22("M -70 -56 L 70 -56 L 70 -20 Q 0 -44 -70 -20 Z", x, y), "#cbd5e1", 1.5, "#475569") + _path(_pt22("M -12 62 L -14 26 Q -48 14 -46 0 Q -30 -14 0 -14 Q 30 -14 46 0 Q 48 14 14 26 L 12 62 Z", x, y), "#e2e8f0", 1.8, "#94a3b8")
                + _path(_pt22("M -48 -14 Q 0 -34 48 -14 Q 0 -18 -48 -14 Z", x, y), "#38bdf8", 5, "#38bdf8") + _path(_pt22("M -52 -14 L -50 6 M 52 -14 L 50 6", x, y), "#fbbf24", 5))

    def cap(x, y):
        return _skull22(x, y) + _con22(x, y) + _path(_pt22("M -48 10 Q -30 22 4 30 L 32 28 Q 48 20 46 8 Q 40 -40 9 -40 Q -18 -40 -28 -10 Z", x, y), "#c4b5fd", 2.5, "rgba(196,181,253,0.35)")

    def acc(x, y):
        return _mand22(x - 4, y + 10, over=_path(_pt22("M 40 -62 L 46 -4", x - 4, y + 10), "#34d399", 4) + _path(_pt22("M 92 -44 L 78 26", x - 4, y + 10), "#fbbf24", 4) + _oval(x + 42, y + 6, 4, 4, "#0b1329", "#fde047", 1.5))
    return _m12("LIGAMENTS OF THE TMJ (TOM p592)",
                [("TEMPOROMANDIBULAR", lat, [("Yellow outer oblique: limits opening", _YEL), ("Green inner: to lateral pole", _GRN)]), ("COLLATERAL (FRONT)", front, [("Disc to both poles", _YEL), "Disc cannot leave the condyle"]),
                 ("CAPSULAR", cap, [("Retains synovial fluid", "#c4b5fd"), "Proprioception"]), ("ACCESSORY", acc, [("Green sphenomandibular to lingula", _GRN), ("Yellow stylomandibular: limits protrusion", _YEL)])],
                [("Open: lateral pterygoid", "#ef4444"), ("Close: masseter, temporalis, medial pterygoid", "#38bdf8"), ("Retrude: posterior temporalis", "#10b981")],
                [("Synovial fluid: 1.2 mL above, 0.8 mL below. Lubricates, feeds, bathes and cleans. Gelation: viscid when movement stops", _WHT), ("Nerves: auriculotemporal, masseteric, posterior deep temporal (TOM p593)", _YEL)])


def _svg_m22_classification():
    p = _open14(500, "TMJ DISORDERS: INSIDE OR OUTSIDE THE CAPSULE (TOM p594, DMR p725)")
    p.append(_box(350, 48, 200, 30, "TMJ DISORDERS", "#fbbf24", 12) + _arr(400, 80, 260, 104) + _arr(500, 80, 720, 104))
    p.append(_panel(24, 106, 560, 300, "INTRACAPSULAR") + _panel(596, 106, 280, 300, "EXTRACAPSULAR"))
    for i, (h, t, c) in enumerate([("DEGENERATIVE", "Osteoarthritis", "#f59e0b"), ("INFLAMMATORY", "Rheumatoid, psoriatic", "#ef4444"), ("INFECTION", "Gonorrhea, spread, TB, syphilis", "#ef4444"), ("DEVELOPMENTAL", "Hyperplasia, hypoplasia, agenesis", "#38bdf8"), ("TRAUMATIC", "Fracture, ankylosis, dislocation, disc", "#a78bfa"), ("METABOLIC", "Gout; pseudogout (DMR)", "#10b981"), ("NEOPLASIA", "Benign, malignant", "#fb7185"), ("DRUG", "Steroid; DMR adds neuropathic", "#94a3b8")]):
        r, k = divmod(i, 2)
        x, y = 38 + k * 272, 144 + r * 64
        p.append(f'<rect x="{x}" y="{y}" width="260" height="54" rx="7" fill="{_PANEL}" stroke="{c}" stroke-width="1.5"/>' + _t(x + 130, y + 21, h, c, 11.5, weight="700") + _t(x + 130, y + 40, t, _WHT, 10.5))
    p.append(_wrap(736, 160, [("Psychophysiologic: MPDS", _YEL), "Iatrogenic, traumatic", "Referred from teeth", "Infection, otologic", "Neoplastic", ("DMR adds Costen's syndrome, myositis, myositis ossificans", _GRN)], 36, 11, 17, 12))
    p.append(_t(450, 434, "Weldon Bell: muscle, derangement, trauma, degenerative, inflammatory, hypomobility, growth", _YEL, 11) + _t(450, 456, "McNeill (DMR p726): cranial bones, TMJ disorders, masticatory muscle disorders", _WHT, 11) + _t(450, 478, "Clark (DMR p727): muscle and facial, TMJ, mobility, growth", _WHT, 11) + '</svg>')
    return "".join(p)


def _svg_m22_criteria():
    def ax(x, y):
        return _line(x, y - 56, x, y + 58, "#64748b", True) + _oval(x, y - 56, 4, 4, _GRN) + _t(x + 34, y - 52, "closed", "#94a3b8", 9.5)
    return _m12("PATH OF THE LOWER INCISORS ON OPENING (DMR p730-731)",
                [("NORMAL", lambda x, y: ax(x, y) + _arr(x, y - 52, x, y + 54, _GRN, 3), ["Straight, full opening"]),
                 ("WITH REDUCTION", lambda x, y: ax(x, y) + _path(f"M{x} {y - 52} Q{x - 46} {y - 14} {x - 4} {y + 14}", _YEL, 3) + _arr(x - 4, y + 14, x, y + 54, _YEL, 3) + _t(x - 44, y - 30, "click", _YEL, 10.5), [("Noise at variable positions", _YEL), "No restriction"]),
                 ("WITHOUT REDUCTION", lambda x, y: ax(x, y) + _arr(x, y - 52, x - 38, y + 4, _RED, 3) + _line(x - 62, y + 10, x + 30, y + 10, "#ef4444") + _t(x - 10, y + 26, "stops: closed lock", _RED, 10.5), [("Straight line to the affected side", _RED), "Opening markedly limited"]),
                 ("MUSCLE", lambda x, y: ax(x, y) + _arr(x, y - 52, x, y - 10, "#a78bfa", 3) + _t(x, y + 16, "pain stops it", "#c4b5fd", 10.5), [("Splinting: pain on use, not at rest", "#c4b5fd"), "Contracture: firm, unyielding"])],
                [("Osteoarthrosis: no inflammation", "#f59e0b"), ("Osteoarthritis: plus synovitis", "#ef4444"), ("Synovitis: pain at rest, T2 fluid", "#38bdf8")],
                [("Deviation in form: noise at the same position on opening and closing", _WHT), ("Myofascial pain: trigger points; eased by local anesthetic or spray and stretch", _YEL)])


def _svg_m22_imaging():
    def clock(x, y, a):
        import math as _m
        r = "".join(_oval(round(x + 50 * _m.sin(_m.radians(t))), round(y + 14 - 50 * _m.cos(_m.radians(t))), 1.8, 1.8, "#94a3b8", "none", 0) for t in range(-90, 91, 30))
        return r + _con22(x - 10, y + 22, bot=42) + _path(f"M{x} {y + 14} L{x + 48 * _m.sin(_m.radians(a)):.0f} {y + 14 - 48 * _m.cos(_m.radians(a)):.0f}", _YEL if a else _GRN, 3) + _t(x, y - 46, "12", _WHT, 10) + _t(x - 52, y - 8, "10", _WHT, 10)
    return _m12("IMAGING THE TMJ (DMR p720-723, p756)",
                [("NORMAL FILM", lambda x, y: _tmj22(x, y, disc=None) + _line(x + 28, y, x + 46, y + 2, "#fde047") + _t(x + 60, y + 42, "widest", _YEL, 10), ["Widest gap: condyle to tympanic plate"]),
                 ("MRI NORMAL", lambda x, y: clock(x, y, 0), [("Posterior band at 12 o'clock", _GRN), "Mouth closed"]), ("PARTIAL DISPLACEMENT", lambda x, y: clock(x, y, -60), [("Posterior band at 10 o'clock", _YEL), "In front of its normal place"]),
                 ("ARTHROGRAM", lambda x, y: _skull22(x, y) + _con22(x, y) + _path(_pt22("M -14 18 Q -16 -2 -4 -18 Q 10 -30 24 -18", x, y), "#f8fafc", 5) + _disc22(x, y, -1, -5), [("Contrast in the lower space", _WHT), "Leak to the upper space: perforation"])],
                [("CT: bone", "#94a3b8"), ("MRI: disc, fluid, marrow", "#38bdf8"), ("Arthrogram: perforation", "#fbbf24"), ("Isotope: growth", "#a78bfa")],
                [("Condyle low: fluid or blood. High: soft tissue lost. Back: disc displaced. Forward: juvenile arthritis", _YEL), ("T2 marrow: bright is edema, dark is sclerosis or fibrosis", _WHT)])


def _svg_m22_hypoplasia():
    return _m12("HYPOPLASIA AND AGENESIS OF THE CONDYLE (TOM p593-596, DMR p726-731)",
                [("NORMAL", lambda x, y: _mand22(x, y + 8), ["Condyle and coronoid in balance"]),
                 ("HYPOPLASIA", lambda x, y: _mand22(x, y + 8, ch=30, cw=6, cor=52, notch=True, body=16) + _arr(x + 24, y + 66, x + 24, y + 46, _YEL), [("Short condyle, slender neck", _YEL), ("Antegonial notch, large coronoid", _WHT)]),
                 ("AGENESIS", lambda x, y: _mand22(x, y + 8, cor=46, notch=True, body=20, cond=False) + f'<ellipse cx="{x + 68}" cy="{y - 34}" rx="13" ry="11" fill="none" stroke="#ef4444" stroke-width="2" stroke-dasharray="4,3"/>', [("Condyle absent", _RED), "Goldenhar, Hallermann-Streiff"]),
                 ("FACE", lambda x, y: _shift22(x, y, -1, -1), [("Chin to the affected side", _YEL), "Normal side long and flat"])],
                [("Commonest cause: trauma", "#ef4444"), ("Bilateral: micrognathia, class II", "#f59e0b"), ("Costochondral graft", "#10b981")],
                [("Agenesis: ear defects, small ramus, macrostomia (TOM) or microstomia (DMR); osteoplasty if severe", _WHT), ("Mimic in a child: juvenile rheumatoid arthritis (DMR p729)", _YEL)])


def _svg_m22_hyperplasia():
    return _m12("HYPERPLASIA OF THE CONDYLE (TOM p596-597, DMR p723-726)",
                [("NORMAL", lambda x, y: _mand22(x, y + 8), ["Ramus of normal height"]),
                 ("HYPERPLASIA", lambda x, y: _mand22(x, y + 14, ch=66, cw=17, cor=42), [("Large condyle, long neck", _YEL), "Tall, thick ramus; inverted L"]),
                 ("UNILATERAL", lambda x, y: _shift22(x, y, 1, -1), [("Chin to the unaffected side", _YEL), "Cross bite, open bite"]),
                 ("BILATERAL", lambda x, y: _prof(x + 8, y) + _path(f"M{x - 36} {y + 38} Q{x - 66} {y + 38} {x - 60} {y + 54} Q{x - 40} {y + 62} {x - 14} {y + 50} Z", "#cbd5e1", 1.5, "#5b6b86") + _arr(x - 40, y + 70, x - 66, y + 70), [("Anterior cross bite", _YEL), "Obtuse angle, relative microdontia"])],
                [("15 to 19 years", "#38bdf8"), ("99mTc scan: is it active?", "#a78bfa"), ("Condylectomy", "#10b981")],
                [("Normal cortex and trabeculae separate hyperplasia from a tumor (DMR p726)", _GRN), ("Osteochondroma: irregular, and grows after skeletal growth stops", _YEL)])


def _svg_m22_bifid():
    bif = "M -12 62 L -14 30 Q -48 20 -44 -4 Q -34 -24 -12 -18 Q -2 -14 0 6 Q 2 -14 12 -18 Q 34 -24 44 -4 Q 48 20 14 30 L 12 62 Z"
    nor = "M -12 62 L -14 28 Q -48 16 -46 0 Q -30 -16 0 -16 Q 30 -16 46 0 Q 48 16 14 28 L 12 62 Z"
    zyg = lambda x, y: _path(_pt22("M -30 -34 L 88 -34 L 88 -22 L -30 -20 Z", x, y), "#fde047", 1.2, "rgba(253,224,71,0.35)")
    return _m12("BIFID CONDYLE AND CORONOID HYPERPLASIA (TOM p597-598, DMR p731-734)",
                [("NORMAL, FRONT", lambda x, y: _path(_pt22(nor, x, y), "#e2e8f0", 2, "#94a3b8"), ["One smooth head"]),
                 ("BIFID, FRONT", lambda x, y: _path(_pt22(bif, x, y), "#e2e8f0", 2, "#94a3b8") + _arr(x, y - 46, x, y - 8), [("Anteroposterior groove, heart shape", _YEL), "Females 3:2, usually no treatment"]),
                 ("NORMAL CORONOID", lambda x, y: _mand22(x, y + 14, cor=36, ch=44) + zyg(x, y), ["Tip stays under the arch"]),
                 ("LONG CORONOID", lambda x, y: _mand22(x, y + 14, cor=72, ch=44) + zyg(x, y) + _oval(x + 41, y - 28, 9, 11, "none", "#ef4444", 2.5), [("Hits the zygoma: opening blocked", _RED), "Males 5:1, second decade"])],
                [("Bifid: old fracture or fibrous septa", "#38bdf8"), ("Coronoid 1 cm above the lower rim of the arch", "#f59e0b"), ("Coronoidectomy", "#10b981")],
                [("CT with the mouth wide open shows the coronoid block (DMR p733)", _WHT), ("Painless loss of opening: always include the coronoid in the image", _YEL)])


def _svg_m22_juvenile():
    return _m12("REMODELING AND JUVENILE ARTHROSIS (DMR p732-735)",
                [("NORMAL", lambda x, y: _tmj22(x, y, disc=None), ["Convex head, even space"]),
                 ("REMODELING", lambda x, y: _tmj22(x, y, "flat", disc=None) + _path(_pt22("M -13 -9 L 25 -11", x, y), "#f8fafc", 6), [("Flat, thick cortex, dense bone", _GRN), "Space kept; an adaptation"]),
                 ("DEGENERATIVE", lambda x, y: _tmj22(x, y, "beak", dy=-12, disc=None), [("Erosion, osteophyte, narrow space", _RED), "Adaptation has failed"]),
                 ("JUVENILE ARTHROSIS", lambda x, y: _tmj22(x, y, "toad", dx=2, disc=None), [("Toad stool, short neck", _YEL), "Tilted backwards; was once normal"])],
                [("Boering's arthrosis: young females", "#a78bfa"), ("Deep antegonial notch", "#f59e0b"), ("Remodeling: treat only symptoms", "#10b981")],
                [("Remodeling begins on the anterosuperior condyle and posterior slope of the eminence, lateral side first", _WHT)])


def _svg_m22_oa():
    p = _open14(480, "OSTEOARTHRITIS: SIGNS ON THE CONDYLE (TOM p598-600, DMR p735-738)")
    p.append(_panel(24, 50, 560, 340, "LABEL THIS"))
    q = lambda d, k=2.2: " ".join((t if t[0].isalpha() else str(float(t) * k)) for t in d.split())
    p.append(_path(_pt22(q("M -88 -52 L 88 -52 L 88 14 Q 70 26 48 10 Q 42 -40 9 -40 Q -18 -40 -30 -14 L -52 -6 Q -68 -4 -88 -8 Z"), 300, 218), "#cbd5e1", 2, "#475569"))
    p.append(_path(_pt22(q("M 20 66 L 4 24 Q -10 16 -18 6 L -38 0 L -20 -14 L 24 -24 Q 32 -10 28 4 L 30 22 L 44 66 Z"), 300, 218), "#e2e8f0", 2, "#94a3b8") + _path(_pt22(q("M -16 -13 L 23 -22"), 300, 218), "#f8fafc", 10))
    p.append(_oval(318, 200, 13, 10, "#0b1329", "#f8fafc", 2.5) + _oval(346, 214, 8, 7, "#0b1329", "#f8fafc", 2) + _oval(226, 246, 7, 5, "#fde047", "#713f12", 1) + _oval(206, 262, 5, 4, "#fde047", "#713f12", 1))
    for s, x1, y1, x2, y2, c in [("eburnation", 330, 172, 470, 116, "#f8fafc"), ("Ely's cyst", 330, 202, 500, 250, _YEL), ("beak (osteophyte)", 222, 214, 98, 210, _YEL), ("joint mice", 214, 256, 104, 300, "#fde047"), ("narrow space", 286, 152, 200, 84, _RED), ("flat eminence", 200, 202, 90, 160, _WHT)]:
        p.append(_line(x1, y1, 156 if s.startswith("beak") else x2, y1 if s.startswith("beak") else y2 + (13 if y2 < y1 else -4), "#fde047") + _t(x2, y2 + 8, s, c, 11, weight="700"))
    p.append(_panel(594, 50, 282, 340, "THE STORY"))
    p.append(_wrap(735, 88, [("Overload, or an old dry joint", _YEL), "Females 6 to 1; pain worse in the evening; crepitus", ("First erosion about 6 months after pain starts", _RED), "Severe for nine months, burns out in 1 to 3 years", ("Remove the cause, splint, NSAID, heat, exercise", _GRN), "Lavage; low dose doxycycline; glucosamine", ("DMR: more erosion if acute, more new bone if chronic", "#38bdf8")], 40, 11, 17, 10))
    p.append(_t(450, 418, "Secondary causes: Perthes, Wilson's, alkaptonuria, fracture, acromegaly, gout, hemophilia, sickle cell", _WHT, 11) + _t(450, 442, "Ely's cyst is not a true cyst: fibrous and granulation tissue with osteoid (DMR p738)", _YEL, 11) + '</svg>')
    return "".join(p)


def _svg_m22_ra():
    pan = lambda x, y, op: _path(_pt22("M -20 4 Q -26 -16 -2 -26 Q 22 -34 34 -8 Q 26 -18 10 -20 Q -8 -18 -12 2 Z", x, y), "#7f1d1d", 1, "#ef4444")
    return _m12("RHEUMATOID ARTHRITIS: FOUR RADIOLOGICAL STAGES (TOM p600-602, DMR p739-741)",
                [("I", lambda x, y: _skull22(x, y) + _con22(x, y, fill="#64748b") + _glow(x + 10, y - 26, 26, 8, "#ef4444", 0.5), [("Periarticular osteoporosis", _YEL), "Synovium inflamed, fluid"]),
                 ("II", lambda x, y: _tmj22(x, y, disc=None) + pan(x, y, 1), [("Loss of articular cartilage", _YEL), ("Pannus covers the surface", _RED)]),
                 ("III", lambda x, y: _tmj22(x, y, "pencil", disc=None), [("Erosion", _YEL), "Sharpened pencil, mouth piece of flute"]),
                 ("IV", lambda x, y: _tmj22(x, y, "eroded", dx=-10, dy=-16, disc=None), [("Subluxation and ankylosis", _YEL), "Condyle up and forward: open bite"])],
                [("Women 20 to 50 years", "#a78bfa"), ("Rose Waaler positive 70 percent", "#38bdf8"), ("TMJ in 50 percent (DMR)", "#f59e0b")],
                [("Small joint dose: methylprednisolone 4 to 10 mg, triamcinolone 2 to 6 mg (TOM p602)", _WHT), ("Juvenile type: under 16 years (DMR), peak 1 to 3 years (TOM); micrognathia, bird face", _YEL)])


def _svg_m22_psoriatic():
    def plaque(x, y):
        return (f'<rect x="{x - 84}" y="{y - 56}" width="168" height="112" rx="12" fill="{_SKN}"/>' + _path(_pt22("M -56 0 Q -60 -34 -20 -36 Q 10 -46 40 -30 Q 66 -10 54 18 Q 30 42 -6 34 Q -48 36 -56 0 Z", x, y), "#7f1d1d", 1.5, "#b91c1c")
                + "".join(_path(_pt22(f"M {a} {b} L {a + 14} {b - 5} L {a + 24} {b + 2} L {a + 9} {b + 7} Z", x, y), "#94a3b8", 0.8, "#f1f5f9") for a, b in ((-46, -8), (-22, -22), (6, -28), (-30, 12), (-2, -4))) + _dots([(x + 32, y + 2), (x + 40, y + 12), (x + 26, y + 16), (x + 12, y + 20), (x + 42, y - 6)], 2.6, "#fecaca"))

    def spine(x, y):
        return _oval(x - 34, y - 38, 12, 13, "#5b6b86", "#cbd5e1", 1.5) + _path(f"M{x - 26} {y - 27} Q{x + 26} {y - 26} {x + 10} {y + 22} L{x + 8} {y + 60}", "#cbd5e1", 7) + _path(f"M{x - 4} {y - 18} L{x - 34} {y + 12}", "#cbd5e1", 4) + _path(f"M{x - 24} {y - 27} Q{x + 26} {y - 26} {x + 10} {y + 20}", "#ef4444", 2.5)
    return _m12("PSORIATIC ARTHRITIS AND ANKYLOSING SPONDYLITIS (TOM p602-604, DMR p741-743)",
                [("PSORIASIS", plaque, [("Silver scale; bleeding points: Auspitz", _YEL), "Trunk, arms, face, scalp"]), ("PSORIATIC TMJ", lambda x, y: _tmj22(x, y, "eroded", dy=-8, disc=None), [("Irregular surface, less space", _WHT), "Usually one side; dense sclerosis (DMR)"]),
                 ("SPONDYLITIS", spine, [("Stooped, stiff after sleep", _YEL), "Young men; spine fuses"]), ("SPONDYLITIC TMJ", lambda x, y: _tmj22(x, y, "beak", disc=None), [("Flat surface, osteophytes", _WHT), "Some erosion"])],
                [("Arthritis in 7 percent of psoriasis", "#ef4444"), ("Both are seronegative (DMR)", "#a78bfa"), ("NSAID, heat, exercise", "#10b981")],
                [("Psoriatic: salicylate and screw wedge appliance. Spondylitis: NSAID, sulfasalazine (DMR p743)", _WHT)])


def _svg_m22_septic():
    def route(x, y):
        r = _tmj22(x, y, disc=None)
        for a, b, s, tx, ty, c in ((64, -4, "ear", 66, -34, _WHT), (76, 22, "mastoid", 66, 40, _WHT), (0, 58, "parotid", -12, 72, _WHT), (-52, 40, "molar", -60, 54, _WHT)):
            r += _arr(x + a, y + b, x + 10 + (18 if a > 20 else -8), y + (0 if b < 40 else 16), _RED, 2)
            r += _t(x + tx, y + ty, s, c, 10, weight="700")
        return r
    return _m12("INFECTIVE (SEPTIC) ARTHRITIS (TOM p603-604, DMR p742)",
                [("ROUTES", route, ["Direct spread, trauma or blood"]), ("ACUTE", lambda x, y: _skull22(x, y) + _path(_pt22("M -24 6 Q -22 -34 10 -36 Q 40 -34 42 4 Q 30 20 -4 18 Z", x, y), "none", 0, "#fde68a") + _con22(x, y, dy=10), [("Space wide and hazy with pus", _YEL), "Erosion in front and above"]),
                 ("CHRONIC", lambda x, y: _tmj22(x, y, "cup", dy=-6, disc=None) + _path(_pt22("M 4 -2 Q -2 6 6 14", x, y), "#f8fafc", 4), [("Cup-shaped anterior defect", _YEL), "Condensing osteitis around it"]), ("PATIENT", lambda x, y: _prof(x, y) + _glow(x + 4, y + 2, 14, 16) + _dots([(x + 14, y + 40), (x + 22, y + 48), (x + 8, y + 50)], 5, "#fbbf24"), [("Hot swelling, tender nodes", _YEL), "Teeth cannot meet"])],
                [("Unilateral", "#38bdf8"), ("Bone change after 7 to 10 days (DMR)", "#f59e0b"), ("Then osseous ankylosis", "#ef4444")],
                [("Rest, liquid diet, antibiotics; incision and drainage if there is pus", _GRN), ("Children, no sex predilection (TOM); no age predilection (DMR)", _WHT)])


def _svg_m22_fracture():
    p = _open14(490, "CONDYLAR FRACTURE: LINES, PULL AND FORCE (TOM p604-607)")
    p.append(_panel(24, 50, 276, 320, "LEVELS"))
    p.append(_path("M60 250 H190 Q206 226 210 160 Q222 178 234 206 L250 146 Q236 112 262 100 Q288 104 284 134 L276 160 L280 310 Q266 330 230 330 H60 Z", "#cbd5e1", 1.8, "#475569"))
    p.append(_path("M242 122 L288 126", _RED, 3.5) + _path("M236 204 L282 226", _YEL, 3.5) + _path("M230 214 L284 268", _GRN, 3.5))
    p.append(_t(130, 118, "intracapsular", _RED, 11, weight="700") + _t(116, 186, "high condylar", _YEL, 11, weight="700") + _t(110, 218, "subcondylar", _GRN, 11, weight="700") + _t(160, 352, "schematic levels", "#94a3b8", 10))
    p.append(_line(172, 114, 240, 121) + _line(160, 184, 234, 203) + _line(150, 216, 228, 214))
    p.append(_panel(310, 50, 270, 320, "LATERAL PTERYGOID PULL (FRONT)"))
    p.append(_path("M480 330 L484 214 L520 214 L530 330 Z", "#cbd5e1", 1.8, "#475569") + _path("M486 206 L436 158 Q420 130 446 118 Q472 116 480 142 L514 200 Z", "#e2e8f0", 1.8, "#94a3b8") + _path("M482 130 Q500 96 540 104 Q556 122 530 140 L520 206", "#64748b", 1.8, "none", "5,4"))
    p.append(_arr(438, 134, 356, 160, _RED, 4) + _t(368, 184, "medially", _RED, 11) + _t(368, 200, "and forwards", _RED, 11) + _t(400, 262, "head tilts", _YEL, 11) + _t(400, 278, "about 45 degrees", _YEL, 11) + _t(536, 92, "normal", "#94a3b8", 10))
    p.append(_panel(590, 50, 286, 320, "WHERE THE BLOW LANDS"))
    for cy, h, a in ((140, "CENTER: BOTH CONDYLES", 0), (290, "SIDE: OPPOSITE CONDYLE", 1)):
        p.append(_path(f"M660 {cy - 40} L672 {cy + 6} Q690 {cy + 44} 733 {cy + 48} Q776 {cy + 44} 794 {cy + 6} L806 {cy - 40}", "#94a3b8", 9) + _t(733, cy - 50, h, _YEL, 11, weight="700"))
        p.append((_arr(733, cy + 82, 733, cy + 54, _RED, 4) + _path(f"M650 {cy - 26} L676 {cy - 20} M790 {cy - 20} L816 {cy - 26}", _RED, 3.5)) if not a else (_arr(836, cy + 40, 794, cy + 24, _RED, 4) + _path(f"M650 {cy - 26} L676 {cy - 20}", _RED, 3.5)))
    _strip(p, 384, [("Crack: observe", "#10b981"), ("Slight shift: 4 weeks", "#38bdf8"), ("One dislocated: 10 days", "#f59e0b"), ("Both: arch bar, 4 weeks", "#ef4444")])
    p.append(_t(450, 446, "One side: chin to the injured side, ipsilateral molars gag. Both dislocated: anterior open bite", _YEL, 11) + _t(450, 468, "Newborn, forceps: partly opened scissors on the panoramic film (DMR p747)", _WHT, 11) + '</svg>')
    return "".join(p)


def _svg_m22_ankylosis():
    fuse = lambda x, y: _mand22(x, y + 10, ch=52, cw=8, cor=60, notch=True, body=14) + _path(_pt22("M 40 -62 L 92 -62 L 90 -36 Q 70 -26 52 -36 Z", x, y + 6), "#f8fafc", 1.5, "#cbd5e1")
    return _m12("ANKYLOSIS OF THE TMJ (TOM p607-610, DMR p747-751)",
                [("FIBROUS", lambda x, y: _tmj22(x, y, "eroded", dy=-13, disc=None) + _path(_pt22("M -14 -20 L -4 -30 M 4 -34 L 8 -26 M 18 -34 L 20 -26 M 32 -16 L 40 -18", x, y), "#fbbf24", 2.5), [("Jigsaw surfaces, thin space", _YEL), "Forced opening hurts"]),
                 ("BONY", fuse, [("Sclerotic bone fills the space", _RED), "Notch, long coronoid; no pain"]), ("GAP ARTHROPLASTY", lambda x, y: _mand22(x, y + 10, cw=8) + _path(_pt22("M 50 -22 L 80 -2 M 48 -12 L 80 10", x, y + 10), _GRN, 3), [("Two parallel cuts, 45 degrees", _GRN), "Sigmoid notch to posterior border"]),
                 ("FACES", lambda x, y: _shift22(x, y, -1, -1), [("Unilateral: full side is the sick side", _YEL), "Bilateral: bird face, class II"])],
                [("Usually 1 to 10 years", "#38bdf8"), ("Trauma, infection; RA if bilateral", "#ef4444"), ("Coronal CT is best (DMR)", "#a78bfa")],
                [("False ankylosis: muscle fibrosis, hysteria, coronoid, scars, neurogenic. True: fibrous or bony adhesion in the joint", _WHT), ("Brisement force, condylectomy, gap arthroplasty (TOM p610)", _GRN)])


def _svg_m22_dislocation():
    return _m12("DISLOCATION OF THE TMJ (TOM p611, DMR p745-746)",
                [("ANTERIOR", lambda x, y: _scl22(x + 6, y, 0.8, lambda a, b: _tmj22(a, b, dx=-84, dy=20, disc=None), 10), [("Locked in front of the eminence", _YEL), "Open bite, drooling"]),
                 ("CENTRAL", lambda x, y: _tmj22(x, y, dy=-32, disc=None) + _path(_pt22("M -10 -44 L -2 -54 M 28 -44 L 22 -56", x, y), _RED, 3), [("Through the roof of the fossa", _RED), "Brain signs, facial palsy, deafness"]),
                 ("POSTERIOR", lambda x, y: _tmj22(x, y, dx=36, dy=4, disc=None), [("Into the tympanic plate", _RED), "Elderly; front of fossa empty"]),
                 ("REDUCTION", lambda x, y: _mand22(x, y + 6, cw=9) + _arr(x - 6, y - 48, x - 6, y - 14, _YEL, 4) + _arr(x - 72, y + 76, x - 72, y + 54, _GRN, 4) + _arr(x + 4, y + 66, x + 50, y + 66, "#38bdf8", 4), [("Down on molars, lift the chin", _YEL), "Then back and up"])],
                [("Chin to the normal side", "#f59e0b"), ("LA in one joint: about 1 minute", "#38bdf8"), ("GA: rest 10 to 14 days", "#10b981")],
                [("Causes: yawning, mouth gag, epilepsy, phenothiazine, big bite", _WHT), ("Fracture: chin to the injured side. Dislocation: chin to the normal side", _YEL)])


def _svg_m22_subluxation():
    return _m12("SUBLUXATION: GOES OUT AND RETURNS BY ITSELF (TOM p612, DMR p746)",
                [("REST", lambda x, y: _tmj22(x, y), ["Condyle in the fossa"]), ("NORMAL OPEN", lambda x, y: _scl22(x, y, 0.8, lambda a, b: _tmj22(a, b, dx=-60, dy=42, disc=None, over=_odisc22(a, b, _OPEN22)), 12), ["At the summit of the eminence"]),
                 ("SUBLUXED", lambda x, y: _scl22(x + 6, y, 0.8, lambda a, b: _tmj22(a, b, dx=-84, dy=26, disc=None) + _path(_pt22("M -52 44 Q -14 52 6 0", a, b), _GRN, 3) + _arr(2, 8, 8, -8, _GRN), 12), [("Too far forward, then jumps back", _YEL), "Crack, click, brief lock"]),
                 ("TREATMENT", lambda x, y: _tmj22(x, y, disc=None) + _path(_pt22("M -48 10 Q -30 22 4 30 L 32 28 Q 48 20 46 8", x, y), "#c4b5fd", 5) + _arr(x - 60, y + 58, x - 18, y + 26, _GRN, 3), [("Sclerosant shrinks the capsule", _GRN), "Or tighten it by surgery"])],
                [("5 percent sodium psylliate", "#a78bfa"), ("Repeat every 2 to 3 weeks", "#38bdf8"), ("More than 5 mm past the eminence (DMR)", "#f59e0b")],
                [("Pain in the last few millimeters of opening; weak joint on yawning", _WHT), ("Surgery: overlap and suture the capsule, 7 days fixation; shorten the temporalis tendon", _GRN)])


def _svg_m22_disc():
    p = _open14(500, "INTERNAL DERANGEMENT: WATCH THE DISC (TOM p612-615, DMR p751-757)")
    p.append(_t(48, 150, "closed", _YEL, 11, weight="700") + _t(48, 320, "open", _YEL, 11, weight="700"))
    nd = _DISC22
    cols = [("NORMAL", [(0, 0, nd), (-60, 42, _OPEN22)], "Disc stays between the bones", _GRN), ("WITH REDUCTION", [(2, -6, _SLIP22), (-60, 42, _OPEN22)], "Click: the condyle jumps under the disc", _YEL), ("WITHOUT REDUCTION", [(2, -6, _SLIP22), (-10, 6, _SLIP22)], "Closed lock: the disc blocks the way", _RED)]
    for i, (h, rows, cap, c) in enumerate(cols):
        x = 192 + i * 266
        p.append(_panel(x - 104, 50, 256, 350, h))
        for r, (dx, dy, dd) in enumerate(rows):
            off = -10 if (r and dd == _SLIP22) else 0
            p.append(_scl22(x + 24, 140 + r * 156, 0.92, lambda a, b: _tmj22(a, b, dx=dx, dy=dy, disc=None, over=_odisc22(a + off, b - off * 0.7, dd))))
        p.append(_t(x + 24, 390, cap, c, 10.5, weight="700"))
    _strip(p, 412, [("Click", "#10b981"), ("Reciprocal click", "#f59e0b"), ("Closed lock", "#ef4444"), ("Perforation: grinding", "#a78bfa")])
    p.append(_t(450, 474, "MRI: posterior band in front of the condyle. Posterior displacement: teeth cannot meet, opening is free. Adhesion: one click on waking", _WHT, 10.5) + '</svg>')
    return "".join(p)


def _svg_m22_gout():
    ear = lambda x, y: _path(_pt22("M -10 54 Q -40 20 -34 -20 Q -20 -58 14 -54 Q 44 -44 36 -8 Q 30 14 12 24 Q 10 50 -10 54 Z", x, y), "#7c5a45", 2, _SKN) + _path(_pt22("M -18 -14 Q -8 -38 14 -34 Q 26 -22 18 -4 Q 4 10 -4 24", x, y), "#7c5a45", 2.5) + _oval(x + 24, y - 38, 9, 7, "#f8fafc", "#cbd5e1", 1.2) + _oval(x + 34, y - 22, 6, 5, "#f8fafc", "#cbd5e1", 1.2)
    needles = "".join
    return _m12("GOUT AND STEROID DAMAGE (TOM p615-618, DMR p744)",
                [("TOPHUS", ear, [("Chalky nodules in ear cartilage", _YEL), "Also nose and eyelids"]), ("PUNCHED OUT", lambda x, y: _tmj22(x, y, disc=None) + _oval(x - 1, y - 6, 8, 7, "#0b1329", "#f8fafc", 1.5) + _oval(x + 18, y + 4, 6, 5, "#0b1329", "#f8fafc", 1.5) + _dots([(x - 14, y - 22), (x + 6, y - 32), (x + 26, y - 28)], 3), [("Punched out holes in the condyle", _YEL), "Calcium specks in the space"]),
                 ("URATE CRYSTALS", lambda x, y: needles(_path(f"M{x + a - 14} {y + b + 9} L{x + a + 14} {y + b - 9}", "#fde68a", 3) for a, b in ((-40, -26), (-8, -38), (30, -20), (-30, 10), (8, -2), (44, 18), (-6, 34))), [("Monosodium urate", _YEL), "Foreign body giant cell reaction"]),
                 ("STEROID", lambda x, y: _tmj22(x, y, disc=None) + _glow(x + 10, y - 2, 11, 9, "#a78bfa", 0.9), [("Begins inside condylar cartilage", "#c4b5fd"), "DNA, RNA and protein fall"])],
                [("Night pain, skin peels", "#ef4444"), ("Colchicine 0.5 mg every 2 hours", "#38bdf8"), ("Maximum 6 mg in 24 hours", "#f59e0b")],
                [("Triggers: thiazide, surgery, trauma, alcohol, rapid weight loss", _WHT), ("DMR adds allopurinol, and control of purine and alcohol", _GRN)])


def _svg_m22_tumors():
    return _m12("TUMORS OF THE TMJ (TOM p616-617, DMR p757-760)",
                [("BENIGN", lambda x, y: _tmj22(x, y, disc=None) + _path(_pt22("M -6 4 Q -20 2 -26 14 Q -48 14 -44 34 Q -30 48 -14 36 Q -4 24 2 18 Z", x, y), "#f8fafc", 1.5, "#cbd5e1"), [("Pedunculated osteochondroma", _GRN), "Stiff joint, slow growth"]),
                 ("MALIGNANT", lambda x, y: _tmj22(x, y, "eroded", disc=None) + _oval(x + 6, y + 6, 13, 12, "#0b1329", "none", 0) + _dots([(x - 30, y + 30), (x - 22, y + 42), (x + 48, y + 34), (x - 36, y + 18)], 3), [("Ragged central destruction", _RED), "Soft tissue mass, dots of calcium"]),
                 ("DEGENERATIVE", lambda x, y: _tmj22(x, y, "beak", dy=-8, disc=None), [("Edges first, with osteophyte", _YEL), "No mass"])],
                [("Intrinsic: chondrosarcoma, synovial sarcoma", "#ef4444"), ("Extrinsic: parotid", "#f59e0b"), ("Commoner: metastasis (DMR)", "#a78bfa")],
                [("Malignant: pain on full opening and diminished hearing (TOM p616)", _YEL), ("Metastasis from breast, kidney, lung, colon, prostate, thyroid (DMR p759)", _WHT)])


def _svg_m22_chondromatosis():
    seeds = [(-30, 12), (-20, -8), (-10, -24), (6, -34), (24, -30), (36, -14), (40, 4), (-36, 26)]
    return _m12("SYNOVIAL CHONDROMATOSIS (TOM p617, DMR p743)",
                [("1 METAPLASIA", lambda x, y: _skull22(x, y) + _con22(x, y, dy=6) + _path(_pt22("M -30 20 Q -30 -34 10 -36 Q 44 -34 44 6", x, y), "#f9a8d4", 5) + _dots([(x - 27, y - 4), (x - 8, y - 30), (x + 28, y - 28)], 4.5, "#38bdf8"), [("Cartilage foci in the synovium", "#38bdf8")]),
                 ("2 DETACHMENT", lambda x, y: _skull22(x, y) + _con22(x, y, dy=8) + _dots([(x + a, y + b) for a, b in seeds], 4.5, "#38bdf8"), ["Free bodies fed by synovial fluid"]),
                 ("3 CALCIFICATION", lambda x, y: _skull22(x, y) + _con22(x, y, dy=10) + "".join(_oval(x + a, y + b, 6, 5, "#f8fafc", "#94a3b8", 1.2) for a, b in seeds), [("Round radiopaque loose bodies", _YEL), "Wide, irregular joint space"])],
                [("Females 3 to 1", "#a78bfa"), ("40 to 60 years", "#38bdf8"), ("Remove bodies with synovectomy", "#10b981")],
                [("Crepitus, preauricular swelling, deviation to the affected side; will not resolve by itself", _WHT), ("CT: look for erosion into the middle cranial fossa (DMR p743)", _YEL)])


def _svg_m22_loose():
    fine = [(-28, 10), (-22, -2), (-16, -14), (-8, -24), (2, -31), (12, -33), (22, -30), (32, -20), (38, -8), (-26, 2), (-12, -20), (28, -26)]
    return _m12("LOOSE BODIES, PSEUDOGOUT AND EFFUSION (DMR p743-744)",
                [("JOINT MICE", lambda x, y: _tmj22(x, y, "beak", dy=-6, disc=None) + _oval(x - 38, y + 22, 5, 4, "#fde047", "#713f12", 1) + _oval(x - 28, y + 30, 4, 3, "#fde047", "#713f12", 1), [("One or two chips; narrow space", _YEL), "Degenerative disease"]),
                 ("CHONDROMATOSIS", lambda x, y: _skull22(x, y) + _con22(x, y, dy=10) + "".join(_oval(x + a, y + b, 6, 5, "#f8fafc", "#94a3b8", 1.2) for a, b in ((-28, 10), (-14, -14), (6, -30), (28, -24), (40, 0))), ["Round masses; wide space"]),
                 ("PSEUDOGOUT", lambda x, y: _skull22(x, y) + _con22(x, y, dy=5) + _dots([(x + a, y + b) for a, b in fine], 1.9), [("Fine, even specks", _YEL), "Calcium pyrophosphate"]),
                 ("EFFUSION, T2", lambda x, y: _skull22(x, y) + _path(_pt22("M -26 10 Q -24 -36 10 -38 Q 42 -36 44 6 Q 30 22 -4 20 Z", x, y), "none", 0, "#f8fafc") + _con22(x, y, dy=10, fill="#475569"), [("Fluid is bright white", _WHT), "Wide space, ear symptoms"])],
                [("Pseudogout: males, one side", "#38bdf8"), ("Gout: urate, punched out", "#f59e0b"), ("Tumoral calcinosis: kidney", "#a78bfa")],
                [("Effusion usually goes with internal derangement; fever and nodes mean septic arthritis", _YEL)])


def _svg_m22_mpds():
    p = _open14(500, "MYOFASCIAL PAIN DYSFUNCTION SYNDROME (TOM p618-619)")
    p.append(_panel(24, 50, 270, 340, "WHERE MUSCLES REFER PAIN"))
    p.append(_prof(168, 206, 1.75) + _glow(150, 130, 38, 24, "#38bdf8", 0.55) + _glow(140, 252, 26, 26, "#ef4444", 0.6) + _glow(180, 210, 9, 9, "#fde047", 0.95) + _glow(192, 276, 13, 13, "#a78bfa", 0.8))
    p.append(_t(152, 134, "temporalis", _INK, 10, weight="700") + _t(138, 256, "masseter", _INK, 10, weight="700") + _t(238, 232, "TMJ", "#fde047", 10.5) + _t(266, 296, "medial", "#c4b5fd", 10) + _t(266, 309, "pterygoid", "#c4b5fd", 10))
    p.append(_t(159, 352, "Temporalis: temple, upper teeth", "#38bdf8", 10.5) + _t(159, 370, "Masseter: jaw, upper molar, ear", _RED, 10.5))
    p.append(_panel(304, 50, 300, 340, "THE CYCLE"))
    for x, y, s, c in ((454, 104, "Spasm of a muscle", "#ef4444"), (528, 168, "Lactic acid, low pH", "#f59e0b"), (520, 246, "Histamine, bradykinin", "#fbbf24"), (454, 310, "Trigger zone", "#a78bfa"), (380, 246, "CNS bombarded", "#38bdf8"), (376, 168, "Referred pain", "#10b981")):
        p.append(_box(x - 66, y - 15, 132, 30, s, c, 10.5))
    p.append(_arr(500, 122, 522, 150) + _arr(528, 186, 526, 228) + _arr(516, 264, 484, 292) + _arr(424, 292, 392, 264) + _arr(378, 228, 376, 186) + _arr(386, 150, 410, 122))
    p.append(_wrap(454, 352, [("Overextension, overcontraction, fatigue, dental irritation", _WHT)], 46, 10.5, 15))
    p.append(_panel(614, 50, 262, 340, "LASKIN: FOUR YES, TWO NO"))
    p.append(_wrap(745, 92, [("YES 1. Unilateral dull pain", _YEL), ("YES 2. Muscle tenderness", _YEL), ("YES 3. Click or pop", _YEL), ("YES 4. Limited function or deviation", _YEL), ("NO 1. No radiographic or biochemical change", _GRN), ("NO 2. No joint tenderness through the ear canal", _GRN), "Middle-aged women; episodes with stress"], 34, 11.5, 17, 13))
    _strip(p, 402, [("Separator helps: lateral pterygoid", "#10b981"), ("Separator does not: elevators", "#ef4444"), ("Trismus: elevators", "#f59e0b")])
    p.append(_t(450, 468, "Bruxism signs: tongue indentations, ridged buccal mucosa, attrition", _WHT, 11) + '</svg>')
    return "".join(p)


def _svg_m22_mpds_mgmt():
    return _flow16("MANAGING MPDS, GENTLE STEPS FIRST (TOM p619-621; ORDER IS EXTRA)",
                   [("EDUCATE", "Explain, reassure, suggest: benign spasm", "#38bdf8"), ("EXERCISE", "Tongue back; open 10 times; then against resistance", "#10b981"), ("DRUGS", "Aspirin, tranquilizer, antidepressant", "#a78bfa"),
                    ("HEAT AND CURRENT", "Moist heat 10 minutes; massage; ultrasound; TENS 120 minutes", "#f59e0b"), ("SPLINT", "Soft guard, Lucia jig, bite plate 1 to 2 weeks, full coverage", "#fbbf24"), ("MIND", "EMG or temperature biofeedback; relaxation; hypnosis", "#38bdf8"),
                    ("SPRAY", "Ethyl chloride or fluoromethane, slow sweeps, no frosting", "#10b981"), ("INJECT", "Trigger point: no adrenaline. Joint: 0.5 mL of 0.5 percent xylocaine", "#ef4444"), ("CORRECT", "Restorations, dentures, orthodontics; surgery last", "#a78bfa")],
                   [("Reciprocal inhibition: opening against resistance relaxes the closing muscles", _WHT), ("Anterior bite plate for more than one or two weeks may raise the bite", _YEL)])


def _svg_m22_arthrocentesis():
    def spl(x, y, full):
        r = "".join(_tooth(x + a, y - 14, 34, up=True) for a in (-60, -36, -12, 12, 36, 60)) + "".join(_tooth(x + a, y + 26, 30) for a in (-60, -36, -12, 12, 36, 60))
        return r + (f'<rect x="{x - 76}" y="{y - 4}" width="152" height="14" rx="6" fill="#67e8f9" opacity="0.85"/>' if full else f'<rect x="{x - 76}" y="{y - 6}" width="52" height="18" rx="6" fill="#67e8f9" opacity="0.85"/>')
    syr = lambda x, y: (_skull22(x, y) + _path(_pt22("M -22 2 Q -18 -36 10 -38 Q 38 -36 42 4 Q 34 -20 14 -27 Q -6 -24 -22 2 Z", x, y), "none", 0, "#7dd3fc") + _disc22(x, y, 0, 6) + _con22(x, y, dy=8)
                        + _path(_pt22("M 52 -66 L 22 -34", x, y), "#f8fafc", 3) + _path(_pt22("M -46 -66 L -13 -22", x, y), "#f8fafc", 3) + _arr(x + 50, y - 62, x + 30, y - 41, _GRN) + _arr(x - 20, y - 32, x - 38, y - 56, _YEL))
    return _m12("SPLINTS AND ARTHROCENTESIS (DMR p762-763)",
                [("STABILIZATION SPLINT", lambda x, y: spl(x, y, True), [("All upper teeth; 12 to 18 hours a day", _GRN), "4 to 6 months; review every 2 weeks"]), ("RELAXATION SPLINT", lambda x, y: spl(x, y, False), [("Upper incisors only", _YEL), "Up to 4 weeks"]),
                 ("ARTHROCENTESIS", syr, [("In at the fossa, out at the eminence", _GRN), "18 or 19 gauge; Ringer lactate; upper space"])],
                [("NSAID 14 to 21 days", "#38bdf8"), ("Heat 15 to 20 minutes, 4 times", "#f59e0b"), ("Ice 20 minutes, 4 times", "#10b981")],
                [("Block the auriculotemporal nerve first: 0.5 mL of 2 percent lignocaine", _WHT), ("After: naproxen 275 mg thrice daily, diazepam at night, soft diet, physiotherapy next day", _YEL)])


def _svg_m22_trismus():
    p = _open14(520, "TRISMUS: SEVEN GROUPS OF CAUSES (DMR p764-765)")
    p.append(_prof(450, 226, 1.3) + _glow(438, 252, 22, 24, "#ef4444", 0.6) + _t(450, 334, "muscle spasm,", _YEL, 11) + _t(450, 350, "mouth will not open", _YEL, 11))
    data = [("TRAUMATIC", "In: condylar fracture, ankylosis. Out: faulty block, coronoid or arch fracture, scar", "#ef4444", 24, 54), ("INFLAMMATORY", "In: septic, rheumatoid, gout. Out: pericoronitis, space abscess, quinsy, mumps", "#f59e0b", 24, 164), ("NEOPLASTIC", "In: osteochondroma, chondrosarcoma. Out: nasopharynx, antrum, parotid", "#fb7185", 24, 274),
            ("SYSTEMIC", "Tetanus, tetany, epilepsy, hysteria, scleroderma, strychnine", "#38bdf8", 560, 54), ("DEVELOPMENTAL", "Large coronoid or condyle, fusion, arthrogryposis", "#a78bfa", 560, 164), ("MISCELLANEOUS", "Submucous fibrosis, osteoradionecrosis, MPDS, burns, metoclopramide", "#10b981", 560, 274)]
    for h, t, c, x, y in data:
        p.append(f'<rect x="{x}" y="{y}" width="316" height="96" rx="8" fill="{_PANEL}" stroke="{c}" stroke-width="1.5"/>' + _t(x + 158, y + 24, h, c, 12, weight="700") + _wrap(x + 158, y + 46, [t], 50, 10.5, 16))
    p.append(_box(24, 386, 852, 34, "CYSTIC: large cysts of the mandible, ramus and posterior maxilla", "#94a3b8", 11.5))
    p.append(_t(450, 448, "In: inside the joint. Out: outside the joint", _WHT, 11) + _t(450, 472, "Joint pain: disc attachment, retrodiscal (back teeth open on that side), capsular, arthritic", _YEL, 11) + _t(450, 496, "Slow painless loss of movement: think of a tumor (DMR p765)", _RED, 11) + '</svg>')
    return "".join(p)


REGISTRY.update({
    "om_m22_joint_anatomy": _svg_m22_anatomy,
    "om_m22_ligaments_movements": _svg_m22_ligaments,
    "om_m22_classification": _svg_m22_classification,
    "om_m22_diagnostic_criteria": _svg_m22_criteria,
    "om_m22_imaging": _svg_m22_imaging,
    "om_m22_condylar_hypoplasia": _svg_m22_hypoplasia,
    "om_m22_condylar_hyperplasia": _svg_m22_hyperplasia,
    "om_m22_bifid_coronoid": _svg_m22_bifid,
    "om_m22_juvenile_arthrosis_remodeling": _svg_m22_juvenile,
    "om_m22_osteoarthritis": _svg_m22_oa,
    "om_m22_rheumatoid_arthritis": _svg_m22_ra,
    "om_m22_psoriatic_ankylosing": _svg_m22_psoriatic,
    "om_m22_infective_arthritis": _svg_m22_septic,
    "om_m22_condylar_fracture": _svg_m22_fracture,
    "om_m22_ankylosis": _svg_m22_ankylosis,
    "om_m22_dislocation": _svg_m22_dislocation,
    "om_m22_subluxation": _svg_m22_subluxation,
    "om_m22_internal_derangement": _svg_m22_disc,
    "om_m22_gout_steroid": _svg_m22_gout,
    "om_m22_tumors": _svg_m22_tumors,
    "om_m22_synovial_chondromatosis": _svg_m22_chondromatosis,
    "om_m22_loose_bodies_effusion": _svg_m22_loose,
    "om_m22_mpds_features": _svg_m22_mpds,
    "om_m22_mpds_management": _svg_m22_mpds_mgmt,
    "om_m22_drugs_splints_arthrocentesis": _svg_m22_arthrocentesis,
    "om_m22_pain_trismus": _svg_m22_trismus,
})

LAYMAN_ANALOGIES.update({
    "om_m22_joint_anatomy": {"title": "Ball, Cushion and Ceiling", "analogy": "The condyle is a ball under a curved ceiling with a small cushion between them. The cushion is thin in the middle, so the ball sits in its dent."},
    "om_m22_ligaments_movements": {"title": "Door Hinge on a Drawer", "analogy": "First the door swings on its hinge, then the whole hinge slides forward like a drawer. The ligaments are the stoppers."},
    "om_m22_classification": {"title": "Is the Fault in the Lock or the Door?", "analogy": "A door that will not open may have a broken lock (inside the joint) or something pushing on it from outside (muscle, tooth or ear)."},
    "om_m22_diagnostic_criteria": {"title": "Track of a Drawer", "analogy": "A straight track is healthy, a track that jerks and corrects has a slipping cushion, and a track that stops halfway is jammed."},
    "om_m22_imaging": {"title": "The Right Camera", "analogy": "CT photographs the walls, MRI photographs the cushion and the water, and dye finds the leak."},
    "om_m22_condylar_hypoplasia": {"title": "One Short Table Leg", "analogy": "A table with one short leg tilts to that side. The chin leans to the side of the small condyle."},
    "om_m22_condylar_hyperplasia": {"title": "One Leg Too Long", "analogy": "A leg that keeps growing tilts the table to the other side. First check whether it is still growing, then cut it."},
    "om_m22_bifid_coronoid": {"title": "Fork and Long Horn", "analogy": "A bifid condyle is a spoon that became a fork and still works. A long coronoid is a horn that hits the door frame."},
    "om_m22_juvenile_arthrosis_remodeling": {"title": "Shoe Sole", "analogy": "A sole that flattens to fit the walker is remodeling. A young sole that melts into a mushroom shape is juvenile arthrosis."},
    "om_m22_osteoarthritis": {"title": "Worn Hinge", "analogy": "After years of use the hinge loses its polish, grows rusty spikes and drops small chips. It creaks most at the end of the day."},
    "om_m22_rheumatoid_arthritis": {"title": "Weeds Over a Stone", "analogy": "The lining grows like a weed over the stone and eats it from the edges until only a sharpened pencil is left."},
    "om_m22_psoriatic_ankylosing": {"title": "Silver Paint and Bamboo", "analogy": "Psoriasis is flaking silver paint that bleeds when scraped. Spondylitis turns a flexible chain into a stiff bamboo pole."},
    "om_m22_infective_arthritis": {"title": "Water Under the Lid", "analogy": "Pus fills the pan and lifts the lid, so the teeth on that side cannot meet. Later the lid may rust shut."},
    "om_m22_condylar_fracture": {"title": "Fuse of the Skull", "analogy": "The thin condylar neck is a fuse. It breaks first so that the brain above is not hit."},
    "om_m22_ankylosis": {"title": "Hinge Welded Shut", "analogy": "Fibrous ankylosis is a hinge stuck with glue: pulling hurts. Bony ankylosis is a weld: nothing moves and nothing hurts."},
    "om_m22_dislocation": {"title": "Drawer Off Its Rail", "analogy": "The drawer was pulled too far and dropped in front of the stopper. Press down, push back, and it goes home."},
    "om_m22_subluxation": {"title": "Loose Drawer", "analogy": "The drawer jumps over the stopper and slides back with a bang. Tighten the rail and it stops."},
    "om_m22_internal_derangement": {"title": "Carpet Slipping Under a Chair", "analogy": "The mat slides in front of the chair leg. At first the leg hops back on it with a click; later the mat bunches up and blocks the chair."},
    "om_m22_gout_steroid": {"title": "Sugar Crystals in Syrup", "analogy": "When syrup is too strong, crystals drop out. Uric acid does the same in a joint, and each crystal is a needle."},
    "om_m22_tumors": {"title": "Knob and Moth", "analogy": "A benign tumor is an extra knob on the door. A malignant one is a moth eating the wood from the middle."},
    "om_m22_synovial_chondromatosis": {"title": "Pearls in an Oyster", "analogy": "The lining makes small pearls that drop into the joint and harden. Remove the pearls and the lining that makes them."},
    "om_m22_loose_bodies_effusion": {"title": "What Is in the Pocket?", "analogy": "Chips, pearls, sand or water: shake the pocket and the picture tells which one it is."},
    "om_m22_mpds_features": {"title": "Cramp in the Calf", "analogy": "The joint is innocent. A tired muscle is in cramp and shouts so loudly that the pain is heard in the ear and temple."},
    "om_m22_mpds_management": {"title": "Calming a Clenched Fist", "analogy": "Talk to the person, warm the hand, stretch it slowly, and put something soft in it. Do not start with a knife."},
    "om_m22_drugs_splints_arthrocentesis": {"title": "Flushing a Blocked Pipe", "analogy": "One needle brings clean water in, the other lets dirty water out, and the stuck valve moves again."},
    "om_m22_pain_trismus": {"title": "Jammed Gate", "analogy": "A gate may jam because of a broken hinge, a swollen post, a tree growing on it, or a guard who will not let go."},
})

FLASHCARDS.update({
    "om_m22_joint_anatomy": [{"q": "What type of joint is the TMJ?", "a": "Ginglymodiarthrodial synovial joint (TOM p590)."}, {"q": "What covers the articular surfaces?", "a": "Avascular fibrous connective tissue with a variable number of cartilage cells, called fibrocartilage (TOM p590)."}, {"q": "Name the three regions of the fossa surface.", "a": "Posterior slope of the eminence, preglenoid plane and entaglenoid process (TOM p591)."}, {"q": "What bounds the fossa medially?", "a": "The entaglenoid process (TOM p591)."}, {"q": "Which lamina is rich in elastin?", "a": "The superior lamina (DMR p717)."}],
    "om_m22_ligaments_movements": [{"q": "Name the functional ligaments of the TMJ.", "a": "Collateral, capsular and temporomandibular (TOM p592)."}, {"q": "What is the other name of the collateral ligaments?", "a": "Discal ligaments (TOM p592)."}, {"q": "Which ligament limits mouth opening?", "a": "The outer oblique part of the temporomandibular ligament (TOM p592)."}, {"q": "Volumes of the upper and lower joint cavities?", "a": "1.2 and 0.8 mL (TOM p592)."}, {"q": "What does the jaw opening reflex do?", "a": "It inhibits the closing muscles and prevents injury (DMR p719)."}],
    "om_m22_classification": [{"q": "Who gave the first classification in the book?", "a": "Weldon Bell (TOM p594)."}, {"q": "Where does MPD belong?", "a": "Masticatory muscle disorders in Bell's scheme; extracapsular in the second (TOM p594)."}, {"q": "Name two types of contracture of elevator muscles.", "a": "Myostatic and myofibrotic (TOM p594)."}, {"q": "Name three conventional views of the TMJ.", "a": "Transcranial, transorbital and transpharyngeal (TOM p593)."}, {"q": "Four categories in the Clark classification?", "a": "Muscle and facial, TMJ, mandibular mobility, and maxillomandibular growth disorders (DMR p727)."}],
    "om_m22_diagnostic_criteria": [{"q": "What is deviation in form?", "a": "Painless mechanical dysfunction from irregular form of the articular tissues (DMR p730)."}, {"q": "Where is the noise in displacement with reduction?", "a": "Usually at variable positions (DMR p730)."}, {"q": "What may T2-weighted MRI show in synovitis?", "a": "Joint fluid (DMR p730)."}, {"q": "What relieves myofascial pain?", "a": "Local anesthetic injection or vapocoolant spray with stretch (DMR p730)."}, {"q": "How does a contracture feel on passive stretch?", "a": "Unyielding and firm (DMR p731)."}],
    "om_m22_imaging": [{"q": "What is the method of choice for disc position?", "a": "MRI (DMR p722)."}, {"q": "Which plane shows medial or lateral disc displacement?", "a": "Coronal (DMR p722)."}, {"q": "What does reduced marrow signal mean?", "a": "Sclerosis or fibrosis (DMR p723)."}, {"q": "Into which space is contrast usually injected in arthrography?", "a": "The lower joint space (DMR p721)."}, {"q": "What is radioisotope scanning used for?", "a": "To detect condylar hyperplasia and raised metabolic activity (DMR p723)."}],
    "om_m22_condylar_hypoplasia": [{"q": "Define hypoplasia of the condyle.", "a": "Underdevelopment of the mandibular condyle which can be congenital or acquired (TOM p593)."}, {"q": "Name three hereditary causes.", "a": "Achondroplasia, mandibulofacial dysostosis and progeria (TOM p594)."}, {"q": "How does the face look on the unaffected side?", "a": "Flat, with an elongated body of the mandible (TOM p594)."}, {"q": "How does the coronoid look?", "a": "Relatively large, heavier and directed posteriorly (TOM p595)."}, {"q": "Which mouth anomaly does DMR list with condylar agenesis?", "a": "Microstomia, while TOM prints macrostomia (DMR p731)."}],
    "om_m22_condylar_hyperplasia": [{"q": "What is condylar hyperplasia?", "a": "A rare disorder characterized by excessive growth of condyles (TOM p596)."}, {"q": "To which side does the chin shift?", "a": "The unaffected side (TOM p596)."}, {"q": "Which endocrine disorder can cause it?", "a": "Gigantism (TOM p596)."}, {"q": "What shapes may the condyle take?", "a": "Conical, spherical, pear-shaped or lobulated (TOM p596)."}, {"q": "Which bite may be seen on the affected side?", "a": "Posterior open bite (DMR p723)."}],
    "om_m22_bifid_coronoid": [{"q": "What divides a bifid condyle?", "a": "An anteroposterior groove (TOM p597)."}, {"q": "Sex ratio of bifid condyle?", "a": "Females to males 3 to 2 (TOM p597)."}, {"q": "Sex ratio of coronoid hyperplasia?", "a": "Males 5 to 1 (TOM p598)."}, {"q": "To which side does the mandible deviate in unilateral coronoid hyperplasia?", "a": "The affected side (TOM p598)."}, {"q": "Which CT position shows coronoid interference?", "a": "Axial CT with the mouth wide open (DMR p733)."}],
    "om_m22_juvenile_arthrosis_remodeling": [{"q": "Other names of juvenile arthrosis?", "a": "Boering's arthrosis and arthrosis deformans juvenilis (DMR p732)."}, {"q": "Which sex is more affected?", "a": "Females (DMR p732)."}, {"q": "Which notch deepens in juvenile arthrosis?", "a": "The antegonial notch (DMR p733)."}, {"q": "Which aspect of the joint is affected first?", "a": "The lateral aspect (DMR p735)."}, {"q": "When is remodeling treated?", "a": "Only when there are clinical signs and symptoms (DMR p735)."}],
    "om_m22_osteoarthritis": [{"q": "Synonyms of osteoarthritis?", "a": "Osteoarthrosis and degenerative arthritis (TOM p598)."}, {"q": "Why does the aging joint become brittle?", "a": "Matrix holds less water and marrow blood flow falls (TOM p598)."}, {"q": "When is the pain worse?", "a": "In the evening (TOM p599)."}, {"q": "What is eburnation?", "a": "Dense radiopaque subchondral sclerosis of the condylar head (TOM p599)."}, {"q": "Why may osteoarthritis cause an open bite?", "a": "A large fossa and small condyle let the condyle move forwards and upwards (DMR p738)."}],
    "om_m22_rheumatoid_arthritis": [{"q": "Where does rheumatoid arthritis start in the joint?", "a": "In the synovial membrane (TOM p600)."}, {"q": "Which age and sex is most affected?", "a": "Women from 20 to 50 years (TOM p600)."}, {"q": "Most frequent finding in chronic TMJ cases?", "a": "Crepitus (TOM p601)."}, {"q": "Radiological stage I?", "a": "Periarticular osteoporosis (TOM p601)."}, {"q": "What does contrast MRI show in active disease?", "a": "Enhancement of the synovial membrane and pannus (DMR p741)."}],
    "om_m22_psoriatic_ankylosing": [{"q": "What is Auspitz's sign?", "a": "Small bleeding points left when the scales are scraped (TOM p602)."}, {"q": "Common sites of skin lesions?", "a": "Trunk, arms, face and scalp (TOM p602)."}, {"q": "Joint space in psoriatic arthritis?", "a": "Diminished with proliferative changes (TOM p602)."}, {"q": "Other names of ankylosing spondylitis?", "a": "Marie-Strumpell disease and rheumatoid spondylitis (TOM p604)."}, {"q": "Name a drug other than NSAIDs for ankylosing spondylitis.", "a": "Sulfasalazine (DMR p743)."}],
    "om_m22_infective_arthritis": [{"q": "Another name for infective arthritis?", "a": "Septic arthritis (TOM p603)."}, {"q": "Which tooth infection can spread to the joint?", "a": "Maxillary molar (TOM p603)."}, {"q": "Which sign separates it from other TMJ disorders?", "a": "Tender cervical lymph nodes on the side of infection (TOM p603)."}, {"q": "Where is erosion usually seen?", "a": "Anterior and superior aspect of the condyle (TOM p603)."}, {"q": "What follows after the infection subsides?", "a": "Osseous ankylosis (DMR p742)."}],
    "om_m22_condylar_fracture": [{"q": "Which muscle displaces the fractured condyle?", "a": "The lateral pterygoid, medially, inferiorly and anteriorly (TOM p604)."}, {"q": "What is a parade ground fracture?", "a": "Bilateral condylar fracture from falling on the chin, as when a soldier faints on parade (TOM p605)."}, {"q": "Which fracture is seen in children?", "a": "Greenstick fracture (TOM p605)."}, {"q": "Why may the lower lip be numb?", "a": "Blood tracks to the foramen ovale and presses on the mandibular nerve (TOM p605)."}, {"q": "What decides the degree of hypoplasia after childhood fracture?", "a": "The stage of mandibular development at the time of injury (DMR p747)."}],
    "om_m22_ankylosis": [{"q": "What does ankylosis mean?", "a": "A Greek word for fusion of a body part (TOM p607)."}, {"q": "Define false ankylosis.", "a": "Limited mobility from pathologic conditions outside the joint (TOM p607)."}, {"q": "Which congenital infection can cause ankylosis?", "a": "Congenital syphilis (TOM p607)."}, {"q": "To which side is the chin deviated?", "a": "The affected side (TOM p608)."}, {"q": "What is created surgically to restore movement?", "a": "A pseudarthrosis (DMR p751)."}],
    "om_m22_dislocation": [{"q": "Does the condyle leave the capsule in dislocation?", "a": "No, it remains within the capsule (TOM p611)."}, {"q": "What is spontaneous dislocation?", "a": "Dislocation from excessive opening while eating, yawning or singing (TOM p611)."}, {"q": "Why does saliva drool?", "a": "The patient has great difficulty in swallowing (TOM p611)."}, {"q": "Why is posterior dislocation commoner in the elderly?", "a": "Their gonial angle is increased (TOM p611)."}, {"q": "Why is clinical information needed to diagnose dislocation?", "a": "A normal condyle may also pass the summit of the eminence (DMR p745)."}],
    "om_m22_subluxation": [{"q": "Define subluxation simply.", "a": "Self-reducing incomplete dislocation with the condyle anterior to the eminence (TOM p612)."}, {"q": "Name a dental cause.", "a": "Long continuous mouth opening in the dental chair (TOM p612)."}, {"q": "Radiographic sign?", "a": "Excessive excursion of the condyle on wide opening (TOM p612)."}, {"q": "How often is the injection repeated?", "a": "Every 2 to 3 weeks until fibrosis occurs (TOM p612)."}, {"q": "Differential diagnosis of subluxation on the film?", "a": "Normal range of motion of the condyle (DMR p747)."}],
    "om_m22_internal_derangement": [{"q": "In which direction is the disc usually displaced?", "a": "Anteromedially (TOM p612)."}, {"q": "Which eminence shape raises the risk?", "a": "A very steep articular eminence (TOM p613)."}, {"q": "What causes the first click?", "a": "The condyle suddenly meets the intermediate zone on opening (TOM p613)."}, {"q": "What is retrodiscitis?", "a": "Inflammation of the retrodiscal tissue from pressure of the condylar head (TOM p613)."}, {"q": "What may mimic the disc on MRI?", "a": "Fibrotic change of the bilaminar zone (DMR p757)."}],
    "om_m22_gout_steroid": [{"q": "Which crystals are deposited in gout?", "a": "Monosodium urate (TOM p615)."}, {"q": "When does the pain get worse?", "a": "At night (TOM p615)."}, {"q": "Radiographic sign in the condyle?", "a": "Punched out radiolucency (TOM p616)."}, {"q": "Dose of colchicine?", "a": "0.5 mg every 2 hours to a maximum of 6 mg in 24 hours (TOM p616)."}, {"q": "Which hormone did triamcinolone raise in animal studies?", "a": "Parathyroid hormone (DMR p760)."}],
    "om_m22_tumors": [{"q": "Two benign tumors of the TMJ?", "a": "Osteoma and osteochondroma (TOM p616)."}, {"q": "Radiograph of a benign condylar tumor?", "a": "Bony mass protruding from the condyle (TOM p616)."}, {"q": "Example of an extrinsic malignant tumor?", "a": "Neoplasm of the parotid gland (TOM p616)."}, {"q": "Which sense may be affected?", "a": "Hearing is diminished (TOM p616)."}, {"q": "How does malignancy differ from degenerative disease on the film?", "a": "Central destruction with a soft tissue mass and no proliferative change (DMR p760)."}],
    "om_m22_synovial_chondromatosis": [{"q": "Another name for synovial chondromatosis?", "a": "Chondrometaplasia (TOM p617)."}, {"q": "Does it resolve by itself?", "a": "No (TOM p617)."}, {"q": "Which joints are usually affected?", "a": "Large joints like knee, elbow, hip and shoulder (TOM p617)."}, {"q": "Main radiographic sign?", "a": "Radiopaque loose bodies in the joint (TOM p617)."}, {"q": "Which malignant lesion is in the differential?", "a": "Chondrosarcoma, which shows severe bone destruction (DMR p743)."}],
    "om_m22_loose_bodies_effusion": [{"q": "Name four sources of articular loose bodies.", "a": "Joint mice, synovial chondromatosis, pseudogout and tumoral calcinosis (DMR p743)."}, {"q": "Which crystals are seen in pseudogout?", "a": "Calcium pyrophosphate dihydrate (DMR p743)."}, {"q": "How do its opacities differ from chondromatosis?", "a": "They are finer and more evenly distributed (DMR p743)."}, {"q": "Ear symptoms of effusion?", "a": "Sensation of fluid, tinnitus and hearing difficulty (DMR p744)."}, {"q": "Main differential diagnosis of effusion?", "a": "Septic arthritis (DMR p744)."}],
    "om_m22_mpds_features": [{"q": "How does MPDS begin?", "a": "As spasm of one or more masticatory muscles (TOM p618)."}, {"q": "Two organic changes from persistent myospasm?", "a": "Degenerative arthritis and contracture (TOM p618)."}, {"q": "Which acid accumulates in the muscle?", "a": "Lactic acid (TOM p618)."}, {"q": "Who is mostly affected?", "a": "Middle-aged women (TOM p618)."}, {"q": "How does MPDS pain differ from neuralgia?", "a": "Constant dull ache, not sudden sharp shooting pain (DMR p760)."}],
    "om_m22_mpds_management": [{"q": "First step in managing MPDS?", "a": "Education and reassurance of the patient (TOM p619)."}, {"q": "Principle of voluntary resistance?", "a": "Reciprocal muscle inhibition (TOM p619)."}, {"q": "What is a Lucia jig?", "a": "A smooth acrylic rim on the lingual of the upper incisors that disoccludes posterior teeth (TOM p620)."}, {"q": "What is stress impasse III?", "a": "Severe symptoms resulting in TMJ damage (TOM p620)."}, {"q": "Name three surgical procedures used.", "a": "Eminectomy, menisectomy and high condylectomy (TOM p620)."}],
    "om_m22_drugs_splints_arthrocentesis": [{"q": "For how long are NSAIDs given?", "a": "14 to 21 days (DMR p762)."}, {"q": "Dose of ibuprofen?", "a": "200 to 600 mg three times a day (DMR p762)."}, {"q": "Dose of ultrasound?", "a": "0.7 to 1 watt per square cm for 10 minutes on alternate days (DMR p762)."}, {"q": "How long is a relaxation splint used?", "a": "Up to 4 weeks (DMR p763)."}, {"q": "Which drugs are given after arthrocentesis?", "a": "Naproxen sodium 275 mg thrice daily and diazepam at bedtime for 2 weeks (DMR p763)."}],
    "om_m22_pain_trismus": [{"q": "Define trismus.", "a": "Motor disturbance of the trigeminal nerve producing muscle spasm with difficulty in opening the mouth (DMR p765)."}, {"q": "Four types of TMJ arthralgic pain?", "a": "Disc attachment, retrodiscal, capsular and arthritic (DMR p763)."}, {"q": "When does capsular pain occur?", "a": "Whenever translation stretches the capsule (DMR p765)."}, {"q": "Seven groups of causes of trismus?", "a": "Traumatic, inflammatory, neoplastic, cystic, systemic, developmental and miscellaneous (DMR p764)."}, {"q": "Which oral premalignant condition is in the miscellaneous group?", "a": "Oral submucous fibrosis (DMR p764)."}],
})


# ---------------------------------------------------------------- TOM Chapter 23 with DMR Chapter 35 (salivary gland disorders)

_BR23 = [(-22, 6, -8, -30, 1), (-8, -30, -18, -50, 0), (-8, -30, 8, -52, 0), (4, 0, 30, -34, 1), (30, -34, 26, -56, 0), (30, -34, 50, -46, 0), (20, -4, 58, -16, 1), (58, -16, 76, -30, 0),
         (58, -16, 80, -8, 0), (14, -2, 46, 22, 1), (46, 22, 74, 18, 0), (46, 22, 58, 44, 0), (-6, 2, 8, 34, 1), (8, 34, -6, 54, 0), (8, 34, 26, 54, 0)]
_TIP23 = [(-18, -50), (8, -52), (26, -56), (50, -46), (76, -30), (80, -8), (74, 18), (58, 44), (-6, 54), (26, 54)]


def _duct23(x, y, w=3.5, d="M -84 14 Q -40 4 20 -4"):
    return _path(_pt22(d, x, y), "#f8fafc", w)


def _tree23(x, y, w=3.5, fine=True, br=1.0):
    """Parotid sialogram drawn as a branching tree, mouth on the left."""
    r = _field(x, y, 184, 126, "#1e293b") + _duct23(x, y, w)
    for a, b, c, d, main in _BR23:
        if main or fine:
            r += _path(f"M{x + a} {y + b} L{x + c} {y + d}", "#e2e8f0", (2.2 if main else 1.2) * br)
    return r


def _bush23(x, y):
    """Submandibular sialogram: wide duct, short abrupt branches."""
    r = _field(x, y, 184, 126, "#1e293b") + _path(f"M{x - 80} {y - 34} Q{x - 20} {y - 30} {x + 10} {y + 2}", "#f8fafc", 7)
    for a, b in ((34, -22), (46, -2), (44, 22), (24, 38), (0, 40), (-16, 24)):
        r += _path(f"M{x + 10} {y + 2} L{x + a} {y + b}", "#e2e8f0", 2)
        for k in (-7, 7):
            r += _path(f"M{x + a} {y + b} L{x + round(a * 1.25) + k} {y + round(b * 1.25) + abs(k) - 4}", "#e2e8f0", 1.1)
    return r


def _pg23(cx, cy, s=1.0, fill="#fbbf24", op=0.85):
    """Parotid gland on the left-facing profile of _prof."""
    d = "M 8 -14 Q -12 -8 -16 10 Q -14 30 4 42 Q 18 48 26 36 Q 26 24 18 18 Q 6 14 8 -14 Z"
    toks = [t if t[0].isalpha() else str(float(t) * s) for t in d.split()]
    return f'<path d="{_pt22(" ".join(toks), cx, cy)}" fill="{fill}" stroke="#78350f" stroke-width="1.2" opacity="{op}"/>'


def _floor23(x, y, over="", skin=True):
    """Frontal section: tongue above, mandible on both sides, mylohyoid sling, glands."""
    r = _path(_pt22("M -92 -50 L -92 30 Q -60 62 0 62 Q 60 62 92 30 L 92 -50", x, y), "#cbd5e1", 1.2, "#3b1f35") if skin else ""
    r += _path(_pt22("M -46 -14 Q -54 -58 0 -58 Q 54 -58 46 -14 Q 20 -2 0 -4 Q -20 -2 -46 -14 Z", x, y), "#881337", 1.2, _TNG)
    r += "".join(_path(_pt22(f"M {k * 58} -34 L {k * 74} -34 L {k * 76} 22 L {k * 62} 22 Z", x, y), "#cbd5e1", 1.2, "#94a3b8") + _tooth(x + k * 66, y - 34, 14, s=0.6) for k in (-1, 1))
    r += _path(_pt22("M -62 6 Q -30 22 0 30 Q 30 22 62 6", x, y), "#ef4444", 4)
    r += "".join(_oval(x + k * 44, y + 2, 11, 7, "#f59e0b", "#78350f", 1) + _oval(x + k * 50, y + 34, 15, 11, "#fbbf24", "#78350f", 1) for k in (-1, 1))
    return r + over


def _ax23(x, y, over=""):
    """Axial section through the right parotid: face to the left, ear side at the bottom."""
    r = _field(x, y, 190, 126, "#1e293b")
    r += _path(_pt22("M -46 -8 Q 0 -20 30 -52 Q 58 -40 70 0 Q 74 34 44 50 Q 0 56 -44 34 Q -58 14 -46 -8 Z", x, y), "#cbd5e1", 1.2, "#64748b")
    r += f'<rect x="{x - 62}" y="{y - 22}" width="56" height="17" rx="7" fill="#e2e8f0" stroke="#475569"/><rect x="{x - 78}" y="{y - 2}" width="66" height="18" rx="8" fill="#9f1239" stroke="#4c0519"/>'
    return r + over


def _oc23(x, y, kind):
    """Small microscope fields for salivary tumors."""
    r = _field(x, y, 176, 122, "#3b1f35")
    if kind == "cribriform":
        for a, b, q in ((-44, -20, 34), (40, -26, 28), (34, 34, 26)):
            r += _oval(x + a, y + b, q, q * 0.8, "#7c3aed", "#ddd6fe", 1.2) + _dots([(x + a + i * q // 3, y + b + j * q // 3) for i in (-1, 0, 1) for j in (-1, 0, 1)], q / 9 + 1.4, "#fce7f3")
        return r + _oval(x - 40, y + 36, 22, 12, "#fde047", "#713f12", 1.5) + _t(x - 40, y + 40, "nerve", "#422006", 9.5)
    if kind == "acinic":
        for a, b in ((-50, -28), (0, -34), (50, -26), (-28, 14), (26, 16), (-60, 40), (64, 40), (0, 46)):
            r += "".join(_oval(x + a + round(13 * _m23.cos(i)), y + b + round(11 * _m23.sin(i)), 7, 6.5, "#a78bfa", "#312e81", 1) for i in (0, 1.05, 2.1, 3.14, 4.2, 5.25))
        return r
    if kind == "warthin":
        r += _oval(x, y - 4, 76, 48, "#fce7f3", "#e2e8f0", 1.2)
        for a in (-48, -16, 16, 48):
            r += f'<rect x="{x + a - 11}" y="{y - 10}" width="22" height="58" rx="10" fill="#4338ca" stroke="#f9a8d4" stroke-width="4"/>' + _oval(x + a, y + 18, 6, 9, "#a5b4fc", "none", 0)
        return r
    if kind == "onco":
        return r + "".join(_oval(x - 66 + c * 27, y - 40 + q * 27, 12, 11, "#f472b6", "#831843", 1) + _oval(x - 66 + c * 27, y - 40 + q * 27, 3.5, 3.5, "#312e81", "none", 0) for c in range(6) for q in range(4))
    if kind == "muco":
        r += "".join(_oval(x + a, y + b, 20, 15, "#bae6fd", "#0369a1", 1.5) for a, b in ((-52, -28), (-6, -34), (-40, 22)))
        r += "".join(f'<rect x="{x + 28 + c * 18}" y="{y - 28 + q * 18}" width="16" height="16" rx="3" fill="#f9a8d4" stroke="#9d174d"/>' for c in range(3) for q in range(4))
        return r + _dots([(x - 6 + i * 7, y + 18 + (i % 3) * 9) for i in range(5)] + [(x - 12 + i * 8, y + 46) for i in range(4)], 3.4, "#818cf8")
    if kind == "basal":
        for a, b in ((-46, -22), (32, -26), (-30, 32), (48, 30)):
            r += _oval(x + a, y + b, 34, 21, "#4338ca", "#c7d2fe", 2) + _dots([(x + a - 18 + i * 12, y + b - 6 + (i % 2) * 12) for i in range(4)], 3, "#c7d2fe")
        return r + f'<rect x="{x - 84}" y="{y - 58}" width="168" height="116" rx="8" fill="none" stroke="#fbbf24" stroke-width="3"/>'
    if kind == "canal":
        for j in (-34, 6, 44):
            for k in (-6, 6):
                r += _dots([(x - 78 + i * 12, y + j + k + round(7 * _m23.sin(i * 0.9)) * (1 if k > 0 else -1)) for i in range(14)], 4, "#a78bfa")
        return r
    if kind == "myo":
        for i in range(18):
            a, b = -72 + (i % 6) * 26, -40 + (i // 6) * 34
            r += _path(f"M{x + a} {y + b} Q{x + a + 10} {y + b - 9} {x + a + 22} {y + b} Q{x + a + 10} {y + b + 9} {x + a} {y + b} Z", "#9d174d", 1, "#f9a8d4") + _oval(x + a + 11, y + b, 4, 2, "#312e81", "none", 0)
        return r
    r += _oval(x, y, 68, 48, "#0b1329", "#f9a8d4", 4) + _path(f"M{x} {y + 46} V{y - 8}", "#f9a8d4", 5)
    return r + "".join(_path(f"M{x} {y + b} Q{x + k * 18} {y + b - 4} {x + k * 34} {y + b - 18}", "#f9a8d4", 6) for b in (34, 14, -6) for k in (-1, 1))


import math as _m23


def _svg_m23_gland_anatomy():
    p = _open14(470, "THE THREE MAJOR SALIVARY GLANDS (TOM p625-626)")
    p.append(_panel(24, 50, 500, 350, "SIDE VIEW, LEFT CHEEK CUT AWAY"))
    x, y, s = 290, 226, 2.15
    p.append(_prof(x, y, s) + _pg23(x, y, s) + _path(f"M{x - 34} {y + 18} Q{x - 62} {y + 14} {x - 74} {y + 30}", "#fde68a", 5))
    for a, b in ((-70, -40), (-88, -4), (-82, 52), (-58, 84), (-20, -70)):
        p.append(_path(f"M{x + 20} {y + 30} Q{x - 16} {y + (b + 20) // 2} {x + a} {y + b}", "#fef08a", 1.8, dash="6,3"))
    p.append(_oval(x - 36, y + 92, 30, 14, "#f59e0b", "#78350f", 1.2) + _path(f"M{x - 62} {y + 86} Q{x - 80} {y + 72} {x - 88} {y + 60}", "#fde68a", 4) + _oval(x - 74, y + 66, 17, 6, "#fb923c", "#78350f", 1))
    for tx, ty, a, b, s1, c in ((464, 226, x + 40, y + 60, "PAROTID", _YEL), (96, 190, x - 72, y + 26, "Stensen's duct", _WHT), (92, 120, x - 70, y - 40, "facial nerve", "#fef08a"), (96, 268, x - 82, y + 64, "sublingual", "#fdba74"), (100, 356, x - 60, y + 94, "SUBMANDIBULAR", _YEL), (96, 312, x - 78, y + 74, "Wharton's duct", _WHT)):
        p.append(_t(tx, ty, s1, c, 11, weight="700") + _line(tx + (-38 if tx > 400 else 46), ty - 4, a, b, "#64748b", "3,3"))
    p.append(_panel(536, 50, 340, 350, "WHAT TO SAY"))
    p.append(_wrap(706, 94, [("PAROTID: 6th week, about 15 grams, inverted flattened pyramid, split by the facial nerve", _YEL), "Stensen's duct: about 5 cm, over masseter, through buccinator, opposite the upper second molar",
                             ("SUBMANDIBULAR: 6th week, digastric triangle", _YEL), "Wharton's duct: about 5 cm, thin wall, between mylohyoid and hyoglossus, sublingual papilla",
                             ("SUBLINGUAL: 8th week, floor of the mouth above mylohyoid", "#fdba74")], 46, 11.5, 18, 14))
    _strip(p, 412, [("Parotid 25 percent", _YEL), ("Submandibular 70 percent", "#f59e0b"), ("Sublingual 5 percent", "#fb923c")])
    return "".join(p) + '</svg>'


def _svg_m23_minor_glands():
    p = _open14(440, "WHERE THE MINOR SALIVARY GLANDS LIE (TOM p626)")
    p.append(_panel(24, 50, 420, 326, "PALATE, LIPS AND CHEEK") + _palate17(234, 206))
    p.append(_lips17(234, 328, s=0.9))
    p.append(_dots([(210 + i * 12, 192 + j * 12) for i in range(5) for j in range(3)], 3, "#fbbf24") + _dots([(200, 326), (216, 344), (250, 344), (268, 326)], 3.5, "#38bdf8") + _dots([(234, 160)], 4, "#a78bfa") + _dots([(172, 262), (296, 262)], 4.5, "#fb923c") + _dots([(154, 200), (314, 200)], 4.5, "#10b981"))
    for tx, ty, s, c in ((94, 160, "incisive", "#a78bfa"), (374, 176, "palatine: mucus", _YEL), (84, 204, "buccal", _GRN), (92, 268, "retromolar", "#fb923c"), (380, 268, "glossopalatine: mucus", "#fb923c"), (374, 332, "labial: mixed", "#38bdf8")):
        p.append(_t(tx, ty, s, c, 11, weight="700"))
    p.append(_panel(456, 50, 420, 326, "TONGUE") + _tng(640, 212, 2.1))
    p.append(_dots([(560 + i * 20, 176 - (i if i < 5 else 8 - i) * 9 + 8) for i in range(9)], 4, "#38bdf8") + _dots([(566, 106), (600, 98), (680, 98), (714, 106)], 5, "#fbbf24") + _oval(626, 314, 8, 11, "#10b981", "#064e3b", 1) + _oval(654, 314, 8, 11, "#10b981", "#064e3b", 1))
    p.append(_t(810, 104, "posterior lingual:", _YEL, 11, weight="700") + _t(810, 119, "purely mucus", _WHT, 11) + _t(812, 172, "von Ebner:", "#38bdf8", 11, weight="700") + _t(812, 187, "serous", _WHT, 11) + _t(794, 306, "Blandin and Nuhn:", _GRN, 11, weight="700") + _t(794, 321, "chiefly mucus,", _WHT, 11) + _t(794, 336, "on the under surface", _WHT, 11))
    p.append(_t(450, 402, "Their job is to keep the mucosa moist; they do not really supply saliva for food", _WHT, 11.5) + _t(450, 424, "A firm lump over any dot may be a minor gland tumor", _YEL, 11.5) + '</svg>')
    return "".join(p)


def _svg_m23_saliva():
    p = _open14(420, "SALIVA: SHARE, NUMBERS AND COLLECTORS (TOM p626-627)")
    p.append(_panel(24, 50, 270, 300, "SHARE OF EACH GLAND"))
    cx, cy, r, a0 = 159, 192, 84, -90
    for v, c, s in ((70, "#f59e0b", "SMG 70"), (25, "#fbbf24", "Parotid 25"), (5, "#38bdf8", "SL 5")):
        a1 = a0 + v * 3.6
        f = lambda q, k=r: (cx + k * _m23.cos(_m23.radians(q)), cy + k * _m23.sin(_m23.radians(q)))
        (x0, y0), (x1, y1) = f(a0), f(a1)
        p.append(f'<path d="M{cx} {cy} L{x0:.1f} {y0:.1f} A{r} {r} 0 {1 if v > 50 else 0} 1 {x1:.1f} {y1:.1f} Z" fill="{c}" stroke="#0b1329" stroke-width="2"/>')
        tx, ty = f((a0 + a1) / 2, 50 if v > 6 else 100)
        p.append(_t(round(tx), round(ty) + 4, s, "#0b1329" if v > 6 else "#38bdf8", 11, weight="700"))
        a0 = a1
    p.append(_t(159, 306, "About 1.5 liters a day", _WHT, 11.5) + _t(159, 326, "DMR p868: 90 and 10 percent split", "#94a3b8", 10.5))
    p.append(_panel(304, 50, 300, 300, "LASHLEY CUP, 1916 (PAROTID)"))
    p.append(f'<rect x="334" y="100" width="22" height="160" fill="#f9a8d4" stroke="#9d174d"/>' + _path("M334 180 H300", "#f9a8d4", 6) + _path("M356 128 H400 V232 H356", "#cbd5e1", 4) + _path("M356 156 H382 V204 H356", "#38bdf8", 4) + _path("M400 142 H470", "#cbd5e1", 4) + _path("M382 180 H500", "#38bdf8", 4) + _oval(488, 142, 20, 15, "#ef4444", "#7f1d1d", 1.5) + f'<rect x="500" y="172" width="22" height="56" rx="6" fill="#0b1329" stroke="#38bdf8" stroke-width="2"/><rect x="502" y="198" width="18" height="28" fill="#7dd3fc"/>')
    p.append(_t(345, 280, "cheek", "#f9a8d4", 10.5) + _t(488, 118, "bulb: suction", _RED, 10.5) + _t(560, 206, "saliva", "#7dd3fc", 10.5) + _t(454, 312, "Outer ring holds, inner ring collects", _WHT, 11) + _t(454, 332, "Schneyer's segregator: other two glands", _YEL, 11))
    p.append(_panel(614, 50, 262, 300, "NUMBERS TO KNOW") + _wrap(745, 98, [("99.5 percent water", "#7dd3fc"), "0.5 percent solid", ("pH 6.7 to 7.4", _YEL), "Specific gravity 1.002 to 1.012", ("Resting flow 0.3 to 0.4 mL per minute", _GRN), ("Stimulated flow in 15 minutes = 0.78 x age + 5.6", _YEL)], 32, 12, 18, 14))
    p.append(_t(450, 384, "Whole saliva: spit. Parotid saliva: cup on Stensen's duct. Submandibular and sublingual: segregator.", _WHT, 11.5) + '</svg>')
    return "".join(p)


def _svg_m23_examination():
    p = _open14(440, "EXAMINING A SWOLLEN GLAND (TOM p628, DMR p869-870)")
    p.append(_panel(24, 50, 330, 310, "BIMANUAL PALPATION, FRONTAL SECTION"))
    p.append(_floor23(189, 190) + _path("M150 92 Q148 150 156 184", "#fcd9b8", 15) + _arr(134, 300, 138, 244, "#fcd9b8", 6))
    p.append(_t(232, 92, "finger inside", "#fcd9b8", 11) + _t(244, 292, "other hand outside", "#fcd9b8", 11) + _t(189, 322, "Gland: stays still. Node: slips sideways.", _YEL, 11.5) + _t(189, 342, "Parotid: milk from behind forwards", _WHT, 11))
    p.append(_panel(366, 50, 510, 310, "WHAT DOES THE SWELLING DO?"))
    for i, (a, b, c) in enumerate((("Comes up at meals", "Obstruction: stone or stricture", "#38bdf8"), ("Discrete mass", "Tumor or cyst", "#f59e0b"), ("Diffuse, both sides, no pain", "Sialosis: diabetes, liver, alcohol", "#10b981"), ("Diffuse with dry eyes and mouth", "Sjogren's syndrome", "#a78bfa"), ("Acute, painful, pus or fever", "Infection: bacterial or mumps", "#fbbf24"), ("Rapid, rock hard, facial palsy, older age", "Malignancy", "#ef4444"))):
        y = 88 + i * 43
        p.append(_box(380, y, 228, 32, a, c, 10.5) + _arr(611, y + 16, 634, y + 16) + _box(638, y, 226, 32, b, c, 10.5))
    p.append(_t(450, 390, "The smaller the gland, the greater the chance that its tumor is malignant (DMR p870)", _YEL, 11.5) + _t(450, 414, "First question: does it swell at meals?", _WHT, 11.5) + '</svg>')
    return "".join(p)


def _svg_m23_classification():
    p = _open14(450, "EIGHT GROUPS OF SALIVARY GLAND DISORDERS (TOM p629, DMR p867)")
    p.append(_box(300, 50, 300, 36, "SALIVARY GLAND DISORDERS", _YEL, 13))
    items = (("DEVELOPMENTAL", "Aberrancy, aplasia, atresia, accessory lobe, Stafne's defect", "#38bdf8"), ("FUNCTIONAL", "Sialorrhea, xerostomia", "#10b981"), ("OBSTRUCTIVE", "Sialolith, mucus plug, stricture", "#f59e0b"), ("CYSTS", "Mucocele, ranula, duct cyst", "#22d3ee"),
             ("ASYMPTOMATIC ENLARGEMENT", "Sialosis, allergic, malnutrition", "#a78bfa"), ("INFECTION", "Mumps, CMV, acute and chronic bacterial", "#fbbf24"), ("AUTOIMMUNE", "Sjogren's, Mikulicz's disease", "#f472b6"), ("NEOPLASMS", "Benign and malignant", "#ef4444"))
    p.append(_line(450, 86, 450, 256, "#64748b", ""))
    for i, (a, b, c) in enumerate(items):
        x, y = 24 + (i % 4) * 216, 118 + (i // 4) * 158
        p.append(_line(x + 102, y - 16, 450, y - 16, "#64748b", "") + _line(x + 102, y - 16, x + 102, y, "#64748b", ""))
        p.append(f'<rect x="{x}" y="{y}" width="204" height="102" rx="8" fill="{_PANEL}" stroke="{c}" stroke-width="1.8"/>' + _t(x + 102, y + 26, a, c, 11.5, weight="700") + _wrap(x + 102, y + 50, [b], 30, 11, 16))
    p.append(_t(450, 406, "Ducts: sialogram. Function: technetium scan. Solid or cystic: ultrasound. Stone or bone: CT. Tumor: MRI.", _YEL, 11.5) + _t(450, 430, "DMR adds lymphoepithelial and branchial cysts, Frey's syndrome and salivary fistula", _WHT, 11) + '</svg>')
    return "".join(p)


def _svg_m23_sialography():
    return _m12("NORMAL SIALOGRAMS (DMR p872-874)",
                [("PAROTID", _tree23, [("Tree in winter", _YEL), "Duct 1 to 2 mm, tapers gradually"]), ("SUBMANDIBULAR", _bush23, [("Bush in winter", _YEL), "Duct 3 to 4 mm, narrows abruptly"]),
                 ("THE METHOD", lambda x, y: f'<rect x="{x - 90}" y="{y - 40}" width="70" height="22" rx="4" fill="#0b1329" stroke="#cbd5e1" stroke-width="2"/><rect x="{x - 62}" y="{y - 37}" width="40" height="16" fill="#7dd3fc"/>' + _path(f"M{x - 20} {y - 29} Q{x + 10} {y - 29} {x + 22} {y}", "#7dd3fc", 3) + _path(f"M{x + 22} {y} Q{x + 40} {y + 20} {x + 64} {y + 24}", "#fde68a", 8) + _oval(x + 74, y + 30, 20, 26, "#fbbf24", "#78350f", 1.2) + _path(f"M{x + 14} {y - 40} L{x + 26} {y + 34}", "#f9a8d4", 6), ["Contrast is instilled backwards into the duct", ("Plain film first", _GRN)])],
                [("Not in active infection", "#ef4444"), ("Not in contrast allergy", "#ef4444"), ("Not with a stone in the distal duct", "#f59e0b")],
                [("Oil contrast: dense, but may leave granuloma. Water contrast: diluted by saliva, poor peripheral filling (DMR p873)", _WHT)])


def _svg_m23_signs():
    def stone(x, y):
        return _tree23(x, y, 3) + _path(_pt22("M -46 7 Q -20 2 20 -4", x, y), "#f8fafc", 9) + _oval(x - 48, y + 8, 9, 5, "#1e293b", "#fbbf24", 1.6)
    def saus(x, y):
        r = _field(x, y, 184, 126, "#1e293b") + _duct23(x, y, 3)
        return r + "".join(_oval(x + a, y + b, 11, 7, "#f8fafc", "none", 0) for a, b in ((-70, 11), (-44, 7), (-18, 2), (8, -2))) + "".join(_path(f"M{x + a} {y + b} L{x + c} {y + d}", "#e2e8f0", 2.4) for a, b, c, d, m in _BR23 if m)
    snow = lambda x, y: _tree23(x, y, 3, False, 0.6) + _dots([(x + a, y + b) for a, b in _TIP23 + [(18, -20), (40, 0), (60, 32), (4, 18), (-24, -30), (66, -44), (36, 40), (-20, 34), (44, -22), (22, 22)]], 4)
    return _m12("FOUR PATHOLOGICAL SIALOGRAMS (DMR p874-876)",
                [("STONE", stone, [("Filling defect", _YEL), "Duct is wide behind it"]), ("SIALODOCHITIS", saus, [("Sausage link", _YEL), "Main duct: narrow, wide, narrow"]), ("SJOGREN'S, SIALADENITIS", snow, [("Dots and blobs", _YEL), "Main duct usually normal"]), ("TUMOR", _ball23, [("Ball in hand", _YEL), "Ducts bend round the mass"])],
                [("Balloon catheter: dilates", "#10b981"), ("Dormia basket: pulls out stones", "#38bdf8"), ("Emptying film: retention", "#f59e0b")],
                [("Sialadenitis: the acinus is dilated. Sjogren's: the dye leaks through a weak duct wall and stays (DMR p875)", _WHT)])


def _ball23(x, y):
    r = _field(x, y, 184, 126, "#1e293b") + _path(f"M{x - 86} {y + 14} Q{x - 60} {y + 12} {x - 42} {y + 4}", "#f8fafc", 3.5) + _oval(x + 18, y, 30, 27, "#334155", "#64748b", 1)
    for k, sw in ((36, 2.6), (44, 2), (52, 1.5)):
        r += _path(f"M{x - 42} {y + 4} Q{x - 30} {y - k} {x + 18} {y - k} Q{x + 50} {y - k} {x + 58} {y - 16}", "#e2e8f0", sw) + _path(f"M{x - 42} {y + 4} Q{x - 24} {y + k} {x + 18} {y + k} Q{x + 50} {y + k} {x + 60} {y + 18}", "#e2e8f0", sw)
    return r


def _svg_m23_scintigraphy():
    p = _open14(430, "SCINTIGRAPHY AND ULTRASOUND (DMR p876-878)")
    p.append(_panel(24, 50, 340, 300, "TIME ACTIVITY CURVE") + _path("M60 90 V300 H346", "#94a3b8", 1.5) + _path("M60 296 L84 250 Q150 150 240 118 L250 116 Q258 220 300 250 L340 262", "#38bdf8", 3) + _line(84, 90, 84, 300, "#64748b") + _line(250, 90, 250, 300, "#64748b"))
    p.append(_t(72, 82, "1", _YEL, 12, weight="700") + _t(166, 104, "2 concentration", _YEL, 11, weight="700") + _t(302, 104, "3 washout", _YEL, 11, weight="700") + _t(268, 134, "lemon", _GRN, 11, "start") + _t(204, 320, "time", "#94a3b8", 10.5) + _t(194, 340, "1 = flow phase, 15 to 20 seconds", _WHT, 11))
    p.append(_panel(374, 50, 250, 300, "PERTECHNETATE SCAN") + _face(499, 180, 1.35, "#1e293b") + _glow(444, 206, 15, 24, "#38bdf8", 0.8) + _glow(554, 206, 15, 24, "#38bdf8", 0.8) + _glow(476, 246, 11, 8, "#38bdf8", 0.7) + _glow(522, 246, 11, 8, "#38bdf8", 0.7) + _oval(554, 226, 11, 11, "#fde047", "#ef4444", 2.5))
    p.append(_t(499, 296, "Hot nodule that stays after lemon:", _WHT, 11) + _t(499, 316, "Warthin's tumor or oncocytoma", _YEL, 11.5, weight="700") + _t(499, 336, "Most other tumors are cold", "#7dd3fc", 11))
    p.append(_panel(634, 50, 242, 300, "ULTRASOUND") + _path("M680 88 H830 L862 250 H648 Z", "#475569", 1, "#1e293b") + _oval(755, 144, 14, 6, "#f8fafc", "#cbd5e1", 1) + '<path d="M741 150 H769 L776 250 H734 Z" fill="#020617"/>' + _t(755, 124, "stone", _YEL, 10.5) + _t(755, 216, "shadow", "#94a3b8", 10.5))
    p.append(_wrap(755, 280, [("No radiation; solid or cystic", _GRN), "The ramus hides the deep lobe"], 34, 11, 17) + _t(450, 382, "Tc 99m pertechnetate, 10 to 20 mCi: the test of function. Ultrasound: the test of structure.", _WHT, 11.5) + _t(450, 406, "Both may be done in acute infection, when a sialogram may not", _GRN, 11.5) + '</svg>')
    return "".join(p)


def _svg_m23_ct_mri():
    p = _open14(440, "AXIAL ANATOMY OF THE PAROTID AND CHOICE OF SCAN (DMR p879-881)")
    p.append(_panel(24, 50, 470, 320, "AXIAL SECTION, FACE TO THE LEFT"))
    x, y = 270, 206
    p.append(_path(f"M{x - 60} {y - 20} Q{x - 10} {y - 50} {x + 60} {y - 100} Q{x + 130} {y - 70} {x + 140} {y + 10} Q{x + 130} {y + 80} {x + 40} {y + 96} Q{x - 50} {y + 92} {x - 90} {y + 66} Q{x - 20} {y + 40} {x - 60} {y - 20} Z", "#cbd5e1", 1.5, "#64748b"))
    p.append(f'<rect x="{x - 130}" y="{y - 26}" width="122" height="30" rx="13" fill="#e2e8f0" stroke="#475569"/><rect x="{x - 170}" y="{y + 12}" width="142" height="32" rx="14" fill="#9f1239" stroke="#4c0519"/>')
    p.append(_t(x - 70, y - 6, "ramus", "#0b1329", 11, weight="700") + _t(x - 100, y + 32, "masseter", "#fecdd3", 11, weight="700") + _path(f"M{x + 120} {y + 26} Q{x + 40} {y + 20} {x - 10} {y + 52} L{x - 60} {y + 62}", "#fde047", 3, dash="7,4") + _oval(x + 14, y + 18, 10, 9, "#2563eb", "#dbeafe", 1.5) + _oval(x + 58, y + 62, 24, 18, "#f59e0b", "#78350f", 2))
    p.append(_t(x + 66, y - 40, "DEEP LOBE", _WHT, 11, weight="700") + _t(x + 86, y - 2, "facial nerve", "#fde047", 10.5) + _t(x + 58, y + 66, "mass", "#0b1329", 10.5) + _t(x - 14, y + 84, "SUPERFICIAL", _WHT, 10.5, weight="700") + _t(116, 296, "retromandibular vein", "#93c5fd", 10.5) + _line(168, 290, x + 6, y + 24, "#64748b", "3,3"))
    p.append(_t(258, 350, "The nerve plane divides the superficial lobe from the deep lobe", _WHT, 11))
    p.append(_panel(506, 50, 370, 320, "WHICH SCAN?") + _wrap(691, 94, [("CT: bone, calcified stones, inflammation", "#38bdf8"), "Ionizing; restorations scatter", ("MRI: tumors before surgery", _GRN), "Not with pacemaker, metal clips or claustrophobia", ("T1 and T2: parotid is brighter than muscle and darker than fat", _YEL), ("Dark on both: calcification, fast blood flow, fibrous tissue", _YEL), ("Neither shows function", _RED)], 46, 11.5, 18, 12))
    p.append(_t(450, 400, "Signal void in a parotid mass means calcification and favors pleomorphic adenoma (DMR p880, p891)", _YEL, 11.5) + '</svg>')
    return "".join(p)


def _svg_m23_developmental():
    p = _open14(440, "DEVELOPMENTAL DISORDERS (TOM p629-630)")
    p.append(_panel(24, 50, 420, 330, "ACCESSORY LOBE AND FISTULA OPENINGS"))
    x, y, s = 246, 206, 2.0
    p.append(_prof(x, y, s) + _pg23(x, y, s) + _path(f"M{x - 32} {y + 18} L{x - 72} {y + 26}", "#fde68a", 4) + _oval(x - 52, y + 10, 14, 8, "#fb923c", "#78350f", 1.2) + _oval(x + 52, y + 4, 5, 5, "#ef4444", "#fff", 1.2) + _oval(x + 8, y - 6, 5, 5, "#ef4444", "#fff", 1.2))
    for tx, ty, a, b, q, c in ((92, 178, x - 60, y + 6, "accessory lobe", "#fdba74"), (94, 262, x - 66, y + 28, "Stensen's duct", _WHT), (394, 300, x + 54, y + 8, "behind the pinna", _RED), (100, 116, x + 6, y - 8, "in front of tragus", _RED)):
        p.append(_t(tx, ty, q, c, 10.5, weight="700") + _line(tx + (46 if tx < 200 else -46), ty + (4 if tx < 200 else -12), a, b, "#64748b", "3,3"))
    p.append(_t(234, 364, "Accessory lobe: commonest anomaly, up to 20 percent", _YEL, 11.5))
    p.append(_panel(456, 50, 420, 330, "THE OTHERS"))
    for i, (a, b, c) in enumerate((("ABERRANCY", "Gland tissue where it is not normally found", "#38bdf8"), ("APLASIA", "Gland absent: dry mouth, caries. Gruber, 1885", "#ef4444"), ("HYPERPLASIA", "Palatal lump like a tumor: excise for microscopy", "#f59e0b"), ("ATRESIA", "Newborn, swelling within 2 or 3 days", "#a78bfa"), ("ACCESSORY DUCTS AND LOBES", "Extra tissue on the masseter", "#fb923c"))):
        p.append(_oval(484, 104 + i * 54, 9, 9, c, "none", 0) + _t(504, 101 + i * 54, a, c, 11.5, "start", "700") + _t(504, 119 + i * 54, b, _WHT, 11, "start"))
    p.append(_t(450, 412, "Rampant caries and a dry mouth in a child who takes no drugs: count the glands on imaging", _YEL, 11.5) + '</svg>')
    return "".join(p)


def _svg_m23_stafne():
    lat = lambda x, y: _mand22(x, y) + _path(_pt22("M 52 -8 Q 30 14 -60 14", x, y), "#fde047", 2.5, dash="6,3") + _oval(x + 38, y + 32, 15, 9, "#0b1329", "#f8fafc", 3)
    cross = lambda x, y: _path(_pt22("M -20 -54 Q 0 -60 18 -54 L 24 -10 L 14 14 Q 4 22 14 36 L 8 56 Q -14 58 -24 44 Z", x, y), "#f8fafc", 4, "#475569") + _oval(x - 2, y + 2, 5, 5, "#fde047", "#713f12", 1) + _oval(x + 30, y + 24, 20, 15, "#fbbf24", "#78350f", 1.3) + _t(x + 68, y + 28, "gland", _YEL, 10.5) + _t(x - 44, y + 5, "canal", "#fde047", 10.5) + _t(x + 52, y - 38, "lingual", "#94a3b8", 10.5)
    rad = lambda x, y: _tooth(x, y - 14, 46, s=1.5) + _oval(x, y + 48, 17, 13, "#0b1329", "#e2e8f0", 1.6) + _oval(x, y - 30, 6, 6, "#1e293b", "none", 0)
    return _m12("STAFNE'S DEFECT, THE STATIC BONE CAVITY (TOM p631)",
                [("ON THE FILM", lat, [("Below the canal, near the angle", _YEL), "Round or ovoid, 1 to 3 cm"]), ("CROSS SECTION", cross, ["Gland tissue lies in a dent of the lingual plate", ("Thick wall gives a dense border", _YEL)]), ("NOT THIS: RADICULAR CYST", rad, [("Attached to a carious tooth", _RED), "Stafne: tooth is sound"])],
                [("Described by Stafne, 1942", "#38bdf8"), ("Asymptomatic", "#10b981"), ("No treatment", "#10b981")],
                [("Synonyms: static bone cavity, lingual mandibular bone cavity, latent bone cyst", _WHT)])


def _svg_m23_sialorrhea():
    return _flow16("SIALORRHEA: CLIMB THE LADDER SLOWLY (TOM p631-632)",
                   [("OBSERVE", "Infants: poor swallowing, not overproduction", "#38bdf8"), ("ORAL MOTOR TRAINING", "At least six months before any surgery", "#10b981"), ("BIOFEEDBACK", "Teaches the patient to swallow", "#10b981"),
                    ("LOCAL FACTORS", "Remove what irritates the mouth", "#fbbf24"), ("ATROPINE", "0.4 mg every 4 to 6 hours", "#f59e0b"), ("SURGERY", "Duct relocation, gland removal, neurectomy", "#ef4444")],
                   [("Atropine: not in asthma, glaucoma or synechia", _RED), ("Causes: lithium, cholinergic agonists, mercury and other metals. Driven by the parasympathetic system.", _WHT)])


def _svg_m23_xerostomia():
    p = _open14(450, "XEROSTOMIA: CAUSES AROUND A DRY MOUTH (TOM p632-633)")
    p.append(_mouth19(450, 212, _tng(450, 230, 0.9, "#c2566e", False) + "".join(_path(f"M{450 + a} {214 + b} L{450 + a + c} {214 + b + d}", "#4c0519", 1.6) for a, b, c, d in ((-22, -6, 14, 6), (10, -2, 14, -6), (-26, 18, 16, 4), (8, 20, 18, 2), (-10, 34, 18, 4))) + _glow(424, 236, 7, 5, "#f8fafc", 0.9) + _glow(472, 250, 6, 5, "#f8fafc", 0.9), 104) + _dots([(424, 180), (446, 180), (468, 180)], 3.5, "#713f12"))
    for x, y, a, b, c in ((24, 60, "DRUGS", "About 500; mostly antimuscarinic", "#ef4444"), (24, 170, "RADIATION", "Parotid first; serous before mucus", "#f59e0b"), (24, 280, "SYSTEMIC DISEASE", "Sjogren's, diabetes, dehydration", "#a78bfa")):
        p.append(f'<rect x="{x}" y="{y}" width="280" height="82" rx="8" fill="{_PANEL}" stroke="{c}" stroke-width="1.6"/>' + _t(x + 140, y + 30, a, c, 12.5, weight="700") + _t(x + 140, y + 55, b, _WHT, 11) + _arr(x + 284, y + 41, 338, 190 + (y - 170) // 4, c))
    for y, a, b, c in ((60, "MUCOSA", "Dry, pale, thin; tongue blade sticks", "#f9a8d4"), (170, "TEETH AND TONGUE", "More caries; fissured tongue; candida", "#fbbf24"), (280, "SALIVA LEFT", "Foamy, thick and ropey", "#7dd3fc")):
        p.append(f'<rect x="596" y="{y}" width="280" height="82" rx="8" fill="{_PANEL}" stroke="{c}" stroke-width="1.6"/>' + _t(736, y + 30, a, c, 12.5, weight="700") + _t(736, y + 55, b, _WHT, 11) + _arr(562, 190 + (y - 170) // 4, 592, y + 41, c))
    p.append(_t(450, 312, "CAUSES on the left", _WHT, 11) + _t(450, 330, "SIGNS on the right", _WHT, 11) + _t(450, 400, "Xerostomia is a feeling of dryness: a sign of salivary gland dysfunction", _YEL, 12) + _t(450, 426, "First question to ask: which medicines do you take?", _GRN, 11.5) + '</svg>')
    return "".join(p)


def _svg_m23_xero_mgmt():
    return _flow16("XEROSTOMIA CARE IN FOUR MOVES (TOM p633)",
                   [("REMOVE THE CAUSE", "Stop or change the drug", "#ef4444"), ("STIMULATE", "Sugar-free gum and candy, no citric acid", "#10b981"), ("SUBSTITUTE", "Carboxymethyl or hydroxyethyl cellulose solutions", "#38bdf8"), ("PROTECT", "Guard the teeth from caries", "#fbbf24")],
                   [("Pilocarpine 5 mg three times a day, lasts 3 hours, not in asthma", _YEL), ("Bromhexine 8 mg TDS; anethole trithione 25 mg, 1 to 2 tablets TDS", _WHT), ("Substitutes are viscous, costly and give no protection", _RED)], per=4)


def _svg_m23_sialolith():
    p = _open14(440, "SIALOLITHIASIS (TOM p633-634)")
    p.append(_panel(24, 50, 300, 320, "STONE IN WHARTON'S DUCT") + _oval(246, 230, 52, 40, "#fbbf24", "#78350f", 1.5) + _path("M204 214 Q170 180 148 172", "#fde68a", 17) + _path("M136 166 Q104 150 70 146", "#fde68a", 6) + _oval(142, 168, 13, 8, "#f8fafc", "#64748b", 1.5) + _oval(142, 168, 7, 4, "none", "#94a3b8", 1))
    p.append(_t(74, 130, "orifice", _WHT, 10.5) + _t(138, 144, "stone", _YEL, 11, weight="700") + _t(230, 168, "dilated duct", "#fde68a", 10.5) + _t(246, 234, "gland swells", "#422006", 11, weight="700") + _wrap(174, 308, [("Pain and swelling at meals that settle afterwards", _YEL)], 40, 11.5, 17))
    p.append(_panel(334, 50, 262, 320, "TWO-SWAB TEST") + _tng(465, 196, 1.5, mid=False))
    p.append(f'<rect x="374" y="190" width="52" height="24" rx="10" fill="#7dd3fc" stroke="#e2e8f0"/><rect x="504" y="190" width="52" height="24" rx="10" fill="#f8fafc" stroke="#e2e8f0"/>' + _t(400, 206, "wet", "#0b1329", 11, weight="700") + _t(530, 206, "dry", "#0b1329", 11, weight="700") + _wrap(465, 312, ["Lemon on the tongue, a swab on each side", ("The dry side has the stone", _YEL)], 44, 11, 17))
    p.append(_panel(606, 50, 270, 320, "WHERE STONES FORM"))
    for i, (a, v, c) in enumerate((("Submandibular", 83, "#f59e0b"), ("Parotid", 10, "#fbbf24"), ("Sublingual", 7, "#38bdf8"))):
        p.append(_t(622, 104 + i * 58, f"{a} {v} percent", c, 11.5, "start", "700") + f'<rect x="622" y="{112 + i * 58}" width="{round(v * 2.8)}" height="18" rx="4" fill="{c}"/>')
    p.append(_wrap(741, 296, [("Hydroxyapatite with octacalcium phosphate, in concentric shells", _WHT)], 38, 11, 17))
    p.append(_t(450, 404, "Stone in the duct hurts more than a stone in the gland", _WHT, 11.5) + '</svg>')
    return "".join(p)


def _svg_m23_sialo_rad():
    occ = lambda x, y: _path(_pt22("M -70 56 Q -76 -56 0 -58 Q 76 -56 70 56 L 48 56 Q 50 -32 0 -34 Q -50 -32 -48 56 Z", x, y), "#cbd5e1", 1.5, "#475569") + f'<g transform="rotate(68 {x - 28} {y + 14})">' + _oval(x - 28, y + 14, 19, 7, "#f8fafc", "#cbd5e1", 1.5) + _oval(x - 28, y + 14, 12, 3.5, "none", "#94a3b8", 1) + '</g>'
    phleb = lambda x, y: "".join(_oval(x + a, y + b, 13, 13, "#cbd5e1", "#f8fafc", 2) + _oval(x + a, y + b, 8, 8, "none", "#64748b", 1.5) + _oval(x + a, y + b, 3.5, 3.5, "#0b1329", "none", 0) for a, b in ((-34, -16), (20, -30), (6, 24)))
    node = lambda x, y: "".join(_oval(x + a, y + b, 13, 11, "#e2e8f0", "#94a3b8", 1) for a, b in ((-22, 0), (-8, -17), (12, -16), (24, 2), (10, 16), (-10, 15), (0, 0)))
    tons = lambda x, y: _dots([(x + a, y + b) for a, b in ((-20, -26), (-4, -34), (12, -20), (-12, -8), (8, 0), (22, -6), (-22, 12), (0, 18), (16, 24), (-6, 34))], 3.6)
    return _m12("SIALOLITH AND ITS LOOK-ALIKES (TOM p634-637, DMR p882-883)",
                [("SIALOLITH", occ, [("Oval or cigar, smooth, laminated", _YEL), "Mandibular occlusal view"]), ("PHLEBOLITH", phleb, [("Round, laminated, dark center", _YEL), "Often many"]), ("CALCIFIED NODE", node, [("Cauliflower outline", _YEL)]), ("TONSILLOLITH", tons, [("Many small specks", _YEL)])],
                [("Only the sialolith swells at meals", "#ef4444"), ("Radiolucent stone: filling defect", "#38bdf8"), ("Parotid: film in buccal vestibule", "#f59e0b")],
                [("Near the orifice: incise over the stone. In the gland: remove the gland (TOM p637)", _GRN), ("Take two films at right angles: a root may hide a stone (DMR p871, p883)", _WHT)])


def _svg_m23_obstruction():
    def base(x, y):
        return _oval(x + 62, y, 28, 40, "#fbbf24", "#78350f", 1.3) + _path(f"M{x + 40} {y} H{x - 84}", "#fde68a", 13)
    return _m12("OBSTRUCTION WITHOUT A STONE, AND FISTULA (TOM p637-638, DMR p885)",
                [("MUCUS PLUG", lambda x, y: base(x, y) + _oval(x - 34, y, 14, 6, "#a3e635", "#365314", 1.2), [("Sialolith not yet mineralized", _YEL), "Nothing on the plain film"]),
                 ("STRICTURE", lambda x, y: base(x, y) + f'<path d="M{x - 52} {y - 8} Q{x - 34} {y + 3} {x - 16} {y - 8} Z M{x - 52} {y + 8} Q{x - 34} {y - 3} {x - 16} {y + 8} Z" fill="#7f1d1d"/>', [("Scar narrows the duct", _YEL), "Lacrimal probes, then ductoplasty"]),
                 ("DENTURE FLANGE", lambda x, y: base(x, y) + f'<rect x="{x - 72}" y="{y + 9}" width="22" height="52" rx="6" fill="#f9a8d4" stroke="#9d174d"/>' + _arr(x - 40, y + 44, x - 40, y + 14, "#ef4444"), [("Presses on the duct from outside", _YEL), "So can muscle, tumor or node"]),
                 ("EXTERNAL FISTULA", lambda x, y: base(x, y) + _path(f"M{x - 20} {y} L{x - 20} {y - 46}", "#38bdf8", 4) + f'<rect x="{x - 88}" y="{y - 56}" width="120" height="9" fill="#d6a07a"/>' + _dots([(x - 20, y - 62), (x - 30, y - 60), (x - 10, y - 60)], 3, "#7dd3fc"), [("Cheek is wet only at meals", _YEL), "Skin is excoriated"])],
                [("Sialodochitis: sausage-string duct", "#f59e0b"), ("Papilla: ulcerative or fibrotic block", "#ef4444"), ("Internal fistula: opens in the mouth", "#10b981")],
                [("Swelling at meals and no stone on any film: think of these", _WHT)])


def _svg_m23_mucocele():
    ext = lambda x, y: _muc(x, y - 10, 184, 72) + _dome(x, y - 8, 46, 40, "#60a5fa") + _oval(x, y + 6, 40, 20, "#7dd3fc", "none", 0) + _oval(x - 24, y + 48, 16, 9, "#fbbf24", "#78350f", 1) + _path(f"M{x - 16} {y + 42} L{x - 6} {y + 30}", "#fde68a", 4) + _path(f"M{x - 4} {y + 24} L{x + 2} {y + 16}", "#ef4444", 3, dash="2,2") + _dots([(x - 20, y), (x + 4, y - 14), (x + 18, y + 4), (x - 6, y + 8)], 3, "#1e3a8a")
    ret = lambda x, y: _muc(x, y - 10, 184, 72) + _dome(x, y - 8, 42, 34, "#f9a8d4") + _oval(x, y + 6, 34, 22, "#7dd3fc", "#be185d", 5) + _path(f"M{x + 20} {y - 24} L{x + 12} {y - 10}", "#fde68a", 4) + _oval(x + 18, y - 21, 6, 4, "#f8fafc", "#64748b", 1) + _oval(x - 24, y + 48, 16, 9, "#fbbf24", "#78350f", 1) + _path(f"M{x - 16} {y + 42} L{x - 8} {y + 28}", "#fde68a", 4)
    lip = lambda x, y: _lips17(x, y - 4) + _oval(x + 28, y + 16, 13, 11, "#60a5fa", "#dbeafe", 1.5)
    return _m12("MUCOCELE AND SALIVARY DUCT CYST (TOM p638-641, DMR p888)",
                [("EXTRAVASATION: MUCOCELE", ext, [("Torn duct, no epithelial lining", _YEL), "Not a true cyst"]), ("RETENTION: DUCT CYST", ret, [("Blocked duct, epithelial lining", _YEL), "True cyst, older patients"]), ("USUAL PLACE", lip, [("Lower lip, bluish dome, 5 to 10 mm", "#7dd3fc"), "Young patients"])],
                [("Remove the feeding glands too", "#10b981"), ("T1 dark, T2 bright", "#38bdf8"), ("No enhancement inside", "#a78bfa")],
                [("A firm lump of the UPPER lip: think of a tumor first (extra)", _RED)])


def _svg_m23_ranula():
    sim = lambda x, y: _floor23(x, y, _oval(x + 26, y - 4, 27, 17, "#38bdf8", "#dbeafe", 1.5))
    plu = lambda x, y: _floor23(x, y, _oval(x + 26, y - 4, 20, 13, "#38bdf8", "#dbeafe", 1.5) + _path(f"M{x + 28} {y + 6} L{x + 28} {y + 30}", "#38bdf8", 10) + _oval(x + 24, y + 44, 30, 16, "#38bdf8", "#dbeafe", 1.5))
    der = lambda x, y: _floor23(x, y, _oval(x, y + 6, 24, 16, "#fde68a", "#713f12", 1.5))
    return _m12("RANULA (TOM p639-640)",
                [("SIMPLE", sim, [("Above the mylohyoid (red)", "#7dd3fc"), "Blue dome, one side of the frenum"]), ("PLUNGING", plu, [("Passes into the neck", "#7dd3fc"), "Bidigital palpation"]), ("NOT THIS: DERMOID", der, [("Midline, does not glow", _YEL)])],
                [("Looks like a frog's belly", "#10b981"), ("Fluctuant, brilliantly translucent", "#38bdf8"), ("T1 low, T2 very high", "#a78bfa")],
                [("Mucocele of the floor of the mouth, from the sublingual or submandibular ducts", _WHT)])


def _jowl23(x, y, col="#fbbf24", both=True, s=0.95):
    return _face(x, y, s) + "".join(_glow(x + k * 45 * s, y + 20 * s, 14 * s, 26 * s, col, 0.75) for k in ((-1, 1) if both else (1,)))


def _svg_m23_sialosis():
    leaf = lambda x, y: _tree23(x, y, 2.5, True, 0.8)
    rash = lambda x, y: _jowl23(x, y) + _dots([(x - 26, y + 20), (x - 14, y + 26), (x + 16, y + 22), (x + 26, y + 12), (x - 4, y - 40), (x + 12, y - 36)], 3, "#ef4444") + _glow(x - 17, y - 13, 9, 6, "#ef4444", 0.6) + _glow(x + 17, y - 13, 9, 6, "#ef4444", 0.6)
    return _m12("SIALOSIS AND ALLERGIC SIALADENITIS (TOM p641-642)",
                [("SIALOSIS", _jowl23, [("Both parotids, painless, recurrent", _YEL), "More in females"]), ("SIALOGRAM", leaf, [("Leafless tree (TOM)", _YEL), "DMR uses this for a normal gland"]), ("ALLERGIC", rash, [("Drug, rash, conjunctivitis", _RED), "Self-limiting"])],
                [("Cirrhosis, alcoholism", "#f59e0b"), ("Diabetes, thyroid, ovary", "#38bdf8"), ("Anorexia nervosa", "#a78bfa"), ("Potassium up, sodium down", "#10b981")],
                [("Not a tumor and not an inflammation: treat the cause", _WHT)])


def _svg_m23_mumps():
    p = _open14(430, "MUMPS (TOM p642-643)")
    p.append(_panel(24, 50, 300, 310, "BOY OF 5 TO 15 YEARS") + _jowl23(174, 176, "#f59e0b", s=1.35) + _path("M108 168 L96 152", "#fde047", 3) + _path("M240 168 L252 152", "#fde047", 3))
    p.append(_t(174, 292, "Ear lobules pushed up", "#fde047", 11.5) + _t(174, 314, "Rubbery, no pus, red puffy papilla", _WHT, 11) + _t(174, 336, "Second side follows in 24 to 48 hours", _YEL, 11))
    p.append(_panel(334, 50, 262, 310, "TIME LINE"))
    for i, (a, b, c) in enumerate((("Day 0", "Infected saliva, paramyxovirus", "#38bdf8"), ("2 to 3 weeks", "Incubation ends, fever", "#fbbf24"), ("Then", "One parotid, then the other", "#f59e0b"), ("Later", "Look for complications", "#ef4444"))):
        p.append(_oval(362, 108 + i * 62, 8, 8, c, "none", 0) + (_line(362, 118 + i * 62, 362, 160 + i * 62, "#64748b", "") if i < 3 else "") + _t(382, 104 + i * 62, a, c, 11.5, "start", "700") + _t(382, 121 + i * 62, b, _WHT, 11, "start"))
    p.append(_panel(606, 50, 270, 310, "COMPLICATIONS") + _person(664, 206, 1.7) + _glow(664, 124, 11, 11, "#a78bfa", 0.8) + _glow(664, 190, 13, 7, "#f59e0b", 0.9) + _glow(664, 234, 10, 8, "#ef4444", 0.9))
    p.append(_t(726, 122, "brain, ear", "#c4b5fd", 11, "start") + _t(726, 198, "pancreas", "#fbbf24", 11, "start") + _t(726, 236, "testis: orchitis in", _RED, 11, "start") + _t(726, 252, "20 percent of men", _RED, 11, "start"))
    p.append(_t(450, 390, "Vaccine at 12 to 15 months, again at 4 to 5 years", _GRN, 12) + _t(450, 414, "Clear saliva with fever: mumps. Pus: bacteria.", _YEL, 11.5) + '</svg>')
    return "".join(p)


def _svg_m23_acute():
    p = _open14(440, "ACUTE BACTERIAL SIALADENITIS (TOM p643-644)")
    p.append(_panel(24, 50, 420, 320, "ONE HOT, TENDER PAROTID"))
    x, y, s = 246, 206, 2.0
    p.append(_prof(x, y, s) + _glow(x + 4, y + 34, 56, 66, "#ef4444", 0.35) + _pg23(x, y, s, "#ef4444") + _path(f"M{x - 32} {y + 18} L{x - 72} {y + 26}", "#fde68a", 5) + _dots([(x - 78, y + 28), (x - 86, y + 34), (x - 78, y + 40)], 4, "#fef08a"))
    p.append(_t(94, 262, "pus at the duct", "#fef08a", 11, weight="700") + _t(80, 160, "red, warm skin", _RED, 11) + _arr(x + 30, y + 84, x + 40, y + 126, "#f59e0b") + _t(x + 122, y + 122, "neck spaces", "#f59e0b", 10.5) + _arr(x + 46, y + 8, x + 100, y - 14, "#f59e0b") + _t(x + 140, y - 24, "ear canal", "#f59e0b", 10.5) + _arr(x - 6, y + 60, x - 70, y + 104, "#f59e0b") + _t(x - 104, y + 120, "skin", "#f59e0b", 10.5))
    p.append(_panel(456, 50, 420, 320, "WHY, WHO, WHAT TO DO") + _wrap(666, 94, [("Germs climb the duct when flow is low or blocked", _WHT), ("Penicillin resistant Staphylococcus aureus, Streptococcus viridans", _YEL), ("After surgery: day 5 to 7", _YEL), ("Culture the pus", "#38bdf8"), ("Hydrate the patient", _GRN), ("Parenteral antibiotics at once", _GRN), ("Drain if it does not settle", _GRN)], 48, 12, 19, 13))
    p.append(_t(450, 402, "NO sialogram in the acute stage (DMR p885)", _RED, 12.5, weight="700") + _t(450, 424, "An elderly dehydrated patient can die of it", _WHT, 11) + '</svg>')
    return "".join(p)


def _svg_m23_chronic():
    ect = lambda x, y: _tree23(x, y, 10) + _dots([(x + a, y + b) for a, b in _TIP23], 6)
    sau = lambda x, y: _field(x, y, 184, 126, "#1e293b") + _duct23(x, y, 3) + "".join(_oval(x + a, y + b, 13, 8, "#f8fafc", "none", 0) for a, b in ((-68, 11), (-36, 5), (-4, 0), (24, -5)))
    hard = lambda x, y: _floor23(x, y, _oval(x + 50, y + 34, 26, 18, "#a16207", "#fde68a", 2.5) + _oval(x + 40, y + 28, 5, 4, "#f8fafc", "#64748b", 1))
    return _m12("CHRONIC SIALADENITIS: TWO FORMS (TOM p644-645)",
                [("CHRONIC BACTERIAL", ect, [("Ectasias and a wide main duct", _YEL), "Parotid, child of 3 to 5 years"]), ("CHRONIC SCLEROSING", sau, [("Sausage link, no terminal branches", _YEL)]), ("KUTTNER'S DISEASE", hard, [("Hard submandibular mass", "#fbbf24"), "After stones and infection; feels like a tumor"])],
                [("Streptococcus viridans, E. coli, Proteus", "#ef4444"), ("Intraductal erythromycin or tetracycline", "#10b981"), ("15 mg/mL", "#38bdf8")],
                [("Minimal pain, one side, flecks of pus; last steps are duct ligation and gland removal", _WHT)])


def _svg_m23_sjogren():
    p = _open14(460, "SJOGREN'S SYNDROME: THE TRIAD (TOM p646)")
    p.append(_path("M450 96 L250 330 L650 330 Z", "#a78bfa", 2.5, "#17203d"))
    p.append(_oval(450, 100, 66, 40, "#101a33", "#38bdf8", 2) + _path("M414 100 Q450 74 486 100 Q450 126 414 100 Z", "#1e293b", 1.5, "#f8fafc") + _oval(450, 100, 11, 11, "#1e3a8a", "none", 0) + _path("M418 96 L436 100 M464 100 L484 96", "#ef4444", 1.6))
    p.append(_oval(250, 326, 66, 56, "#101a33", "#ef4444", 2) + _tng(250, 328, 0.75, "#dc2626", False) + _path("M236 310 L262 316 M234 330 L264 334 M240 348 L260 346", "#7f1d1d", 2))
    p.append(_oval(650, 326, 66, 56, "#101a33", "#fbbf24", 2) + "".join(_path(f"M{618 + i * 16} 366 L{614 + i * 18} 304", "#d6a07a", 9) + _oval(616 + i * 17, 334, 7, 7, "#ef4444", "#7f1d1d", 1) for i in range(5)))
    p.append(_t(450, 160, "DRY EYES", "#38bdf8", 12.5, weight="700") + _t(250, 402, "DRY MOUTH, red lobulated tongue", _RED, 11.5, weight="700") + _t(650, 402, "RHEUMATOID ARTHRITIS", _YEL, 11.5, weight="700"))
    p.append(_wrap(450, 214, [("PRIMARY = eyes + mouth", "#7dd3fc"), ("SECONDARY = plus a connective tissue disease", _YEL), "Lymphocytes round the ducts destroy the gland"], 34, 11.5, 17, 9))
    p.append(_wrap(126, 100, [("Primary: HLA-B8, DR3", "#7dd3fc"), ("Secondary: HLA-B8, DR4, BW44", _YEL)], 30, 11.5, 17, 9) + _wrap(774, 100, [("About 90 percent are females", _WHT), "Henrik Sjogren, 1933", ("Severe cervical caries, clicking speech", _RED)], 28, 11.5, 17, 9))
    p.append(_t(450, 438, "Sandy eyes, burning mouth and new cervical caries: do a Schirmer test before new crowns (scene is extra)", _WHT, 11) + '</svg>')
    return "".join(p)


def _svg_m23_sjogren_dx():
    p = _open14(440, "SJOGREN'S SYNDROME: THE TESTS (TOM p647, DMR p887)")
    p.append(_panel(24, 50, 270, 320, "SCHIRMER TEST") + _path("M70 130 Q159 76 248 130 Q159 178 70 130 Z", "#d6a07a", 3, "#f8fafc") + _oval(159, 128, 24, 24, "#1e3a8a", "none", 0) + '<rect x="196" y="140" width="20" height="130" fill="#fef9c3" stroke="#a16207"/><rect x="197" y="141" width="18" height="24" fill="#7dd3fc"/>' + "".join(_path(f"M216 {152 + i * 14} h7", "#cbd5e1", 1.2) + _t(238, 156 + i * 14, str(i * 5), "#cbd5e1", 9.5) for i in range(1, 8)))
    p.append(_t(104, 222, "strip in the", _WHT, 11) + _t(104, 238, "lower lid", _WHT, 11) + _wrap(159, 300, [("Below 5 mm in 5 minutes (text)", _YEL), ("Below 8 mm (Table 23.1)", "#fdba74")], 40, 11.5, 17))
    p.append(_panel(304, 50, 300, 320, "SIALOGRAM") + _tree23(454, 162, 3, False, 0.6) + _dots([(454 + a, 162 + b) for a, b in _TIP23 + [(18, -20), (40, 0), (60, 32), (4, 18), (-24, -30), (66, -44), (36, 40), (-20, 34), (44, -22), (22, 22), (-30, 26), (34, 12)]], 3.6))
    p.append(_wrap(454, 252, [("Snowstorm with a normal main duct", _YEL), "Also cherry blossom, branchless fruit laden tree", ("Punctate under 1, globular 1 to 2, cavitary over 2 mm", "#7dd3fc")], 44, 11.5, 17, 8))
    p.append(_panel(614, 50, 262, 320, "LIP BIOPSY") + _lips17(745, 136, s=1.1) + _path("M716 158 H774", "#fde047", 3) + _dots([(728, 166), (742, 168), (758, 166)], 4, "#fbbf24"))
    p.append(_wrap(745, 214, [("Minor glands of the lower lip mirror the major glands", _YEL), "Safe and easy to reach", ("Rose Bengal stains the damaged cornea pink", "#f9a8d4")], 36, 11.5, 17, 10))
    p.append(_t(450, 404, "HIV parotid: multiple cysts and diffuse cervical nodes, not dots (DMR p887)", _WHT, 11.5) + '</svg>')
    return "".join(p)


def _svg_m23_mikulicz():
    mik = lambda x, y: _jowl23(x, y) + "".join(_glow(x + k * 26, y - 27, 11, 7, "#fbbf24", 0.85) for k in (-1, 1))
    hee = lambda x, y: _jowl23(x, y) + "".join(_glow(x + k * 17, y - 13, 10, 7, "#ef4444", 0.65) for k in (-1, 1)) + _path(f"M{x + 8} {y + 29} Q{x + 18} {y + 36} {x + 22} {y + 44}", "#ef4444", 3)
    rec = lambda x, y: _jowl23(x, y, "#fb923c", False)
    return _m12("MIKULICZ, HEERFORDT AND RECURRENT PAROTITIS (TOM p648-649)",
                [("MIKULICZ'S DISEASE, 1888", mik, [("Lacrimal and salivary glands, painless", _YEL), "Epimyoepithelial islands"]), ("HEERFORDT'S SYNDROME", hee, [("Uveitis, parotids, facial palsy", _RED), "A form of sarcoidosis"]), ("RECURRENT PAROTITIS", rec, [("Boys, onset at 3 to 4 years", "#fdba74"), "May stop at puberty"])],
                [("Mikulicz: remove surgically", "#f59e0b"), ("Heerfordt: none or corticosteroid", "#10b981"), ("Uveitis comes first", "#ef4444")],
                [("Red eyes with facial palsy and both parotids firm: sarcoid, not cancer (contrast is extra)", _WHT)])


def _svg_m23_tumor_class():
    p = _open14(440, "SALIVARY TUMORS: RISK AND SIZE (TOM p649-650, DMR p893)")
    p.append(_panel(24, 50, 440, 310, "MALIGNANT SHARE BY GLAND (DMR p893)"))
    for i, (a, v, s, c) in enumerate((("Parotid", 20, "20", "#10b981"), ("Submandibular", 60, "50 to 60", "#fbbf24"), ("Minor", 75, "60 to 75", "#f59e0b"), ("Sublingual", 90, "90", "#ef4444"))):
        h = round(v * 2.1)
        p.append(f'<rect x="{60 + i * 100}" y="{306 - h}" width="64" height="{h}" rx="4" fill="{c}"/>' + _t(92 + i * 100, 298 - h, s, c, 12, weight="700") + _t(92 + i * 100, 324, a, _WHT, 11))
    p.append(_line(44, 306, 446, 306, "#94a3b8", "") + _t(244, 346, "percent; smaller gland, bigger danger", "#94a3b8", 10.5))
    p.append(_panel(476, 50, 400, 310, "SPIRO T STAGES (TOM p649)"))
    for x, r, a, b, c in ((536, 24, "T1", "0 to 3 cm", "#10b981"), (636, 42, "T2", "3.1 to 6 cm", "#fbbf24"), (782, 66, "T3", "over 6 cm", "#ef4444")):
        p.append(_oval(x, 176, r, r, "#1e293b", c, 3) + _t(x, 181, a, c, 14, weight="700") + _t(x, 270, b, _WHT, 11.5))
    p.append(_t(676, 300, "T3 also if fixed, ulcerated or with facial palsy", _RED, 11.5) + _t(676, 326, "Joint Committee: T1 2 cm or less, T2 2 to 4, T3 over 4 to 6 cm", "#94a3b8", 11))
    p.append(_t(450, 390, "FIRM: pleomorphic, adenoid cystic, high grade mucoepidermoid. SOFT: Warthin, low grade mucoepidermoid.", _YEL, 11.5) + _t(450, 414, "Ill-defined margin, fat invasion and bone destruction suggest malignancy (DMR p895)", _WHT, 11.5) + '</svg>')
    return "".join(p)


def _svg_m23_pleomorphic():
    lump = lambda x, y: _prof(x, y) + _blob(x + 6, y + 24, 17, "#78350f", "#fbbf24", 1.5)
    dumb = lambda x, y: _ax23(x, y, _path(_pt22("M 4 -26 Q 34 -46 40 -20 Q 26 -10 22 4 Q 48 10 44 34 Q 14 44 -2 26 Q -6 12 8 0 Q 14 -12 4 -26 Z", x, y), "#78350f", 1.5, "#f59e0b") + _t(x - 34, y - 9, "ramus", "#0b1329", 9.5) + _oval(x + 62, y - 6, 9, 13, "#e2e8f0", "#475569", 1))
    return _m12("PLEOMORPHIC ADENOMA (TOM p650-651, DMR p889-891)",
                [("CLINICAL", lump, [("Slow, painless, rubbery, bosselated", _YEL), "Not fixed; women"]), ("DUMBBELL TUMOR", dumb, [("Squeezes between ramus and stylomandibular ligament", _YEL), "Superficial and deep parts"]), ("SIALOGRAM", _ball23, [("Ball in hand", _YEL), "Cold on the scan"])],
                [("Commonest salivary tumor", "#fbbf24"), ("Parotid: 90 (TOM) or 80 percent (DMR)", "#38bdf8"), ("Remove the lobe with the tumor", "#10b981")],
                [("Recurs in 5 to 30 percent (TOM p651) or nearly 50 percent (DMR p889)", _WHT), ("Sudden growth, pain or facial palsy: it has turned malignant", _RED)])


def _svg_m23_warthin():
    scan = lambda x, y: _prof(x, y, 1.0, "#1e293b") + _pg23(x, y, 1.0, "#38bdf8", 0.6) + _oval(x + 12, y + 36, 10, 9, "#fde047", "#ef4444", 2.5)
    return _m12("WARTHIN'S TUMOR AND ONCOCYTOMA (TOM p652-653, DMR p891)",
                [("WARTHIN: MICROSCOPE", lambda x, y: _oc23(x, y, "warthin"), [("Papillae in a cyst, germinal centers", _YEL)]), ("SCAN", scan, [("Hot nodule, lower pole", _YEL), "Both tumors are hot"]), ("ONCOCYTOMA: MICROSCOPE", lambda x, y: _oc23(x, y, "onco"), [("Rows of eosinophilic cells", _YEL)])],
                [("Warthin: men 5 to 1, 1 to 3 cm", "#38bdf8"), ("Doughy, often both sides", "#fbbf24"), ("Oncocytoma: women, 3 to 5 cm", "#f472b6")],
                [("Warthin's tumor is the second commonest benign salivary lesion; oncocytoma is under 1 percent", _WHT)])


def _svg_m23_other_benign():
    f = lambda k: lambda x, y: _oc23(x, y, k)
    return _m12("FOUR LESS COMMON BENIGN TUMORS (TOM p652-653)",
                [("BASAL CELL ADENOMA", f("basal"), [("Baseloid islands in a capsule", _YEL), "Parotid, women over 60"]), ("CANALICULAR ADENOMA", f("canal"), [("Double row strands, party wall", _YEL), "Upper lip, minor glands only"]), ("MYOEPITHELIOMA", f("myo"), [("Spindle or plasmacytoid cells", _YEL), "Parotid and palate"]), ("DUCTAL PAPILLOMA", f("pap"), [("Fronds inside a duct", _YEL), "Three types"])],
                [("Intraductal papilloma", "#f9a8d4"), ("Inverted ductal papilloma", "#f9a8d4"), ("Sialadenoma papilliferum", "#f9a8d4")],
                [("Upper lip nodule over 60 years: more likely canalicular adenoma than mucocele (comparison is extra)", _WHT)])


def _svg_m23_hemangioma():
    baby = lambda x, y: _face(x, y, 0.92, "#8b7a86") + _glow(x + 40, y + 24, 20, 28, "#4f46e5", 0.8) + _dots([(x + 32, y + 14), (x + 44, y + 28), (x + 38, y + 38)], 2.5, "#c7d2fe")
    phleb = lambda x, y: "".join(_oval(x + a, y + b, r, r, "#cbd5e1", "#f8fafc", 2) + _oval(x + a, y + b, r * 0.35, r * 0.35, "#0b1329", "none", 0) for a, b, r in ((-36, -18, 17), (18, -28, 13), (4, 22, 20), (48, 14, 11)))
    mri = lambda x, y: _ax23(x, y, _blob(x + 28, y + 8, 28, "#f8fafc", "#ffffff", 1.5))
    return _m12("HEMANGIOMA OF THE PAROTID (TOM p659, DMR p893)",
                [("INFANT", baby, [("Soft, blue skin, one side", "#a5b4fc"), "Female; 85 percent in the parotid"]), ("PHLEBOLITHS", phleb, [("Radiolucent center", _YEL), "Several, not in a duct"]), ("MRI, T2", mri, [("Very bright on T2", _WHT), "Like muscle on T1; enhances intensely"])],
                [("Commonest non-epithelial tumor", "#a78bfa"), ("Sialolith: one, no dark center", "#f59e0b"), ("Wait first: may go by itself", "#10b981")],
                [("A soft parotid swelling with a birthmark in a baby is a hemangioma", _YEL)])


def _svg_m23_mucoepidermoid():
    mand = lambda x, y: _mand22(x, y) + "".join(_oval(x + a, y + b, rx, ry, "#0b1329", "#f8fafc", 1.8) for a, b, rx, ry in ((-30, 10, 12, 9), (-10, 6, 11, 9), (8, 12, 10, 9), (-20, 22, 9, 6))) + _path(_pt22("M 52 -8 Q 34 34 -64 33", x, y), "#fde047", 2.5, dash="6,3")
    pal = lambda x, y: _pal20(x, y, over=_oval(x + 24, y + 6, 14, 12, "#7c3aed", "#c4b5fd", 1.5))
    return _m12("MUCOEPIDERMOID CARCINOMA (TOM p654-656, DMR p895)",
                [("THREE CELL TYPES", lambda x, y: _oc23(x, y, "muco"), [("Mucus (blue), epidermoid (pink), intermediate (dots)", _YEL)]), ("PERIPHERAL", pal, [("Blue or red painless palatal lump", "#c4b5fd"), "Can pass for a mucocele: biopsy"]), ("CENTRAL", mand, [("Soap bubble or honeycomb above the canal", _YEL), "Premolar-molar, females"])],
                [("One-third of malignant ones", "#fbbf24"), ("Low grade: like pleomorphic", "#10b981"), ("High grade: 50 percent recur", "#ef4444")],
                [("Term from Stewart, Foote and Becker, 1945; 6 to 9 percent of salivary tumors", _WHT)])


def _svg_m23_acinic_adenoid():
    pal = lambda x, y: _pal20(x, y, over=_oval(x - 22, y + 4, 15, 12, "#be123c", "#fecdd3", 1.5))
    return _m12("ACINIC CELL, ADENOID CYSTIC AND PLGA (TOM p656-657, DMR p896)",
                [("ACINIC CELL TUMOR", lambda x, y: _oc23(x, y, "acinic"), [("Cells like normal acini", _YEL), "Tail of the parotid, women 2 to 1"]), ("ADENOID CYSTIC", lambda x, y: _oc23(x, y, "cribriform"), [("Swiss cheese; hugs the nerve", _RED), "Also called cylindroma"]), ("PLGA", pal, [("Palate, mean age 59, females", _YEL), "First described in 1984"])],
                [("Acinic: 8 to 59 percent recur", "#fbbf24"), ("Adenoid cystic: 60 to 92 percent", "#ef4444"), ("Nerve spread: post-contrast MRI", "#38bdf8")],
                [("Pain or facial weakness out of proportion to a small lump: think of adenoid cystic carcinoma", _WHT)])


def _svg_m23_malignant_mixed():
    p = _open14(440, "MALIGNANT MIXED TUMOR AND METASTASIS (TOM p658-659, DMR p895)")
    p.append(_panel(24, 50, 380, 320, "SKIN CANCERS THAT DRAIN TO THE PAROTID"))
    x, y, s = 214, 206, 2.0
    p.append(_prof(x, y, s) + _pg23(x, y, s, "#64748b") + "".join(_oval(x + a, y + b, 8, 8, "#ef4444", "#fecaca", 1.5) for a, b in ((6, 18), (12, 48), (30, 62))))
    for a, b, q, tx, ty in ((50, -104, "scalp", 92, -108), (-26, -56, "temple", -48, -76), (42, -14, "ear", 74, -26)):
        p.append(_oval(x + a, y + b, 8, 6, "#111827", "#f59e0b", 2) + _arr(x + a, y + b + 10, x + 8 + a // 8, y + 8, "#f59e0b") + _t(x + tx, y + ty, q, "#fdba74", 11.5, weight="700"))
    p.append(_t(214, 356, "Mostly melanoma and squamous carcinoma", _YEL, 11.5) + _panel(416, 50, 460, 320, "THREE MALIGNANT MIXED TYPES (DMR p895)"))
    for i, (a, b, c) in enumerate((("CARCINOMA EX MIXED TUMOR", "Carcinoma grows inside an old benign tumor", "#f59e0b"), ("TRUE MALIGNANT MIXED TUMOR", "Both parts are malignant", "#ef4444"), ("METASTASIZING MIXED TUMOR", "Looks benign but spreads", "#a78bfa"))):
        q = 88 + i * 74
        p.append(f'<rect x="432" y="{q}" width="428" height="62" rx="8" fill="#0b1329" stroke="{c}" stroke-width="1.6"/>' + _t(646, q + 25, a, c, 12, weight="700") + _t(646, q + 46, b, _WHT, 11.5))
    p.append(_t(646, 330, "About ten years older than the benign form", _YEL, 11.5) + _t(646, 350, "1 percent of parotid tumors, 7 percent of malignant ones", _WHT, 11))
    p.append(_t(450, 402, "Old slow lump, sudden growth, pain, facial palsy: treat as malignant", _RED, 12) + '</svg>')
    return "".join(p)


def _svg_m23_sialometaplasia():
    ulc = lambda x, y: _pal20(x, y, over=_oval(x + 22, y + 4, 17, 14, "#7f1d1d", "#fde68a", 2.5) + _oval(x + 22, y + 4, 9, 7, "#1c0a0a", "none", 0))
    bone = lambda d, c: lambda x, y: _path(_pt22("M -84 40 L -84 -10 " + d + " L 84 -10 L 84 40 Z", x, y), c, 2.5, "#475569") + _path(f"M{x - 84} {y + 40} H{x + 84}", "#64748b", 2)
    return _m12("NECROTIZING SIALOMETAPLASIA AND PALATAL TUMORS (TOM p659-660)",
                [("CRATER ON THE PALATE", ulc, [("1 to 3 cm, deep, little pain", _YEL), "Males, 4th and 5th decades"]), ("BENIGN TUMOR AND BONE", bone("L -40 -10 Q 0 34 40 -10", "#f8fafc"), [("Saucer-like depression, smooth", _GRN)]), ("MALIGNANT TUMOR AND BONE", bone("L -42 -10 L -34 8 L -26 2 L -18 22 L -8 12 L 0 28 L 10 10 L 20 20 L 28 2 L 36 8 L 42 -10", "#ef4444"), [("Ragged defect", _RED)])],
                [("Cause: ischemia of minor glands", "#ef4444"), ("Heals in 6 to 12 weeks", "#10b981"), ("Biopsy, do not resect", "#38bdf8")],
                [("Minor gland tumors: posterior hard palate, women, often malignant (TOM p659-660, DMR p893)", _WHT)])


REGISTRY.update({
    "om_m23_gland_anatomy": _svg_m23_gland_anatomy, "om_m23_minor_glands": _svg_m23_minor_glands, "om_m23_saliva": _svg_m23_saliva, "om_m23_examination_enlargement": _svg_m23_examination,
    "om_m23_classification_tests": _svg_m23_classification, "om_m23_plain_film_sialography": _svg_m23_sialography, "om_m23_sialographic_signs": _svg_m23_signs, "om_m23_ultrasound_scintigraphy": _svg_m23_scintigraphy,
    "om_m23_ct_mri": _svg_m23_ct_mri, "om_m23_developmental": _svg_m23_developmental, "om_m23_stafne": _svg_m23_stafne, "om_m23_sialorrhea": _svg_m23_sialorrhea, "om_m23_xerostomia_features": _svg_m23_xerostomia,
    "om_m23_xerostomia_management": _svg_m23_xero_mgmt, "om_m23_sialolithiasis_features": _svg_m23_sialolith, "om_m23_sialolithiasis_radiology": _svg_m23_sialo_rad, "om_m23_other_obstruction": _svg_m23_obstruction,
    "om_m23_mucocele_duct_cyst": _svg_m23_mucocele, "om_m23_ranula": _svg_m23_ranula, "om_m23_sialosis_allergic": _svg_m23_sialosis, "om_m23_mumps_cmv": _svg_m23_mumps, "om_m23_acute_bacterial": _svg_m23_acute,
    "om_m23_chronic_sialadenitis": _svg_m23_chronic, "om_m23_sjogren_features": _svg_m23_sjogren, "om_m23_sjogren_diagnosis": _svg_m23_sjogren_dx, "om_m23_mikulicz_uveoparotid": _svg_m23_mikulicz,
    "om_m23_tumor_classification": _svg_m23_tumor_class, "om_m23_pleomorphic_adenoma": _svg_m23_pleomorphic, "om_m23_warthin_oncocytoma": _svg_m23_warthin, "om_m23_other_benign": _svg_m23_other_benign,
    "om_m23_hemangioma": _svg_m23_hemangioma, "om_m23_mucoepidermoid": _svg_m23_mucoepidermoid, "om_m23_acinic_adenoid_adenocarcinoma": _svg_m23_acinic_adenoid,
    "om_m23_malignant_mixed_metastatic": _svg_m23_malignant_mixed, "om_m23_necrotizing_sialometaplasia": _svg_m23_sialometaplasia,
})

LAYMAN_ANALOGIES.update({
    "om_m23_gland_anatomy": {"title": "Three Water Tanks", "analogy": "Three pairs of tanks feed one room. The biggest tank sits by the ear, but the middle one under the jaw does most of the daily work. Each has its own pipe and tap."},
    "om_m23_minor_glands": {"title": "Drip Irrigation", "analogy": "Big pumps flood the field at mealtimes. The minor glands are the drip pipes that keep the soil damp all day."},
    "om_m23_saliva": {"title": "Tap Water With a Pinch of Salt", "analogy": "Saliva is almost all water. The tiny half percent of solids does the digesting, buffering and guarding."},
    "om_m23_examination_enlargement": {"title": "The Hosepipe Question", "analogy": "If a hose bulges only when the tap is opened, the end is blocked. A gland that swells only at meals is the same."},
    "om_m23_classification_tests": {"title": "Map, Meter and Camera", "analogy": "A sialogram is the map of the pipes, the technetium scan is the flow meter, and MRI is the camera that shows the lump."},
    "om_m23_plain_film_sialography": {"title": "Winter Trees", "analogy": "Fill a gland with dye and you see bare branches. The parotid is a tall tree in winter; the submandibular gland is a short bush."},
    "om_m23_sialographic_signs": {"title": "Reading Shapes", "analogy": "Sausages mean a scarred pipe, snow means leaking ends, and a hand holding a ball means something solid is pushing the branches apart."},
    "om_m23_ultrasound_scintigraphy": {"title": "Fill, Hold, Flush", "analogy": "Like testing a cistern: watch it fill, watch it hold, then pull the lemon chain and see if it empties."},
    "om_m23_ct_mri": {"title": "Bone Expert and Flesh Expert", "analogy": "CT is the mason who knows hard things such as bone and stones. MRI is the butcher who knows soft tissue."},
    "om_m23_developmental": {"title": "Building Errors", "analogy": "The builder can forget the tank, forget the pipe, build it in the wrong room or add an extra one."},
    "om_m23_stafne": {"title": "Thumb Print in Clay", "analogy": "Press a thumb into the inside of a clay pot. From the front it looks like a hole, but nothing is missing inside the clay. The gland is the thumb."},
    "om_m23_sialorrhea": {"title": "Overflowing Sink", "analogy": "A sink overflows when the tap is too open or the drain is slow. In most drooling children the drain, which is swallowing, is at fault."},
    "om_m23_xerostomia_features": {"title": "River in Drought", "analogy": "When the river dries, the mud cracks, weeds grow and the banks crumble. In the mouth that is fissures, candida and caries."},
    "om_m23_xerostomia_management": {"title": "Garden in a Dry Season", "analogy": "Find who closed the tap, pump what is left, bring water in buckets, and shade the plants."},
    "om_m23_sialolithiasis_features": {"title": "Pebble in a Garden Hose", "analogy": "At mealtime the pump starts, the pebble blocks the hose and the pipe behind it swells and hurts. When the pump stops, it eases."},
    "om_m23_sialolithiasis_radiology": {"title": "Pearl in Layers", "analogy": "A stone grows like a pearl, one shell over another. That is why the film shows rings."},
    "om_m23_other_obstruction": {"title": "Blocked Without a Pebble", "analogy": "A hose can also be blocked by slime, by a kink or by someone standing on it. Those are the plug, the stricture and the denture flange."},
    "om_m23_mucocele_duct_cyst": {"title": "Burst Pipe or Blocked Pipe", "analogy": "A burst pipe makes a puddle with no walls: the mucocele. A blocked pipe balloons but keeps its own wall: the duct cyst."},
    "om_m23_ranula": {"title": "Frog's Belly Under the Tongue", "analogy": "A frog puffs out a thin, bluish, see-through belly. A ranula does the same under one side of the tongue."},
    "om_m23_sialosis_allergic": {"title": "Overfed, Not Injured", "analogy": "The gland is like a cushion that has been overstuffed. It is bigger, but it is not hot, sore or cancerous."},
    "om_m23_mumps_cmv": {"title": "Uninvited Guest With Luggage", "analogy": "The mumps virus first settles in the parotids, then may carry its bags to the testes, pancreas or brain."},
    "om_m23_acute_bacterial": {"title": "Fish Swimming Upstream", "analogy": "A strong stream keeps fish out. When the saliva stream becomes weak, germs swim up the duct."},
    "om_m23_chronic_sialadenitis": {"title": "Old Drain That Keeps Clogging", "analogy": "Each block and flood leaves the pipe wider and the wall more scarred until the tank turns to stone-hard scar."},
    "om_m23_sjogren_features": {"title": "Guards Who Attack the Fountain", "analogy": "The body's own guards mistake the fountains for enemies and break them, so eyes and mouth run dry."},
    "om_m23_sjogren_diagnosis": {"title": "Blotting Paper", "analogy": "Schirmer's strip is blotting paper hung on the eyelid. A dry eye barely wets it."},
    "om_m23_mikulicz_uveoparotid": {"title": "Two Look-alike Neighbors", "analogy": "Both have full cheeks. One has puffy eyelids and no other trouble; the other has red eyes and a drooping face."},
    "om_m23_tumor_classification": {"title": "Small Shop, Bigger Risk", "analogy": "The big shop has most of the customers but few thieves. The smallest shop has few customers, yet nearly all are thieves. That is the parotid and the sublingual gland."},
    "om_m23_pleomorphic_adenoma": {"title": "Mixed Fruit Bag With a Thin Skin", "analogy": "Many tissues sit in one bag whose skin has bulges. If you only shell out the bag, a bulge stays and grows again."},
    "om_m23_warthin_oncocytoma": {"title": "Warm Bulbs on the Scan", "analogy": "Most lumps are switched-off bulbs. These two stay lit because they hold the tracer and have no pipe to let it out."},
    "om_m23_other_benign": {"title": "Rare Cousins", "analogy": "They belong to the same family as the mixed tumor, but each wears only one kind of clothes, so the microscope tells them apart."},
    "om_m23_hemangioma": {"title": "Sponge Full of Blood", "analogy": "It is soft and blue like a wet sponge. Small pebbles with a hole in the middle may form inside its slow streams."},
    "om_m23_mucoepidermoid": {"title": "Three Workers in One Factory", "analogy": "One worker makes mucus, one makes skin and one can become either. The more mucus workers, the calmer the factory."},
    "om_m23_acinic_adenoid_adenocarcinoma": {"title": "Swiss Cheese on a Wire", "analogy": "Adenoid cystic carcinoma looks like cheese with holes and creeps along nerves the way ivy follows a wire."},
    "om_m23_malignant_mixed_metastatic": {"title": "Quiet Neighbor Turns Violent", "analogy": "A lump that behaved for years suddenly grows, hurts and pulls down the face. Something inside has changed."},
    "om_m23_necrotizing_sialometaplasia": {"title": "Burnt Patch on a Lawn", "analogy": "When water to one patch is cut off, the grass dies and leaves an ugly hole. Leave it alone and it grows back."},
})

FLASHCARDS.update({
    "om_m23_gland_anatomy": [{"q": "When do the parotid and submandibular buds appear?", "a": "Sixth week (TOM p625)."}, {"q": "When does the sublingual bud appear?", "a": "Eighth week (TOM p625)."}, {"q": "Weight of the parotid?", "a": "About 15 grams (TOM p625)."}, {"q": "Where does Stensen's duct open?", "a": "Opposite the upper second molar (TOM p625)."}, {"q": "Which duct has the thinner wall?", "a": "Wharton's duct (TOM p626)."}],
    "om_m23_minor_glands": [{"q": "Main job of the minor glands?", "a": "Keeping the oral mucosa moist (TOM p626)."}, {"q": "Which minor glands are serous?", "a": "Von Ebner's glands (TOM p626)."}, {"q": "Which glands are purely mucus?", "a": "Palatine, glossopalatine and posterior lingual (TOM p626)."}, {"q": "Where are the glands of Blandin and Nuhn?", "a": "Near the apex of the tongue on its inferior surface (TOM p626)."}, {"q": "What do labial glands contain?", "a": "Mucus tubules with serous demilunes (TOM p626)."}],
    "om_m23_saliva": [{"q": "How much saliva is made daily?", "a": "About 1.5 liters (TOM p626)."}, {"q": "Which gland gives the largest share?", "a": "Submandibular, 70 percent (TOM p626)."}, {"q": "Normal pH of saliva?", "a": "6.7 to 7.4 (TOM p626)."}, {"q": "Resting flow rate?", "a": "0.3 to 0.4 mL per minute (TOM p627)."}, {"q": "Who developed the parotid cup?", "a": "Lashley, 1916 (TOM p627)."}],
    "om_m23_examination_enlargement": [{"q": "Direction of milking the parotid?", "a": "From behind forwards (TOM p628)."}, {"q": "Gland or node: which one moves sideways?", "a": "The lymph node (TOM p628)."}, {"q": "Swelling at meals suggests?", "a": "Obstruction (DMR p870)."}, {"q": "Feel of a malignant gland tumor?", "a": "Rock hard (DMR p869)."}, {"q": "Gland size and cancer risk?", "a": "The smaller the gland, the greater the chance of malignancy (DMR p870)."}],
    "om_m23_classification_tests": [{"q": "How many main groups of disorders are there?", "a": "Eight (TOM p629, DMR p867)."}, {"q": "Best test for the ducts?", "a": "Sialography (DMR p872)."}, {"q": "Best test for function?", "a": "Scintigraphy (DMR p877)."}, {"q": "Which test tells solid from cystic without radiation?", "a": "Ultrasonography (DMR p876)."}, {"q": "Best scan before tumor surgery?", "a": "MRI (DMR p880)."}],
    "om_m23_plain_film_sialography": [{"q": "What is sialography?", "a": "Imaging of the ducts after contrast is instilled backwards into them (DMR p872)."}, {"q": "Two contraindications?", "a": "Active infection and allergy to contrast (DMR p873)."}, {"q": "Normal parotid appearance?", "a": "Tree in winter (DMR p873)."}, {"q": "Normal submandibular appearance?", "a": "Bush in winter (DMR p874)."}, {"q": "Normal width of the two main ducts?", "a": "Parotid 1 to 2 mm, submandibular 3 to 4 mm (DMR p873)."}],
    "om_m23_sialographic_signs": [{"q": "Sign of a stone?", "a": "Filling defect with dilatation behind it (DMR p874)."}, {"q": "Sign of sialodochitis?", "a": "Sausage link appearance (DMR p874)."}, {"q": "Sign of an intrinsic tumor?", "a": "Ball in hand (DMR p875)."}, {"q": "What are the dots in sialadenitis?", "a": "Sialectasis of dilated acini (DMR p875)."}, {"q": "Which instrument pulls out a stone?", "a": "Dormia basket (DMR p876)."}],
    "om_m23_ultrasound_scintigraphy": [{"q": "Tracer used in salivary scintigraphy?", "a": "Technetium 99m pertechnetate (DMR p877)."}, {"q": "Dose?", "a": "10 to 20 mCi (DMR p878)."}, {"q": "Three phases of the scan?", "a": "Flow, concentration and washout (DMR p878)."}, {"q": "Two hot tumors?", "a": "Warthin's tumor and oncocytoma (DMR p878)."}, {"q": "What hides the deep lobe on ultrasound?", "a": "The mandibular ramus (DMR p876)."}],
    "om_m23_ct_mri": [{"q": "What is CT best for?", "a": "Bone, calcified stones and inflammatory disease (DMR p879)."}, {"q": "Scan of choice before tumor surgery?", "a": "MRI (DMR p880)."}, {"q": "Parotid signal on T1?", "a": "Brighter than muscle, darker than fat (DMR p880)."}, {"q": "What is dark on both T1 and T2?", "a": "Calcification, rapid blood flow and fibrous tissue (DMR p880)."}, {"q": "Do CT and MRI show function?", "a": "No (DMR p880-881)."}],
    "om_m23_developmental": [{"q": "What is aberrancy?", "a": "Salivary tissue in a place where it is not normally found (TOM p629)."}, {"q": "Who first described aplasia?", "a": "Gruber, 1885 (TOM p629)."}, {"q": "Commonest anomaly?", "a": "Accessory parotid lobe, up to 20 percent (TOM p630)."}, {"q": "When does atresia show?", "a": "Within 2 or 3 days of birth (TOM p630)."}, {"q": "Why excise palatal hyperplasia?", "a": "It looks like a tumor, so it needs microscopy (TOM p630)."}],
    "om_m23_stafne": [{"q": "Year of Stafne's description?", "a": "1942 (TOM p631)."}, {"q": "Site?", "a": "Below the mandibular canal near the angle (TOM p631)."}, {"q": "Size?", "a": "1 to 3 cm (TOM p631)."}, {"q": "Why is the border dense?", "a": "Rays pass tangentially through its thick wall (TOM p631)."}, {"q": "Treatment?", "a": "None (TOM p631)."}],
    "om_m23_sialorrhea": [{"q": "Define sialorrhea.", "a": "Increased salivary secretion (TOM p631)."}, {"q": "Which nervous system drives it?", "a": "Parasympathetic (TOM p631)."}, {"q": "Why do infants drool?", "a": "Poor swallowing, not overproduction (TOM p631)."}, {"q": "Dose of atropine?", "a": "0.4 mg every 4 to 6 hours (TOM p632)."}, {"q": "How long is oral motor training tried?", "a": "At least six months before surgery (TOM p632)."}],
    "om_m23_xerostomia_features": [{"q": "What is xerostomia?", "a": "Subjective dryness of the mouth (TOM p632)."}, {"q": "How many drugs can cause it?", "a": "About 500 (TOM p632)."}, {"q": "Most radiosensitive gland?", "a": "Parotid (TOM p632)."}, {"q": "Which acini go first after radiation?", "a": "Serous before mucus (TOM p632)."}, {"q": "What does the remaining saliva look like?", "a": "Foamy, thick and ropey (TOM p633)."}],
    "om_m23_xerostomia_management": [{"q": "Dose of pilocarpine?", "a": "5 mg three times a day (TOM p633)."}, {"q": "Which disease excludes pilocarpine?", "a": "Asthma (TOM p633)."}, {"q": "Dose of bromhexine?", "a": "8 mg TDS (TOM p633)."}, {"q": "Base of saliva substitutes?", "a": "Carboxymethylcellulose or hydroxyethylcellulose (TOM p633)."}, {"q": "How long does pilocarpine act?", "a": "3 hours (TOM p633)."}],
    "om_m23_sialolithiasis_features": [{"q": "Share of stones in the submandibular gland?", "a": "83 percent (TOM p634, DMR p882)."}, {"q": "Main mineral of a stone?", "a": "Hydroxyapatite (TOM p633)."}, {"q": "Typical symptom?", "a": "Pain and swelling at meals (TOM p634)."}, {"q": "What does a dry swab mean?", "a": "That duct is blocked (TOM p634)."}, {"q": "Which hurts more, duct or gland stone?", "a": "Duct stone (TOM p634)."}],
    "om_m23_sialolithiasis_radiology": [{"q": "Film for a submandibular duct stone?", "a": "Mandibular occlusal view (TOM p634)."}, {"q": "Film for a parotid duct stone?", "a": "Periapical film in the buccal vestibule (TOM p634)."}, {"q": "Look of a calcified node?", "a": "Cauliflower (DMR p883)."}, {"q": "How is a radiolucent stone found?", "a": "As a filling defect on the sialogram (DMR p882)."}, {"q": "Treatment of a stone in the gland?", "a": "Excision of the gland (TOM p637)."}],
    "om_m23_other_obstruction": [{"q": "What is a mucus plug?", "a": "An incompletely mineralized sialolith (TOM p637)."}, {"q": "Two types of papillary obstruction?", "a": "Acute ulcerative and chronic fibrotic (TOM p637)."}, {"q": "What dilates a stricture?", "a": "Lacrimal probes (TOM p637)."}, {"q": "Sialogram of sialodochitis?", "a": "Sausage-string duct (DMR p885)."}, {"q": "When does a parotid fistula leak?", "a": "During meals (TOM p638)."}],
    "om_m23_mucocele_duct_cyst": [{"q": "Why is a mucocele not a true cyst?", "a": "It has no epithelial lining (TOM p638)."}, {"q": "Commonest site?", "a": "Lower lip (TOM p638)."}, {"q": "How is recurrence prevented?", "a": "Remove the feeding minor glands as well (TOM p638-639)."}, {"q": "Cause of a salivary duct cyst?", "a": "Obstruction of the duct (TOM p641)."}, {"q": "Cyst signal on MRI?", "a": "Low on T1, high on T2 (DMR p888)."}],
    "om_m23_ranula": [{"q": "What is a ranula?", "a": "A mucocele of the floor of the mouth (TOM p639)."}, {"q": "What does it look like?", "a": "A blue dome like a frog's belly (TOM p639)."}, {"q": "Transillumination?", "a": "Brilliantly translucent (TOM p640)."}, {"q": "What is a plunging ranula?", "a": "One that extends into the neck (TOM p640)."}, {"q": "Which midline cyst is in the differential?", "a": "Sublingual dermoid, which does not transilluminate (TOM p640)."}],
    "om_m23_sialosis_allergic": [{"q": "Nature of sialosis?", "a": "Non-neoplastic and non-inflammatory enlargement (TOM p641)."}, {"q": "Is it painful?", "a": "No (TOM p641)."}, {"q": "Name three linked diseases.", "a": "Cirrhosis, diabetes and thyroid insufficiency (TOM p641)."}, {"q": "Change in salivary ions?", "a": "Potassium up, sodium down (TOM p642)."}, {"q": "Course of allergic sialadenitis?", "a": "Self-limiting (TOM p642)."}],
    "om_m23_mumps_cmv": [{"q": "Virus of mumps?", "a": "Paramyxovirus (TOM p642)."}, {"q": "Incubation period?", "a": "2 to 3 weeks (TOM p642)."}, {"q": "How often does orchitis occur?", "a": "In 20 percent of adult males (TOM p642)."}, {"q": "Age for vaccination?", "a": "12 to 15 months, repeated at 4 to 5 years (TOM p643)."}, {"q": "What happens to the ear lobule?", "a": "It is raised (TOM p642)."}],
    "om_m23_acute_bacterial": [{"q": "Two usual organisms?", "a": "Staphylococcus aureus and Streptococcus viridans (TOM p643)."}, {"q": "Diagnostic sign at the duct?", "a": "Pus on milking (TOM p643-644)."}, {"q": "When does postoperative parotitis appear?", "a": "5 to 7 days after surgery (TOM p644)."}, {"q": "Is sialography allowed?", "a": "No, not in the acute stage (DMR p885)."}, {"q": "Route of antibiotics in severe cases?", "a": "Parenteral (TOM p644)."}],
    "om_m23_chronic_sialadenitis": [{"q": "Usual age in children?", "a": "3 to 5 years (TOM p645)."}, {"q": "Sialogram of the chronic bacterial type?", "a": "Multiple ectasias with a dilated main duct (TOM p645)."}, {"q": "Intraductal antibiotic strength?", "a": "15 mg/mL (TOM p645)."}, {"q": "What is Kuttner's disease?", "a": "Chronic sclerosing sialadenitis of the submandibular gland (TOM p645)."}, {"q": "Three organisms?", "a": "Streptococcus viridans, E. coli and Proteus (TOM p644)."}],
    "om_m23_sjogren_features": [{"q": "Parts of primary Sjogren's syndrome?", "a": "Dry eyes and dry mouth (TOM p646)."}, {"q": "What is added in the secondary form?", "a": "A connective tissue disease (TOM p646)."}, {"q": "Sex affected?", "a": "Females, about 90 percent (TOM p646)."}, {"q": "HLA types in primary disease?", "a": "B8 and DR3 (TOM p646)."}, {"q": "Look of the tongue?", "a": "Red and lobulated (TOM p646)."}],
    "om_m23_sjogren_diagnosis": [{"q": "Classic sialogram?", "a": "Snowstorm (TOM p647)."}, {"q": "Positive Schirmer test?", "a": "Below 5 mm in 5 minutes in the text; Table 23.1 prints 8 mm (TOM p647)."}, {"q": "Site of biopsy?", "a": "Minor glands of the lower lip (TOM p647)."}, {"q": "What does Rose Bengal show?", "a": "Damaged cornea stained pink (TOM p647)."}, {"q": "Size of globular change?", "a": "1 to 2 mm (DMR p887)."}],
    "om_m23_mikulicz_uveoparotid": [{"q": "Year of Mikulicz's report?", "a": "1888 (TOM p648)."}, {"q": "Biopsy finding in Mikulicz's disease?", "a": "Epimyoepithelial islands (TOM p648)."}, {"q": "Triad of Heerfordt's syndrome?", "a": "Uveitis, parotid swelling and facial palsy (TOM p648)."}, {"q": "It is a form of which disease?", "a": "Sarcoidosis (TOM p648)."}, {"q": "Which comes first, uveitis or parotid swelling?", "a": "Uveitis (TOM p648)."}],
    "om_m23_tumor_classification": [{"q": "Malignant share in the parotid?", "a": "20 percent (DMR p893)."}, {"q": "Malignant share in the sublingual gland?", "a": "90 percent (DMR p893)."}, {"q": "Spiro T1?", "a": "0 to 3 cm (TOM p649)."}, {"q": "Name two soft tumors.", "a": "Warthin's tumor and low grade mucoepidermoid carcinoma (TOM p650)."}, {"q": "Three malignant signs on imaging?", "a": "Ill-defined margin, fat invasion and bone destruction (DMR p895)."}],
    "om_m23_pleomorphic_adenoma": [{"q": "Commonest salivary gland tumor?", "a": "Pleomorphic adenoma (TOM p650)."}, {"q": "Who suggested the term?", "a": "Willis (TOM p650)."}, {"q": "Sialographic sign?", "a": "Ball in hand (TOM p651)."}, {"q": "Hot or cold on the scan?", "a": "Cold (DMR p891)."}, {"q": "Recurrence rate?", "a": "5 to 30 percent (TOM p651); nearly 50 percent (DMR p889)."}],
    "om_m23_warthin_oncocytoma": [{"q": "Other name of Warthin's tumor?", "a": "Adenolymphoma (TOM p652)."}, {"q": "Sex ratio?", "a": "Men 5 to 1 (TOM p652)."}, {"q": "Site of Warthin's tumor?", "a": "Lower pole of the parotid (TOM p652)."}, {"q": "How common is oncocytoma?", "a": "Under 1 percent (TOM p653)."}, {"q": "Technetium scan in both?", "a": "Hot (DMR p878, p891)."}],
    "om_m23_other_benign": [{"q": "Usual oral site of canalicular adenoma?", "a": "Upper lip (TOM p652)."}, {"q": "Its histological sign?", "a": "Double row of cells with party walls (TOM p652)."}, {"q": "Who gets basal cell adenoma?", "a": "Women over 60 (TOM p652)."}, {"q": "Two cell forms of myoepithelioma?", "a": "Spindle and plasmacytoid (TOM p653)."}, {"q": "Three ductal papillomas?", "a": "Intraductal, inverted and sialadenoma papilliferum (TOM p653)."}],
    "om_m23_hemangioma": [{"q": "Commonest non-epithelial salivary tumor?", "a": "Hemangioma (DMR p893)."}, {"q": "Share in the parotid?", "a": "85 percent (DMR p893)."}, {"q": "Usual patient?", "a": "Female infant (DMR p893, TOM p659)."}, {"q": "Signal on T2?", "a": "Very bright (DMR p893)."}, {"q": "What marks a phlebolith?", "a": "Radiolucent center (DMR p893)."}],
    "om_m23_mucoepidermoid": [{"q": "Three cell types?", "a": "Mucus, epidermoid and intermediate (TOM p654)."}, {"q": "Who named the tumor?", "a": "Stewart, Foote and Becker, 1945 (TOM p654)."}, {"q": "Share of malignant salivary tumors?", "a": "One-third (TOM p654)."}, {"q": "Look of the central type?", "a": "Soap bubble or honeycomb above the canal (TOM p656)."}, {"q": "Recurrence of the high grade type?", "a": "50 percent (DMR p895)."}],
    "om_m23_acinic_adenoid_adenocarcinoma": [{"q": "Old name of adenoid cystic carcinoma?", "a": "Cylindroma (TOM p657)."}, {"q": "Its pattern?", "a": "Swiss cheese or cribriform (TOM p657)."}, {"q": "How does it spread?", "a": "Along nerve sheaths (DMR p896)."}, {"q": "Sex ratio of acinic cell tumor?", "a": "Women 2 to 1 (TOM p656)."}, {"q": "Site and mean age of PLGA?", "a": "Palate, 59 years (TOM p657)."}],
    "om_m23_malignant_mixed_metastatic": [{"q": "Three malignant mixed types in DMR?", "a": "Carcinoma ex mixed, true malignant mixed and metastasizing mixed tumor (DMR p895)."}, {"q": "How much older are the patients?", "a": "About ten years older than with the benign form (TOM p658)."}, {"q": "Share of parotid tumors?", "a": "1 percent (TOM p658)."}, {"q": "Which cancers spread to the parotid?", "a": "Melanoma and squamous carcinoma (TOM p659)."}, {"q": "From which skin?", "a": "Scalp, temple and ear (TOM p659)."}],
    "om_m23_necrotizing_sialometaplasia": [{"q": "Cause?", "a": "Ischemia of minor salivary glands (TOM p659)."}, {"q": "Size of the crater?", "a": "1 to 3 cm (TOM p659)."}, {"q": "Healing time?", "a": "Six to twelve weeks (TOM p659)."}, {"q": "Who is affected?", "a": "Males in the 4th and 5th decades (TOM p659)."}, {"q": "Commonest site of minor gland tumors?", "a": "Posterior hard palate (TOM p659-660)."}],
})


# ---------------------------------------------------------------- TOM Chapter 24 with DMR Chapter 31 (maxillary sinus disorders)

_AIR24 = "#0b1329"
_SHP24 = "M -48 -26 L 38 -30 Q 66 -18 60 4 Q 42 32 10 34 Q -26 36 -46 20 Z"


def _sin24(x, y, fill=_AIR24, over="", tooth=True, line="#f8fafc", sw=2):
    """Frontal section of one maxillary sinus: orbit above, nose on the left, molar below."""
    r = _path(_pt22("M -90 -64 L 84 -64 Q 92 0 58 48 L -58 48 L -90 38 Z", x, y), "#94a3b8", 1.2, "#475569")
    r += _oval(x + 10, y - 48, 44, 14, "#1e3a5f", "#cbd5e1", 1.2) + f'<rect x="{x - 88}" y="{y - 40}" width="30" height="72" fill="{_AIR24}" stroke="#94a3b8"/>'
    r += "".join(_oval(x - 78, y + b, 7, 5, "#f9a8d4", "none", 0) for b in (-22, 0, 20))
    r += _path(_pt22(_SHP24, x, y), line, sw, fill) + _path(f"M{x - 59} {y - 17} H{x - 46}", _AIR24, 6)
    if tooth:
        r += _tooth(x + 8, y + 50, 15, up=True, s=0.75)
    return r + over


def _wat24(x, y, left=_AIR24, right=_AIR24, over=""):
    """Water's view outline: orbits, nose and two sinuses."""
    r = _oval(x, y, 78, 64, "#334155", "#94a3b8", 1.5)
    for k, f in ((-1, left), (1, right)):
        r += _oval(x + k * 32, y - 26, 21, 15, "#1e293b", "#e2e8f0", 1.5)
        r += _path(_pt22(f"M {k * 14} -4 L {k * 52} -6 Q {k * 60} 10 {k * 40} 34 Q {k * 22} 38 {k * 14} 22 Z", x, y), "#f8fafc", 1.8, f)
    return r + _path(_pt22("M -8 -18 L 8 -18 L 10 22 L -10 22 Z", x, y), "#cbd5e1", 1, "#1e293b") + _path(f"M{x} {y - 16} V{y + 20}", "#cbd5e1", 1.5) + over


def _svg_m24_development():
    p = _open14(410, "GROWTH OF THE MAXILLARY SINUS (TOM p662, DMR p767)")
    p.append(_panel(24, 50, 440, 290, "FRONTAL OUTLINE, NOSE ON THE LEFT"))
    p.append(_path("M70 90 H410 Q440 200 350 310 H70 Z", "#94a3b8", 1.5, "#334155") + _oval(260, 108, 110, 26, "#1e3a5f", "#cbd5e1", 1.5) + _t(260, 112, "orbit", _WHT, 11) + '<rect x="70" y="140" width="44" height="130" fill="#0b1329" stroke="#94a3b8"/>' + _t(92, 210, "nose", _WHT, 10.5))
    p.append(_path("M124 148 L340 146 Q402 172 380 218 Q330 292 230 296 Q140 292 124 252 Z", "#f8fafc", 2, "#0f1d3d") + _path("M124 150 L318 148 Q352 176 330 214 Q280 258 200 262 Q136 256 124 236 Z", "#fbbf24", 1.8, "#13264d", "5,3") + _path("M124 152 L236 150 Q254 176 232 200 Q180 218 124 208 Z", "#38bdf8", 1.8, "#17346b") + _oval(138, 170, 11, 19, "#1d4ed8", "#a5b4fc", 1.8))
    p.append(_t(168, 174, "birth", "#a5b4fc", 10.5) + _t(208, 194, "2 years", "#38bdf8", 11) + _t(270, 226, "9 years", _YEL, 11) + _t(330, 248, "adult", _WHT, 11) + _path("M112 156 H130", "#ef4444", 6) + _t(180, 142, "ostium stays high", _RED, 10.5))
    p.append(_panel(476, 50, 400, 290, "DATES"))
    for i, (a, b, c) in enumerate((("START", "12 weeks (TOM); 17th day (DMR)", "#a5b4fc"), ("BIRTH", "Slit, no more than 8 mm", "#a5b4fc"), ("2 YEARS", "Half of adult size", "#38bdf8"), ("9 YEARS", "Reaches zygoma and nasal floor", _YEL), ("15 YEARS", "Side growth stops; about 15 ml", _WHT))):
        p.append(_oval(500, 98 + i * 50, 8, 8, c, "none", 0) + _t(518, 95 + i * 50, a, c, 11.5, "start", "700") + _t(518, 112 + i * 50, b, _WHT, 11, "start"))
    p.append(_t(450, 368, "Down growth leaves the opening near the top: poor drainage by gravity", _YEL, 11.5) + _t(450, 392, "Ethmoid: 8 to 15 cells. Frontal: absent in 4 percent. Sphenoid ostium: 2 to 3 mm.", _WHT, 11.5) + '</svg>')
    return "".join(p)


def _svg_m24_anatomy():
    p = _open14(450, "WALLS OF THE MAXILLARY SINUS (TOM p663, DMR p768)")
    p.append(_panel(24, 50, 520, 330, "FRONTAL SECTION, NOSE ON THE LEFT"))
    p.append(_path("M70 86 H470 Q500 200 400 330 H70 Z", "#94a3b8", 1.5, "#475569") + _oval(290, 112, 130, 28, "#1e3a5f", "#cbd5e1", 1.5) + '<rect x="70" y="140" width="66" height="136" fill="#0b1329" stroke="#94a3b8"/>' + "".join(_oval(90, b, 16, 11, "#f9a8d4", "none", 0) for b in (164, 206, 250)))
    p.append(_path("M156 154 L388 148 Q452 172 436 214 Q390 284 280 290 Q180 290 156 258 Z", "#f9a8d4", 5, _AIR24) + _path("M134 176 H160", _AIR24, 11) + "".join(_tooth(a, 330, 46, up=True, s=1.1) for a in (244, 290, 336)))
    p.append(_t(290, 116, "ROOF: orbit, infraorbital nerve", _WHT, 11, weight="700") + _t(290, 216, "air", "#7dd3fc", 12) + _t(218, 178, "ostium, middle meatus", _RED, 10.5) + _t(103, 294, "MEDIAL: nose", _WHT, 10.5) + _t(490, 288, "LATERAL:", _WHT, 10.5, weight="700") + _t(490, 303, "zygoma", _WHT, 10.5) + _t(290, 268, "FLOOR: 1 cm below the nose", _YEL, 10.5, weight="700") + _t(284, 372, "1st and 2nd molars are nearest", _YEL, 11))
    p.append(_panel(556, 50, 320, 330, "KEY FACTS") + _wrap(716, 94, [("Antrum of Highmore; pyramid with a medial base", _WHT), ("3.5 high, 2.5 wide, 3.2 cm front to back", _YEL), ("Pseudostratified ciliated columnar epithelium", "#f9a8d4"), ("FRONT: canine fossa, way in for Caldwell-Luc", "#38bdf8"), ("BACK: pterygopalatine fossa", "#38bdf8"), ("Nerves: infraorbital and superior alveolar", _GRN), ("Lymph: submandibular nodes", _GRN)], 40, 11.5, 17, 12))
    p.append(_t(450, 408, "Functions: lighter skull, resonance, insulation, air conditioning, water conservation, olfaction", _WHT, 11.5) + _t(450, 432, "The sinus and the upper molars share nerves, so one can hurt like the other (extra)", _YEL, 11) + '</svg>')
    return "".join(p)


def _svg_m24_examination():
    p = _open14(430, "EXAMINING THE SINUS (TOM p663-664)")
    p.append(_panel(24, 50, 274, 310, "TRANSILLUMINATION") + _face(161, 172, 1.45, "#1e293b") + _glow(135, 194, 21, 17, "#fde047", 0.85) + _oval(187, 194, 21, 17, "#0b1329", "#64748b", 1.5) + _glow(161, 220, 14, 7, "#fef08a", 0.95))
    p.append(_t(161, 288, "Bright: air, or clear cyst fluid", _YEL, 11) + _t(161, 308, "Dark: pus, solid lesion, thick mucosa", "#94a3b8", 11) + _t(161, 334, "Compare below the inner third of the orbit", _WHT, 10.5))
    p.append(_panel(308, 50, 284, 310, "PROOF PUNCTURE"))
    p.append(_path("M330 90 H570 Q580 200 530 268 H330 Z", "#94a3b8", 1.5, "#475569") + '<rect x="330" y="104" width="78" height="150" fill="#0b1329" stroke="#94a3b8"/>' + _oval(386, 140, 20, 10, "#f9a8d4", "none", 0) + _oval(388, 190, 20, 12, "#f9a8d4", "none", 0) + _path("M416 122 L530 118 Q560 140 546 176 Q520 226 470 232 Q430 232 416 216 Z", "#f8fafc", 2, "#3f4d1f") + _path("M340 240 L450 192", "#38bdf8", 5) + _path("M450 192 L470 184", "#e2e8f0", 3))
    p.append(_t(368, 162, "inferior", "#f9a8d4", 10) + _t(368, 174, "turbinate", "#f9a8d4", 10) + _t(490, 160, "pus", "#fef08a", 11) + _t(450, 288, "Below the inferior turbinate", _YEL, 11) + _t(450, 308, "Aim at the tragus of the same ear", _WHT, 11) + _t(450, 334, "Send for culture and cytology", _GRN, 11))
    p.append(_panel(602, 50, 274, 310, "ORDER") + _wrap(739, 90, [("1. Look at the middle third of the face", _WHT), ("2. Press above the premolars: thinnest bone", _YEL), ("3. Look in the mouth: loose, numb, tender", _WHT), ("4. Rhinoscopy after a vasoconstrictor", _WHT), ("5. Nasendoscopy of the middle meatus", _WHT), ("6. Antroscopy: unclear blow-out fracture", "#38bdf8")], 34, 11.5, 16, 12))
    p.append(_t(450, 390, "Large cyst with clear fluid: opaque on the film, bright on transillumination", _YEL, 11.5) + _t(450, 412, "Palatal ulcer without a cause that has not healed in 1 week: biopsy", _RED, 11.5) + '</svg>')
    return "".join(p)


def _svg_m24_imaging():
    p = _open14(450, "IMAGING THE SINUS (TOM p664, DMR p770-771)")
    p.append(_panel(24, 50, 280, 320, "WATER'S VIEW: BEST FILM"))
    x, y = 164, 196
    p.append(_oval(x, y, 122, 116, "#334155", "#94a3b8", 1.5) + _path(_pt22("M -34 -98 Q -8 -108 -2 -80 L -32 -74 Z", x, y), "#7dd3fc", 1.5, _AIR24) + _path(_pt22("M 30 -96 Q 10 -108 3 -80 L 36 -74 Z", x, y), "#7dd3fc", 1.5, _AIR24) + "".join(_oval(x + k * 52, y - 42, 34, 24, "#1e293b", "#e2e8f0", 1.5) + _path(_pt22(f"M {k * 24} -8 L {k * 84} -12 Q {k * 96} 16 {k * 66} 56 Q {k * 36} 62 {k * 24} 34 Z", x, y), "#fbbf24", 2, _AIR24) + "".join(_oval(x + k * 12, y - 58 + j * 16, 6, 7, _AIR24, "#a78bfa", 1.2) for j in range(3)) for k in (-1, 1)))
    p.append(_t(x, y - 62, "frontal", "#7dd3fc", 9.5) + _t(x - 58, y + 26, "maxillary", _YEL, 10) + _t(x + 58, y + 26, "maxillary", _YEL, 10) + _t(x, y - 2, "ethmoid", "#c4b5fd", 9.5) + _t(164, 334, "Mouth open: sphenoid sinus also seen", _WHT, 11) + _t(164, 352, "Compare the two sides", _WHT, 11))
    p.append(_panel(314, 50, 240, 320, "CORONAL CT") + _sin24(438, 160, _AIR24, _oval(384, 143, 15, 13, "none", "#ef4444", 2.5)))
    p.append(_wrap(434, 252, [("Red ring: osteomeatal complex", _RED), "Best for bone and for the extent of chronic sinusitis", ("MRI: disease is bright on T2; air and cortex give no signal", "#7dd3fc")], 36, 11, 16, 9))
    p.append(_panel(564, 50, 312, 320, "WHICH FILM FOR WHAT"))
    for i, (a, b) in enumerate((("Periapical", "floor and molar roots"), ("Lateral occlusal", "root tips"), ("Panoramic", "floor, back wall, both sides"), ("Caldwell", "frontal, ethmoid, upper antrum"), ("Lateral skull", "sphenoid; sides overlap"), ("Submentovertex", "sphenoid; lateral, back borders"), ("Ultrasound", "fluid, thick lining, tumor"), ("Bone scan", "carcinoma in bone, delayed phase"))):
        p.append(_t(580, 100 + i * 33, a, _YEL, 11, "start", "700") + _t(580, 115 + i * 33, b, _WHT, 10.5, "start"))
    p.append(_t(450, 400, "MRI separates retained fluid from a soft tissue mass", _GRN, 11.5) + _t(450, 424, "A bone scan may show cancer in bone before the film does", _YEL, 11.5) + '</svg>')
    return "".join(p)


def _svg_m24_classification():
    p = _open14(440, "CLASSIFICATION OF SINUS DISORDERS (TOM TABLE 24.3, p665)")
    p.append(_box(300, 50, 300, 36, "MAXILLARY SINUS DISORDERS", _YEL, 13) + _line(450, 86, 450, 250, "#64748b", ""))
    items = (("DEVELOPMENTAL", "Crouzon, Treacher Collins, Binder", "#38bdf8"), ("INFLAMMATORY", "Mucositis, sinusitis, empyema", "#fbbf24"), ("CYST", "Pseudocyst, mucocele, ciliated; dental cysts", "#22d3ee"), ("BENIGN TUMOR", "Polyp, papilloma, osteoma, ameloblastoma", "#10b981"),
             ("MALIGNANT TUMOR", "Squamous cell carcinoma, invasion, metastasis", "#ef4444"), ("TRAUMATIC", "Root, contusion, fractures, oroantral fistula", "#f59e0b"), ("CALCIFICATION", "Antroliths", "#e2e8f0"), ("MISCELLANEOUS", "Fibrous dysplasia, pseudotumor", "#a78bfa"))
    for i, (a, b, c) in enumerate(items):
        x, y = 24 + (i % 4) * 216, 118 + (i // 4) * 152
        p.append(_line(x + 102, y - 16, 450, y - 16, "#64748b", "") + _line(x + 102, y - 16, x + 102, y, "#64748b", ""))
        p.append(f'<rect x="{x}" y="{y}" width="204" height="100" rx="8" fill="{_PANEL}" stroke="{c}" stroke-width="1.8"/>' + _t(x + 102, y + 28, a, c, 11.5, weight="700") + _wrap(x + 102, y + 52, [b], 30, 11, 16))
    p.append(_t(450, 400, "Intrinsic: starts inside, no cortical line. Extrinsic: starts outside and pushes the sinus border in.", _YEL, 11.5) + _t(450, 424, "DMR adds specific infections and metabolic diseases (Table 31.1, p769)", _WHT, 11.5) + '</svg>')
    return "".join(p)


def _svg_m24_mucositis():
    ab = lambda x, y: _oval(x + 8, y + 33, 8, 7, "#ef4444", "#7f1d1d", 1)
    rib = lambda x, y: _path(_pt22("M -42 20 Q -20 34 10 32 Q 40 30 54 10 L 48 4 Q 34 14 10 12 Q -20 12 -42 8 Z", x, y), "none", 0, "#94a3b8")
    return _m12("WHAT A SICK MOLAR DOES TO THE SINUS FLOOR (TOM p665, DMR p771, p781)",
                [("NORMAL", lambda x, y: _sin24(x, y), [("Mucosa about 1 mm", _GRN), "Not seen on the film"]), ("MUCOSITIS", lambda x, y: _sin24(x, y, over=rib(x, y) + ab(x, y)), [("Grey ribbon, no cortex", _YEL), "10 to 15 times thicker"]), ("PERIOSTITIS", lambda x, y: _sin24(x, y, over=_path(_pt22("M -12 32 Q 8 4 30 30", x, y), "#f8fafc", 2.6, "#1e293b") + _path(_pt22("M -4 32 Q 8 14 22 31", x, y), "#f8fafc", 1.6) + ab(x, y)), [("Halo of new bone", _YEL), "Thin line, thick line or onion skin"])],
                [("Over 3 mm: probably pathological", "#f59e0b"), ("Usually no symptoms", "#38bdf8"), ("Treat the tooth", "#10b981")],
                [("The change is centered directly above the sick root and clears in days or weeks after treatment", _WHT)])


def _svg_m24_sinusitis():
    p = _open14(450, "MAXILLARY SINUSITIS: HOW IT STARTS AND HOW IT FEELS (TOM p666-667, DMR p771-774)")
    p.append(_panel(24, 50, 400, 320, "THREE WAYS IN"))
    p.append('<g transform="translate(-206 -152) scale(1.9)">' + _sin24(228, 184, _AIR24, _path(_pt22("M -46 6 L 60 6 Q 42 32 10 34 Q -26 36 -46 20 Z", 228, 184), "none", 0, "#a3a635") + _oval(236, 217, 6, 5, "#ef4444", "#7f1d1d", 0.8) + _path("M172 167 H184", "#ef4444", 5)) + '</g>')
    p.append(_t(122, 356, "1 blocked ostium: cold, allergy, septum", _RED, 10.5) + _t(330, 356, "2 abscess  3 oroantral opening", _YEL, 10.5) + _t(240, 230, "pus level", "#0b1329", 11.5, weight="700"))
    p.append(_panel(436, 50, 440, 320, "THREE TYPES"))
    for i, (a, b, c, d) in enumerate((("ACUTE", "under 2 weeks", "Severe pain, worse on stooping; fever; discharge", "#ef4444"), ("SUBACUTE", "2 weeks to 3 months", "No pain; purulent discharge; night cough", "#f59e0b"), ("CHRONIC", "over 3 months", "Tired, stuffy on one side, headache", "#38bdf8"))):
        y = 86 + i * 70
        p.append(f'<rect x="452" y="{y}" width="408" height="58" rx="8" fill="#0b1329" stroke="{d}" stroke-width="1.6"/>' + _t(656, y + 23, f"{a}: {b}", d, 12, weight="700") + _t(656, y + 44, c, _WHT, 11))
    p.append(_t(656, 316, "Hot, cold and sweet do not change sinus pain", _YEL, 11.5) + _t(656, 340, "Press the cheek with the thumb to find tenderness", _WHT, 11.5))
    p.append(_t(450, 398, "About 10 percent of sinus inflammation comes from the teeth; common cold is the commonest cause of a blocked ostium", _WHT, 11) + _t(450, 424, "Watch the eye: spread to the orbit is the commonest complication", _RED, 12) + '</svg>')
    return "".join(p)


def _svg_m24_sinusitis_rad():
    f = "#a8b3c4"
    a = lambda x, y: _wat24(x, y, over=_path(_pt22("M 16 22 Q 24 38 40 34 L 50 22 Q 34 26 16 14 Z", x, y), "none", 0, f))
    b = lambda x, y: _wat24(x, y, right=f, over=_path(_pt22("M 22 4 L 44 2 Q 48 12 36 26 Q 28 28 22 18 Z", x, y), "none", 0, _AIR24))
    c = lambda x, y: _wat24(x, y, right=f, over=_oval(x + 20, y + 2, 5, 5, _AIR24, "none", 0))
    d = lambda x, y: _wat24(x, y, right=f)
    p = _open14(600, "SINUSITIS ON WATER'S VIEW (TOM p667, DMR p773-775)")
    _cases(p, 50, 210, [("1 FLOOR", a, ["Localized thickening"]), ("2 ALL ROUND", b, ["Lining thick on every wall"]), ("3 ALL BUT THE OSTIUM", c, ["Small air space medially"]), ("4 COMPLETE", d, ["No air left"])], False, 130)
    p.append(_panel(24, 274, 420, 206, "PROVE A FLUID LEVEL: TILT THE HEAD"))
    for cx, rot, t in ((130, 0, "upright"), (330, 24, "tilted: level stays flat")):
        sh = _pt22("M -48 -40 L 42 -44 Q 60 0 34 40 Q -10 52 -44 34 Z", cx, 376)
        p.append(f'<clipPath id="m24c{rot}"><path d="{sh}" transform="rotate({rot} {cx} 376)"/></clipPath><path d="{sh}" transform="rotate({rot} {cx} 376)" fill="{_AIR24}" stroke="#f8fafc" stroke-width="2"/><rect x="{cx - 80}" y="384" width="160" height="60" fill="{f}" clip-path="url(#m24c{rot})"/>' + _t(cx, 454, t, _WHT, 11))
    p.append(_t(234, 472, "Central ray horizontal; wait before the second film", _YEL, 10.5))
    p.append(_panel(456, 274, 420, 206, "READ THE EDGE") + _path("M480 356 H640", "#cbd5e1", 3) + _path("M480 342 H640", f, 8) + _path("M690 356 H850", "#cbd5e1", 3) + _path("M690 354 Q710 318 732 352 Q752 312 776 352 Q800 322 820 352 Q836 336 850 354 Z", f, 1, f))
    p.append(_t(560, 384, "INFECTION: smooth, parallel", _YEL, 11, weight="700") + _t(770, 384, "ALLERGY: lobulated", _YEL, 11, weight="700") + _wrap(666, 414, ["Chronic: wall is sclerotic or thick; opacity persists", ("Antral halo: remodeled floor over an infected tooth", "#7dd3fc"), ("Healing starts in the interior", _GRN)], 60, 11, 17, 4))
    p.append(_t(450, 510, "MRI: inflamed mucosa enhances, fluid does not; dried mucus may be dark on all sequences", _WHT, 11.5) + _t(450, 534, "Empyema: sinus completely opaque, bone around it hazy; may lead to osteomyelitis", _RED, 11.5) + _t(450, 558, "Transillumination: the sick side is dark", _WHT, 11.5) + '</svg>')
    return "".join(p)


def _svg_m24_sinusitis_mgmt():
    return _flow16("TREATING MAXILLARY SINUSITIS (TOM p667-668, DMR p775)",
                   [("TREAT THE TOOTH", "Drain through the root canal or extract", "#ef4444"), ("ANTIBIOTIC", "Doxycycline 100 mg daily, or penicillin", "#f59e0b"), ("PAIN RELIEF", "Ibuprofen or nimesulide", "#fbbf24"),
                    ("OPEN THE NOSE", "Ephedrine 0.5 percent drops; steam with menthol", "#38bdf8"), ("ANTRAL LAVAGE", "Trocar below the inferior turbinate, warm saline", "#a78bfa"), ("SURGERY", "Inferior or middle meatal antrostomy; endoscopic surgery", "#10b981")],
                   [("Goals: control infection, promote drainage, relieve pain", _WHT), ("Xylometazoline 0.1 percent works too but has more rebound effect", _YEL)])


def _svg_m24_pseudocyst():
    dome = lambda x, y: _sin24(x, y, over=_path(_pt22("M -26 32 Q -26 -8 6 -8 Q 38 -8 36 28 Q 10 36 -26 32 Z", x, y), "none", 0, "#a8b3c4") + _path(_pt22("M -46 20 Q -26 36 10 34 Q 42 32 58 8", x, y), "#f8fafc", 2.2))
    odo = lambda x, y: _sin24(x, y, over=_path(_pt22("M -26 38 Q -26 -6 8 -6 Q 42 -6 36 34 Q 10 42 -26 38 Z", x, y), "#f8fafc", 3.5, "#7b8798") + _tooth(x + 8, y + 50, 15, up=True, s=0.75))
    pol = lambda x, y: _sin24(x, y, over=_path(_pt22("M -46 20 Q -26 36 10 34 Q 42 32 58 8 L 50 0 Q 36 18 10 20 Q -24 20 -44 8 Z", x, y), "none", 0, "#94a3b8") + "".join(_oval(x + a, y + b, r, r, "#cbd5e1", "none", 0) for a, b, r in ((-24, 6, 11), (4, 8, 14), (32, -2, 12), (40, -18, 9))))
    return _m12("DOME IN THE SINUS: PSEUDOCYST OR NOT? (TOM p668-669, DMR p775-776, p783)",
                [("PSEUDOCYST", dome, [("Smooth dome, NO white border", _YEL), "Floor line intact below it"]), ("ODONTOGENIC CYST", odo, [("White cortical border", _RED), "Floor pushed up; tooth involved"]), ("POLYPS", pol, [("Many, on a thick lining", _YEL), "More opaque, heterogeneous"])],
                [("21 to 30 years, males 2 to 1", "#38bdf8"), ("Ruptures: yellow fluid from nose", "#fbbf24"), ("DMR: no treatment", "#10b981")],
                [("No epithelial lining, so it is a false cyst. TOM removes large ones by Caldwell-Luc operation.", _WHT)])


def _svg_m24_mucocele():
    p = _open14(430, "SINUS MUCOCELE: A BALLOON WITH A BLOCKED NECK (TOM p669, DMR p776-777)")
    p.append(_panel(24, 50, 440, 310, "WHERE IT PUSHES"))
    p.append(_path("M60 84 H420 V336 H60 Z", "#94a3b8", 1, "#334155") + _oval(250, 112, 90, 24, "#1e3a5f", "#cbd5e1", 1.3) + '<rect x="60" y="140" width="52" height="130" fill="#0b1329" stroke="#94a3b8"/>' + _oval(244, 214, 88, 78, "#8fa3bd", "#f8fafc", 2.5) + '<rect x="140" y="172" width="26" height="14" rx="4" fill="#ef4444"/>' + "".join(_tooth(a, 326, 26, up=True, s=0.9) for a in (210, 250, 290)))
    p.append(_t(244, 210, "MUCUS", "#0b1329", 14, weight="700") + _t(244, 228, "round, opaque sinus", "#0b1329", 11) + _arr(244, 160, 244, 128, "#fbbf24", 3) + _arr(178, 230, 118, 230, "#fbbf24", 3) + _arr(310, 230, 372, 230, "#fbbf24", 3) + _arr(272, 270, 272, 302, "#fbbf24", 3))
    p.append(_t(250, 108, "ORBIT: diplopia, proptosis", _WHT, 10.5, weight="700") + _t(100, 300, "NOSE: blocked", _WHT, 10.5) + _t(376, 256, "CHEEK: swelling", _WHT, 10.5) + _t(370, 310, "TEETH: loose", _WHT, 10.5) + _t(122, 160, "blocked ostium", _RED, 10.5))
    p.append(_panel(476, 50, 400, 310, "SINUS BY SINUS") + _wrap(676, 94, [("90 percent: ethmoid and frontal", _YEL), "Frontal: scalloped border becomes smooth", "Ethmoid: lamina papyracea pushed into the orbit", "Sphenoid: grows up like a pituitary tumor", "Maxillary: teeth displaced or resorbed", ("Infected: pyocele or mucopyocele", _RED), ("Caldwell-Luc, or endoscopic middle meatal antrostomy", _GRN)], 50, 12, 18, 13))
    p.append(_t(450, 390, "After gadolinium only a thin peripheral rim enhances (DMR p777)", _WHT, 11.5) + _t(450, 412, "Mucocele thins and expands the wall; carcinoma eats it (comparison is extra)", _YEL, 11.5) + '</svg>')
    return "".join(p)


def _svg_m24_postop():
    return _m12("POSTOPERATIVE MAXILLARY CYST (TOM p669-670, DMR p777)",
                [("1 AT SURGERY", lambda x, y: _sin24(x, y, over=_path(f"M{x + 48} {y + 30} L{x + 74} {y + 20}", "#ef4444", 4) + _path(f"M{x + 52} {y + 22} L{x + 60} {y + 34}", "#f9a8d4", 4)), [("Sinus lining caught in the wound", "#f9a8d4"), "Caldwell-Luc or difficult extraction"]), ("2 YEARS LATER", lambda x, y: _sin24(x, y, over=_oval(x + 50, y + 24, 21, 16, "#1e293b", "#f8fafc", 4)), [("Cyst with a sclerotic border", _YEL), "Ciliated columnar lining"]), ("3 CONTRAST TEST", lambda x, y: _sin24(x, y, "#f8fafc", _oval(x + 50, y + 24, 21, 16, "#1e293b", "#94a3b8", 4)), [("Dye fills the sinus, not the cyst", _YEL), "So they do not communicate"])],
                [("4th and 5th decades, males 2 to 1", "#38bdf8"), ("Range 21 to 72 years", "#a78bfa"), ("Enucleation", "#10b981")],
                [("As it grows it thins and perforates the sinus wall, so it may look malignant", _RED)])


def _svg_m24_odontogenic():
    rad = lambda x, y: _sin24(x, y, over=_oval(x + 8, y + 20, 26, 22, "#64748b", "#f8fafc", 3) + _tooth(x + 8, y + 52, 14, up=True, s=0.75, col="#a16207"))
    den = lambda x, y: _sin24(x, y, "#64748b", _path(_pt22("M -46 -16 Q 10 -40 58 -12", x, y), _AIR24, 6) + f'<g transform="rotate(150 {x + 34} {y - 14})">' + _tooth(x + 34, y - 14, 16, up=True, s=0.8) + '</g>', tooth=False)
    ame = lambda x, y: _sin24(x, y, "#64748b", "".join(_oval(x + a, y + b, r, r * 0.85, "#475569", "#f8fafc", 1.8) for a, b, r in ((-26, -8, 15), (2, -12, 14), (30, -10, 16), (-14, 16, 14), (14, 14, 13), (40, 10, 11))))
    return _m12("ODONTOGENIC LESIONS THAT PUSH INTO THE SINUS (TOM p670-672, DMR p781-783)",
                [("RADICULAR CYST", rad, [("Halo: floor raised over a dead tooth", _YEL), "First molar, lateral incisor"]), ("DENTIGEROUS CYST", den, [("Third molar pushed to the orbit", _YEL), "Air left as a thin saddle"]), ("AMELOBLASTOMA", ame, [("Multilocular, thin wall eroded", _YEL), "Painless deformity, loose teeth"])],
                [("White line: lesion is from outside", "#38bdf8"), ("Cyst wall: thick, no vessel marks", "#fbbf24"), ("Loculation: air, more radiolucent", "#a78bfa")],
                [("Ameloblastoma is the commonest extrinsic tumor of the sinus and can reach the skull base", _WHT)])


def _svg_m24_polyp():
    def nose(x, y):
        return _sin24(x, y, over=_path(_pt22("M -46 20 Q -26 36 10 34 Q 42 32 58 8 L 50 0 Q 36 18 10 20 Q -24 20 -44 8 Z", x, y), "none", 0, "#94a3b8") + _oval(x - 24, y + 2, 13, 12, "#cbd5e1", "none", 0) + _oval(x + 12, y + 6, 15, 13, "#cbd5e1", "none", 0) + _path(f"M{x - 34} {y - 12} Q{x - 52} {y - 22} {x - 66} {y - 12}", "#cbd5e1", 8) + _oval(x - 70, y - 2, 9, 14, "#cbd5e1", "none", 0))
    roof = lambda x, y: _sin24(x, y, over=_path(_pt22("M -10 -28 Q -10 0 8 2 Q 26 0 26 -29 Z", x, y), "none", 0, "#cbd5e1"))
    tri = lambda x, y: "".join(_oval(x + a, y + b, 34, 27, c, "#e2e8f0", 1.2) for a, b, c in ((0, -26, "#1d4ed8"), (-32, 20, "#b45309"), (32, 20, "#047857"))) + _t(x, y - 32, "polyps", "#ffffff", 11, weight="700") + _t(x - 36, y + 27, "aspirin", "#ffffff", 11, weight="700") + _t(x + 36, y + 27, "asthma", "#ffffff", 11, weight="700")
    return _m12("ANTRAL POLYP (TOM p671, DMR p778)",
                [("ANTROCHOANAL POLYP", nose, [("Slips through the ostium into the nose", _YEL), "4 to 6 percent"]), ("SAINT'S TRIAD", tri, [("Polyposis, aspirin sensitivity, asthma", _YEL)]), ("ROOF POLYP", roof, [("Can look like a blow-out fracture", _RED), "Ask about trauma"])],
                [("Young persons", "#38bdf8"), ("T1 low to intermediate, T2 high", "#a78bfa"), ("Excise: endoscope or Caldwell-Luc", "#10b981")],
                [("Thick mucosa nearby and many lesions point to polyp, not pseudocyst", _WHT), ("Bone destruction with opacity: take a biopsy", _RED)])


def _svg_m24_papilloma():
    pap = lambda x, y: _sin24(x, y, over=_path(_pt22("M -46 14 L -40 -6 L -32 0 L -26 -16 L -16 -6 L -8 -20 L 0 -6 L 10 -14 L 14 2 L 22 6 L 14 20 L 4 34 Q -26 36 -46 20 Z", x, y), "#cbd5e1", 1, "#94a3b8") + _path(f"M{x - 47} {y - 2} V{y + 20}", _AIR24, 4, dash="3,4"))
    ost = lambda x, y: _sin24(x, y, over=_blob(x + 12, y + 2, 23, "#ffffff", "#f8fafc", 2))
    return _m12("ANTRAL PAPILLOMA AND OSTEOMA (TOM p671-672, DMR p778-779)",
                [("PAPILLOMA", pap, [("Warty, soft tissue density", _YEL), "Pressure erodes the wall; nose bleeds"]), ("OSTEOMA", ost, [("Bone-white, lobulated, sharp margin", _WHT), "Slow and silent"])],
                [("Papilloma: men of 20 to 25", "#fbbf24"), ("10 percent linked to carcinoma", "#ef4444"), ("Osteoma: males 2 to 1", "#38bdf8")],
                [("Both are removed by surgery. Papilloma can be proved only under the microscope.", _WHT), ("Osteoma look-alikes: antrolith, mycolith, tooth, odontoma", _YEL)])


def _svg_m24_carcinoma():
    p = _open14(480, "CARCINOMA OF THE ANTRUM: THE WALL DECIDES THE SIGN (TOM p672, DMR p779-780)")
    p.append(_rag(450, 224, 96, 70, "#7f1d1d", "#fca5a5", 20) + _t(450, 220, "ANTRAL", "#fecaca", 13, weight="700") + _t(450, 238, "CARCINOMA", "#fecaca", 13, weight="700"))
    for x, y, w, a, b, c, ar in ((300, 50, 300, "ROOF: ORBIT", "Diplopia, proptosis, cheek pain", "#38bdf8", (450, 150, 450, 128)), (24, 180, 266, "MEDIAL: NOSE", "Blocked nose, bleeding, epiphora", "#a78bfa", (350, 222, 296, 222)), (610, 116, 266, "LATERAL: CHEEK", "Facial and vestibular swelling", "#fbbf24", (536, 192, 606, 166)), (610, 246, 266, "POSTERIOR: PTERYGOID", "Trismus, stuffy ear, V2 and V3 pain", "#f59e0b", (536, 254, 606, 280)), (300, 330, 300, "FLOOR: MOUTH", "Loose or numb teeth, bad denture fit", "#ef4444", (450, 298, 450, 326))):
        p.append(f'<rect x="{x}" y="{y}" width="{w}" height="74" rx="8" fill="{_PANEL}" stroke="{c}" stroke-width="1.8"/>' + _t(x + w // 2, y + 29, a, c, 12.5, weight="700") + _t(x + w // 2, y + 52, b, _WHT, 11.5) + _arr(*ar, c, 3))
    p.append(_wrap(157, 318, [("Mean 60 years, males 2 to 1", _YEL), "Sinusitis, snuff, smoke, boot and shoe, nickel"], 42, 11.5, 17, 6) + _wrap(743, 356, [("Nodes: always (TOM), 10 percent (DMR)", _YEL)], 44, 11.5, 17))
    p.append(_t(450, 436, "Unexplained opaque sinus after 40 years of age: investigate thoroughly (DMR p779)", _RED, 12.5) + _t(450, 460, "80 to 90 percent of cancers of the paranasal sinuses are squamous cell carcinoma", _WHT, 11.5) + '</svg>')
    return "".join(p)


def _svg_m24_carcinoma_rad():
    late = lambda x, y: _wat24(x, y, over=_rag(x + 36, y + 14, 34, 28, "#a8b3c4", "#a8b3c4", 14))
    early = lambda x, y: _wat24(x, y, over=_oval(x + 34, y + 16, 11, 10, "#a8b3c4", "none", 0) + _path(_pt22("M 52 -6 Q 60 10 42 32", x, y), "#334155", 4) + _path(_pt22("M 53 -6 Q 61 10 42 33", x, y), "#ef4444", 1.5, dash="3,4"))
    pdl = lambda x, y: _tooth(x, y + 12, 60, up=True, s=1.5) + _path(_pt22("M -20 12 L -18 -10 L -23 -22 L -13 -44 L -4 -56 L 6 -54 L 14 -38 L 22 -24 L 17 -8 L 21 12", x, y), "#ef4444", 3.5, dash="6,3")
    return _m12("ANTRAL CARCINOMA ON THE FILM (TOM p672-674, DMR p780)",
                [("EARLY", early, [("Round, nonspecific opacity", _YEL), "Lateral wall line lost: sensitive sign"]), ("LARGE", late, [("Ragged destruction of the walls", _RED), "Even the zygomatic arch"]), ("AT THE TEETH", pdl, [("Irregular widening of the ligament space", _RED), "Bone lost round the roots"])],
                [("CT: extent beyond the walls", "#38bdf8"), ("MRI: mucus or tumor", "#a78bfa"), ("Biopsy proves it", "#10b981")],
                [("TOM: radiotherapy is the main mode. DMR: surgery with radiation.", _WHT), ("Metastasis to the sinus is rare: kidney, then breast or testicle", _YEL)])


def _svg_m24_pseudotumor():
    fun = lambda x, y: _sin24(x, y, over=_rag(x + 6, y - 4, 58, 36, "#4d5b2a", "#bef264", 18) + _dots([(x - 10, y - 6), (x + 14, y + 4), (x + 28, y - 12), (x - 22, y + 12)], 3, "#f8fafc"))
    fib = lambda x, y: _sin24(x, y, "#a9b4c2", _path(_pt22("M -30 -14 L 24 -17 Q 40 -10 36 0 Q 26 14 6 16 Q -18 17 -29 8 Z", x, y), "#f8fafc", 1.5, _AIR24) + _dots([(x + a, y + b) for a, b in ((-38, -18), (-38, 0), (-36, 18), (-14, 26), (12, 26), (34, 18), (48, 0), (46, -16), (20, -24), (-8, -21))], 2, "#e2e8f0"))
    return _m12("FUNGAL PSEUDOTUMOR AND FIBROUS DYSPLASIA (DMR p780, p785)",
                [("FUNGAL PSEUDOTUMOR", fun, [("Mass that erodes the walls like cancer", _RED), "Diabetes, immune compromise"]), ("FIBROUS DYSPLASIA", fib, [("Ground glass bone shrinks the sinus", _YEL), "New bone runs parallel to the wall"])],
                [("Debride; amphotericin B, rifampin", "#10b981"), ("Children and young adults", "#38bdf8"), ("Roots move but do not resorb", "#fbbf24")],
                [("Paget's disease: older person, sinus not obliterated. Ossifying fibroma: definite border.", _WHT)])


def _svg_m24_root():
    sock = lambda x, y: _sin24(x, y, tooth=False, over=_path(_pt22("M -2 48 L 2 30 Q 8 24 14 30 L 18 48", x, y), "#f8fafc", 2.4, "#1e293b") + _path(_pt22("M 4 40 L 6 32 Q 8 29 10 32 L 12 40 Z", x, y), "#64748b", 1, "#f8fafc"))
    sub = lambda x, y: _sin24(x, y, tooth=False, over=_path(_pt22("M -46 16 Q -30 30 -14 28 Q 6 4 30 26 Q 48 20 58 4", x, y), "#f9a8d4", 4) + f'<g transform="rotate(70 {x + 8} {y + 24})">' + _path(_pt22("M 3 32 L 6 20 Q 8 16 10 20 L 13 32 Z", x, y), "#64748b", 1, "#f8fafc") + '</g>')
    free = lambda x, y: _sin24(x, y, tooth=False, over=f'<g transform="rotate(40 {x + 14} {y + 18})">' + _path(_pt22("M 8 28 L 12 12 Q 14 8 16 12 L 20 28 Z", x, y), "#64748b", 1, "#f8fafc") + _path(_pt22("M 14 26 L 14 14", x, y), "#1e293b", 1.4) + '</g>' + _path(_pt22("M 0 48 L 2 34 M 18 48 L 16 34", x, y), "#cbd5e1", 1.5))
    return _m12("WHERE IS THE ROOT? (TOM p675, DMR p785-787)",
                [("IN THE SOCKET", sock, [("Lamina dura is present", _GRN), "Only superimposed on the sinus"]), ("UNDER THE LINING", sub, [("Fixed; between bone and lining", _YEL), "Not in the lumen"]), ("FREE IN THE SINUS", free, [("Lamina dura is lost", _RED), "Lies on the floor; moves on tilting"])],
                [("Two views: occlusal and Water's", "#38bdf8"), ("Bubbles: nose-blowing test", "#fbbf24"), ("Socket or Caldwell-Luc removal", "#10b981")],
                [("Antrolith has no pulp canal; exostosis and bony septa may also mimic a root", _WHT)])


def _svg_m24_blowout():
    p = _open14(430, "BLOW-OUT FRACTURE AND SINUS CONTUSION (TOM p675, DMR p787)")
    p.append(_panel(24, 50, 410, 310, "BLOW-OUT: HANGING DROP"))
    p.append(_path("M70 86 H400 Q420 220 350 330 H70 Z", "#94a3b8", 1.2, "#475569") + _oval(236, 144, 108, 52, "#7c5a45", "#cbd5e1", 1.5) + _oval(236, 132, 38, 36, "#f8fafc", "#64748b", 1.5) + _oval(236, 126, 13, 13, "#1e3a8a", "none", 0) + _path("M120 206 H200 M276 206 H372 Q384 250 330 296 H150 Q118 280 120 206", "#f8fafc", 3, _AIR24))
    p.append(_path("M202 188 Q210 212 222 246 Q238 276 254 246 Q266 212 274 188 Z", "#fbbf24", 1.5, "#fbbf24") + _path("M214 178 Q240 214 264 178", "#ef4444", 6) + _path("M200 206 L212 222 M276 206 L264 222", "#f8fafc", 3) + _arr(256, 82, 242, 104, "#ef4444", 4))
    p.append(_t(268, 104, "blow", "#fca5a5", 11.5, "start", "700") + _t(318, 238, "tear drop:", _YEL, 11, weight="700") + _t(318, 253, "fat and muscle", _WHT, 10.5) + _t(134, 198, "inferior rectus", _RED, 10.5) + _t(160, 320, "maxillary sinus", "#7dd3fc", 11))
    p.append(_panel(446, 50, 430, 310, "TELL THEM APART"))
    p.append(_t(661, 94, "BLOW-OUT FRACTURE", _YEL, 12.5, weight="700") + _wrap(661, 116, ["Orbital floor breaks when orbital pressure rises", "Double vision on looking UP: inferior rectus is caught", "Enophthalmos after the edema goes and fat atrophies", "Opaque sinus with or without a fluid level"], 58, 11.5, 17, 4))
    p.append(_t(661, 224, "SINUS CONTUSION", "#38bdf8", 12.5, weight="700") + _wrap(661, 246, ["Lining is torn or bruised; bone is not broken, or greenstick", "Bloody discharge, extreme tenderness", "Hazy sinus, fluid level, or a mass like a retention cyst", ("Clears rapidly, unlike sinusitis", _GRN)], 62, 11.5, 17, 4))
    p.append(_t(450, 390, "A polyp on the antral roof can imitate the hanging drop (TOM p671)", _WHT, 11.5) + _t(450, 412, "Films inconclusive: fiberoptic antroscopy helps (TOM p664)", _WHT, 11.5) + '</svg>')
    return "".join(p)


def _svg_m24_fractures():
    iso = lambda x, y: _sin24(x, y, over=_path(_pt22("M 38 -30 Q 66 -18 60 4 Q 54 16 44 22", x, y), "#fde047", 4) + _path(f"M{x + 56} {y - 10} L{x + 66} {y - 2}", "#ef4444", 3))
    zyg = lambda x, y: _sin24(x, y, over=_path(_pt22("M -46 6 L 60 6 Q 42 32 10 34 Q -26 36 -46 20 Z", x, y), "none", 0, "#a8b3c4") + _path(_pt22("M 10 -62 L 16 -34 L 28 -22 L 48 6 L 44 30 L 60 46", x, y), "#ef4444", 3.5, dash="6,3") + _arr(x + 88, y - 12, x + 66, y - 6, "#fbbf24", 3))
    tub = lambda x, y: _path(_pt22("M -84 -20 L 60 -26 Q 84 -10 78 20 Q 70 40 40 40 L -84 40 Z", x, y), "#cbd5e1", 1.5, "#475569") + _path(_pt22("M -56 -12 L 48 -16 Q 62 0 48 14 Q 0 26 -56 18 Z", x, y), "#f8fafc", 1.5, _AIR24) + _tooth(x + 44, y + 42, 22, up=True, s=0.95) + _path(_pt22("M 20 42 L 24 22 L 34 12 L 50 -4 L 64 -24", x, y), "#ef4444", 3.5, dash="6,3") + _arr(x + 70, y + 40, x + 82, y + 58, "#fbbf24", 3)
    return _m12("THREE FRACTURES THAT INVOLVE THE SINUS (TOM p675-676, DMR p787-788)",
                [("ISOLATED", iso, [("One wall, a bright line", _YEL), "Anterolateral wall is commonest"]), ("ZYGOMATIC COMPLEX", zyg, [("Through the orbital floor", _YEL), "Cloudy antrum or fluid level"]), ("TUBEROSITY", tub, [("Lone upper third molar", _YEL), "Bone moves with the tooth: STOP"])],
                [("Line: medial to the suture", "#38bdf8"), ("Lining tears and bleeds", "#ef4444"), ("Antibiotic, nasal drops, inhalation", "#10b981")],
                [("After a tuberosity fracture the aim is to prevent a chronic oroantral fistula", _WHT)])


def _svg_m24_oaf():
    gap = lambda x, y: _path(_pt22("M -2 50 L 0 28 L 16 28 L 18 50 Z", x, y), "none", 0, _AIR24)
    fresh = lambda x, y: _sin24(x, y, tooth=False, over=gap(x, y) + _path(_pt22("M 8 58 L 8 10 Q 0 -14 -44 -17 L -66 -17", x, y), "#38bdf8", 3.5, dash="6,3") + _arr(x - 66, y - 17, x - 74, y + 12, "#38bdf8", 3))
    clot = lambda x, y: _sin24(x, y, tooth=False, over=gap(x, y) + _path(_pt22("M -2 48 L 0 28 L 16 28 L 18 48 Z", x, y), "none", 0, "#991b1b"))
    late = lambda x, y: _sin24(x, y, "#7c7f3a", tooth=False, over=gap(x, y) + _path(_pt22("M -1 48 L 1 28 M 19 48 L 17 28", x, y), "#f9a8d4", 3) + _path(_pt22("M 3 20 L 3 48 Q -6 66 8 66 Q 24 66 14 48 L 14 20 Z", x, y), "#9d174d", 1, "#f9a8d4"))
    return _m12("OROANTRAL OPENING BECOMES A FISTULA (TOM p676, DMR p788-789)",
                [("SAME DAY", fresh, [("Fluid runs from mouth to nose", "#7dd3fc"), "Cannot blow the cheek or smoke; nosebleed"]), ("CLOT PLUGS IT", clot, [("No symptoms for a time", _YEL), "Infection breaks the clot down"]), ("ESTABLISHED FISTULA", late, [("Lined track, pus, polyp on the crest", _RED), "Foul or salty taste, postnasal drip"])],
                [("Apices within 3 mm of the floor", "#38bdf8"), ("Risk: a lone upper molar", "#f59e0b"), ("A dimple may be the only sign", "#a78bfa")],
                [("Other causes: blind instrumentation, cyst surgery, trauma, tumor, osteomyelitis, gumma, implant denture, deep pocket", _WHT)])


def _svg_m24_oaf_mgmt():
    p = _open14(450, "PROVE IT, THEN CLOSE IT (TOM p677, DMR p789)")
    p.append(_panel(24, 50, 270, 320, "AIR BLOW TEST") + _sin24(162, 160, over=_path("M160 210 L162 188 L178 188 L180 210 Z", "none", 0, _AIR24) + _oval(166, 200, 4, 4, "none", "#e2e8f0", 1.5) + _oval(174, 208, 5, 5, "none", "#e2e8f0", 1.5) + _oval(168, 218, 6, 6, "none", "#e2e8f0", 1.5) + _path("M88 176 Q92 146 116 143 Q160 150 168 184", "#fde047", 3, dash="6,3"), tooth=False))
    p.append(_wrap(159, 256, [("Pinch the nose, open the mouth, blow", _YEL), "Bubbles in the socket: opening present", "Probe only with a blunt instrument", ("Film with a silver probe or gutta-percha", "#7dd3fc")], 42, 11.5, 17, 8))
    p.append(_panel(304, 50, 270, 320, "FLAP CLOSURE, PALATE VIEW") + _palate17(439, 164) + _oval(496, 158, 9, 8, "#0b1329", "#ef4444", 2) + _path("M514 146 V172 M482 144 V174", "#f8fafc", 2) + _path("M484 146 L508 146 M484 158 L508 158 M484 170 L508 170", "#fde047", 2) + _path("M462 126 Q458 160 464 196", "#38bdf8", 3) + _path("M474 212 Q478 160 456 116", "#ef4444", 2, dash="4,3"))
    p.append(_wrap(439, 256, [("Buccal and palatal flaps meet, no tension", _YEL), ("Blue: relaxing incision", "#38bdf8"), ("Red: palatine artery, keep away", _RED), "Lower the ridge, freshen the edges"], 44, 11.5, 17, 8))
    p.append(_panel(584, 50, 292, 320, "SMALL OR LARGE?") + _t(730, 98, "SMALL", _GRN, 13, weight="700") + _wrap(730, 120, ["Protect the clot", "No irrigation, hard rinsing or nose blowing", "Most heal"], 40, 11.5, 17, 5) + _t(730, 206, "LARGE", _RED, 13, weight="700") + _wrap(730, 228, ["Close at once with flaps", "Nasal drops to shrink the mucosa"], 40, 11.5, 17, 5) + _t(730, 288, "BOTH", "#38bdf8", 13, weight="700") + _wrap(730, 310, ["Amoxicillin and decongestant for 1 week"], 42, 11.5, 17))
    p.append(_t(450, 400, "Old fistula: cauterize granulation tissue and polyps; wash with warm salt water 3 or 4 times daily", _WHT, 11.5) + _t(450, 424, "Radiograph: break in the line of the sinus floor, which is not always visible", _YEL, 11.5) + '</svg>')
    return "".join(p)


def _svg_m24_antrolith():
    ant = lambda x, y: _sin24(x, y, over="".join(_oval(x + 38, y - 4, r, r * 0.85, c, "#64748b", 1) for r, c in ((19, "#f8fafc"), (14, "#64748b"), (10, "#f8fafc"), (5, "#64748b"))))
    root = lambda x, y: _sin24(x, y, tooth=False, over=f'<g transform="rotate(48 {x + 6} {y + 18})">' + _path(_pt22("M -2 34 L 4 10 Q 7 5 10 10 L 16 34 Z", x, y), "#64748b", 1, "#f8fafc") + _path(_pt22("M 7 32 L 7 12", x, y), "#1e293b", 1.8) + '</g>')
    return _m12("ANTROLITH OR ROOT? (TOM p678, DMR p786)",
                [("ANTROLITH", ant, [("Layers of white and dark", _YEL), "Attached to the wall"]), ("ROOT FRAGMENT", root, [("Pulp canal seen", _YEL), "Moves when the head is tilted"])],
                [("Endogenous: root, bone, blood, mucus", "#38bdf8"), ("Exogenous: snuff, paper", "#f59e0b"), ("Remove if symptomatic", "#10b981")],
                [("Usually silent; if it grows: bloodstained discharge, blocked nose, facial pain", _WHT)])


REGISTRY.update({
    "om_m24_development": _svg_m24_development, "om_m24_anatomy_functions": _svg_m24_anatomy, "om_m24_examination": _svg_m24_examination, "om_m24_imaging": _svg_m24_imaging, "om_m24_classification": _svg_m24_classification,
    "om_m24_mucositis": _svg_m24_mucositis, "om_m24_sinusitis_features": _svg_m24_sinusitis, "om_m24_sinusitis_radiology": _svg_m24_sinusitis_rad, "om_m24_sinusitis_management": _svg_m24_sinusitis_mgmt, "om_m24_pseudocyst": _svg_m24_pseudocyst,
    "om_m24_mucocele": _svg_m24_mucocele, "om_m24_postoperative_cyst": _svg_m24_postop, "om_m24_odontogenic_invasion": _svg_m24_odontogenic, "om_m24_polyp": _svg_m24_polyp, "om_m24_papilloma_osteoma": _svg_m24_papilloma,
    "om_m24_carcinoma_features": _svg_m24_carcinoma, "om_m24_carcinoma_radiology": _svg_m24_carcinoma_rad, "om_m24_pseudotumor_fibrous": _svg_m24_pseudotumor, "om_m24_root_foreign_body": _svg_m24_root, "om_m24_contusion_blowout": _svg_m24_blowout,
    "om_m24_other_fractures": _svg_m24_fractures, "om_m24_oaf_features": _svg_m24_oaf, "om_m24_oaf_management": _svg_m24_oaf_mgmt, "om_m24_antrolith": _svg_m24_antrolith,
})

LAYMAN_ANALOGIES.update({
    "om_m24_development": {"title": "A Room Dug From the Top", "analogy": "Workers dig a cellar deeper every year but leave the drain near the ceiling. Water that gets in cannot run out by itself."},
    "om_m24_anatomy_functions": {"title": "The Room With Five Neighbors", "analogy": "The eye lives upstairs, the teeth downstairs, the nose next door, the cheek outside and the chewing muscles behind. Trouble in the room disturbs each neighbor in its own way."},
    "om_m24_examination": {"title": "Torch in a Paper Lantern", "analogy": "An empty lantern glows. Fill it with mud and it stays dark. That is transillumination."},
    "om_m24_imaging": {"title": "Photo, Slice and Water Finder", "analogy": "Water's view is the group photo, CT is the slice of bread, and MRI is the tool that tells water from meat."},
    "om_m24_classification": {"title": "Sorting Trouble in a House", "analogy": "Built wrong, damp, blisters, harmless lumps, dangerous lumps, broken walls, stones and the rest. The sinus has the same eight boxes."},
    "om_m24_mucositis": {"title": "Damp Patch on the Ceiling", "analogy": "A leaking pipe below makes a damp patch in the floor above it. Mend the pipe, which is the tooth, and the patch dries."},
    "om_m24_sinusitis_features": {"title": "Blocked Bathroom", "analogy": "If the drain is shut or dirty water comes up from below, the room floods and smells. Bending forward makes the water press on the door."},
    "om_m24_sinusitis_radiology": {"title": "Water in a Bottle", "analogy": "Tilt a half-filled bottle and the water line stays flat. Mud stuck to the wall does not move."},
    "om_m24_sinusitis_management": {"title": "Close the Leak, Open the Drain", "analogy": "Stop the dirty water first, then unblock the drain, then rinse. Making a new door comes last."},
    "om_m24_pseudocyst": {"title": "Blister Under Wallpaper", "analogy": "Fluid lifts the paper into a smooth dome. The wall behind stays whole, and one day the blister pops."},
    "om_m24_mucocele": {"title": "Balloon in a Box", "analogy": "Keep blowing with the neck tied and the balloon bends the box outwards, toward the eye, nose and cheek."},
    "om_m24_postoperative_cyst": {"title": "Seed Left in the Wound", "analogy": "A bit of lining is sewn into the wall like a seed. Years later it has grown its own small room with no door to the big one."},
    "om_m24_odontogenic_invasion": {"title": "Neighbor Building Upwards", "analogy": "The neighbor below keeps raising his roof. Your room shrinks to a thin saddle, but his roof line can still be seen."},
    "om_m24_polyp": {"title": "Grapes on a Wet Wall", "analogy": "Long-wet lining sags into soft grapes. One of them can hang through the door into the nose."},
    "om_m24_papilloma_osteoma": {"title": "Cauliflower and Pebble", "analogy": "Papilloma is a soft cauliflower that pushes the wall. Osteoma is a white pebble that only matters when it blocks the door."},
    "om_m24_carcinoma_features": {"title": "Fire in a Closed Room", "analogy": "Nobody sees the fire until it burns through a wall. The wall it burns tells you which neighbor will shout first."},
    "om_m24_carcinoma_radiology": {"title": "Missing Pencil Line", "analogy": "The lateral wall is like a fine pencil line on the film. When a part of the line has been rubbed out, look for cancer."},
    "om_m24_pseudotumor_fibrous": {"title": "Mold and Extra Plaster", "analogy": "Fungus is mold that eats the wall. Fibrous dysplasia is a mason who keeps adding plaster inside until the room is small."},
    "om_m24_root_foreign_body": {"title": "Coin Through the Floorboards", "analogy": "A coin can be stuck in the crack, slip under the carpet or roll free in the cellar. You need to know which before you start digging."},
    "om_m24_contusion_blowout": {"title": "Drawer That Falls Open", "analogy": "Hit the top of a full drawer and its thin bottom gives way, so the contents hang down. The eye socket does the same."},
    "om_m24_other_fractures": {"title": "Three Cracks in One Box", "analogy": "One crack in one side, one across the corner, and one where a stubborn nail tore out the wood."},
    "om_m24_oaf_features": {"title": "Hole in the Ceiling", "analogy": "Break through the ceiling and water from below reaches the room above. A plug may hide the hole for a few days."},
    "om_m24_oaf_management": {"title": "Puncture Repair", "analogy": "Blow air, watch for bubbles, and patch the hole. A pinhole seals itself if you leave it alone."},
    "om_m24_antrolith": {"title": "Scale on a Forgotten Pebble", "analogy": "Leave a pebble in hard water and it grows a coat, layer after layer. An antrolith grows the same way around a root tip."},
})

FLASHCARDS.update({
    "om_m24_development": [{"q": "First paranasal sinus to develop?", "a": "Maxillary (DMR p767)."}, {"q": "Size at birth?", "a": "No more than 8 mm anteroposteriorly (DMR p767)."}, {"q": "Size at 2 years?", "a": "About half of adult size (TOM p662)."}, {"q": "Adult volume?", "a": "About 15 ml (DMR p767)."}, {"q": "When does lateral growth stop?", "a": "By the 15th year (DMR p767)."}],
    "om_m24_anatomy_functions": [{"q": "Antrum of Highmore is?", "a": "The maxillary sinus (TOM p663)."}, {"q": "Lining epithelium?", "a": "Pseudostratified ciliated columnar (TOM p663)."}, {"q": "Where does it open?", "a": "Middle meatus, lower part of the hiatus semilunaris (TOM p663)."}, {"q": "Teeth nearest to it?", "a": "First and second molars (TOM p663)."}, {"q": "Three dimensions?", "a": "3.5, 2.5 and 3.2 cm (DMR p768)."}],
    "om_m24_examination": [{"q": "Meaning of a dark sinus on transillumination?", "a": "Pus, solid lesion or thick mucosa (TOM p664)."}, {"q": "Route of proof puncture?", "a": "Inferior meatus (TOM p664)."}, {"q": "Aim of the trocar?", "a": "Tragus of the same ear (TOM p664)."}, {"q": "Thinnest facial wall of the sinus?", "a": "Above the premolars (TOM p663)."}, {"q": "Main use of antroscopy?", "a": "Orbital blow-out fracture that stays unclear (TOM p664)."}],
    "om_m24_imaging": [{"q": "Best film for the maxillary sinuses?", "a": "Water's view (DMR p770)."}, {"q": "Best study for the osteomeatal complex?", "a": "Coronal CT (DMR p771)."}, {"q": "T2 signal of soft tissue disease?", "a": "High (DMR p771)."}, {"q": "Film for the sinus floor and roots?", "a": "Periapical (TOM p664)."}, {"q": "Bone scan phase for antral carcinoma?", "a": "Delayed phase (DMR p771)."}],
    "om_m24_classification": [{"q": "Which TOM table is the fullest classification?", "a": "Table 24.3 (TOM p665)."}, {"q": "Intrinsic disease?", "a": "One that starts within the sinus (DMR p770)."}, {"q": "Three syndromes?", "a": "Crouzon, Treacher Collins and Binder (TOM p664)."}, {"q": "Binder syndrome means?", "a": "Maxillonasal dysplasia (TOM p664)."}, {"q": "Name a specific infection of the sinus.", "a": "Mucormycosis (DMR p769)."}],
    "om_m24_mucositis": [{"q": "Normal mucosal thickness?", "a": "About 1 mm (TOM p665)."}, {"q": "Pathological thickness?", "a": "More than 3 mm (DMR p771)."}, {"q": "Look on the film?", "a": "Non-corticated band parallel to the wall (DMR p771)."}, {"q": "What is the periosteal halo?", "a": "New bone above an inflamed root (DMR p781)."}, {"q": "Treatment?", "a": "Remove the cause (TOM p666)."}],
    "om_m24_sinusitis_features": [{"q": "Acute sinusitis lasts?", "a": "Less than two weeks (DMR p773)."}, {"q": "Chronic sinusitis lasts?", "a": "More than three months (DMR p773)."}, {"q": "Commonest cause of a blocked ostium?", "a": "Common cold (TOM p666)."}, {"q": "Effect of stooping?", "a": "Pain gets worse (TOM p666)."}, {"q": "Commonest complication?", "a": "Spread to the orbit (TOM p667)."}],
    "om_m24_sinusitis_radiology": [{"q": "How many patterns of opacity?", "a": "Four (TOM p667)."}, {"q": "Lobulated mucosa suggests?", "a": "Allergy (TOM p667)."}, {"q": "Shape of a fluid level?", "a": "Horizontal and straight with a meniscus (DMR p774)."}, {"q": "Bone in chronic sinusitis?", "a": "Sclerotic or thick (DMR p774)."}, {"q": "Empyema is?", "a": "A cavity filled with pus (DMR p775)."}],
    "om_m24_sinusitis_management": [{"q": "Dose of doxycycline?", "a": "100 mg daily (TOM p667)."}, {"q": "Strength of ephedrine drops?", "a": "0.5 percent (TOM p667)."}, {"q": "Which decongestant has more rebound?", "a": "Xylometazoline 0.1 percent (TOM p667)."}, {"q": "Fluid for antral lavage?", "a": "Warmed saline (TOM p668)."}, {"q": "Next step if lavage fails?", "a": "Antrostomy (TOM p668)."}],
    "om_m24_pseudocyst": [{"q": "Typical shape?", "a": "Dome (TOM p668)."}, {"q": "Border?", "a": "Smooth but not corticated (DMR p776)."}, {"q": "Lining?", "a": "No epithelium (DMR p775)."}, {"q": "Age and sex?", "a": "21 to 30 years, males 2 to 1 (TOM p668)."}, {"q": "Treatment?", "a": "None in DMR p776; Caldwell-Luc for large ones in TOM p669."}],
    "om_m24_mucocele": [{"q": "Cause of a sinus mucocele?", "a": "Blocked ostium (TOM p669)."}, {"q": "Commonest sinuses?", "a": "Ethmoid and frontal, 90 percent (TOM p669)."}, {"q": "Infected mucocele?", "a": "Pyocele or mucopyocele (TOM p669)."}, {"q": "Shape of the sinus?", "a": "More circular (DMR p777)."}, {"q": "Orbital signs?", "a": "Diplopia and proptosis (TOM p669)."}],
    "om_m24_postoperative_cyst": [{"q": "Other name?", "a": "Surgical ciliated cyst (TOM p669)."}, {"q": "Origin?", "a": "Sinus lining trapped in the wound (TOM p669)."}, {"q": "Contrast test?", "a": "Dye in the sinus does not enter the cyst (TOM p670)."}, {"q": "Age group?", "a": "4th and 5th decades (TOM p669)."}, {"q": "Treatment?", "a": "Enucleation (TOM p670)."}],
    "om_m24_odontogenic_invasion": [{"q": "Halo appearance?", "a": "Sinus floor raised by a radicular cyst (TOM p670)."}, {"q": "Saddle of air?", "a": "Remaining sinus over a large cyst or tumor (DMR p783)."}, {"q": "Tooth in a dentigerous cyst here?", "a": "Third molar (DMR p783)."}, {"q": "Commonest extrinsic tumor?", "a": "Ameloblastoma (TOM p672)."}, {"q": "Sign that a cyst is extrinsic?", "a": "Radiopaque line between cyst and sinus (DMR p783)."}],
    "om_m24_polyp": [{"q": "Saint's triad?", "a": "Polyposis, aspirin sensitivity and asthma (TOM p671)."}, {"q": "Antrochoanal polyp?", "a": "One that passes through the ostium into the nose (TOM p671)."}, {"q": "Age?", "a": "Young persons (TOM p671)."}, {"q": "Mucosa near a polyp?", "a": "Thickened (DMR p778)."}, {"q": "Treatment?", "a": "Excision (TOM p671)."}],
    "om_m24_papilloma_osteoma": [{"q": "Surface of a papilloma?", "a": "Warty (TOM p671)."}, {"q": "Carcinoma risk in papilloma?", "a": "10 percent (DMR p778)."}, {"q": "Commonest mesenchymal sinus tumor?", "a": "Osteoma (TOM p672)."}, {"q": "Commonest sites of osteoma?", "a": "Frontal and ethmoidal sinuses (TOM p672)."}, {"q": "Margins of osteoma?", "a": "Sharply defined (TOM p672)."}],
    "om_m24_carcinoma_features": [{"q": "Mean age?", "a": "60 years (TOM p672)."}, {"q": "Sign of floor involvement?", "a": "Loose, numb teeth and ill-fitting denture (TOM p672)."}, {"q": "Sign of posterior wall involvement?", "a": "Trismus and stuffy ear (TOM p672)."}, {"q": "Sign of roof involvement?", "a": "Diplopia and proptosis (TOM p672)."}, {"q": "Workers at risk?", "a": "Boot and shoe, and nickel workers (TOM p672)."}],
    "om_m24_carcinoma_radiology": [{"q": "Sensitive early sign?", "a": "Loss of the lateral wall line (TOM p673)."}, {"q": "Sign round the teeth?", "a": "Irregular widening of the ligament space (TOM p673)."}, {"q": "MRI helps to separate?", "a": "Mucus from tumor (DMR p780)."}, {"q": "Main treatment in TOM?", "a": "Radiotherapy (TOM p674)."}, {"q": "Commonest primary of sinus metastasis?", "a": "Kidney (TOM p674)."}],
    "om_m24_pseudotumor_fibrous": [{"q": "Nature of a sinus pseudotumor?", "a": "Fungal disease (DMR p780)."}, {"q": "Antifungal used?", "a": "Amphotericin B with rifampin (DMR p780)."}, {"q": "Film look of fibrous dysplasia?", "a": "Ground glass or orange peel (DMR p785)."}, {"q": "Are roots resorbed?", "a": "No (DMR p785)."}, {"q": "Paget's disease and the sinus?", "a": "It does not obliterate the sinus (DMR p785)."}],
    "om_m24_root_foreign_body": [{"q": "Lamina dura present means?", "a": "Root is in the socket (TOM p675)."}, {"q": "Where does a free root lie?", "a": "Near the sinus floor (DMR p786)."}, {"q": "Views for localization?", "a": "Lateral occlusal and Water's (DMR p786)."}, {"q": "Later complication?", "a": "Sinusitis (DMR p786)."}, {"q": "Surgical approach?", "a": "Caldwell-Luc through the canine fossa (TOM p675)."}],
    "om_m24_contusion_blowout": [{"q": "Hanging drop appearance?", "a": "Blow-out fracture (TOM p675)."}, {"q": "Trapped muscle?", "a": "Inferior rectus (TOM p675)."}, {"q": "Diplopia is on looking?", "a": "Upward (TOM p675)."}, {"q": "Discharge in contusion?", "a": "Bloody (TOM p675)."}, {"q": "Bone in contusion?", "a": "Not fractured, or greenstick (DMR p787)."}],
    "om_m24_other_fractures": [{"q": "Commonest isolated fracture site?", "a": "Anterolateral wall (TOM p675)."}, {"q": "Its film sign?", "a": "Bright line (TOM p675)."}, {"q": "Sinus in zygomatic complex fracture?", "a": "Cloudy or with a fluid level (TOM p675)."}, {"q": "Tooth linked to tuberosity fracture?", "a": "Lone upper third molar (TOM p675)."}, {"q": "Bone moves with the tooth?", "a": "Stop immediately (TOM p676)."}],
    "om_m24_oaf_features": [{"q": "What is an oroantral fistula?", "a": "Pathological pathway between mouth and maxillary sinus (TOM p676)."}, {"q": "Commonest setting?", "a": "Extraction of an upper posterior tooth (TOM p676)."}, {"q": "Immediate sign on rinsing?", "a": "Water runs from the nose (TOM p676)."}, {"q": "Only sign of an old fistula may be?", "a": "A dimple on the ridge (TOM p676)."}, {"q": "Why delayed symptoms?", "a": "A clot plugs the defect first (TOM p676)."}],
    "om_m24_oaf_management": [{"q": "Positive air blow test?", "a": "Bubbles in the socket (TOM p677)."}, {"q": "Radiographic sign?", "a": "Break in the sinus floor (TOM p677)."}, {"q": "Care of a small opening?", "a": "Protect the clot (TOM p677)."}, {"q": "Care of a large opening?", "a": "Immediate flap closure (TOM p677)."}, {"q": "Vessel to avoid?", "a": "Palatine artery (TOM p677)."}],
    "om_m24_antrolith": [{"q": "What is an antrolith?", "a": "Calcific encrustation of an antral foreign body (TOM p678)."}, {"q": "Usual nidus?", "a": "Root tip (TOM p678)."}, {"q": "Inner structure?", "a": "Laminated (TOM p678)."}, {"q": "Difference from a root?", "a": "No pulp canal; does not move (TOM p678)."}, {"q": "When to remove?", "a": "When symptomatic (TOM p678)."}],
})


# ---------------------------------------------------------------- TOM Chapter 25 with DMR Chapter 33 (traumatic injuries)

_FX = "#ef4444"
_BL25 = "#60a5fa"


def _fx25(cx, cy, *ds, col=_FX, w=3, dash=""):
    """Fracture lines written around 0,0."""
    return "".join(_path(_pt22(d, cx, cy), col, w, "none", dash) for d in ds)


def _inc25(cx, cy, over="", dy=0, bone=True, h=52, col="#e2e8f0"):
    """Upper incisor: root up in bone, crown down. Neck at cy + 14."""
    r = _bone(cx - 46, cy - 60, 92, 70) if bone else ""
    r += _path(f"M{cx - 14} {cy + 12 + dy} L{cx - 9} {cy - 36 + dy} Q{cx} {cy - 48 + dy} {cx + 9} {cy - 36 + dy} L{cx + 14} {cy + 12 + dy} Z", "#0b1329", 5, "none") if bone else ""
    r += _path(f"M{cx - 13} {cy + 14 + dy} L{cx - 6} {cy + 14 - h + dy} Q{cx} {cy + 8 - h + dy} {cx + 6} {cy + 14 - h + dy} L{cx + 13} {cy + 14 + dy} L{cx + 17} {cy + 50 + dy} H{cx - 17} Z", "#64748b", 1.2, col)
    r += _path(f"M{cx} {cy + 30 + dy} L{cx} {cy + 20 - h + dy}", "#f87171", 3.5)
    return r + over


def _sk25(cx, cy, over="", s=1.0):
    """Front view of a skull, about 104 by 132 units."""
    def art(x, y):
        r = _oval(x, y - 22, 50, 44, "#475569", "#cbd5e1", 1.5)
        r += _path(_pt22("M -34 -4 L -50 -2 L -48 12 L -30 20 L -26 34 L 26 34 L 30 20 L 48 12 L 50 -2 L 34 -4 Z", x, y), "#cbd5e1", 1.3, "#526079")
        r += _path(_pt22("M -44 14 L -40 44 Q -30 64 0 64 Q 30 64 40 44 L 44 14 L 36 16 L 32 38 L -32 38 L -36 16 Z", x, y), "#cbd5e1", 1.3, "#475569")
        for k in (-1, 1):
            r += _oval(x + k * 20, y - 10, 12, 10, "#0b1329", "#e2e8f0", 1.3) + _oval(x + k * 21, y + 13, 8, 8, "#334155", "#94a3b8", 0.8)
        r += _path(_pt22("M 0 -12 L -7 14 L 7 14 Z", x, y), "#e2e8f0", 1.2, "#0b1329")
        return r + "".join(f'<rect x="{x - 24 + 8 * i}" y="{y + 28}" width="6.5" height="9" rx="2" fill="#f1f5f9"/>' for i in range(6))
    return _scl22(cx, cy, s, art) + over


_LF1 = "M -32 21 L -22 24 L -12 20 L 0 23 L 12 20 L 22 24 L 32 21"
_LF2 = "M -30 26 L -26 12 L -18 0 L -8 -10 L 0 -20 L 8 -10 L 18 0 L 26 12 L 30 26"
_LF3 = "M -50 4 L -40 -4 L -34 -16 L -24 -12 L -8 -18 L 0 -22 L 8 -18 L 24 -12 L 34 -16 L 40 -4 L 50 4"


def _svg_m25_soft_tissue():
    def sec(blood, press):
        def f(cx, cy):
            r = _muc(cx, cy - 30, 180, 84)
            if blood:
                r += _dots([(cx - 60 + 13 * (i % 10), cy - 8 + 15 * (i // 10) + 5 * (i % 3)) for i in range(30)], 3.4, "#dc2626")
            else:
                r += "".join(_oval(cx - 56 + 28 * i, cy + 8, 7, 13, "#dc2626" if not press else "#3b1f35", "#fca5a5", 1.3) for i in range(5))
            return r + (f'<rect x="{cx - 34}" y="{cy - 52}" width="68" height="20" rx="8" fill="#fcd9bd" stroke="#94a3b8"/>' + _arr(cx, cy - 64, cx, cy - 52) if press else "")
        return f
    return _m12("RED SPOT: PRESS IT (TOM p681-682)", [
        ("ERYTHEMATOUS MACULE", sec(False, False), ["Low grade, chronic insult", "Blood is inside vessels (extra)"]),
        ("PRESSED: MAY BLANCH", sec(False, True), ["Vessels empty", ("Remove the irritant", _GRN)]),
        ("ECCHYMOSIS: STAYS RED", sec(True, True), ["Blunt force; RBCs lie in the tissue", ("No treatment", _GRN)])],
        [("Sharp object: laceration", _YEL), ("Blunt object: contusion", _YEL), ("Rubbing: abrasion", _YEL)],
        [("Unexplained recurrent emphysema: look for puncture marks of self-injury (TOM p683)", _WHT)], cap=60)


def _svg_m25_emphysema():
    air = lambda x, y, n=12, rx=20, ry=16: _dots([(round(x + rx * ((i * 7) % 11 - 5) / 5), round(y + ry * ((i * 5) % 9 - 4) / 4)) for i in range(n)], 3, "#bae6fd")
    return _m12("CERVICOFACIAL EMPHYSEMA (TOM p682)", [
        ("AIR ENTERS", lambda x, y: _bone(x - 70, y - 4, 140, 56) + _tooth(x - 34, y - 4, 38) + _path(f"M{x + 20} {y - 4} V{y + 34} H{x + 46} V{y - 4}", "#94a3b8", 1.5, "#0b1329") + _arr(x + 33, y - 54, x + 33, y + 12, "#bae6fd", 3) + air(x + 50, y + 36, 9, 14, 10), ["Extraction, air rotor, compressed air in a canal or pocket", "Mid-facial fracture, surgery"]),
        ("FACE AND NECK SWELL", lambda x, y: _prof(x, y, 0.95) + _glow(x - 16, y + 34, 26, 20, "#38bdf8", 0.35) + air(x - 16, y + 34) + air(x + 12, y + 56, 8, 14, 6), [("Very rapid, one side; crepitus", _YEL), "Usually gone in 2 to 5 days"]),
        ("MEDIASTINUM", lambda x, y: _oval(x, y, 62, 56, "#24406f", "#94a3b8") + _oval(x + 8, y + 14, 24, 28, "#dc2626", "#fca5a5") + air(x - 20, y - 14, 12, 18, 24) + air(x + 10, y - 26, 8, 20, 8), [("Hamman's crunch: crepitus with each heartbeat", _RED), "Dysphonia, dysphagia, dyspnea"])],
        [("Two clues: history and crepitus", _YEL), ("Broad-spectrum antibiotic", _GRN), ("Pneumoparotid: frothy saliva", _WHT)],
        [("Pneumoparotid: antibiotics, massage, hydration, sialogogues, warm compress", _WHT)], cap=78)


def _svg_m25_classification():
    crown = lambda pts, blood=False: (lambda x, y: _inc25(x, y, _path(_pt22(pts, x, y), "#101a33", 1, _PANEL) + (_dots([(x, y + 32)], 5, _FX) if blood else "")))
    top = [("I: ENAMEL", crown("M 8 52 L 19 40 L 19 53 Z"), ["Simple crown fracture"]),
           ("II: DENTIN", crown("M -6 52 L 19 26 L 19 53 Z"), ["No pulp exposure"]),
           ("III: PULP", crown("M -19 36 L 19 28 L 19 53 L -19 53 Z", True), [("Pulp exposed", _RED)]),
           ("V: LOST", lambda x, y: _bone(x - 46, y - 60, 92, 70) + _path(f"M{x - 14} {y + 10} L{x - 7} {y - 36} Q{x} {y - 46} {x + 7} {y - 36} L{x + 14} {y + 10} Z", "#e2e8f0", 1.2, "#0b1329"), ["Empty socket"]),
           ("VI: ROOT", lambda x, y: _inc25(x, y, _fx25(x, y, "M -14 -14 L -4 -18 L 4 -12 L 14 -16")), ["With or without crown loss"]),
           ("VII: MOVED", lambda x, y: _bone(x - 46, y - 60, 92, 70) + f'<g transform="rotate(16 {x} {y - 20})">' + _inc25(x, y, bone=False, dy=6) + '</g>', ["No fracture"])]
    return _m12("ELLIS AND DAVEY ON THE UPPER INCISOR (TOM p683)", top,
                [("IV: tooth becomes nonvital", _YEL), ("VIII: crown fractured as a whole", _YEL), ("IX: deciduous teeth", _YEL)],
                [("Sharp blow: clean crown fracture. Blunt or cushioned blow: luxation, root or alveolar fracture", _WHT), ("Garcia Godoy: 0 crack, 3 pulp exposed, 6 root, 7 concussion, 10 intrusion, 11 extrusion, 12 avulsion (TOM p684)", _WHT)], cap=48)


def _svg_m25_tooth_radiography():
    ob = "M -14 -2 L 14 -26"
    beam = lambda x1, y1, x2, y2: (lambda x, y: _inc25(x, y, _fx25(x, y, ob) + _arr(x + x1, y + y1, x + x2, y + y2, _YEL, 3) + _line(x + 58, y - 62, x + 58, y + 46, "#e2e8f0") if y1 == y2 else _inc25(x, y, _fx25(x, y, ob) + _arr(x + x1, y + y1, x + x2, y + y2, _YEL, 3) + _line(x - 50, y + 58, x + 60, y + 58, "#e2e8f0"))))
    return _m12("ONE FRACTURE, TWO BEAMS (DMR p807-808)", [
        ("PARALLELING PERIAPICAL", beam(-90, -14, 48, -14), ["Beam crosses the oblique line", ("Fracture missed", _RED)]),
        ("UPPER OCCLUSAL, 65 DEGREES", beam(48, -60, -34, 8), ["Beam runs along the line", ("Fracture seen", _GRN)]),
        ("SIGNS ON THE FILM", lambda x, y: _inc25(x, y, _fx25(x, y, "M -14 -10 L 14 -14", col="#0b1329", w=4) + _t(x + 70, y - 34, "line", _YEL) + _t(x + 76, y - 4, "outline", _YEL) + _t(x - 74, y - 4, "ligament", _YEL)), ["Dark line, altered outline, broken ligament shadow"])],
        [("At least two views", _YEL), ("Reproducible for follow-up", _WHT), ("Lost tooth: chest film", _RED)],
        [("A normal film does not exclude a fracture (DMR p805)", _WHT)], cap=64)


def _svg_m25_concussion():
    return _m12("CONCUSSION OF A TOOTH (TOM p684, DMR p807)", [
        ("INJURY", lambda x, y: _inc25(x, y, _glow(x, y - 44, 22, 13) + _arr(x - 80, y + 36, x - 20, y + 36, _FX, 3)), ["Apical vessels and ligament crushed", "Inflammatory edema"]),
        ("FILM TODAY", lambda x, y: _inc25(x, y, _path(f"M{x - 10} {y - 34} Q{x} {y - 56} {x + 10} {y - 34}", "#0b1329", 8)), [("Ligament space wide at the apex", _YEL), "Tooth slightly lifted"]),
        ("FILM LATER", lambda x, y: _inc25(x - 50, y, _path(f"M{x - 50} {y + 30} V{y - 30}", "#e2e8f0", 4) + _path(f"M{x - 50} {y + 24} V{y - 20}", "#f87171", 1.2)) + _inc25(x + 50, y, _path(f"M{x + 50} {y + 32} V{y - 32}", "#334155", 7) + _oval(x + 50, y - 46, 13, 10, "#0b1329")), ["Left: pulp lives, canal shrinks", "Right: pulp dies, canal looks wide"])],
        [("Sore, not loose", _YEL), ("Percussion positive", _YEL), ("Relieve the opposing tooth", _GRN)],
        [("Repeat vitality tests and films (DMR p807)", _WHT)], cap=66)


def _svg_m25_luxation():
    return _m12("LUXATION: POSITION, LIGAMENT SPACE AND SPLINT (TOM p684-685, DMR p809-810)", [
        ("SUBLUXATION", lambda x, y: _inc25(x, y, _dots([(x - 18, y + 14), (x + 18, y + 14)], 4, _FX) + _arr(x - 6, y + 58, x + 28, y + 58) + _arr(x + 6, y + 58, x - 28, y + 58)), ["Loose, not displaced", ("Splint 7 to 10 days", _GRN)]),
        ("EXTRUSIVE", lambda x, y: _bone(x - 46, y - 60, 92, 70) + _path(f"M{x - 14} {y + 10} L{x - 9} {y - 40} Q{x} {y - 52} {x + 9} {y - 40} L{x + 14} {y + 10} Z", "none", 0, "#0b1329") + _inc25(x, y, bone=False, dy=14), ["Wide space at the apex", ("Splint 2 to 3 weeks", _GRN)]),
        ("LATERAL", lambda x, y: _bone(x - 46, y - 60, 92, 70) + _path(f"M{x - 18} {y + 10} L{x - 20} {y - 40} Q{x} {y - 52} {x + 9} {y - 40} L{x + 16} {y + 10} Z", "none", 0, "#0b1329") + f'<g transform="rotate(12 {x} {y})">' + _inc25(x, y, bone=False) + '</g>', ["Apex locked in the labial bone", ("Splint 14 days or more", _GRN)]),
        ("INTRUSIVE", lambda x, y: _bone(x - 46, y - 60, 92, 70) + _inc25(x, y, bone=False, dy=-18, h=44) + _arr(x + 32, y + 48, x + 32, y + 6), ["Short crown, space lost", ("Wait for re-eruption; RCT", _GRN)])],
        [("Upper incisors, two or more teeth", _WHT), ("Bleeding crevice: ligament torn", _RED), ("Review monthly", _YEL)],
        [("Sequelae: root resorption, ankylosis, canal obliteration, pulp necrosis, marginal bone loss", _WHT)], cap=62)


def _svg_m25_avulsion():
    return _flow16("AVULSED PERMANENT TOOTH (TOM p685, DMR p811)",
                   [("FIND THE TOOTH", "Not found: film of the lip or tongue, then chest film", "#38bdf8"), ("REPLANT AT ONCE", "Rinse with water if dirty. Do not handle the root", "#10b981"), ("IF NOT POSSIBLE, CARRY IT", "Milk, saline or saliva; water if none is present", "#38bdf8"),
                    ("DRY UNDER 2 HOURS", "Replant immediately. The same if kept in storage medium", "#10b981"), ("DRY OVER 2 HOURS", "Topical fluoride 5 to 20 minutes, saline rinse, replant", "#f59e0b"), ("SOCKET", "Aspirate gently, irrigate a clot with saline, no flap", "#a78bfa"),
                    ("MATURE ROOT", "Fill the canals before implantation", "#a78bfa"), ("SPLINT", "Wire, acrylic, bands and arch wire", "#3b82f6"), ("WATCH", "Root resorption: 1 week to 10 years", "#ef4444")],
                   [("Healed socket mimics: thin dark line like a pulp canal; dense bone like a retained root", _WHT)])


def _svg_m25_bruxism():
    def teeth(cx, cy, flat):
        r = _bone(cx - 78, cy + 4, 156, 46)
        for i in range(5):
            x = cx - 60 + 30 * i
            top = f"L{x - 12} {cy - 6} H{x + 12}" if flat else f"L{x - 12} {cy - 22} L{x - 6} {cy - 30} L{x} {cy - 22} L{x + 6} {cy - 30} L{x + 12} {cy - 22}"
            r += _path(f"M{x - 9} {cy + 10} {top} L{x + 9} {cy + 10} Z", "#64748b", 1, "#e2e8f0") + (_path(f"M{x - 8} {cy - 5} H{x + 8}", "#d97706", 4) if flat else "")
        return r
    return _m12("BRUXISM (TOM p685-687)", [
        ("NORMAL CUSPS", lambda x, y: teeth(x, y, False), ["White enamel, sharp cusps"]),
        ("CHRONIC BRUXER", lambda x, y: teeth(x, y, True), [("Flat, short, yellow dentin", _YEL), "As if filed"]),
        ("SQUARE JAW", lambda x, y: _face(x, y) + _path(f"M{x - 44} {y + 10} L{x - 46} {y + 44} L{x - 20} {y + 62} H{x + 20} L{x + 46} {y + 44} L{x + 44} {y + 10}", "#cbd5e1", 2) + _glow(x - 38, y + 26, 9, 22) + _glow(x + 38, y + 26, 9, 22), ["Masseter hypertrophy", "It may block the parotid duct"]),
        ("NIGHTGUARD", lambda x, y: teeth(x, y + 10, True) + _path(f"M{x - 76} {y - 6} H{x + 76} V{y - 24} H{x - 76} Z", "#38bdf8", 2, "#0c4a6e"), [("Splint: commonest treatment", _GRN), "Worn at night"])],
        [("Grinding: noisy, jaw moves", _YEL), ("Clenching: silent, jaw still", _YEL), ("EMG feedback, relaxation", _WHT)],
        [("Causes: local, systemic, psychological, occupational", _WHT)], cap=60)


def _svg_m25_crown():
    return _m12("CROWN FRACTURE: HOW DEEP? (TOM p687-688, DMR p811-812)", [
        ("INFRACTION", lambda x, y: _inc25(x, y, _fx25(x, y, "M 4 50 L 8 40 L 5 32 L 9 24", w=2)), ["Enamel crack, nothing lost", "Seen in indirect light", ("Round off sharp edges", _GRN)]),
        ("UNCOMPLICATED", lambda x, y: _inc25(x, y, _path(_pt22("M -4 53 L 20 28 L 20 53 Z", x, y), _PANEL, 1, _PANEL) + _path(_pt22("M -4 50 L 17 28", x, y), "#d97706", 4)), ["Enamel or enamel and dentin", "Sensitive dentin", ("Bond, composite, Ca(OH)2 base", _GRN)]),
        ("COMPLICATED", lambda x, y: _inc25(x, y, _path(_pt22("M -20 38 L 20 26 L 20 53 L -20 53 Z", x, y), _PANEL, 1, _PANEL) + _dots([(x, y + 32), (x + 1, y + 40), (x, y + 47)], 4, _FX)), [("Pulp open and bleeding", _RED), "Immature: cap or pulpotomy", ("Mature: same, or pulpectomy", _GRN)])],
        [("Oblique is worse than horizontal", _YEL), ("Deciduous with pulp open: extract", _RED), ("Film: pulp, extent, root stage", _WHT)],
        [("Usual site: mesial or distal corner of the maxillary central incisor", _WHT)], cap=78)


def _svg_m25_root():
    lvl = lambda a: (lambda x, y: _inc25(x, y, _fx25(x, y, f"M -14 {a} L -4 {a - 4} L 4 {a + 2} L 14 {a - 3}")))
    return _m12("ROOT FRACTURE BY LEVEL (TOM p688, DMR p812-814)", [
        ("APICAL THIRD", lvl(-26), [("Most stable", _GRN), "Reposition and splint"]),
        ("MIDDLE THIRD", lvl(-10), [("Commonest level", _YEL), "Reposition and splint"]),
        ("CORONAL THIRD", lvl(8), [("Poor prognosis", _RED), "Extract"]),
        ("LIP LINE", lambda x, y: _inc25(x, y, _path(f"M{x - 84} {y + 24} Q{x} {y + 8} {x + 84} {y + 24}", "#94a3b8", 5)), ["Shadow runs beyond the tooth", "Not a fracture"])],
        [("Beam in the plane: sharp line", _WHT), ("Beam oblique: gray shadow", _WHT), ("Sensitivity back in 6 months", _YEL)],
        [("Finger on the bone, move the crown: if only the crown moves, suspect root fracture (DMR p813)", _WHT)], cap=52)


def _svg_m25_crown_root():
    def molar(x, y, over=""):
        r = _bone(x - 74, y - 10, 148, 66)
        r += _path(_pt22("M -34 -8 L -36 -40 Q -20 -50 0 -42 Q 20 -50 36 -40 L 34 -8 L 26 44 Q 18 50 12 42 L 4 10 L -4 10 L -12 42 Q -18 50 -26 44 Z", x, y), "#64748b", 1.3, "#e2e8f0")
        return r + over
    return _m12("CROWN-ROOT AND VERTICAL ROOT FRACTURE (TOM p689-690, DMR p814-815)", [
        ("CROWN-ROOT, FROM THE SIDE", lambda x, y: _inc25(x, y, _fx25(x, y, "M -19 36 L -4 18 L 14 0")), ["Labial: gingival third of the crown", "Exits below the gingival attachment"]),
        ("VERTICAL ROOT FRACTURE", lambda x, y: molar(x, y, _path(_pt22("M 34 -8 L 58 -8 L 40 30 L 27 40 Z", x, y), "none", 0, "#0b1329") + _fx25(x, y, "M 18 -44 L 16 -16 L 21 8 L 17 42")), [("Bone loss from the crest down", _YEL), "Mandibular molar, pins, posts, root filling"]),
        ("HEMISECTION", lambda x, y: _bone(x - 74, y - 10, 148, 66) + _path(_pt22("M -34 -8 L -36 -40 Q -20 -50 -2 -42 L -3 10 L -12 42 Q -18 50 -26 44 Z", x, y), "#64748b", 1.3, "#e2e8f0") + _path(_pt22("M 4 10 L 12 42 Q 18 50 26 44 L 34 -8 L 36 -40 Q 20 -50 4 -42 Z", x, y), _FX, 1.5, "none", "4,3"), ["Sound half: endodontics and crown", ("Broken half: extract", _RED)])],
        [("Dull pain of long duration", _YEL), ("Failed endodontics", _YEL), ("Denta scan shows it best", _GRN)],
        [("Single root: extract. Crown-root with only 3 to 4 mm of root left: extract", _WHT)], cap=68)


def _svg_m25_perforation():
    return _m12("PERFORATION AND ANKYLOSIS (TOM p690)", [
        ("LATERAL PERFORATION", lambda x, y: _tip(x, y, over=_oval(x + 26, y + 6, 13, 11, "#0b1329") + _path(f"M{x} {y - 34} L{x + 2} {y - 10} L{x + 26} {y + 6}", "#fbbf24", 2.5)), ["Wire or broach leaves through the side", ("Radiolucency beside the root", _YEL)]),
        ("NORMAL TOOTH", lambda x, y: _tip(x, y, over=_pdl(x, y)), ["Dark ligament line all round", "Sharp percussion note"]),
        ("ANKYLOSIS", lambda x, y: _tip(x, y, under=_oval(x, y + 10, 30, 30, "#94a3b8", "none", 0)), [("No ligament line; bone blends", _YEL), "Dull, muffled note"])],
        [("Perforation: apex or side of the root", _WHT), ("Ankylosis: difficult extraction", _RED), ("Ankylosis: no treatment", _GRN)],
        [("Causes of ankylosis: resorption with repair, occlusal trauma, after root canal therapy", _WHT)], cap=60)


def _svg_m25_signs():
    b = lambda x, y: _bone(x - 74, y - 34, 148, 68)
    dk = "#0b1329"
    return _m12("SIGNS OF A FRACTURED JAW ON FILM (TOM p690-691, DMR p805-806)", [
        ("DARK LINE", lambda x, y: b(x, y) + _fx25(x, y, "M -4 -36 L 4 -10 L -4 12 L 4 36", col=dk, w=6), ["Beam in the plane of the fracture"]),
        ("DOUBLE LINE", lambda x, y: b(x, y) + _fx25(x, y, "M -26 -36 L -8 10 L 0 34", "M 26 -36 L 10 6 L 0 34", col=dk, w=4), [("Meet at the lower border: one fracture", _YEL)]),
        ("STEP", lambda x, y: _bone(x - 74, y - 40, 72, 62) + _bone(x + 4, y - 20, 70, 62), ["Cortex out of line; occlusal plane broken"]),
        ("OVERLAP", lambda x, y: _bone(x - 74, y - 34, 90, 68) + _bone(x - 16, y - 30, 90, 68) + f'<rect x="{x - 16}" y="{y - 30}" width="32" height="64" fill="#e2e8f0" opacity="0.7"/>', ["Impacted: density increases"])],
        [("Line past the bone edge: not a fracture", _RED), ("Greenstick: sharp angle, one cortex", _WHT)],
        [("Remove the tooth in the line: longitudinal root fracture, dislocation, periapical infection, pericoronitis or periodontitis", _WHT)], cap=54)


def _svg_m25_dentoalveolar():
    def seg(x, y, mv=0, bar=False):
        r = _bone(x - 100, y - 62, 200, 66)
        r += "".join(_tooth(x - 78 + 26 * i, y + (mv if 2 <= i <= 4 else 0), 36, up=True, s=0.9) for i in range(7))
        r += _fx25(x, y, "M -44 6 L -42 -44 L -20 -50 L 10 -44 L 40 -48 L 42 6")
        return r + (_path(f"M{x - 88} {y + 10} H{x + 88}", "#fbbf24", 4) if bar else "")
    return _m12("DENTOALVEOLAR FRACTURE (TOM p691, DMR p827-829)", [
        ("BLOCK OF TEETH MOVES", lambda x, y: seg(x, y, 12) + _arr(x, y + 34, x, y + 56), ["Line above the apices", ("Malocclusion; teeth move together", _YEL)]),
        ("REDUCED, ARCH BAR", lambda x, y: seg(x, y, 0, True), ["Manual reduction", ("Arch bar or splint", _GRN)]),
        ("TUBEROSITY", lambda x, y: _bone(x - 90, y - 62, 180, 66) + _oval(x + 24, y - 34, 50, 22, "#0b1329") + _tooth(x + 62, y, 30, up=True) + _fx25(x, y, "M 38 6 L 34 -20 L 88 -30"), ["Lone third molar; sinus floor breaks", ("Nasal discharge on that side", _RED)])],
        [("Maxilla more than mandible", _WHT), ("Labial plate more than palatal", _WHT), ("Impacted: cracked pot sound", _YEL)],
        [("Line that stays with the tooth on two angles is a root fracture (DMR p829)", _WHT)], cap=62)


def _svg_m25_mand_class():
    return _m12("FAVORABLE AND UNFAVORABLE FRACTURES (TOM p692, DMR p827, p835)", [
        ("HORIZONTALLY FAVORABLE", lambda x, y: _mand22(x, y, over=_fx25(x, y, "M 40 -2 L 26 22 L 12 48") + _arr(x + 60, y + 8, x + 60, y - 34)), ["Line resists the elevators", ("Fragments held together", _GRN)]),
        ("HORIZONTALLY UNFAVORABLE", lambda x, y: _mand22(x, y, over=_fx25(x, y, "M 14 0 L 32 20 L 56 46") + _arr(x + 62, y + 2, x + 62, y - 42, _FX, 3)), ["Slants down and back", ("Ramus segment is pulled up", _RED)]),
        ("VERTICALLY UNFAVORABLE, ABOVE", lambda x, y: _path(_pt22("M -70 46 Q -60 -50 0 -54 Q 60 -50 70 46", x, y), "#cbd5e1", 18) + _path(_pt22("M -70 46 Q -60 -50 0 -54 Q 60 -50 70 46", x, y), "#475569", 14) + _fx25(x, y, "M 48 -6 L 70 -22") + _arr(x + 56, y + 28, x + 22, y + 22, _FX, 3), ["Medial pterygoid pulls inward", ("Lingual displacement", _RED)])],
        [("Mandible 61 percent", _YEL), ("Maxilla 46", _WHT), ("Zygoma 27", _WHT), ("Nasal bones 19", _WHT)],
        [("Guardsman fracture: fall on the chin breaks the symphysis and both condyles", _YEL)], cap=62)


def _svg_m25_mand_clinical():
    return _m12("SIGNS OF A BROKEN MANDIBLE (TOM p692-693, DMR p837)", [
        ("STEP AND NUMB LIP", lambda x, y: _face(x, y) + _glow(x + 12, y + 40, 14, 8, "#a78bfa", 0.7) + _path(f"M{x - 18} {y + 34} H{x - 2} V{y + 39} H{x + 16}", "#f8fafc", 3), ["Change in the bite", ("Fracture distal to the mandibular foramen", _YEL)]),
        ("DEVIATION", lambda x, y: _shift22(x, y, 1, 1), ["Toward the broken condyle", "Sound lateral pterygoid is unopposed"]),
        ("BLOOD UNDER THE TONGUE", lambda x, y: _oval(x, y, 58, 48, "#7f1d1d", "#fca5a5", 2) + _oval(x, y - 16, 34, 24, "#f9a8d4") + _glow(x, y + 24, 34, 12, "#4c1d95", 0.9) + "".join(f'<rect x="{x - 40 + 13.5 * i}" y="{y + 36}" width="12" height="12" rx="3" fill="#f1f5f9"/>' for i in range(6)), ["Body or symphysis"]),
        ("AIRWAY", lambda x, y: _prof(x, y) + _oval(x - 18, y + 22, 18, 10, "#f472b6") + _arr(x - 30, y + 36, x + 4, y + 30, _FX, 3), [("Both sides broken: tongue falls back", _RED)])],
        [("Anterior open bite: both condyles", _WHT), ("Long face: bilateral fracture", _WHT), ("Chin back: parasymphysis", _WHT)],
        [("A body fracture on one side often goes with a condyle fracture on the other (DMR p837)", _YEL)], cap=74)


def _svg_m25_mand_rad():
    p = _open14(470, "VIEW FOR EACH SITE, AND THE AIR LINE TRAP (DMR p837-839, TOM p694)")
    p.append(_panel(24, 50, 480, 330, "MANDIBLE FROM THE SIDE"))
    p.append(_scl22(256, 236, 2.0, lambda x, y: _mand22(x, y)))
    for a, b, c, d in ((392, 128, 392, 102), (344, 150, 250, 122), (386, 310, 400, 336), (230, 306, 230, 344), (112, 300, 100, 344)):
        p.append(_oval(a, b, 5, 5, _FX, "none", 0) + _line(a, b, c, d, _YEL))
    p.append(_t(392, 96, "Condyle: reverse Towne's, CT", _YEL, 11) + _t(152, 118, "Coronoid: 0 degree occipitomental", _YEL, 11) + _t(410, 352, "Angle: lateral oblique", _YEL, 11) + _t(256, 360, "Body: PA, occlusal", _YEL, 11) + _t(108, 360, "Symphysis: occlusal 45, 90", _YEL, 11))
    p.append(_panel(520, 50, 356, 330, "AIR LINE OVER THE ANGLE"))
    p.append(_scl22(690, 200, 1.7, lambda x, y: _mand22(x, y)) + _path("M740 86 Q800 190 786 318", "#0b1329", 7) + _t(610, 110, "tongue-palate air", _RED, 11) + _line(664, 108, 744, 100, _RED))
    p.append(_t(698, 336, "The line goes on beyond the bone:", _WHT, 11) + _t(698, 356, "no fracture can do that", _YEL, 11.5))
    p.append(_t(450, 408, "Always add a right-angled view to the panoramic film. Other mimics: hyoid, neck fat line, vertebral space, nutrient canals", _WHT, 11) + _t(450, 434, "Lower 45 degree occlusal: vertical displacement. Lower 90 degree occlusal: horizontal displacement (DMR p838)", _YEL, 11) + '</svg>')
    return "".join(p)


def _svg_m25_mand_mgmt():
    return _flow16("MANAGEMENT OF A MANDIBULAR FRACTURE (TOM p694-695)",
                   [("CLEAR THE MOUTH", "Teeth fragments, broken fillings, dentures", "#ef4444"), ("AIRWAY", "Suture through the dorsum of the tongue if it may fall back", "#ef4444"), ("BLEEDING", "Artery forceps on facial vessels, temporary dressing", "#ef4444"),
                    ("SOFT TISSUE", "Suture within 24 hours", "#f59e0b"), ("ANTIBIOTIC", "Benzyl penicillin 1 mega unit IM 6 hourly, 2 to 3 days; oral 1 week", "#f59e0b"), ("REDUCTION", "Restore alignment of the fragments", "#3b82f6"),
                    ("LITTLE DISPLACED", "Closed reduction and intermaxillary wiring", "#10b981"), ("SEVERELY DISPLACED", "Open reduction and intermaxillary fixation", "#10b981"), ("AFTERCARE", "Sit up, chin forward; oral hygiene", "#a78bfa")],
                   [("No morphine: it depresses the respiratory center and the cough reflex", _RED), ("Metronidazole 400 to 800 mg BD orally in all mandibular fractures", _WHT)])


def _svg_m25_condyle():
    def con(x, y, kind):
        r = _path(_pt22("M -26 60 L -22 6 L -12 -10 L 12 -10 L 22 6 L 26 60 Z", x, y), "#cbd5e1", 1.5, "#475569")
        if kind == "tilt":
            return r + f'<g transform="rotate(-45 {x - 18} {y - 22})">' + _oval(x - 18, y - 26, 32, 13, "#94a3b8") + '</g>' + _fx25(x, y, "M -16 -10 L -4 -14 L 4 -8 L 16 -11") + _arr(x + 6, y - 46, x - 56, y - 14, _YEL, 3)
        r += _path(_pt22("M -12 -10 L -34 -26 Q -36 -44 0 -46 Q 36 -44 34 -26 L 12 -10 Z", x, y), "#cbd5e1", 1.5, "#94a3b8")
        return r + {"levels": _fx25(x, y, "M -34 -24 H 34", col=_YEL, dash="5,3") + _fx25(x, y, "M -24 2 H 24", col=_BL25, dash="5,3") + _t(x + 66, y - 22, "intracapsular", _YEL, 9.5) + _t(x + 62, y + 6, "extracapsular", _BL25, 9.5), "split": _fx25(x, y, "M 2 -46 L -3 -32 L 4 -20 L -1 -8")}[kind]
    return _m12("CONDYLAR FRACTURE FROM THE FRONT (DMR p830-833)", [
        ("LEVELS", lambda x, y: con(x - 20, y, "levels"), ["Above or through the neck: high", "Sigmoid notch to the back of the ramus: low"]),
        ("NECK: COMMONER", lambda x, y: con(x + 10, y, "tilt"), [("Lateral pterygoid pulls the head medially, down and forward", _YEL), "About 45 degrees when dislocated"]),
        ("HEAD: VERTICAL CLEFT", lambda x, y: con(x, y, "split"), ["Fissure-like split", "Remodels better than the neck"])],
        [("Deviates to the broken side", _YEL), ("Over half: body also broken", _RED), ("Reverse Towne's, CT", _GRN)],
        [("Early in life: small mandible on the same side. Late: osteophytes, ankylosis (DMR p833)", _WHT)], cap=72)


def _svg_m25_other_mand():
    return _m12("CORONOID, RAMUS, ANGLE, SYMPHYSIS (TOM p695, DMR p833-837)", [
        ("CORONOID", lambda x, y: _mand22(x, y, over=_fx25(x, y, "M 30 -14 L 42 -20 L 54 -18") + _arr(x + 36, y - 26, x + 28, y - 60)), ["Temporalis pulls it up", "Pain on protrusion"]),
        ("RAMUS", lambda x, y: _mand22(x, y, over=_fx25(x, y, "M 34 -8 L 54 4 L 76 -4", "M 54 4 L 50 26 L 74 32") + _path(f"M{x + 38} {y - 40} L{x + 60} {y + 44}", "#f87171", 9, "none", "3,3")), ["Splinted by masseter and medial pterygoid", "Severe trismus"]),
        ("ANGLE", lambda x, y: _mand22(x, y, over=_fx25(x, y, "M 30 -2 L 44 18 L 62 44") + _path(f"M{x + 8} {y - 10} H{x + 30} V{y - 20} H{x + 44}", _YEL, 2.5)), ["Step behind the last molar", ("Numb lower lip", _YEL)]),
        ("SYMPHYSIS", lambda x, y: _path(_pt22("M -70 -30 L -60 30 Q -40 52 0 52 Q 40 52 60 30 L 70 -30 L 56 -30 L 48 16 L -48 16 L -56 -30 Z", x, y), "#cbd5e1", 1.5, "#475569") + _fx25(x, y, "M 4 16 L -4 30 L 4 52", "M -72 -20 L -54 -16", "M 72 -20 L 54 -16"), ["Look at both condyles", ("Genioglossus loose: airway", _RED)])],
        [("Angle: wiring or plate", _GRN), ("Ramus: open reduction", _GRN), ("Coronoid breaks in cyst surgery", _WHT)],
        [("Symphysis: lower 45 and 90 degree occlusal films (DMR p838)", _WHT)], cap=70)


def _svg_m25_mid_class():
    return _m12("LE FORT LINES (TOM p695-696, DMR p815)", [
        ("LE FORT I", lambda x, y: _sk25(x, y, _fx25(x, y, _LF1, col=_YEL, w=3.5)), ["Low level, Guerin, floating", "Pterygoid: lower third"]),
        ("LE FORT II", lambda x, y: _sk25(x, y, _fx25(x, y, _LF2, col="#34d399", w=3.5)), ["Pyramidal, subzygomatic", "Pterygoid: halfway up"]),
        ("LE FORT III", lambda x, y: _sk25(x, y, _fx25(x, y, _LF3, w=3.5)), ["High, suprazygomatic", "Pterygoid: root"]),
        ("PTERYGOID LEVELS", lambda x, y: _path(_pt22("M -70 -44 H 10 L 6 34 H -70 Z", x, y), "#cbd5e1", 1.3, "#526079") + _path(_pt22("M 18 -50 H 44 L 38 40 L 22 40 Z", x, y), "#cbd5e1", 1.3, "#475569") + _fx25(x, y, "M -70 24 L 44 26", col=_YEL) + _fx25(x, y, "M -70 -30 L -20 0 L 46 -4", col="#34d399") + _fx25(x, y, "M -70 -50 L 50 -46") + _t(x + 60, y + 30, "I", _YEL, 12) + _t(x + 60, y, "II", "#34d399", 12) + _t(x + 64, y - 42, "III", _FX, 12), ["Side view: maxilla in front, pterygoid plate behind"])],
        [("Zygomatic complex and arch", _WHT), ("Nasoethmoidal complex", _WHT), ("Orbit: rim, blow-out", _WHT)],
        [("Midface fractures are rare in children (DMR p815)", _YEL)], cap=56, art=140)


def _svg_m25_mid_rad():
    p = _open14(480, "CAMPBELL'S LINES ON THE OCCIPITOMENTAL FILM (DMR p816-817)")
    p.append(_panel(24, 50, 480, 340, "RUN THE EYE ALONG FOUR CURVES"))
    p.append(_sk25(264, 232, s=2.35))
    for d, c, n, y in (("M130 206 Q264 130 398 206", _YEL, "1", 210), ("M126 250 Q264 168 402 250", "#34d399", "2", 254), ("M138 300 Q264 212 390 300", "#38bdf8", "3", 304), ("M160 350 Q264 276 368 350", "#f472b6", "4", 354)):
        p.append(_path(d, c, 3.5) + _t(int(d.split()[0][1:]) - 14, y, n, c, 15, weight="700"))
    p.append(_panel(520, 50, 356, 340, "THREE STEPS"))
    for i, (a, b, c) in enumerate((("LINE 1", "Frontomalar sutures, supraorbital ridges", _YEL), ("LINE 2", "Zygomatic arches, lower orbital margins, nose", "#34d399"), ("LINE 3", "Condylar necks, coronoids, lateral antral walls", "#38bdf8"), ("LINE 4", "Mandibular angles, occlusal plane", "#f472b6"), ("STEP 2", "Secondary curves: zygoma, arch, orbit, nose", _WHT), ("STEP 3", "Antra: opacity or fluid level", _WHT))):
        p.append(_t(540, 96 + 48 * i, a, c, 12, "start", "700") + _t(540, 114 + 48 * i, b, _WHT, 11, "start"))
    p.append(_t(450, 416, "Order: 0 degree OM, 30 degree OM, true lateral skull. CT is the method of choice (DMR p815, p818)", _YEL, 11.5) + _t(450, 442, "A suture or vascular canal has a thin white line on each side; a fracture does not (TOM p700)", _WHT, 11.5) + '</svg>')
    return "".join(p)


def _svg_m25_lefort1():
    return _m12("LE FORT I (TOM p696-698, DMR p820-821)", [
        ("FRONT", lambda x, y: _sk25(x, y, _fx25(x, y, _LF1, w=4)), ["Above the nasal floor, below the zygoma", "Lower third of the pterygoid plate"]),
        ("HIGH LEVEL: OPEN BITE", lambda x, y: _bone(x - 80, y - 56, 150, 34) + "".join(_tooth(x - 66 + 22 * i, y - 22 + i * 3, 22, up=True, s=0.8) for i in range(6)) + "".join(_tooth(x - 66 + 22 * i, y + 34 - i * 2, 20, s=0.8) for i in range(6)) + _bone(x - 80, y + 36, 150, 24) + _arr(x + 78, y - 40, x + 78, y - 6, _FX, 3), ["Pterygoids pull the back down", ("Molars meet first; long face", _YEL)]),
        ("WATER'S VIEW", lambda x, y: _wat24(x, y, "#94a3b8", "#94a3b8", _line(x - 50, y + 4, x - 20, y + 4, "#f8fafc") + _line(x + 20, y + 4, x + 50, y + 4, "#f8fafc")), ["Both antra cloudy", "Fluid levels"])],
        [("Cracked pot sound if impacted", _YEL), ("Mandible 54, zygoma 23 percent", _WHT), ("Unites rapidly", _WHT)],
        [("Low level: intermaxillary fixation. High level: add craniomaxillary fixation", _GRN)], cap=62, art=140)


def _svg_m25_lefort2():
    return _m12("LE FORT II (TOM p696-698, DMR p821-823)", [
        ("PYRAMID", lambda x, y: _sk25(x, y, _fx25(x, y, _LF2, w=4)), ["Nasal bones, lacrimal bone, infraorbital margin", "Pterygoid laminae halfway up"]),
        ("MOON FACE", lambda x, y: _glow(x, y + 4, 62, 40, "#5b6b86", 1) + _face(x, y) + _glow(x - 18, y - 14, 15, 12, "#4c1d95", 0.7) + _glow(x + 18, y - 14, 15, 12, "#4c1d95", 0.7), ["Both eyes black within minutes", ("Inner conjunctiva bloodshot", _RED)]),
        ("TEST", lambda x, y: _prof(x, y) + _arr(x - 84, y - 14, x - 52, y - 10, _YEL, 3) + _arr(x - 30, y + 62, x - 26, y + 30, _YEL, 3), ["Press nose bridge and palate", ("The pyramid moves", _YEL)])],
        [("CSF: salty taste", _RED), ("Cheek numb: infraorbital nerve", _WHT), ("Step at the infraorbital margin", _YEL)],
        [("Reduction with intermaxillary fixation, or open reduction and wiring of the rims; antibiotics", _GRN)], cap=62, art=140)


def _svg_m25_lefort3():
    def eye(x, y, low):
        d = 16 if low else 0
        r = _path(_pt22("M -58 -34 Q 0 -58 58 -34 L 54 34 Q 0 54 -54 34 Z", x, y), "#cbd5e1", 2, "#334155") + _oval(x, y + d - 4, 27, 25, "#f8fafc") + _oval(x, y + d - 4, 10, 10, "#1e293b", "none", 0)
        r += _path(f"M{x - 52} {y + 22 + d} Q{x} {y + 38 + d} {x + 52} {y + 22 + d}", "#38bdf8", 4, "none", "" if not low else "6,4")
        return r + (_path(f"M{x - 34} {y - 30} Q{x} {y - 40} {x + 34} {y - 30} L{x + 30} {y + 8} Q{x} {y + 16} {x - 30} {y + 8} Z", "#cbd5e1", 1.2, "#5b6b86") if low else "")
    return _m12("LE FORT III: FACE PARTED FROM SKULL (TOM p696-698, DMR p823-825)", [
        ("LINE", lambda x, y: _sk25(x, y, _fx25(x, y, _LF3, w=4)), ["Frontonasal and frontozygomatic sutures", "Ethmoid with cribriform plate"]),
        ("NORMAL EYE", lambda x, y: eye(x, y, False), ["Lockwood's ligament (blue) holds the globe"]),
        ("HOODING", lambda x, y: eye(x, y, True), ["Line above Whitnall's tubercle", ("Globe drops, lid follows", _YEL)])],
        [("Profuse CSF rhinorrhea", _RED), ("Whole face moves as one block", _YEL), ("Ethmoid, sphenoid cloudy", _WHT)],
        [("Control bleeding, keep the airway, operate after edema subsides, external immobilization", _GRN)], cap=60, art=140)


def _svg_m25_zmc():
    return _m12("ZYGOMATIC COMPLEX AND ARCH (TOM p698-699, DMR p825-826)", [
        ("COMPLEX", lambda x, y: _sk25(x, y, _fx25(x, y, "M 32 -20 L 40 -14", "M 22 -2 L 26 10 L 32 22", "M 46 -4 L 52 8", w=4) + _t(x + 74, y - 18, "frontal", _YEL, 9.5) + _t(x + 78, y + 8, "temporal", _YEL, 9.5) + _t(x + 74, y + 28, "maxillary", _YEL, 9.5)), ["Three connections broken", ("Step at the orbital rim, flat cheek", _YEL)]),
        ("ARCH FROM BELOW", lambda x, y: _path(_pt22("M -80 20 Q -40 -20 -26 -16 L 0 14 L 26 -16 Q 40 -20 80 20", x, y), "#e2e8f0", 9) + _fx25(x, y, "M -30 -26 L -24 -6", "M -6 16 L 6 12", "M 30 -26 L 24 -6") + _oval(x, y + 38, 26, 12, "#94a3b8") + _t(x, y + 42, "coronoid", "#0b1329", 10), ["V-shaped: three fracture sites", ("Coronoid trapped: cannot open", _RED)]),
        ("EYE", lambda x, y: _oval(x, y, 60, 34, "#f8fafc", "#cbd5e1", 2) + _path(f"M{x + 20} {y - 31} Q{x + 60} {y - 20} {x + 60} {y} Q{x + 60} {y + 20} {x + 20} {y + 31} Q{x + 34} {y} {x + 20} {y - 31} Z", "none", 0, "#dc2626") + _oval(x, y, 20, 20, "#1e3a5f") + _oval(x, y, 8, 8, "#0b1329", "none", 0), ["Blood near the outer canthus", "Diplopia: orbital floor"])],
        [("I none, II rotated, III en bloc, IV comminuted, V arch", _WHT), ("Arch: submentovertex", _YEL), ("Whole zygoma: Water's, CT", _YEL)],
        [("Minimal displacement: no treatment. Otherwise three-point reduction with fixation", _GRN)], cap=62, art=140)


def _svg_m25_noe():
    return _m12("NASOETHMOIDAL INJURY AND BLOW-OUT (TOM p700, DMR p840)", [
        ("BASE OF NOSE DRIVEN BACK", lambda x, y: _prof(x, y) + _arr(x - 92, y - 6, x - 50, y - 6, _FX, 3) + _fx25(x, y, "M -44 -20 L -34 -10 L -42 0 L -32 8"), ["Tip turns up; crease at the base", ("Suspect CSF leak", _RED)]),
        ("TELECANTHUS", lambda x, y: _oval(x, y, 74, 48, "#5b6b86", "#cbd5e1") + "".join(_oval(x + k * 44, y - 4, 17, 9, "#f8fafc", "#1e293b") + _oval(x + k * 44, y - 4, 5, 5, "#1e293b", "none", 0) for k in (-1, 1)) + _arr(x - 6, y - 24, x - 27, y - 24) + _arr(x + 6, y - 24, x + 27, y - 24) + _path(f"M{x - 8} {y - 10} L{x - 14} {y + 26} H{x + 14} L{x + 8} {y - 10}", "#1e293b", 2), ["Inner canthi pushed apart", "Canthal ligament displaced"]),
        ("BLOW-OUT", lambda x, y: _oval(x, y - 24, 54, 32, "#1e3a5f", "#f8fafc", 2.5) + _path(f"M{x - 54} {y + 8} H{x + 54} L{x + 40} {y + 58} H{x - 40} Z", "#94a3b8", 1.5, "#0b1329") + _path(f"M{x - 16} {y + 6} Q{x - 18} {y + 30} {x} {y + 34} Q{x + 18} {y + 30} {x + 16} {y + 6} Z", "none", 0, "#fbbf24") + _oval(x, y - 26, 22, 20, "#f8fafc") + _arr(x - 4, y - 66, x - 4, y - 46, _FX, 3), ["Rim intact, floor broken", ("Hanging drop in the antrum", _YEL)])],
        [("Ethmoidal artery bleeds", _RED), ("Keep every fragment", _WHT), ("Microplates or wires", _GRN)],
        [("Open reduction early is better than transnasal wires. Skull vault: PA, lateral, Towne's. Odontoid: open mouth AP", _WHT)], cap=60, art=140)


def _svg_m25_healing():
    def st(w, fill="", ends=False):
        def f(x, y):
            r = _bone(x - 72, y - 30, 144, 60) + f'<rect x="{x - w / 2}" y="{y - 32}" width="{w}" height="64" fill="#0b1329"/>'
            if fill:
                r += f'<rect x="{x - w / 2}" y="{y - 30}" width="{w}" height="60" fill="{fill}"/>'
            if ends:
                r += _path(f"M{x - w / 2} {y - 28} Q{x - w / 2 + 9} {y} {x - w / 2} {y + 28}", "#f8fafc", 5, "#475569") + _path(f"M{x + w / 2} {y - 28} Q{x + w / 2 - 9} {y} {x + w / 2} {y + 28}", "#f8fafc", 5, "#475569")
            return r
        return f
    return _m12("HEALING OF A JAW FRACTURE ON FILM (DMR p841, TOM p700)", [
        ("FRESH", st(4), ["Thin dark line"]), ("2 WEEKS", st(14), [("Wider: ends resorb", _YEL)]), ("5 TO 6 WEEKS", st(12, "#334155"), ["Mineral returns"]), ("MONTHS", st(1, "#475569"), [("Remodeled", _GRN)]), ("NON-UNION", st(26, "", True), [("Rounded white ends: eburnation", _RED)])],
        [("Callus is rare in the jaws", _YEL), ("Fibrous union: pseudoarthrosis", _WHT), ("Osteomyelitis: sclerosis, sequestra", _RED)],
        [("Non-union: infection, inadequate immobilization, unsatisfactory apposition", _WHT)], cap=48)


def _svg_m25_dry_socket():
    def so(kind):
        def f(x, y):
            r = _bone(x - 74, y - 20, 148, 76) + _path(f"M{x - 80} {y - 20} H{x + 80}", "#f9a8d4", 9)
            r += _path(f"M{x - 20} {y - 26} L{x - 13} {y + 34} Q{x} {y + 44} {x + 13} {y + 34} L{x + 20} {y - 26} Z", "#f8fafc" if kind == "dry" else "#94a3b8", 3 if kind == "dry" else 1.5, {"clot": "#991b1b", "dry": "#0b1329", "pack": "#fde68a", "fib": "#0b1329"}[kind])
            if kind == "pack":
                r += "".join(_path(f"M{x - 13} {y - 12 + 11 * i} Q{x} {y - 18 + 11 * i} {x + 13} {y - 12 + 11 * i}", "#b45309", 2) for i in range(4))
            if kind == "fib":
                r = _bone(x - 74, y - 20, 148, 76) + _path(f"M{x - 80} {y - 20} H{x + 80}", "#f9a8d4", 9) + _oval(x, y + 16, 26, 22, "#0b1329", "#f8fafc", 1.5)
            return r
        return f
    return _m12("DRY SOCKET AND FIBROUS HEALING (TOM p700-701)", [
        ("NORMAL", so("clot"), ["Clot fills the socket"]),
        ("DRY SOCKET", so("dry"), [("Clot lost, bare bone", _RED), "Severe pain, foul odor, no pus"]),
        ("PACK", so("pack"), [("Iodoform gauze with zinc oxide eugenol", _GRN)]),
        ("FIBROUS HEALING", so("fib"), ["Both plates and periosteum lost", "Symptomless; excise"])],
        [("First few days", _YEL), ("Impacted lower third molar", _WHT), ("Tetracycline in the socket: 0.78 percent", _GRN)],
        [("Also called alveolitis sicca dolorosa or postoperative osteitis", _WHT)], cap=66)


REGISTRY.update({
    "om_m25_soft_tissue": _svg_m25_soft_tissue, "om_m25_emphysema": _svg_m25_emphysema, "om_m25_tooth_classification": _svg_m25_classification, "om_m25_tooth_radiography": _svg_m25_tooth_radiography, "om_m25_concussion": _svg_m25_concussion,
    "om_m25_luxation": _svg_m25_luxation, "om_m25_avulsion": _svg_m25_avulsion, "om_m25_bruxism": _svg_m25_bruxism, "om_m25_crown_fracture": _svg_m25_crown, "om_m25_root_fracture": _svg_m25_root,
    "om_m25_crown_root_vertical": _svg_m25_crown_root, "om_m25_perforation_ankylosis": _svg_m25_perforation, "om_m25_fracture_signs": _svg_m25_signs, "om_m25_dentoalveolar": _svg_m25_dentoalveolar, "om_m25_mandible_classification": _svg_m25_mand_class,
    "om_m25_mandible_clinical": _svg_m25_mand_clinical, "om_m25_mandible_radiology": _svg_m25_mand_rad, "om_m25_mandible_management": _svg_m25_mand_mgmt, "om_m25_condyle": _svg_m25_condyle, "om_m25_other_mandible": _svg_m25_other_mand,
    "om_m25_midface_classification": _svg_m25_mid_class, "om_m25_midface_radiology": _svg_m25_mid_rad, "om_m25_lefort1": _svg_m25_lefort1, "om_m25_lefort2": _svg_m25_lefort2, "om_m25_lefort3": _svg_m25_lefort3,
    "om_m25_zmc": _svg_m25_zmc, "om_m25_nasoethmoidal": _svg_m25_noe, "om_m25_fracture_healing": _svg_m25_healing, "om_m25_dry_socket": _svg_m25_dry_socket,
})

LAYMAN_ANALOGIES.update({
    "om_m25_soft_tissue": {"title": "Ink in the Pipe or on the Paper", "analogy": "Squeeze a rubber tube of red ink and it empties. Red ink spilled on paper stays however hard you press. The first is a red macule, the second an ecchymosis."},
    "om_m25_emphysema": {"title": "Bubble Wrap Under the Skin", "analogy": "Air pumped under wallpaper lifts it and crackles when you press. Air under the skin of the face does the same."},
    "om_m25_tooth_classification": {"title": "Nail, Hammer and Pillow", "analogy": "A sharp tap chips the head of a nail. A heavy, padded push bends it or drives it in. Teeth behave the same way."},
    "om_m25_tooth_radiography": {"title": "Light Through a Cracked Door", "analogy": "You see light through a crack only when you stand in line with it. Move a step and the crack disappears."},
    "om_m25_concussion": {"title": "A Bruised Fence Post", "analogy": "The post still stands firm, but the ground around it is swollen and sore. Lean on it and it hurts."},
    "om_m25_luxation": {"title": "Fence Post After a Car Bump", "analogy": "It may wobble, stand higher, lean or be hammered in. Each needs a different repair and a different time in the brace."},
    "om_m25_avulsion": {"title": "A Plant Pulled From Its Pot", "analogy": "Put it back at once and it may live. Keep its roots wet if you cannot. Never scrub the roots."},
    "om_m25_bruxism": {"title": "Millstones With No Grain", "analogy": "Two stones that turn all night with nothing between them wear each other flat and tire the motor. The nightguard is the grain."},
    "om_m25_crown_fracture": {"title": "Scratch, Dent or Leak", "analogy": "A scratch on a pipe needs polish, a dent needs filling, and a leak needs a plumber. Enamel, dentin and pulp follow the same order."},
    "om_m25_root_fracture": {"title": "Broken Flagpole", "analogy": "Broken deep in the ground, the pole still stands. Broken at ground level, it falls. The level decides the outcome."},
    "om_m25_crown_root_vertical": {"title": "Wedge in Firewood", "analogy": "A wedge driven into a log splits it along its length. A post or pin can do the same to a root."},
    "om_m25_perforation_ankylosis": {"title": "Wrong Turn and Welded Bolt", "analogy": "Perforation is a drill that leaves the tunnel through its wall. Ankylosis is a bolt that has rusted solid with its nut."},
    "om_m25_fracture_signs": {"title": "Cracked Plate", "analogy": "Look for a line, a shifted edge, a changed shape, or a thick spot where two pieces overlap."},
    "om_m25_dentoalveolar": {"title": "A Row of Posts on a Loose Plank", "analogy": "If one post moves alone, the post is loose. If three move together, the plank has broken."},
    "om_m25_mandible_classification": {"title": "Slanted Cut in a Pulled Rope", "analogy": "Muscles pull on both pieces. A cut slanted one way locks them together; slanted the other way it lets them slide apart."},
    "om_m25_mandible_clinical": {"title": "A Door Off Its Hinge", "analogy": "It no longer shuts properly, swings to one side and shows a step at the frame. A broken jaw does all three."},
    "om_m25_mandible_radiology": {"title": "Shadow on a Broken Wall", "analogy": "A crack stops at the edge of the wall. A shadow runs over the wall and onto the floor."},
    "om_m25_mandible_management": {"title": "Accident on the Road", "analogy": "Clear the way, stop the leak, then straighten the frame and hold it until it sets."},
    "om_m25_condyle": {"title": "Lamp With a Bent Neck", "analogy": "The narrow neck gives way first, and the head tips toward the string that pulls it. Here the string is the lateral pterygoid."},
    "om_m25_other_mandible": {"title": "Pieces on Strings", "analogy": "Every broken piece goes where its own string pulls. If two strings balance, the piece stays."},
    "om_m25_midface_classification": {"title": "Three Ways to Cut a Cake", "analogy": "Cut off the bottom layer, cut out the middle pyramid, or lift the whole cake off its plate."},
    "om_m25_midface_radiology": {"title": "Reading Four Lines of Text", "analogy": "You find a misprint by reading each line from left to right, not by staring at the page."},
    "om_m25_lefort1": {"title": "Loose Bottom Drawer", "analogy": "The drawer with all the teeth slides, while the cupboard above it stays put."},
    "om_m25_lefort2": {"title": "Keystone Knocked Loose", "analogy": "The nose and palate move together like the central stone of an arch, while the cheekbones stand."},
    "om_m25_lefort3": {"title": "Mask Off the Head", "analogy": "The whole mask comes away. The eyes sink because the hooks that held them were on the mask."},
    "om_m25_zmc": {"title": "A Dented Car Door", "analogy": "The panel is pushed in and jams the handle behind it. The zygoma is the panel and the coronoid is the handle."},
    "om_m25_nasoethmoidal": {"title": "Punched-in Cardboard Box", "analogy": "The front is thin and has a hollow behind it, so one blow crumples it into many pieces."},
    "om_m25_fracture_healing": {"title": "Mending a Road", "analogy": "Workers first widen the crack to clear the broken edges, and only then fill it."},
    "om_m25_dry_socket": {"title": "Lost Scab", "analogy": "Pull the scab from a deep cut and the raw surface hurts with every breath of air. The clot is the scab of the socket."},
})


def _cards25(chapters):
    """Five recall cards per topic, taken evenly from the topic's own viva list."""
    out = {}
    for ch in chapters:
        qs = ch["viva_questions"]
        pick = [qs[round(i * (len(qs) - 1) / 4)] for i in range(5)]
        out[ch["id"]] = [dict(zip(("q", "a"), (q.split(" (Answer: ")[0], q.split(" (Answer: ")[1][:-2] + "."))) for q in pick]
    return out


def _chapters_of(name):
    """Load a chapter module by path, so this file also works when a script loads it outside the package."""
    import importlib.util as _iu
    import os as _os
    spec = _iu.spec_from_file_location("_om_cards_" + name, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), name + ".py"))
    mod = _iu.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.CHAPTERS


FLASHCARDS.update(_cards25(_chapters_of("om_traumatic_injuries")))


# ---------------------------------------------------------------- TOM Chapter 26 with DMR Chapter 32 (soft tissue calcifications)

_CA = "#f8fafc"


def _neck26(cx, cy, over="", cervical=True):
    """Side view: mandible, hyoid and upper cervical spine, about 260 by 160 units."""
    r = _jaw16(cx - 44, cy - 26, 0.9) + _teeth16(cx - 44, cy - 30, (-66, -48, -30, -12, 6))
    r += _path(f"M{cx - 16} {cy + 40} Q{cx + 4} {cy + 46} {cx + 22} {cy + 38} L{cx + 58} {cy + 26}", "#cbd5e1", 7) + _t(cx - 34, cy + 58, "hyoid", "#94a3b8", 9.5)
    if cervical:
        for i, n in enumerate(("C2", "C3", "C4")):
            y = cy - 32 + 33 * i
            r += f'<rect x="{cx + 88}" y="{y}" width="30" height="28" rx="5" fill="#475569" stroke="#94a3b8"/>' + _t(cx + 103, y + 18, n, "#e2e8f0", 9.5)
    return r + over


def _rot26(x, y, rx, ry, a, col=_CA, stroke="#94a3b8"):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" transform="rotate({a} {x} {y})" fill="{col}" stroke="{stroke}" stroke-width="1"/>'


def _tgt26(x, y, r=12):
    """Phlebolith: rings with a radiolucent center."""
    return _oval(x, y, r, r, _CA, "#94a3b8", 1) + _oval(x, y, r * 0.72, r * 0.72, "#475569", "none", 0) + _oval(x, y, r * 0.52, r * 0.52, _CA, "none", 0) + _oval(x, y, r * 0.24, r * 0.24, "#0b1329", "none", 0)


def _svg_m26_classification():
    def pic(fill, level, pts, col):
        def f(cx, cy):
            r = _cells(cx - 72, cy - 62, 6, 4, fill) + _dots([(cx + a, cy + b) for a, b in pts], 4.5, _CA)
            r += f'<rect x="{cx - 72}" y="{cy + 38}" width="144" height="13" rx="6" fill="#0b1329" stroke="#94a3b8"/><rect x="{cx - 72}" y="{cy + 38}" width="{level}" height="13" rx="6" fill="{col}"/>'
            return r + _t(cx, cy + 66, "serum calcium", "#94a3b8", 9.5)
        return f
    return _m12("THREE GROUPS OF SOFT TISSUE CALCIFICATION (TOM p703-708, DMR p790-800)", [
        ("DYSTROPHIC", pic("#1f2937", 70, [(-40, -40), (-28, -30), (-14, -42), (-20, -18), (-36, -14), (0, -26)], "#10b981"), [("Damaged or dead tissue", _YEL), "Nodes, tonsil, cysticercosis, arteries"]),
        ("IDIOPATHIC", pic("#24406f", 70, [(20, -36), (28, -26), (16, -22)], "#10b981"), [("Normal tissue, normal blood", _YEL), "Sialolith, phlebolith, laryngeal cartilage, rhinolith"]),
        ("METASTATIC", pic("#24406f", 138, [(-50, -40), (-20, -20), (10, -44), (34, -16), (54, -40), (-50, -6), (50, 2)], "#ef4444"), [("Normal tissue, raised calcium", _YEL), "Stylohyoid ligament, osteoma cutis, myositis ossificans"])],
        [("Seen in 4 percent of panoramic films", _WHT), ("Add a view at right angles", _GRN), ("Mostly an incidental finding", _WHT)],
        [("Metastatic deposits: kidney, lungs, gastric mucosa, media of vessels; bilateral and symmetrical", _WHT)], cap=72, art=150)


def _svg_m26_general():
    grains = [(-34, -8), (-26, 6), (-12, -18), (-4, 2), (8, 14), (18, -10), (28, 4), (-18, 20), (2, -28), (34, -14), (12, -2)]
    return _m12("GENERAL DYSTROPHIC CALCIFICATION (TOM p703, DMR p791)", [
        ("DYING TISSUE", lambda x, y: _muc(x, y - 56, 180, 112) + _cells(x - 72, y - 34, 6, 4, "#1f2937") + _dots([(x + a, y + b) for a, b in grains], 3.5, _CA), ["Chronic inflammation or necrosis", ("Phosphatase up, alkaline, no oxygen", _YEL)]),
        ("ON THE FILM", lambda x, y: _bone(x - 110, y - 60, 220, 120) + _cyst(x, y, 62, 42) + _dots([(x + a, y + b) for a, b in grains], 2.6, _CA), ["Old, chronically inflamed cyst", ("Fine grains, rarely above 0.5 cm", _YEL)]),
        ("IN THE MOUTH", lambda x, y: _muc(x, y + 6, 180, 50) + _dome(x, y + 8, 46, 40) + _dots([(x + a * 0.6, y - 6 + b * 0.4) for a, b in grains], 3, "#64748b"), ["Gingiva, tongue, cheek, nodes", ("Usually no symptoms; solid mass", _WHT)])],
        [("Most frequent pathologic calcification", _YEL), ("Serum calcium is normal", _GRN), ("Margins irregular or indistinct", _WHT)],
        [("Also in tuberculosis, arteriosclerosis, scars and areas of fatty degeneration", _WHT)], cap=66)


def _svg_m26_nodes():
    nodes = lambda x, y: _blob(x + 48, y + 6, 13, "#94a3b8", _CA, 1) + _blob(x + 62, y + 36, 10, "#94a3b8", _CA, 1) + _blob(x + 72, y + 62, 8, "#94a3b8", _CA, 1)

    def close(x, y):
        r = _blob(x - 76, y - 14, 34, "#94a3b8", _CA, 1.5) + _path(f"M{x - 100} {y - 22} L{x - 84} {y - 10} L{x - 90} {y + 8} M{x - 76} {y - 40} L{x - 70} {y - 16} L{x - 52} {y - 8} M{x - 74} {y + 14} L{x - 64} {y}", "#475569", 2.5)
        r += _rot26(x + 14, y - 14, 34, 14, -8) + "".join(_tgt26(x + 90 + a, y - 14 + b, 11) for a, b in ((-10, -22), (18, -6), (-6, 16)))
        return r + _t(x - 76, y + 44, "NODE", _YEL, 11) + _t(x + 14, y + 44, "SIALOLITH", _YEL, 11) + _t(x + 94, y + 44, "PHLEBOLITHS", _YEL, 11) + _t(x - 76, y + 60, "cauliflower", _WHT) + _t(x + 14, y + 60, "smooth, painful", _WHT) + _t(x + 94, y + 60, "small, rings", _WHT)
    return _m12("CALCIFIED LYMPH NODES (TOM p703-704, DMR p791-792)", [
        ("SITE ON THE FILM", lambda x, y: _neck26(x, y, nodes(x, y)), [("Behind or below the angle; a row is lymph node chaining", _YEL), "Hard, mobile, round or oblong, no symptoms"]),
        ("THREE LOOK-ALIKES", close, ["Node: mass of coral, patchy with dark gaps", "Sialography helps to exclude a sialolith"])],
        [("Tuberculosis is the classic cause", _YEL), ("TOM: remove large nodes", _GRN), ("DMR: usually none; find the cause", _GRN)],
        [("Also: BCG, sarcoidosis, cat-scratch, fungal infection, treated lymphoma, calcifying metastases", _WHT)], cap=56, art=170)


def _svg_m26_tonsil():
    pts = [(28, -34), (36, -24), (24, -20), (34, -10), (42, -30), (26, -6), (40, -14)]

    def front(x, y):
        r = _oval(x, y - 10, 92, 74, "#24406f", "#94a3b8")
        for k in (-1, 1):
            r += _path(f"M{x + k * 74} {y - 50} L{x + k * 60} {y - 50} L{x + k * 56} {y + 26} L{x + k * 68} {y + 26} Z", "#cbd5e1", 1.5, "#475569")
        r += _path(f"M{x - 68} {y + 26} Q{x - 40} {y + 72} {x} {y + 72} Q{x + 40} {y + 72} {x + 68} {y + 26} L{x + 56} {y + 26} Q{x + 30} {y + 54} {x} {y + 54} Q{x - 30} {y + 54} {x - 56} {y + 26} Z", "#cbd5e1", 1.5, "#475569")
        return r + _dots([(x + 30 + a, y - 14 + b) for a, b in ((0, 0), (8, 8), (-4, 12), (6, -8), (2, 20))], 4, _CA) + _oval(x + 33, y - 8, 17, 26, "none", "#fca5a5", 1.5) + _t(x - 6, y - 26, "tonsil", _RED)
    return _m12("TONSILLOLITHS (TOM p704-705, DMR p792-793)", [
        ("PANORAMIC FILM", lambda x, y: _neck26(x, y, _path(f"M{x - 110} {y - 60} Q{x - 40} {y - 84} {x + 16} {y - 50} Q{x + 40} {y - 30} {x + 44} {y + 10}", "#fca5a5", 2, "none", "5,4") + _dots([(x - 26 + a, y - 4 + b) for a, b in pts], 3.6, _CA) + _t(x - 74, y - 80, "dorsum of tongue", _RED)), [("Speckled dots over the middle of the ramus", _YEL), "As white as cortical bone"]),
        ("FROM THE FRONT (PA, OPEN TOWNE'S)", front, [("Stones lie medial to the ramus", _GRN), "A dense bone island would lie inside the ramus"])],
        [("Recurrent tonsillitis", _WHT), ("20 to 68 years", _WHT), ("Large: pain, fetor, dysphagia", _RED), ("Remove large stones", _GRN)],
        [("Nidus: dead bacteria and pus in enlarged crypts. Size in the books: 0.5 to 14.5 cm", _WHT)], cap=56, art=170)


def _svg_m26_cysticercosis():
    rice = [(-110, 28, 20), (-80, 34, -10), (-46, 32, 12), (-18, 30, -20), (14, -10, 80), (6, 10, 70), (20, 4, 95), (10, -30, 85), (72, 0, 60), (70, 44, 75), (-60, 48, 5)]

    def path(x, y):
        r = _oval(x - 84, y - 40, 9, 9, "#fde68a", "#b45309") + _arr(x - 70, y - 38, x - 42, y - 26)
        r += _path(f"M{x - 38} {y - 52} Q{x - 40} {y - 24} {x - 24} {y - 6} Q{x + 4} {y + 14} {x + 22} {y - 10} Q{x + 30} {y - 36} {x + 2} {y - 34} Q{x - 18} {y - 34} {x - 22} {y - 54} Z", "#fca5a5", 1.8, "#7f1d1d")
        r += _rot26(x - 2, y - 14, 9, 4, 20, "#fde68a") + _arr(x + 16, y + 4, x + 34, y + 28)
        r += f'<rect x="{x - 90}" y="{y + 32}" width="180" height="22" rx="11" fill="#991b1b" stroke="#fca5a5"/>' + "".join(_rot26(x + a, y + 43, 9, 4, 0, "#fde68a") for a in (-60, -10, 40))
        return r + _t(x - 84, y - 58, "egg", _YEL) + _t(x + 58, y - 34, "stomach", _RED) + _t(x, y + 70, "blood and lymph", _RED)
    return _m12("CYSTICERCOSIS: TAENIA SOLIUM (TOM p705, DMR p793-794)", [
        ("ROUTE", path, ["Larva hatches and spreads to brain, muscle, skin, heart"]),
        ("FILM", lambda x, y: _neck26(x, y, "".join(_rot26(x + a, y + b, 8, 3.4, c) for a, b, c in rice)), [("Many grains of rice in the muscles", _YEL), "A living larva is not visible"])],
        [("Dead larva calcifies in 3 months", _YEL), ("Seizures, hydrocephalus", _RED), ("Anthelmintic early", _GRN)],
        [("Nodules: masseter, suprahyoid muscles, cheek, lip. A sialolith is not multiple", _WHT)], cap=50, art=170)


def _svg_m26_arterial():
    def ring(plaque):
        def f(x, y):
            r = _oval(x, y, 58, 58, "#7f1d1d", "#fca5a5", 2) + _oval(x, y, 44, 44, "#b91c1c", "#fca5a5", 1.2) + _oval(x, y, 32, 32, "#0b1329", "#fecaca", 2)
            if plaque:
                r += _path(f"M{x - 31} {y - 8} Q{x - 2} {y - 22} {x - 2} {y + 6} Q{x - 6} {y + 26} {x - 22} {y + 23} Q{x - 34} {y + 8} {x - 31} {y - 8} Z", "#fbbf24", 1.2, "#a16207") + _dots([(x - 22, y - 2), (x - 12, y + 4), (x - 20, y + 12), (x - 12, y - 8)], 3.6, _CA)
                return r + _t(x, y + 74, "calcium in the intima", _YEL)
            r += _oval(x, y, 44, 44, "none", _CA, 6)
            return r + _t(x, y + 74, "calcium in the media", _YEL)
        return f
    art = lambda x, y: _path(f"M{x + 58} {y + 80} Q{x + 78} {y + 50} {x + 66} {y + 28} Q{x + 58} {y} {x + 66} {y - 40}", "#b91c1c", 9) + _dots([(x + 73, y + 34), (x + 69, y + 24), (x + 75, y + 46), (x + 65, y + 14)], 4, _CA)
    return _m12("ARTERIAL CALCIFICATION (TOM p705-706, DMR p794-795)", [
        ("MONCKEBERG'S", ring(False), [("Side: pipe stem, tram track. End: ring", _YEL), "Check occlusive disease, hyperparathyroidism"]),
        ("PLAQUE", ring(True), [("Cause of cerebral emboli", _RED), "Starts at the carotid bifurcation"]),
        ("PANORAMIC FILM", lambda x, y: _neck26(x, y, art(x, y)), [("Beside the hyoid and C3-C4", _YEL), ("Refer: vascular workup", _GRN)])],
        [("Diabetes, Sturge-Weber", _WHT), ("No symptoms at first", _WHT), ("Stroke risk", _RED)],
        [("Mimic: triticeous cartilage is single, smooth and uniform", _WHT)], cap=66, art=170)


def _svg_m26_sialoliths():
    def gland(x, y):
        r = _path(f"M{x + 60} {y - 10} Q{x + 130} {y - 30} {x + 138} {y + 20} Q{x + 130} {y + 64} {x + 80} {y + 56} Q{x + 44} {y + 40} {x + 60} {y - 10} Z", "#fca5a5", 1.8, "#7c2d12")
        r += _path(f"M{x + 74} {y + 14} Q{x + 40} {y + 40} {x + 20} {y + 10} Q{x - 20} {y - 40} {x - 130} {y - 46}", "#fde68a", 9) + _path(f"M{x + 74} {y + 14} Q{x + 40} {y + 40} {x + 20} {y + 10} Q{x - 20} {y - 40} {x - 130} {y - 46}", "#7c2d12", 4)
        r += _rot26(x - 82, y - 42, 14, 5, 10) + _rot26(x + 12, y - 2, 11, 5, 58) + _blob(x + 92, y + 18, 12, "#94a3b8", _CA, 1)
        return r + _t(x - 82, y - 60, "distal duct: half", _YEL, 11) + _t(x - 72, y + 16, "proximal duct: 20 percent", _YEL, 11) + _t(x + 92, y + 74, "gland: 30 percent", _YEL, 11) + _t(x - 128, y - 28, "narrow orifice", _WHT)

    def bars(x, y):
        r = ""
        for i, (n, v, c) in enumerate((("Submandibular", 83, "#3b82f6"), ("Parotid", 10, "#10b981"), ("Sublingual", 7, "#f59e0b"))):
            yy = y - 54 + 42 * i
            r += _t(x - 60, yy + 14, n, _WHT, 10.5, "end") + f'<rect x="{x - 50}" y="{yy}" width="{v * 1.7:.0f}" height="20" rx="4" fill="{c}"/>' + _t(round(x - 38 + v * 1.7), yy + 14, f"{v} percent", _WHT, 10.5, "start")
        return r
    return _m12("SIALOLITHS (DMR p795-797)", [
        ("WHARTON'S DUCT RUNS LONG AND UPHILL", gland, [("Viscous saliva, high mineral content, dependent gland", _YEL), "Duct stone: cylindrical. Hilus stone: large, irregular"]),
        ("WHICH GLAND", bars, ["Radiolucent: under 20 percent submandibular, 40 percent parotid"])],
        [("Occlusal view, half exposure", _GRN), ("Pain and swelling at meals", _YEL), ("No sialography if stone is in distal duct", _RED)],
        [("Treatment: sialogogues, extracorporeal shock wave lithotripsy or surgical removal", _WHT)], cap=56, art=150)


def _svg_m26_phleboliths():
    vein = lambda x, y: f'<rect x="{x - 90}" y="{y - 30}" width="180" height="60" rx="26" fill="#1e3a8a" stroke="#93c5fd" stroke-width="2"/>' + _oval(x - 44, y, 20, 18, "#991b1b", "#fca5a5") + _arr(x - 18, y, x + 8, y) + _tgt26(x + 42, y, 22) + _t(x - 44, y + 50, "thrombus", _RED) + _t(x + 42, y + 50, "phlebolith", _YEL)
    return _m12("PHLEBOLITHS (TOM p706, DMR p797-799)", [
        ("CLOT TO STONE", vein, ["Slow flow; mineral starts at the core", "Calcium phosphate and carbonate"]),
        ("CHEEK FILM", lambda x, y: _neck26(x, y, _glow(x - 46, y - 22, 52, 34, "#a21caf", 0.35) + "".join(_tgt26(x + a, y + b, r) for a, b, r in ((-76, -30, 9), (-52, -8, 11), (-30, -34, 8), (-16, -10, 9), (-58, -44, 7))), cervical=False), [("Target or bull's eye, random cluster", _YEL), "Up to 6 mm, smooth; sausage from the side"]),
        ("SIALOLITHS", lambda x, y: _neck26(x, y, "".join(_rot26(x + a, y + b, 9, 4, 14) for a, b in ((-76, -8), (-50, -1), (-24, 6))), cervical=False), ["Usually one; if several, in one line"])],
        [("Head and neck: always a hemangioma", _RED), ("Pressure blanches it", _YEL), ("Bruit: cavernous type", _YEL)],
        [("Swelling changes with posture or a Valsalva maneuver. Treat the underlying cause", _WHT)], cap=62, art=150)


def _svg_m26_laryngeal():
    def neck(x, y):
        r = _rot26(x + 64, y + 42, 9, 4, 84, _CA) + _path(f"M{x + 62} {y + 84} L{x + 66} {y + 64} L{x + 72} {y + 84}", "#cbd5e1", 3, "#94a3b8")
        return _neck26(x, y, r + _line(x + 58, y + 43, x + 26, y + 54, _YEL) + _t(x + 2, y + 66, "triticeous", _YEL) + _line(x + 62, y + 78, x + 42, y + 80, _YEL) + _t(x + 10, y + 84, "thyroid", _YEL))

    def comp(x, y):
        r = _rot26(x - 60, y - 14, 34, 13, 86, _CA) + "".join(_blob(x + 60 + a, y + b, s, "#94a3b8", _CA, 1) for a, b, s in ((-6, -50, 9), (8, -26, 12), (-4, 0, 8), (6, 22, 10)))
        return r + _t(x - 60, y + 44, "7 to 9 mm by 2 to 4 mm", _WHT) + _t(x + 60, y + 50, "vertical, ragged", _WHT) + _t(x - 60, y + 62, "CARTILAGE", _GRN, 11) + _t(x + 60, y + 66, "PLAQUE", _RED, 11)
    return _m12("LARYNGEAL CARTILAGE OR CAROTID PLAQUE? (DMR p795, p799)", [
        ("LANDMARKS", neck, [("Below the greater cornu, beside the top of C4", _YEL), "Thyroid cornu: only the top 2 to 3 mm on a panoramic film"]),
        ("COMPARE", comp, ["Cartilage: one, smooth, uniform", ("Plaque: several, irregular; refer the patient", _RED)])],
        [("Triticeous: grain of wheat", _YEL), ("Hyaline cartilage, calcifies with age", _WHT), ("No treatment", _GRN)],
        [("It lies in the lateral thyrohyoid ligament", _WHT)], cap=56, art=176)


def _svg_m26_rhinolith():
    def front(x, y):
        r = _path(f"M{x} {y - 74} L{x - 34} {y + 40} Q{x} {y + 54} {x + 34} {y + 40} Z", "#e2e8f0", 1.8, "#0b1329") + _path(f"M{x} {y - 62} V{y + 42}", "#cbd5e1", 3)
        for k in (-1, 1):
            r += _path(f"M{x + k * 48} {y - 20} L{x + k * 116} {y - 24} L{x + k * 104} {y + 36} Q{x + k * 74} {y + 54} {x + k * 52} {y + 30} Z", "#e2e8f0", 1.8, "#0b1329")
            r += _path(f"M{x + k * 26} {y + 6} Q{x + k * 8} {y + 4} {x + k * 12} {y + 20}", "#f9a8d4", 5)
        r += _blob(x + 18, y + 34, 9, "#94a3b8", _CA, 1) + _blob(x - 78, y + 26, 10, "#94a3b8", _CA, 1)
        return r + _line(x + 24, y + 40, x + 44, y + 64, _YEL) + _t(x + 62, y + 76, "rhinolith", _YEL, 11) + _line(x - 78, y + 38, x - 78, y + 62, _YEL) + _t(x - 78, y + 76, "antrolith", _YEL, 11)

    def cut(x, y):
        return _oval(x, y - 6, 62, 54, "#a8a29e", "#e7e5e4", 2) + _oval(x, y - 6, 48, 41, "#78716c", "#e7e5e4", 1.2) + _oval(x, y - 6, 34, 28, "#a8a29e", "#e7e5e4", 1.2) + _oval(x, y - 6, 17, 14, "#38bdf8", "#0b1329", 1.5) + _t(x, y - 2, "nidus", "#0b1329", 10) + _t(x, y + 68, "layers of mineral salts", _YEL)
    return _m12("RHINOLITH AND ANTROLITH (TOM p706-708, DMR p799-800)", [
        ("SITES FROM THE FRONT", front, [("Rhinolith: inferior meatus. Antrolith: above the sinus floor", _YEL), "PA skull locates a rhinolith; CT shows a hyperdense mass"]),
        ("CUT STONE", cut, ["False: bead, pebble, food, cherry pit", "True: bacteria, clot, mucus, sequestrum"])],
        [("One-sided block, epistaxis", _RED), ("Greyish brown or greenish black", _WHT), ("Remove surgically", _GRN)],
        [("Complications: otitis media, sinusitis, septal and palatal perforation, dacryocystitis", _WHT)], cap=56, art=170)


def _svg_m26_stylohyoid():
    sty = lambda x, y: _path(f"M{x + 50} {y - 74} L{x + 62} {y - 70} L{x + 48} {y - 14} L{x + 43} {y - 16} Z", "#94a3b8", 1, _CA) + _path(f"M{x + 45} {y - 11} L{x + 36} {y + 8}", _CA, 5) + _path(f"M{x + 34} {y + 13} L{x + 24} {y + 32}", _CA, 4)
    nerve = lambda x, y: _path(f"M{x + 74} {y - 74} Q{x + 58} {y - 30} {x + 20} {y - 8}", "#fbbf24", 2.5) + _t(x + 84, y - 52, "IX", _YEL, 11)

    def synd(x, y):
        r = f'<rect x="{x - 128}" y="{y - 66}" width="118" height="120" rx="8" fill="#101a33" stroke="#f59e0b"/><rect x="{x + 10}" y="{y - 66}" width="118" height="120" rx="8" fill="#101a33" stroke="#3b82f6"/>'
        r += _t(x - 69, y - 46, "EAGLE'S", "#fbbf24", 11, weight="700") + _t(x + 69, y - 46, "STYLOHYOID", "#93c5fd", 11, weight="700")
        r += _wrap(x - 69, y - 24, ["Neck trauma: yes (tonsillectomy)", "Glossopharyngeal nerve", "Pharyngeal pain"], 19, 10, 14, 5)
        return r + _wrap(x + 69, y - 24, ["Neck trauma: no", "Sympathetic tissue of the carotid", "Vertigo, syncope", "More prevalent"], 19, 10, 14, 5)
    return _m12("OSSIFIED STYLOHYOID LIGAMENT (TOM p708-709, DMR p800-801)", [
        ("SIDE VIEW", lambda x, y: _neck26(x, y, nerve(x, y) + sty(x, y)), [("Thick base, tapering, 0.5 to 2.5 cm, joint-like gaps", _YEL), "From the skull base toward the lesser horn of the hyoid"]),
        ("TWO SYNDROMES (DMR)", synd, ["TOM uses Eagle's for any ossification with discomfort"])],
        [("Hard point over the tonsil", _YEL), ("Pain: swallow, turn, yawn", _RED), ("Amputate the process", _GRN)],
        [("Commonly bilateral. TMJ dysfunction has no ligament ossification on film", _WHT)], cap=56, art=170)


def _svg_m26_osteoma_cutis():
    skin = lambda x, y: f'<rect x="{x - 90}" y="{y - 40}" width="180" height="96" fill="#b98a72"/><rect x="{x - 90}" y="{y + 26}" width="180" height="30" fill="#fde68a"/>' + _path(f"M{x - 90} {y - 40} H{x - 24} Q{x} {y - 22} {x + 24} {y - 40} H{x + 90}", "#f5d0b9", 9) + _oval(x, y + 2, 26, 14, "#fbbf24", _CA, 8) + _arr(x + 60, y - 66, x + 22, y - 6, "#cbd5e1", 2) + _t(x + 62, y - 70, "needle", _WHT)

    def front(x, y):
        r = _oval(x, y, 74, 62, "#5b6b86", "#cbd5e1") + _oval(x, y - 6, 40, 52, "#475569", "#cbd5e1")
        return r + "".join(_oval(x + a, y + b, 5, 5, "#5b6b86", _CA, 3) for a, b in ((-62, 4), (-56, 24), (-60, -14), (60, 8), (56, -10))) + _t(x, y + 4, "jaws", "#e2e8f0") + _arr(x - 44, y - 2, x - 78, y - 2, "#38bdf8", 2) + _arr(x + 44, y - 2, x + 78, y - 2, "#38bdf8", 2)
    ring = lambda x, y: _oval(x, y - 6, 40, 40, "#0b1329", _CA, 17) + _t(x, y - 2, "marrow", _YEL) + _t(x, y + 62, "washer or doughnut", _YEL)
    return _m12("OSTEOMA CUTIS (TOM p709, DMR p801-802)", [
        ("SKIN SECTION", skin, ["Bone in the dermis under an old acne scar", ("Needle meets stone", _YEL)]),
        ("CHEEKS BLOWN OUT, 60 kVp", front, ["Lesions move clear of the jaws", "Skin lesions lie outside mucosal ones"]),
        ("ON THE FILM", ring, ["0.1 mm to 5 cm; single or many", ("Snowflake: calcified cystic acne", _WHT)])],
        [("Face, lip; tongue in the mouth", _WHT), ("Miliary: dozens to hundreds", _YEL), ("Cosmetic removal only", _GRN)],
        [("Excision, or erbium:YAG laser with tretinoin cream", _WHT)], cap=64, art=150)


def _svg_m26_myositis_localized():
    def jaw(x, y):
        r = _jaw16(x - 20, y, 1.15) + _teeth16(x - 20, y - 5, (-80, -60, -40, -20, 2))
        r += _path(f"M{x + 32} {y - 62} L{x + 64} {y - 58} L{x + 58} {y + 44} L{x + 14} {y + 44} Z", "#0b1329", 7, "#7f1d1d") + _path(f"M{x + 32} {y - 62} L{x + 64} {y - 58} L{x + 58} {y + 44} L{x + 14} {y + 44} Z", _CA, 2)
        for i in range(5):
            r += _path(f"M{x + 37 + 5 * i} {y - 52 + 2 * i} L{x + 22 + 7 * i} {y + 38}", "#e2e8f0", 1.6, "none", "14,5")
        return r + _line(x + 66, y + 10, x + 88, y + 26, _YEL) + _t(x + 104, y + 40, "dark band", _YEL) + _t(x + 98, y - 40, "masseter", _RED)

    def time(x, y):
        r = ""
        for i, (n, op) in enumerate((("3 to 4 weeks", 0.25), ("2 months", 0.5), ("5 to 6 months", 0.95))):
            cx = x - 88 + 88 * i
            r += _oval(cx, y - 6, 30, 48, "#7f1d1d", "#fca5a5", 1.2) + _glow(cx, y - 6, 22, 38, _CA, op if i != 1 else 0.12)
            if i == 1:
                r += "".join(_path(f"M{cx - 14 + 7 * k} {y - 36} Q{cx - 8 + 7 * k} {y - 6} {cx - 14 + 7 * k} {y + 24}", _CA, 1.4) for k in range(5))
            r += _t(cx, y + 60, n, _YEL)
        return r
    return _m12("LOCALIZED MYOSITIS OSSIFICANS (TOM p710, DMR p802-804)", [
        ("MASSETER ON THE FILM", jaw, [("Streaks along the fibers: pseudotrabeculae", _YEL), "Rim whiter than the center"]),
        ("MATURATION", time, ["Faint, then lacy or feathery, then dense", "Afterwards it may shrink"])],
        [("Injury, bleeding, scar, cartilage, bone", _WHT), ("Mass at 2 to 3 weeks", _YEL), ("Rest; excise when stationary", _GRN)],
        [("Osteogenic sarcoma is joined to the bone and destroys it: no dark band", _RED)], cap=56, art=160)


def _svg_m26_myositis_progressive():
    def body(x, y):
        r = _oval(x, y - 66, 13, 15, "#5b6b86", "#cbd5e1") + _path(f"M{x - 8} {y - 52} H{x + 8} L{x + 10} {y - 44} L{x + 34} {y - 38} L{x + 46} {y + 16} L{x + 37} {y + 18} L{x + 24} {y - 18} L{x + 22} {y + 16} L{x + 20} {y + 80} H{x + 6} L{x} {y + 26} L{x - 6} {y + 80} H{x - 20} L{x - 22} {y + 16} L{x - 24} {y - 18} L{x - 37} {y + 18} L{x - 46} {y + 16} L{x - 34} {y - 38} L{x - 10} {y - 44} Z", "#cbd5e1", 1.4, "#5b6b86")
        r += "".join(_path(f"M{x + a} {y + b} L{x + c} {y + d}", _CA, 5) for a, b, c, d in ((-5, -52, -7, -34), (5, -52, 7, -34), (-26, -32, -10, -20), (26, -32, 10, -20), (-10, -14, -8, 8), (10, -14, 8, 8)))
        return r + _t(x - 72, y - 46, "1. neck", _YEL) + _t(x + 80, y - 24, "2. upper back", _YEL) + _t(x - 78, y + 20, "3. limbs", _YEL) + _arr(x + 40, y - 6, x + 50, y + 22) + _arr(x - 40, y - 6, x - 50, y + 22)
    jaw = lambda x, y: _jaw16(x - 6, y, 1.1) + _teeth16(x - 6, y - 5, (-76, -58, -40, -22, -4)) + _path(f"M{x + 44} {y - 76} L{x + 74} {y - 72} L{x + 68} {y + 38} L{x + 28} {y + 38} Z", "#94a3b8", 1, _CA) + _t(x - 40, y - 48, "jaw fixed", _RED, 11)
    return _m12("PROGRESSIVE MYOSITIS OSSIFICANS (TOM p710-711, DMR p804)", [
        ("SPREAD", body, ["Starts before 6 years, boys more", ("Painful, hot swelling, then a firm mass", _YEL)]),
        ("MASSETER", jaw, ["Structureless bone replaces the muscle", "Coarse striae: new bone"])],
        [("Small first metatarsal", _YEL), ("Petrified man", _RED), ("Death: 3rd or 4th decade", _RED), ("No effective treatment", _GRN)],
        [("Calcinosis can resorb; this bone never disappears. Usual cause of death: respiratory embarrassment", _WHT)], cap=54, art=176)


REGISTRY.update({
    "om_m26_classification": _svg_m26_classification, "om_m26_general_dystrophic": _svg_m26_general, "om_m26_lymph_nodes": _svg_m26_nodes, "om_m26_tonsilloliths": _svg_m26_tonsil, "om_m26_cysticercosis": _svg_m26_cysticercosis,
    "om_m26_arterial": _svg_m26_arterial, "om_m26_sialoliths": _svg_m26_sialoliths, "om_m26_phleboliths": _svg_m26_phleboliths, "om_m26_laryngeal": _svg_m26_laryngeal, "om_m26_rhinolith": _svg_m26_rhinolith,
    "om_m26_stylohyoid": _svg_m26_stylohyoid, "om_m26_osteoma_cutis": _svg_m26_osteoma_cutis, "om_m26_myositis_localized": _svg_m26_myositis_localized, "om_m26_myositis_progressive": _svg_m26_myositis_progressive,
})

LAYMAN_ANALOGIES.update({
    "om_m26_classification": {"title": "Scale in the Pipes", "analogy": "Scale on a rusty pipe is dystrophic. Scale on a good pipe with good water is idiopathic. Scale on every pipe because the water is too hard is metastatic."},
    "om_m26_general_dystrophic": {"title": "Salt on a Dried Pond", "analogy": "Where the water has gone still and dried, white salt is left behind. Dead tissue collects calcium in the same way."},
    "om_m26_lymph_nodes": {"title": "Old Battlefield Bunkers", "analogy": "After a long fight with tuberculosis the guard posts are filled with concrete. They are hard and quiet, and the fight is over."},
    "om_m26_tonsilloliths": {"title": "Pebbles in a Sponge", "analogy": "The holes of a sponge trap dirt. If it is never washed out, the dirt sets into grit."},
    "om_m26_cysticercosis": {"title": "Rice Thrown Over Cloth", "analogy": "One throw scatters many grains, all of one shape. A single stone in a pipe looks quite different."},
    "om_m26_arterial": {"title": "Lined Pipe or Blocked Pipe", "analogy": "Monckeberg's stiffens the wall like a metal lining. Plaque grows into the bore, and a piece can break off and travel."},
    "om_m26_sialoliths": {"title": "Long Uphill Drain", "analogy": "Thick water in a long uphill pipe with a small outlet leaves sediment. The submandibular duct is that pipe."},
    "om_m26_phleboliths": {"title": "Pearl in a Slow Stream", "analogy": "A grain rests in still water and gains layer after layer. Many pearls mean a wide, slow pool: the hemangioma."},
    "om_m26_laryngeal": {"title": "One Grain of Wheat", "analogy": "A single smooth grain beside the path belongs there. A line of broken gravel does not."},
    "om_m26_rhinolith": {"title": "A Bead That Became a Stone", "analogy": "Leave a bead in hard water and it grows a crust. A bead in a child's nose does the same over years."},
    "om_m26_stylohyoid": {"title": "Rope Turned to Bone", "analogy": "A soft rope from the skull to the hyoid lets the throat move. When it turns to bone, each swallow rubs against a stick."},
    "om_m26_osteoma_cutis": {"title": "Buttons Under the Skin", "analogy": "Each lesion is a small ring of bone, like a button sewn beneath an old scar."},
    "om_m26_myositis_localized": {"title": "Bruise That Sets Like Plaster", "analogy": "Blood in a torn muscle should drain away. Here it sets, first as soft plaster and then as bone."},
    "om_m26_myositis_progressive": {"title": "Slowly Turning to Stone", "analogy": "Each bout of swelling leaves another muscle as bone, until the body is held like a statue."},
})

FLASHCARDS.update(_cards25(_chapters_of("om_soft_tissue_calcifications")))


# ---------------------------------------------------------------- TOM Chapter 27 (bacterial infections)

def _rod27(x, y, a=0, col="#f472b6", l=9):
    return f'<rect x="{x - l}" y="{y - 2.5}" width="{2 * l}" height="5" rx="2.5" transform="rotate({a} {x} {y})" fill="{col}"/>'


def _node27(x, y, r=9, col="#fca5a5"):
    return _oval(x, y, r, r * 0.8, col, "#7f1d1d", 1.2)


def _ulc27(x, y, kind):
    """Ulcer in section: rolled, punched or undermined edge. Surface at y."""
    d = {"rolled": "M -80 0 L -42 0 Q -34 -16 -24 -8 Q -20 8 -12 14 L 12 14 Q 20 8 24 -8 Q 34 -16 42 0 L 80 0 L 80 46 L -80 46 Z",
         "punched": "M -80 0 L -28 0 L -28 30 L 28 30 L 28 0 L 80 0 L 80 46 L -80 46 Z",
         "undermined": "M -80 0 L -16 0 L -38 24 Q 0 34 38 24 L 16 0 L 80 0 L 80 46 L -80 46 Z"}[kind]
    b = {"rolled": ("M -14 14 L 14 14", "#b45309"), "punched": ("M -26 30 L 26 30", "#b91c1c"), "undermined": ("M -34 25 Q 0 34 34 25", "#fde047")}[kind]
    return _path(_pt22(d, x, y), "#f9a8d4", 2, "#7f1d4e") + _path(_pt22(b[0], x, y), b[1], 6)


def _leg27(x, y, bent=True):
    c = 30 if bent else 0
    return _path(f"M{x - 14} {y - 60} Q{x - 14 - c} {y} {x - 12} {y + 56} L{x + 8} {y + 56} Q{x + 6 - c} {y} {x + 12} {y - 60} Z", "#cbd5e1", 1.8, "#94a3b8")


def _throat27(x, y, tonsil="#ef4444", over=""):
    r = _oval(x, y, 74, 54, "#3b0a18", "#e58aa5", 7) + _path(f"M{x - 58} {y - 14} Q{x - 30} {y - 40} {x - 8} {y - 26} Q{x} {y - 4} {x + 8} {y - 26} Q{x + 30} {y - 40} {x + 58} {y - 14}", "#fda4af", 7)
    r += _oval(x - 38, y + 4, 13, 19, tonsil, "#7f1d1d") + _oval(x + 38, y + 4, 13, 19, tonsil, "#7f1d1d") + _oval(x, y + 40, 40, 13, _TNG, "#881337", 1)
    return r + over


def _svg_m27_overview():
    def line(x, y):
        r = _arr(x - 380, y, x + 390, y, "#94a3b8", 3)
        for px, n, t, c in ((-330, "EXPOSURE", "day 0", _WHT), (-190, "PRIMARY", "3 to 90 days", _YEL), (-40, "SECONDARY", "4 to 10 weeks later", _YEL), (120, "LATENT", "silent, serology positive", _GRN), (290, "TERTIARY", "from the third year", _RED)):
            r += _oval(x + px, y, 9, 9, c, "#0b1329") + _t(x + px, y - 24, n, c, 12, weight="700") + _t(x + px, y + 28, t, _WHT, 10.5)
        r += f'<rect x="{x - 345}" y="{y + 44}" width="470" height="22" rx="6" fill="#7f1d1d"/>' + _t(x - 110, y + 59, "EARLY: up to two years, infectious", "#fecaca", 11)
        return r + f'<rect x="{x + 135}" y="{y + 44}" width="250" height="22" rx="6" fill="#1e3a5f"/>' + _t(x + 260, y + 59, "LATE: destructive, not infectious", "#bfdbfe", 11)
    return _m12("SYPHILIS: TIME LINE (TOM p715-718)", [("TREPONEMA PALLIDUM: SEXUAL OR THROUGH THE PLACENTA", line, [("Quaternary: malignant tertiary neurosyphilis in HIV", _RED)])],
        [("Treponemal test confirms", _YEL), ("VDRL, RPR follow therapy", _YEL), ("Penicillin 2.4 million units IM", _GRN)],
        [("VDRL at 1, 3, 6, 9, 12, 18 and 24 months. Dark field microscopy is unreliable for oral lesions", _WHT)], cap=36, art=170)


def _svg_m27_primary():
    lip = lambda x, y: _lip20(x, y, 1.0, _oval(x + 28, y + 22, 21, 15, "#b45309", "#7c2d12", 2) + _oval(x + 28, y + 22, 13, 9, "#7f1d1d", "none", 0))
    tng = lambda x, y: _tng(x, y, 1.0, over=_path(f"M{x - 26} {y - 6} Q{x - 14} {y - 18} {x - 4} {y - 4} Q{x + 6} {y + 8} {x + 20} {y - 2}", "#e5e7eb", 9))
    pap = lambda x, y: _lip20(x, y, 1.0, _oval(x - 70, y - 6, 12, 8, "#fca5a5", "#7f1d1d") + _oval(x - 70, y + 7, 12, 8, "#fca5a5", "#7f1d1d") + _line(x - 84, y, x - 56, y, "#450a0a"))
    return _m12("PRIMARY AND SECONDARY SYPHILIS IN THE MOUTH (TOM p716)", [
        ("PRIMARY: CHANCRE", lip, [("Copper border, reddish brown base", _YEL), "0.5 to 2 cm, indurated, heals in 3 to 8 weeks"]),
        ("SECONDARY: SNAIL TRACK", tng, [("Mucus patches that have joined", _YEL), "Grayish white on a red base; bleeds if rubbed"]),
        ("SECONDARY: SPLIT PAPULE", pap, [("Cracked papule at the commissure", _YEL), ("Highly infectious", _RED)])],
        [("Primary: regional rubbery nodes", _WHT), ("Secondary: generalized nodes", _WHT), ("Condyloma latum: silver gray, flat", _WHT)],
        [("Lues maligna: explosive necrotic ulcers when immunity is compromised", _RED)], cap=66)


def _svg_m27_tertiary():
    pal = lambda x, y: _pal20(x, y, over=_oval(x, y - 8, 15, 13, "#0b1329", "#7f1d1d", 3))
    tng = lambda x, y: _tng(x, y, 1.0, over="".join(_path(f"M{x + a} {y + b} q8 9 16 0", "#881337", 2.5) for a, b in ((-30, -20), (6, -24), (-34, 4), (-6, 2), (16, 6), (-20, 24), (4, 26))))
    def eye(x, y):
        r = ""
        for k, (s, rr, c) in enumerate((("near object", 6, _GRN), ("light", 14, _RED))):
            yy = y - 32 + 64 * k
            r += _path(f"M{x - 34} {yy} Q{x} {yy - 28} {x + 34} {yy} Q{x} {yy + 28} {x - 34} {yy} Z", "#cbd5e1", 1.5, "#f8fafc") + _oval(x, yy, 17, 17, "#60a5fa", "#1e3a8a") + _oval(x, yy, rr, rr, "#020617", "none", 0) + _t(x - 74, yy + 4, s, c, 11) + _t(x + 76, yy + 4, "small" if k == 0 else "stays wide", c, 11)
        return r
    return _m12("TERTIARY SYPHILIS (TOM p716-717)", [
        ("PALATAL GUMMA", pal, [("Midline; punched out; may perforate", _RED), "Vertical walls, dull red granulomatous base"]),
        ("TUFTED TONGUE", tng, ["Scars of healed gummata", ("Luetic glossitis: papillae lost, firm", _YEL)]),
        ("ARGYLL ROBERTSON PUPIL", eye, [("Accommodates, ignores light", _YEL), "General paresis"])],
        [("One third gumma", _WHT), ("One third cardiovascular", _RED), ("One third neurosyphilis", _WHT)],
        [("Tabes dorsalis: slapping gait, Romberg's sign, tabetic crises, Charcot's joint. Aorta: 80 percent of deaths", _WHT)], cap=66, art=140)


def _svg_m27_radiographic():
    def jaw(over):
        return lambda x, y: _jaw16(x, y, 1.1) + _teeth16(x, y - 5, (-72, -54, -36, -18, 0)) + over(x, y)
    cen = jaw(lambda x, y: _glow(x - 40, y + 20, 30, 14, "#0b1329", 0.55) + _glow(x - 40, y + 20, 20, 9, "#0b1329", 0.8) + _glow(x + 14, y + 22, 18, 10, "#0b1329", 0.7))
    cor = jaw(lambda x, y: _path(f"M{x - 60} {y + 52} Q{x - 46} {y + 18} {x - 20} {y + 20} Q{x + 4} {y + 22} {x + 14} {y + 52} Z", "#f8fafc", 1.5, "#0b1329"))
    per = jaw(lambda x, y: "".join(_path(f"M{x - 82} {y + 58 + 8 * i} L{x + 44} {y + 58 + 8 * i} Q{x + 78 + 6 * i} {y + 54 + 7 * i} {x + 88 + 7 * i} {y + 28}", "#e2e8f0", 3) for i in range(3)))
    return _m12("SYPHILIS OF THE JAWS ON THE FILM (TOM p717-718)", [
        ("CENTRAL GUMMA", cen, [("Ill-defined, merges with bone", _YEL), "Areas fuse into one dark shadow"]),
        ("CORTICAL GUMMA", cor, [("Sharp margin, open to the surface", _YEL), "Cortex first, cancellous bone later"]),
        ("PERIOSTITIS", per, [("Layers of new bone parallel to the jaw", _YEL), "Dark line between the layers"])],
        [("Primary stage: no bone change", _GRN), ("Gumma: maxilla, hard palate", _WHT), ("Periostitis: mandible", _WHT)],
        [("Diffuse infiltration: islands of bone, pus and sequestra, like untreated osteomyelitis", _RED)], cap=66, art=150)


def _svg_m27_congenital():
    def teeth(x, y):
        r = "".join(_path(f"M{x + a - 13} {y - 34} L{x + a - 17} {y - 10} Q{x + a - 12} {y + 8} {x + a - 9} {y + 14} L{x + a - 4} {y + 14} Q{x + a} {y + 4} {x + a + 4} {y + 14} L{x + a + 9} {y + 14} Q{x + a + 12} {y + 8} {x + a + 17} {y - 10} L{x + a + 13} {y - 34} Z", "#64748b", 1.2, "#f8fafc") for a in (-76, -36))
        r += _path(f"M{x + 20} {y + 20} Q{x + 6} {y - 8} {x + 30} {y - 24} Q{x + 56} {y - 34} {x + 80} {y - 24} Q{x + 104} {y - 8} {x + 90} {y + 20} Z", "#a16207", 1.2, "#fde68a") + "".join(_oval(x + a, y + b, 8, 7, "#fef3c7", "#a16207", 1) for a, b in ((38, -18), (54, -24), (70, -18), (46, -8), (62, -8)))
        return r + _t(x - 56, y + 40, "screwdriver", _YEL, 11) + _t(x + 55, y + 40, "mulberry", _YEL, 11)
    ear = lambda x, y: _path(f"M{x - 16} {y + 42} Q{x - 40} {y - 54} {x + 8} {y - 52} Q{x + 44} {y - 44} {x + 26} {y - 2} Q{x + 10} {y + 14} {x + 10} {y + 34} Q{x} {y + 56} {x - 16} {y + 42} Z", "#cbd5e1", 2, "#c08497") + _path(f"M{x - 6} {y + 12} Q{x - 16} {y - 32} {x + 8} {y - 32} Q{x + 22} {y - 26} {x + 8} {y - 6}", "#7f1d1d", 2.5) + _line(x - 48, y - 52, x + 48, y + 52, "#ef4444")
    eye = lambda x, y: _path(f"M{x - 66} {y} Q{x} {y - 58} {x + 66} {y} Q{x} {y + 58} {x - 66} {y} Z", "#cbd5e1", 2, "#f8fafc") + _oval(x, y, 29, 29, "#94a3b8", "#475569") + _glow(x, y, 24, 24, "#e2e8f0", 0.8) + _path(f"M{x - 60} {y} Q{x - 44} {y - 8} {x - 26} {y - 4} M{x + 60} {y} Q{x + 44} {y + 8} {x + 26} {y + 5}", "#ef4444", 1.5)
    return _m12("CONGENITAL SYPHILIS: HUTCHINSON'S TRIAD (TOM p718)", [
        ("TEETH", teeth, [("Notched incisors, bud shaped first molars", _YEL), "Hypoplasia; dirty yellow molars"]),
        ("EAR", ear, [("Eighth nerve deafness", _YEL), "Appears after 2 years"]),
        ("EYE", eye, [("Interstitial keratitis", _YEL), "Cloudy cornea, new vessels, loss of vision"])],
        [("Rhagades: mouth and anus", _WHT), ("Saber shin", _WHT), ("Saddle nose, frontal bossing", _WHT), ("Higoumenakis: clavicle", _WHT)],
        [("Early (first 2 years): rhinitis, rash, bullae, peeling palms and soles", _WHT)], cap=66)


def _svg_m27_nonvenereal():
    yaws = lambda x, y: _face(x, y) + _oval(x - 12, y + 2, 7, 12, "#fca5a5", "#7f1d1d") + _oval(x + 12, y + 2, 7, 12, "#fca5a5", "#7f1d1d") + _t(x + 76, y + 4, "goundou", _YEL)
    pin = lambda x, y: f'<rect x="{x - 80}" y="{y - 50}" width="160" height="100" rx="14" fill="#8d5a3b"/>' + _pat(x - 24, y, ((-34, -20), (0, -34), (32, -14), (28, 22), (-6, 34), (-36, 16)), "#e7c9b4") + "".join(_oval(x + a, y + b, 8, 6, "#e7c9b4", "none", 0) for a, b in ((38, -30), (54, 4), (36, 30)))
    return _m12("NON-VENEREAL TREPONEMATOSES (TOM p719-720)", [
        ("BEJEL: ENDEMIC SYPHILIS", lambda x, y: _leg27(x - 44, y) + _t(x + 34, y - 6, "sabre tibia", _YEL, 11) + _t(x + 34, y + 12, "bows forward", _WHT, 10), ["Mucus patches, angular stomatitis", ("Rhinopharyngitis mutilans", _RED)]),
        ("PINTA", pin, [("Skin only: pintides, then loss of pigment", _YEL), "Satellites around the primary papule"]),
        ("YAWS", yaws, [("Frambesial papilloma, goundou", _YEL), ("Gangosa: palate and nose destroyed", _RED)])],
        [("T. pallidum, spirillar form", _WHT), ("T. carateum", _WHT), ("T. pertenue", _WHT)],
        [("Penicillin is the drug of choice in all three. Milder course than venereal syphilis", _GRN)], cap=66, art=140)


def _svg_m27_gonorrhea():
    def gon(x, y):
        r = _cells(x - 84, y - 60, 7, 2)
        for a, b in ((-60, -66), (-37, -44), (-13, -28), (12, -10), (36, 10), (60, 26), (-40, 20), (-8, 36)):
            r += _oval(x + a - 4, y + b, 3.6, 5, "#f472b6", "#831843", 0.8) + _oval(x + a + 4, y + b, 3.6, 5, "#f472b6", "#831843", 0.8)
        return r + _t(x, y + 62, "between the cells to connective tissue", _WHT)
    def face(x, y):
        r = _prof(x, y)
        for a, b, tx, n in ((-46, 24, -92, "lip"), (6, 4, 84, "TMJ"), (-18, 34, -88, "tongue"), (10, 44, 86, "pharynx")):
            r += _oval(x + a, y + b, 5, 5, "#ef4444", "#fecaca") + _line(x + a, y + b, x + tx + (18 if tx < 0 else -18), y + b, _YEL) + _t(x + tx, y + b + 4, n, _YEL, 11)
        return r
    return _m12("GONORRHEA (TOM p720-721)", [
        ("NEISSERIA GONORRHOEAE", gon, ["Gram negative, oval, in pairs", ("Discharge in 2 to 3 days", _YEL)]),
        ("HEAD AND NECK SITES", face, ["Multiple painful round gray white erosions", ("TMJ in 14 percent: fibrous ankylosis", _RED)])],
        [("15 to 24 years, males", _WHT), ("Incubation 2 to 5 days", _WHT), ("Smear, culture, fluorescent antibody", _YEL)],
        [("Ceftriaxone 125 to 250 mg IM with doxycycline 100 mg twice a day for 7 days", _GRN)], cap=56, art=160)


def _svg_m27_strep():
    th = lambda x, y: _throat27(x, y, over=_dots([(x - 40, y - 4), (x - 34, y + 8), (x - 42, y + 12), (x + 36, y - 2), (x + 42, y + 8), (x + 35, y + 14)], 3.6, "#fde047") + _dots([(x - 26, y - 34), (x - 16, y - 30), (x + 14, y - 32), (x + 26, y - 36), (x + 2, y - 38)], 2.2, "#b91c1c"))
    return _m12("STREPTOCOCCAL TONSILLITIS AND PHARYNGITIS (TOM p721-722)", [
        ("THROAT", th, [("Yellowish exudate, palatal petechiae", _YEL), "Red oropharynx and tonsils"]),
        ("NECK", lambda x, y: _prof(x, y) + _node27(x + 10, y + 52) + _node27(x + 24, y + 60, 7) + _t(x + 82, y + 56, "cervical nodes", _YEL), ["Sudden sore throat, fever, dysphagia"])],
        [("Beta-hemolytic streptococci", _WHT), ("Adeno, entero, influenza viruses", _WHT), ("Headache, vomiting", _WHT)],
        [("Penicillin or cephalosporin; erythromycin if sensitive; analgesic; warm saline gargle", _GRN)], cap=50, art=160)


def _svg_m27_leprosy_types():
    def scale(x, y):
        r = f'<path d="M{x - 380} {y + 66} L{x + 380} {y + 66} L{x - 380} {y + 40} Z" fill="#10b981" opacity="0.7"/><path d="M{x - 380} {y + 74} L{x + 380} {y + 74} L{x + 380} {y + 100} Z" fill="#ef4444" opacity="0.7"/>'
        r += _t(x - 330, y + 34, "immunity", _GRN, 11) + _t(x + 344, y + 114, "bacilli", _RED, 11)
        for a, n, b in ((-270, "TUBERCULOID", "few, sharp, numb patches"), (0, "BORDERLINE", "mixed picture"), (270, "LEPROMATOUS", "many ill-defined nodules, claw hand")):
            r += _t(x + a, y - 92, n, _YEL, 12, weight="700") + _t(x + a, y - 76, b, _WHT, 10.5)
        sk = lambda a: f'<rect x="{x + a - 95}" y="{y - 66}" width="190" height="86" rx="12" fill="#8d5a3b"/>'
        r += sk(-270) + _oval(x - 270, y - 23, 34, 25, "#8d5a3b", "#dc2626", 5) + _oval(x - 270, y - 23, 28, 19, "#e7c9b4", "none", 0)
        r += sk(0) + _pat(x - 20, y - 26, ((-24, -14), (0, -22), (24, -10), (18, 16), (-14, 20)), "#d9a78a") + _pat(x + 46, y - 14, ((-14, -8), (4, -14), (16, 0), (4, 14), (-14, 8)), "#d9a78a")
        r += sk(270) + "".join(_glow(x + 270 + a, y - 23 + b, q, q * 0.8, "#dc8a78", 0.85) for a, b, q in ((-66, -22, 13), (-36, 8, 16), (-6, -20, 14), (26, 10, 17), (56, -18, 14), (74, 14, 10), (-74, 18, 10)))
        return r
    return _m12("LEPROSY: IMMUNITY DECIDES THE TYPE (TOM p722)", [("FROM HIGH TO LOW IMMUNITY", scale, [("Borderline leprosy lies between the two poles", _YEL)])],
        [("M. leprae, Hansen 1868", _WHT), ("Lives in Schwann cells", _WHT), ("Not grown in culture", _WHT)],
        [("ENL: crops of tender nodules in the latter half of the first year of treatment", _RED)], cap=36, art=240)


def _svg_m27_leprosy_oral():
    def curve(x, y):
        r = _line(x - 170, y + 50, x + 175, y + 50, "#94a3b8") + _line(x - 170, y + 50, x - 170, y - 56, "#94a3b8")
        r += _path(f"M{x - 170} {y + 48} Q{x - 150} {y - 30} {x - 134} {y - 30} Q{x - 118} {y - 30} {x - 100} {y + 44}", "#38bdf8", 3) + _path(f"M{x - 80} {y + 46} Q{x - 20} {y + 40} {x + 40} {y - 48} Q{x + 90} {y + 30} {x + 165} {y + 46}", "#fbbf24", 3)
        return r + _t(x - 128, y - 40, "FERNANDEZ", "#7dd3fc", 11) + _t(x + 44, y - 56, "MITSUDA", _YEL, 11) + _t(x - 134, y + 66, "24 to 48 hours", _WHT) + _t(x - 52, y + 66, "1 to 2 weeks", _WHT) + _t(x + 44, y + 66, "4 weeks", _WHT)
    def face(x, y):
        r = _face(x, y - 4, 1.0, "#8d6e63") + "".join(_path(f"M{x - 30} {y - 46 + 8 * i} Q{x} {y - 54 + 8 * i} {x + 30} {y - 46 + 8 * i}", "#4e342e", 2.5) for i in range(3)) + _oval(x - 50, y + 14, 6, 14, "#8d6e63", "#cbd5e1") + _oval(x + 50, y + 14, 6, 14, "#8d6e63", "#cbd5e1") + _oval(x, y + 4, 11, 5, "#4e342e", "none", 0)
        for yy, n, a in ((-46, "leonine folds", 32), (4, "saddle nose", 12), (22, "long earlobe", 54)):
            r += _line(x + a, y + yy, x + 92, y + yy, _YEL) + _t(x + 98, y + yy + 4, n, _YEL, 11, "start")
        return r
    return _m12("LEPROSY: FACE AND LEPROMIN TEST (TOM p723-724)", [
        ("FACE", lambda x, y: face(x - 50, y), ["Lepromas: tongue, lips, hard palate", ("Pink anterior teeth: pulpal necrosis", _RED)]),
        ("LEPROMIN TEST", curve, [("Positive: tuberculoid, good prognosis. Negative: lepromatous", _YEL), "Introduced by Mitsuda, 1919"])],
        [("Paucibacillary: 6 months", _GRN), ("Multibacillary: 24 months", _GRN), ("Add clofazimine 50 mg", _WHT)],
        [("Rifampicin 600 mg once a month and dapsone 100 mg daily in both. Ziehl-Neelsen stain: morphological index", _WHT)], cap=62, art=160)


def _svg_m27_tb_general():
    def body(x, y):
        r = _person(x, y + 2, 1.35) + _oval(x - 9, y - 18, 7, 13, "#fca5a5", "#7f1d1d") + _oval(x + 9, y - 18, 7, 13, "#fca5a5", "#7f1d1d") + _dots([(x - 9, y - 26)], 4, "#fde047")
        for a, b, tx, n, c in ((-9, -26, -170, "PRIMARY: inhaled, lung", _YEL), (6, -46, 170, "SCROFULA: neck nodes, infected milk", _YEL), (0, 6, -170, "POTT'S DISEASE: spine, child", _WHT), (12, 30, 170, "MILIARY: blood to kidney, liver", _RED), (-34, 14, -170, "", _WHT), (26, -4, 170, "LUPUS VULGARIS: skin", _WHT)):
            if n:
                r += _line(x + a, y + b, x + (tx + 62 if tx < 0 else tx - 62), y + b, c) + _t(x + (tx + 58 if tx < 0 else tx - 58), y + b + 4, n, c, 11, "end" if tx < 0 else "start")
        return r
    return _m12("TUBERCULOSIS: ONE BACILLUS, MANY NAMES (TOM p724-725)", [("SITES", body, [("Primary: new host. Secondary: reactivation. Cold abscess: no marked pain or heat", _YEL)])],
        [("Evening rise 0.5 to 2 F", _WHT), ("Night sweats, hemoptysis", _WHT), ("Consumption: wasting", _WHT)],
        [("Class 0 not exposed, 1 exposed, 2 infected, 3 current disease, 4 past disease, 5 suspect", _GRN)], cap=36, art=190)


def _svg_m27_tb_oral():
    def skin(x, y):
        r = _path(f"M{x - 170} {y - 26} L{x + 150} {y - 34} L{x + 170} {y + 26} L{x - 170} {y + 40} Z", "#7c2d12", 1.5, _SKN) + _oval(x + 10, y + 2, 44, 20, "#fca5a5", "none", 0) + _oval(x + 10, y + 2, 24, 13, "#dc2626", "#7f1d1d")
        r += _line(x - 14, y + 30, x + 34, y + 30, _YEL) + _line(x - 14, y + 24, x - 14, y + 36, _YEL) + _line(x + 34, y + 24, x + 34, y + 36, _YEL)
        return r + _t(x + 10, y + 56, "measure the hard area, not the redness", _YEL, 11) + _t(x + 10, y - 50, "under 5 mm: negative; 5 to 9: doubtful; 10 or more: positive", _WHT, 10.5)
    ulc = lambda x, y: _ulc27(x, y - 22, "undermined") + _dots([(x - 52, y - 25), (x - 66, y - 24), (x + 50, y - 25), (x + 66, y - 24)], 4.5, "#e5e7eb") + _t(x - 100, y - 44, "sentinel tubercles", _WHT) + _t(x, y + 42, "yellowish granular base, undermined edge", _YEL, 11)
    return _m12("ORAL TUBERCULOSIS (TOM p725-727)", [
        ("ULCER IN SECTION", ulc, ["Tongue first, then palate, lips, cheek, gingiva", ("Painful, slow, minimum induration", _YEL)]),
        ("MANTOUX TEST", skin, ["5 units of PPD in 0.1 mL, intradermal", "Table 27.1"])],
        [("3 sputum samples", _WHT), ("Mandible: osteitis", _WHT), ("Rubber dam, no aerosol", _GRN), ("Culture positive: delay", _RED)],
        [("Isoniazid 5 mg/kg, maximum 300 mg daily, with rifampicin and ethambutol", _GRN)], cap=56, art=150)


def _svg_m27_actinomycosis():
    def gran(x, y):
        import math as _m
        r = _oval(x, y, 40, 38, "#312e81", "#818cf8", 1.5) + "".join(_path(f"M{x + a} {y + b} l14 8 l-6 12", "#a5b4fc", 1.4) for a, b in ((-26, -20), (0, -28), (12, -10), (-22, 6), (-4, 4), (8, 12)))
        for i in range(18):
            t = i * _m.pi / 9
            r += _path(f"M{x + 40 * _m.cos(t):.0f} {y + 38 * _m.sin(t):.0f} L{x + 54 * _m.cos(t):.0f} {y + 52 * _m.sin(t):.0f}", "#fb7185", 5)
        return r + _line(x + 20, y, x + 80, y - 24, "#a5b4fc") + _t(x + 84, y - 26, "filaments: hematoxylin", "#c7d2fe", 11, "start") + _line(x + 50, y + 22, x + 80, y + 34, "#fb7185") + _t(x + 84, y + 38, "clubs: eosin", "#fda4af", 11, "start")
    face = lambda x, y: _prof(x, y, 1.05) + _glow(x - 8, y + 42, 30, 18, "#7e22ce", 0.75) + _dots([(x - 22, y + 40), (x - 6, y + 48), (x + 8, y + 38)], 4, "#fde047") + "".join(_path(f"M{x + a} {y + b} l0 13", "#fde047", 2.5) for a, b in ((-22, 42), (-6, 50), (8, 40))) + _t(x + 104, y + 46, "sinuses, sulfur granules", _YEL, 11)
    return _m12("ACTINOMYCOSIS (TOM p727-728)", [
        ("CERVICOFACIAL FORM", lambda x, y: face(x - 40, y - 4), ["Submandibular, painless, indurated, purplish", ("Trismus before pus", _YEL)]),
        ("SULFUR GRANULE", lambda x, y: gran(x - 70, y), [("Ray fungus appearance", _YEL), "Anaerobic, gram positive, non-acid fast"])],
        [("Mucosal breach needed", _WHT), ("Socket stays dark", _WHT), ("Human bite: skin form", _WHT)],
        [("Two-fold therapy: surgery, then penicillin IV for 2 to 4 weeks and orally for 4 to 6 weeks", _GRN)], cap=56, art=150)


def _svg_m27_noma():
    face = lambda x, y: _face(x, y) + _pat(x + 24, y + 24, ((-24, -16), (0, -24), (22, -10), (22, 14), (0, 26), (-22, 14)), "#1e1b4b", "#fbbf24", 2.5) + _oval(x + 22, y + 26, 11, 9, "#7f1d1d", "none", 0) + "".join(f'<rect x="{x + 14 + 6 * i}" y="{y + 21}" width="5" height="8" fill="#f8fafc"/>' for i in range(3))
    def steps(x, y):
        r = ""
        for i, (a, c) in enumerate((("1. small gingival ulcers", "#f59e0b"), ("2. skin turns black", "#f87171"), ("3. line of demarcation, slough", "#fb7185"), ("4. perforation, bare jaw", "#ef4444"))):
            r += _box(x - 120, y - 70 + 36 * i, 240, 28, a, c, 11)
        return r
    return _m12("NOMA (CANCRUM ORIS) (TOM p728-729)", [
        ("BLUE-BLACK CHEEK", face, ["Fusobacterium necrophorum", ("Foul odor, high fever", _RED)]),
        ("COURSE", steps, ["Malnourished child, often after measles"])],
        [("1. Fluids, electrolytes", _GRN), ("2. Blood", _GRN), ("3. Penicillin", _GRN), ("4. Reconstruction", _GRN)],
        [("Nomein: to devour. Death from toxemia, pneumonia or septicemia", _WHT)], cap=50, art=150)


def _svg_m27_scarlet():
    dot = [(-30, -16), (-14, -22), (6, -20), (24, -14), (-34, 4), (-16, 0), (14, 2), (32, 6), (-24, 22), (0, 18), (22, 22), (-8, 36), (10, 38)]
    white = lambda x, y: _tng(x, y, 1.0, "#f1f5f9", over=_dots([(x + a, y + b) for a, b in dot], 3.4, "#dc2626"))
    red = lambda x, y: _tng(x, y, 1.0, "#b91c1c", over=_dots([(x + a, y + b) for a, b in dot], 3.8, "#f87171") + _path(f"M{x - 24} {y - 8} Q{x - 20} {y + 14} {x - 10} {y + 28}", "#fecaca", 3))
    face = lambda x, y: _face(x, y, 1.0, "#ef6b6b") + _oval(x, y + 32, 27, 18, "#fde2d8", "none", 0) + _path(f"M{x - 15} {y + 32} Q{x} {y + 26} {x + 15} {y + 32} Q{x} {y + 40} {x - 15} {y + 32} Z", "#7f1d1d", 1, "#c0566b")
    return _m12("SCARLET FEVER (TOM p729-730)", [
        ("WHITE STRAWBERRY: FIRST", white, ["White coat, red swollen fungiform papillae"]),
        ("RED RASPBERRY: LATER", red, ["Coat lost from tip and margins; deep red, glistening"]),
        ("FACE", face, [("Circumoral pallor in a flushed face", _YEL)])],
        [("Rash on day 2 or 3", _WHT), ("Sunburn with goose pimples", _YEL), ("Pastia's line in folds", _WHT)],
        [("Group A beta-hemolytic streptococci, erythrogenic toxin. Late: rheumatic fever, glomerulonephritis. Penicillin", _WHT)], cap=52)


def _svg_m27_diphtheria():
    mem = lambda x, y: _throat27(x, y, "#94a3b8", _path(f"M{x - 52} {y - 6} Q{x - 40} {y - 26} {x - 24} {y - 14} Q{x} {y + 4} {x + 24} {y - 14} Q{x + 40} {y - 26} {x + 52} {y - 6} Q{x + 50} {y + 24} {x + 28} {y + 18} Q{x} {y + 10} {x - 28} {y + 18} Q{x - 50} {y + 24} {x - 52} {y - 6} Z", "#e2e8f0", 1.5, "#94a3b8") + _path(f"M{x - 28} {y + 19} Q{x} {y + 11} {x + 28} {y + 19}", "#ef4444", 4))
    def tox(x, y):
        r = _oval(x - 120, y, 34, 26, "#94a3b8", "#e2e8f0") + _t(x - 120, y + 4, "toxin", "#0b1329", 11, weight="700")
        for i, n in enumerate(("heart: failure", "nerve: palate paralysis", "kidney: nephritis", "adrenal, muscle")):
            yy = y - 54 + 36 * i
            r += _arr(x - 84, y - 9 + 6 * i, x - 20, yy, "#ef4444") + _box(x - 14, yy - 13, 170, 26, n, "#f87171", 11)
        return r
    return _m12("DIPHTHERIA (TOM p730)", [
        ("ADHERENT MEMBRANE", mem, [("Thick, grayish; bleeds when removed", _RED), "Bacteria, dead epithelium, macrophages, fibrin"]),
        ("TOXIN TRAVELS IN THE BLOOD", tox, ["Soft palate paralysis in the 3rd to 5th week"])],
        [("Incubation 2 days", _WHT), ("Bull neck, croup", _RED), ("Toxoid prevents", _GRN)],
        [("Antitoxin: mild 10,000 to 20,000, moderate 20,000 to 40,000, severe 50,000 to 100,000 units, with penicillin or erythromycin", _GRN)], cap=56, art=150)


def _svg_m27_cat():
    arm = lambda x, y: _path(f"M{x - 180} {y - 22} L{x + 60} {y - 20} Q{x + 120} {y - 26} {x + 150} {y - 6} Q{x + 160} {y + 14} {x + 120} {y + 20} L{x - 180} {y + 24} Z", "#7c2d12", 1.5, _SKN) + "".join(_path(f"M{x - 90 + 14 * i} {y - 14} L{x - 40 + 14 * i} {y + 16}", "#dc2626", 2) for i in range(3)) + _dots([(x + 14, y + 2)], 7, "#b91c1c") + _t(x - 60, y + 44, "scratch", _YEL, 11) + _t(x + 26, y + 44, "papule or vesicle", _YEL, 11)
    neck = lambda x, y: _prof(x, y) + _oval(x + 6, y + 42, 17, 13, "#fca5a5", "#7f1d1d") + _node27(x + 6, y + 14, 8) + f'<line x1="{x + 100}" y1="{y + 62}" x2="{x + 16}" y2="{y + 43}" stroke="#e2e8f0" stroke-width="3"/>' + _t(x + 110, y + 48, "needle from the side", _GRN, 11)
    return _m12("CAT SCRATCH DISEASE (TOM p730-731)", [
        ("SKIN", arm, ["Incubation 3 to 14 days"]),
        ("NODES IN 1 TO 3 WEEKS", lambda x, y: neck(x - 30, y), [("Preauricular, submaxillary, cervical", _YEL), "Painful, then soft; last 1 to 6 months"])],
        [("Bartonella henselae", _WHT), ("3 of 4 criteria", _YEL), ("Parinaud: eye and node", _WHT)],
        [("Self-limiting. Analgesic; erythromycin first, or doxycycline", _GRN)], cap=50, art=150)


def _svg_m27_tularemia():
    rab = lambda x, y: _oval(x, y + 20, 42, 28, "#a8a29e", "#57534e") + _oval(x - 38, y - 8, 20, 17, "#a8a29e", "#57534e") + _oval(x - 44, y - 40, 6, 22, "#a8a29e", "#57534e") + _oval(x - 30, y - 42, 6, 22, "#a8a29e", "#57534e") + _oval(x - 44, y - 11, 3, 3, "#0b1329", "none", 0) + _oval(x + 42, y + 12, 9, 9, "#f5f5f4", "#57534e", 1)
    arm = lambda x, y: _path(f"M{x - 100} {y + 14} L{x + 60} {y + 8} L{x + 100} {y - 40} L{x + 118} {y - 24} L{x + 76} {y + 44} L{x - 100} {y + 46} Z", "#7c2d12", 1.5, _SKN) + _oval(x - 56, y + 30, 14, 9, "#7f1d1d", "#fde047", 2) + _path(f"M{x - 42} {y + 29} Q{x + 10} {y + 18} {x + 56} {y + 22}", "#ef4444", 2, "none", "5,3") + _node27(x + 68, y + 16, 14)
    mem = lambda x, y: _throat27(x, y, "#cbd5e1", _glow(x, y + 2, 30, 14, "#e2e8f0", 0.85))
    return _m12("TULAREMIA: RABBIT FEVER (TOM p731)", [
        ("SOURCE", rab, ["Rabbit, muskrat, ground squirrel; infected meat"]),
        ("SKIN AND NODE", arm, [("One suppurative ulcer, very large nodes", _YEL)]),
        ("THROAT", mem, [("Membrane like diphtheria, severe pain", _RED)])],
        [("Francisella tularensis", _WHT), ("Up to 7 days", _WHT), ("Agglutination titer rises", _YEL)],
        [("Streptomycin and tetracycline. Types: cutaneous, ophthalmic, pleuropulmonary, oral, abdominal", _GRN)], cap=52)


def _svg_m27_tetanus():
    arch = lambda x, y: _path(f"M{x - 100} {y + 44} Q{x} {y - 74} {x + 84} {y + 34}", "#94a3b8", 20) + _oval(x + 92, y + 40, 16, 15, "#94a3b8", "#cbd5e1") + _line(x - 124, y + 60, x + 124, y + 60, "#64748b") + _t(x, y + 30, "spine arches", _YEL, 11)
    def face(x, y):
        r = _face(x, y)
        return r + _oval(x, y + 33, 24, 10, "#5b6b86", "none", 0) + _path(f"M{x - 26} {y + 24} Q{x} {y + 44} {x + 26} {y + 24} Q{x} {y + 34} {x - 26} {y + 24} Z", "#1e293b", 1.2, "#f8fafc") + _path(f"M{x - 34} {y + 18} l-6 -6 M{x + 34} {y + 18} l6 -6", "#fbbf24", 2.5)
    def path(x, y):
        r = ""
        for i, (a, c) in enumerate((("dirty wound, no oxygen", "#f59e0b"), ("tetanospasmin", "#ef4444"), ("brainstem, anterior horn", "#a78bfa"), ("spasm: jaw first", "#fb7185"))):
            r += _box(x - 95, y - 68 + 36 * i, 190, 26, a, c, 10.5)
        return r
    return _m12("TETANUS (TOM p731-732)", [
        ("RISUS SARDONICUS", face, [("Corners drawn back, lip protruded", _YEL), "Lock jaw; forehead cannot wrinkle"]),
        ("OPISTHOTONOS", arch, [("Respiratory spasm kills", _RED), "Reflex spasms after stimuli"]),
        ("TOXIN PATH", path, ["Clostridium tetani: anaerobic, gram positive"])],
        [("Antitoxin 20,000 IU IV", _GRN), ("Penicillin G 1,000,000 units", _GRN), ("Diazepam", _GRN), ("Nutrition", _GRN)],
        [("Forms: local (under 1 percent mortality), generalized, cephalic (7th nerve), neonatal (3 to 10 days), chronic", _WHT)], cap=62, art=150)


def _svg_m27_rhinoscleroma():
    def nose(w, dots, gum=0):
        def f(x, y):
            r = _path(f"M{x - 12} {y - 54} Q{x - 14} {y - 10} {x - w} {y + 14} Q{x - w - 6} {y + 38} {x - w * 0.5:.0f} {y + 34} Q{x} {y + 44} {x + w * 0.5:.0f} {y + 34} Q{x + w + 6} {y + 38} {x + w} {y + 14} Q{x + 14} {y - 10} {x + 12} {y - 54}", "#7c2d12", 2, _SKN)
            r += _oval(x - w * 0.45, y + 26, 8, 6, "#3b1f12", "none", 0) + _oval(x + w * 0.45, y + 26, 8, 6, "#3b1f12", "none", 0)
            if gum:
                r += _oval(x - w * 0.45, y + 26, 7, 5, "#f87171", "none", 0) + _oval(x + w * 0.45, y + 26, 7, 5, "#f87171", "none", 0)
            return r + "".join(_oval(x + a, y + b, q, q * 0.85, "#e58aa5", "#9f1239", 1) for a, b, q in dots)
        return f
    return _m12("RHINOSCLEROMA: THREE STAGES (TOM p732-733)", [
        ("1. RHINITIS", nose(30, ()), ["Blocked nose, deformity, epistaxis"]),
        ("2. INFILTRATIVE", nose(36, (), 1), ["Granulation tissue, hoarse voice", ("Numb soft palate", _YEL)]),
        ("3. NODULAR", nose(56, ((-40, 6, 12), (40, 4, 13), (-22, -12, 10), (22, -14, 9), (0, 10, 12)), 1), [("Hebra nose", _RED), "Larynx and trachea may be blocked"])],
        [("Klebsiella rhinoscleromatis", _WHT), ("20 to 40 years, both sexes", _WHT), ("Antibiotics", _GRN)],
        [("Mouth: granulomas of lip, soft palate and tonsil; impaired taste; enlarged upper lip and uvula", _WHT)], cap=56)


def _svg_m27_granuloma_inguinale():
    def mac(x, y):
        r = _pat(x, y, ((-66, -30), (-10, -58), (56, -40), (72, 10), (30, 54), (-40, 48), (-74, 14)), "#4c1d95", "#a78bfa", 2) + _oval(x + 38, y - 10, 17, 14, "#a78bfa", "#ddd6fe")
        for a, b, t in ((-40, -18, 20), (-14, -30, 80), (-34, 14, 130), (-6, 6, 40), (10, 32, 100), (-24, 34, 10)):
            r += f'<g transform="rotate({t} {x + a} {y + b})">' + _oval(x + a, y + b, 11, 5, "#ddd6fe", "#6d28d9", 1) + _dots([(x + a - 8, y + b), (x + a + 8, y + b)], 3.4, "#db2777") + '</g>'
        return r
    lip = lambda x, y: _lip20(x, y, 1.0, _pat(x + 10, y + 20, ((-44, -8), (-10, -14), (34, -10), (44, 6), (10, 18), (-34, 14)), "#b91c1c", "#fca5a5", 5))
    return _m12("GRANULOMA INGUINALE (DONOVANOSIS) (TOM p733)", [
        ("DONOVAN BODIES", mac, [("Safety pins: dark at both ends", _YEL), "Gram negative oval bacteria in the smear"]),
        ("LIP LESION", lip, ["Wide shallow ulcer, raised granular margin", "Old lesions: multiple extraoral sinuses"])],
        [("Ulcerative: painful, bleeds", _WHT), ("Exuberant: granular mass", _WHT), ("Cicatricial: scar", _WHT)],
        [("Calymmatobacterium granulomatis. Azithromycin until healed, 2 to 3 weeks", _GRN)], cap=56, art=150)


def _svg_m27_lgv():
    groin = lambda x, y: _path(f"M{x - 120} {y - 62} L{x + 120} {y - 62} L{x + 104} {y + 66} L{x - 60} {y + 66} Q{x - 100} {y + 30} {x - 120} {y - 62} Z", "#7c2d12", 1.5, _SKN) + _path(f"M{x - 96} {y - 42} L{x + 70} {y + 34}", "#7c2d12", 5) + "".join(_node27(x + a, y + b, 12) for a, b in ((-52, -44), (-14, -28), (26, -10), (66, 6))) + "".join(_node27(x + a, y + b, 12) for a, b in ((-70, -8), (-32, 10), (6, 28), (42, 46))) + _line(x + 70, y + 34, x + 122, y + 34, _YEL) + _t(x + 128, y + 38, "ligament", _YEL, 10.5, "start")
    tng = lambda x, y: _tng(x, y, 1.15, over="".join(_path(f"M{x + a} {y - 24} Q{x + a + 5} {y} {x + a * 0.7:.0f} {y + 28}", "#7f1d1d", 3) for a in (-26, -12, 12, 26)) + _oval(x - 18, y + 34, 7, 5, "#fde68a", "#b91c1c", 1.5))
    return _m12("LYMPHOGRANULOMA VENEREUM (TOM p733-734)", [
        ("GROOVE SIGN", groin, [("Nodes above and below the inguinal ligament", _YEL), "Firm, tender, adherent; purulent fistulae"]),
        ("TONGUE", tng, [("Commonest oral site", _YEL), "Shallow non-indurated ulcers; later scars and grooves"])],
        [("Chlamydia trachomatis", _WHT), ("Incubation 10 days", _WHT), ("Node biopsy: tiny cocci", _WHT)],
        [("Macrolides, tetracycline, fluoroquinolones; surgery for bubos and scars", _GRN)], cap=56, art=150)


def _svg_m27_myiasis():
    def larva(x, y, a=0, s=1.0):
        return f'<g transform="translate({x} {y}) rotate({a}) scale({s})">' + "".join(_oval(-16 + 8 * i, 0, 6, 6 - abs(i - 2) * 0.6, "#fef3c7", "#a16207", 1) for i in range(5)) + '</g>'
    def cyc(x, y):
        r = _oval(x, y - 50, 9, 6, "#475569", "#cbd5e1") + _oval(x - 10, y - 58, 10, 4, "#cbd5e1", "#94a3b8", 0.8) + _oval(x + 10, y - 58, 10, 4, "#cbd5e1", "#94a3b8", 0.8) + _t(x, y - 26, "fly (Diptera)", _WHT)
        r += "".join(_oval(x + 96 + a, y + 26 + b, 6, 3, "#f8fafc", "#94a3b8", 1) for a, b in ((-12, 0), (0, -5), (10, 2), (-2, 7))) + _t(x + 96, y + 52, "100 to 500 eggs", _WHT) + larva(x - 96, y + 28, 10, 1.2) + _t(x - 96, y + 52, "maggots", _WHT)
        r += _arr(x + 38, y - 40, x + 84, y + 10) + _arr(x + 66, y + 32, x - 62, y + 32) + _arr(x - 88, y + 10, x - 38, y - 42)
        return r + _t(x, y + 24, "under 1 week", _YEL, 11) + _t(x - 92, y - 22, "about 2 weeks", _YEL, 11)
    gum = lambda x, y: _bone(x - 150, y + 14, 300, 54) + _path(f"M{x - 150} {y - 26} H{x + 20} L{x + 32} {y - 4} L{x + 46} {y - 26} H{x + 150} V{y + 14} H{x - 150} Z", "#be185d", 1.5, "#f9a8d4") + _path(f"M{x + 34} {y - 6} Q{x + 10} {y + 10} {x - 90} {y + 8}", "#450a0a", 14) + larva(x - 60, y + 8, 0, 1.1) + larva(x - 8, y + 8, -6, 1.0) + _t(x + 36, y - 36, "opening", _YEL, 11) + _t(x - 60, y + 42, "bone", "#e2e8f0", 11)
    return _m12("ORAL MYIASIS (TOM p734)", [
        ("LIFE CYCLE", cyc, ["Eggs on food, wounds, necrotic tissue, pockets"]),
        ("TUNNEL UNDER THE MUCOPERIOSTEUM", gum, [("The lesion may pulsate as larvae move", _YEL)])],
        [("1. Hydrogen peroxide", _GRN), ("2. Ether, turpentine oil", _GRN), ("3. Remove larvae", _GRN), ("4. Whitehead varnish", _GRN)],
        [("At risk: mouth-breathers, mental retardation, cerebral palsy, hemiplegia, poor oral hygiene", _WHT)], cap=46, art=150)


REGISTRY.update({
    "om_m27_syphilis_overview": _svg_m27_overview, "om_m27_syphilis_primary_secondary": _svg_m27_primary, "om_m27_syphilis_tertiary": _svg_m27_tertiary, "om_m27_syphilis_radiographic": _svg_m27_radiographic, "om_m27_syphilis_congenital": _svg_m27_congenital,
    "om_m27_nonvenereal_treponematoses": _svg_m27_nonvenereal, "om_m27_gonorrhea": _svg_m27_gonorrhea, "om_m27_strep_tonsillitis": _svg_m27_strep, "om_m27_leprosy_types": _svg_m27_leprosy_types, "om_m27_leprosy_oral": _svg_m27_leprosy_oral,
    "om_m27_tb_general": _svg_m27_tb_general, "om_m27_tb_oral": _svg_m27_tb_oral, "om_m27_actinomycosis": _svg_m27_actinomycosis, "om_m27_noma": _svg_m27_noma, "om_m27_scarlet_fever": _svg_m27_scarlet,
    "om_m27_diphtheria": _svg_m27_diphtheria, "om_m27_cat_scratch": _svg_m27_cat, "om_m27_tularemia": _svg_m27_tularemia, "om_m27_tetanus": _svg_m27_tetanus, "om_m27_rhinoscleroma": _svg_m27_rhinoscleroma,
    "om_m27_granuloma_inguinale": _svg_m27_granuloma_inguinale, "om_m27_lymphogranuloma_venereum": _svg_m27_lgv, "om_m27_myiasis": _svg_m27_myiasis,
})

LAYMAN_ANALOGIES.update({
    "om_m27_syphilis_overview": {"title": "Fire That Goes Quiet", "analogy": "A small flame, a blaze, then embers under ash. Nobody sees smoke in the latent phase, but the test still finds the heat."},
    "om_m27_syphilis_primary_secondary": {"title": "Seed, Then Pollen", "analogy": "One seed is planted at one spot. Weeks later pollen from it is all over the field."},
    "om_m27_syphilis_tertiary": {"title": "Alarm Louder Than the Thief", "analogy": "Few germs remain, but the body overreacts and breaks its own walls. That broken wall is the gumma."},
    "om_m27_syphilis_radiographic": {"title": "Damp, Hole and Plaster", "analogy": "A central gumma is a damp patch inside the wall. A cortical gumma is a hole dug from outside. Periostitis is coat after coat of plaster."},
    "om_m27_syphilis_congenital": {"title": "A Mold Bent Early", "analogy": "Teeth are cast in a mold. If the mold is squeezed while it sets, every tooth from it keeps the pinch."},
    "om_m27_nonvenereal_treponematoses": {"title": "Three Cousins", "analogy": "One spoils only the paint, which is pinta. The other two, bejel and yaws, also bend the beams."},
    "om_m27_gonorrhea": {"title": "Slipping Between the Bricks", "analogy": "The germ does not break the bricks. It goes through the mortar, and the alarm rings on the other side in two or three days."},
    "om_m27_strep_tonsillitis": {"title": "Guards at the Gate", "analogy": "Tonsils are guards at the gate of the throat. In the fight they swell, and the yellow exudate is the debris."},
    "om_m27_leprosy_types": {"title": "Police Strength", "analogy": "A strong force keeps trouble to one street with clear borders. A weak force lets it spread across the town."},
    "om_m27_leprosy_oral": {"title": "Two Knocks at the Door", "analogy": "Fernandez knocks within two days and leaves. Mitsuda comes weeks later and stays, but only if someone strong is at home."},
    "om_m27_tb_general": {"title": "Sleeping Lodger", "analogy": "The first visit ends with the lodger locked in a calcified room. When the house grows weak, the lodger wakes."},
    "om_m27_tb_oral": {"title": "River Bank", "analogy": "Water cuts under the bank and leaves a lip of grass above. The tuberculous ulcer has the same overhanging edge."},
    "om_m27_actinomycosis": {"title": "Roots Under Paving", "analogy": "Slow roots spread in every direction, lift the stones and come up at many points. Cutting one shoot is not enough."},
    "om_m27_noma": {"title": "Fire in Dry Grass", "analogy": "A spark goes out in a green field. In a starved, dry one it burns through everything in days."},
    "om_m27_scarlet_fever": {"title": "Two Fruits", "analogy": "A strawberry under cream shows red points through white. Wash off the cream and it is a raspberry."},
    "om_m27_diphtheria": {"title": "Factory and Smoke", "analogy": "The factory stays on the tonsil. The smoke travels and harms the heart and nerves, so you must clear the smoke too."},
    "om_m27_cat_scratch": {"title": "Late Parcel", "analogy": "The scratch is posted today. The parcel, a sore gland, arrives one to three weeks later."},
    "om_m27_tularemia": {"title": "Diphtheria's Double", "analogy": "Same gray coat in the throat, a different owner. Ask about rabbits before you name it."},
    "om_m27_tetanus": {"title": "Brakes Cut", "analogy": "Muscles need a brake as well as an engine. The toxin leaves the engine running and the smallest touch sets it racing."},
    "om_m27_rhinoscleroma": {"title": "Blocked, Filled, Swollen", "analogy": "A pipe first drips, then fills with soft growth, then bulges out of shape."},
    "om_m27_granuloma_inguinale": {"title": "Safety Pins", "analogy": "Each germ is dark at both ends and pale in the middle, like a closed pin."},
    "om_m27_lymphogranuloma_venereum": {"title": "Valley Between Two Hills", "analogy": "Two rows of swollen nodes rise on each side of a tight band, and the band becomes the valley."},
    "om_m27_myiasis": {"title": "Unlocked Kitchen", "analogy": "Food left open in a warm room brings flies. An open, unclean mouth does the same."},
})

FLASHCARDS.update(_cards25(_chapters_of("om_bacterial_infections")))
