# -*- coding: utf-8 -*-
"""
Original inline SVG schematics, analogies and flashcards for Part A (Oral Medicine, TOM Reference).
Merged into the registries of diagrams_data.py. Zero textbook images, radiographs or Unicode emojis.
Coverage so far: TOM Reference Chapter 8.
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
