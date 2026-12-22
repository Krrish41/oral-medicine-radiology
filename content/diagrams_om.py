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
