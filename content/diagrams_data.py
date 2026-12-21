# -*- coding: utf-8 -*-
"""
Original inline SVG schematics, intuitive analogies, and active-recall flashcards
for Oral Medicine and Radiology Pro. Zero textbook images, radiographs or Unicode emojis.
Coverage: Part B Radiology, DMR Reference Chapter 1.
"""

_SVG_OPEN = '<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:\'Plus Jakarta Sans\',sans-serif; background:#0b1329; border-radius:12px;">'

_PANEL = "#101a33"
_ACCENT = "#3b82f6"
_ACCENT_TEXT = "#93c5fd"
_TITLE = "#bfdbfe"


def _title(w, text):
    return f'<rect width="{w}" height="100%" fill="#0b1329" rx="12"/><text x="{w // 2}" y="32" fill="{_TITLE}" font-size="15" font-weight="700" text-anchor="middle">{text}</text>'


# ---------------------------------------------------------------- Chapter 1

def _svg_r01_timeline():
    events = [
        (1895, "Roentgen", "Discovery of X-rays", "#f59e0b"),
        (1896, "Walkhoff", "First dental radiograph", "#10b981"),
        (1896, "Kells", "First live intraoral (US)", "#10b981"),
        (1901, "Rollins", "Dangers of X-rays", "#ef4444"),
        (1904, "Price", "Bisecting angle", "#3b82f6"),
        (1913, "Coolidge", "Hot cathode tube", "#a78bfa"),
        (1916, "Raper", "First textbook", "#3b82f6"),
        (1920, "McCormack", "Long distance paralleling", "#3b82f6"),
        (1925, "Raper", "Bite-wing film", "#3b82f6"),
        (1933, "Numata", "Panoramic proposed", "#f59e0b"),
        (1947, "Fitzgerald", "Long cone paralleling", "#3b82f6"),
        (1949, "Paatero", "Slit beam panoramic", "#f59e0b"),
    ]
    x0, x1, y = 60, 860, 250
    parts = [_SVG_OPEN.format(w=920, h=470), _title(920, "TIMELINE OF DENTAL RADIOLOGY 1895-1949 (DMR p17-30)")]
    parts.append(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="#e2e8f0" stroke-width="3"/>')
    for yr in (1895, 1905, 1915, 1925, 1935, 1945):
        x = x0 + (yr - 1895) * (x1 - x0) / 55
        parts.append(f'<line x1="{x:.0f}" y1="{y - 6}" x2="{x:.0f}" y2="{y + 6}" stroke="#94a3b8"/><text x="{x:.0f}" y="{y + 24}" fill="#94a3b8" font-size="10" text-anchor="middle">{yr}</text>')
    for i, (yr, who, what, col) in enumerate(events):
        x = x0 + (yr - 1895) * (x1 - x0) / 55 + (8 if i == 2 else 0)
        up = i % 2 == 0
        ty = y - 60 - (i % 4) * 22 if up else y + 60 + (i % 4) * 22
        parts.append(f'<line x1="{x:.0f}" y1="{y}" x2="{x:.0f}" y2="{ty + (8 if up else -18):.0f}" stroke="{col}" stroke-dasharray="3,3"/>')
        parts.append(f'<circle cx="{x:.0f}" cy="{y}" r="6" fill="{col}"/>')
        parts.append(f'<text x="{x:.0f}" y="{ty - 6:.0f}" fill="#e2e8f0" font-size="11" font-weight="700" text-anchor="middle">{yr} {who}</text>')
        parts.append(f'<text x="{x:.0f}" y="{ty + 8:.0f}" fill="#cbd5e1" font-size="9.5" text-anchor="middle">{what}</text>')
    parts.append('<text x="460" y="452" fill="#94a3b8" font-size="10.5" text-anchor="middle">Colour key: amber = discovery and panoramic; green = first dental radiographs; red = hazard; blue = techniques and teaching; violet = tube</text>')
    parts.append('</svg>')
    return "".join(parts)


def _svg_r01_tubes():
    return (_SVG_OPEN.format(w=880, h=440) + _title(880, "GAS TUBE VERSUS COOLIDGE HOT CATHODE TUBE (DMR p24-25)") + f'''
            <rect x="24" y="50" width="404" height="300" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <text x="226" y="74" fill="{_ACCENT_TEXT}" font-size="12.5" font-weight="700" text-anchor="middle">1. GAS (COLD CATHODE) TUBE</text>
            <ellipse cx="210" cy="190" rx="150" ry="70" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/>
            <circle cx="330" cy="120" r="26" fill="#13223e" stroke="#f59e0b" stroke-width="1.6"/>
            <text x="330" y="124" fill="#fbbf24" font-size="9" text-anchor="middle">regulator</text>
            <path d="M74 170 Q90 190 74 210" fill="none" stroke="#94a3b8" stroke-width="4"/>
            <text x="74" y="236" fill="#94a3b8" font-size="10" text-anchor="middle">cold cathode</text>
            <rect x="300" y="174" width="44" height="32" fill="#475569" transform="rotate(-45 322 190)"/>
            <text x="320" y="240" fill="#94a3b8" font-size="10" text-anchor="middle">anode / target</text>
            <g fill="#a78bfa"><circle cx="150" cy="180" r="3"/><circle cx="180" cy="205" r="3"/><circle cx="215" cy="172" r="3"/><circle cx="240" cy="210" r="3"/><circle cx="130" cy="210" r="3"/></g>
            <text x="190" y="150" fill="#c4b5fd" font-size="10" text-anchor="middle">residual gas = electron source</text>
            <text x="226" y="290" fill="#cbd5e1" font-size="10.5" text-anchor="middle">Vacuum rises with use: tube turns 'cranky'</text>
            <text x="226" y="306" fill="#cbd5e1" font-size="10.5" text-anchor="middle">Regulator bulb (caustic potash) re-releases gas</text>
            <text x="226" y="322" fill="#cbd5e1" font-size="10.5" text-anchor="middle">Each tube tested before use</text>

            <rect x="452" y="50" width="404" height="300" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <text x="654" y="74" fill="{_ACCENT_TEXT}" font-size="12.5" font-weight="700" text-anchor="middle">2. COOLIDGE HOT CATHODE TUBE (1913)</text>
            <ellipse cx="654" cy="190" rx="160" ry="66" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/>
            <path d="M520 172 L540 172 L540 208 L520 208" fill="none" stroke="#94a3b8" stroke-width="3"/>
            <path d="M524 182 q4 -6 8 0 q4 6 8 0" fill="none" stroke="#f59e0b" stroke-width="2"/>
            <text x="530" y="236" fill="#fbbf24" font-size="10" text-anchor="middle">tungsten filament</text>
            <text x="530" y="250" fill="#94a3b8" font-size="9.5" text-anchor="middle">in focusing cup</text>
            <line x1="545" y1="190" x2="740" y2="190" stroke="#60a5fa" stroke-width="2" stroke-dasharray="6,4"/>
            <text x="640" y="182" fill="#93c5fd" font-size="10" text-anchor="middle">electrons in high vacuum</text>
            <rect x="742" y="170" width="18" height="40" fill="#cbd5e1"/>
            <rect x="760" y="166" width="54" height="48" fill="#b45309"/>
            <text x="787" y="236" fill="#fbbf24" font-size="9.5" text-anchor="middle">copper backing</text>
            <text x="751" y="160" fill="#e2e8f0" font-size="9.5" text-anchor="middle">tungsten target</text>
            <line x1="751" y1="210" x2="700" y2="268" stroke="#f472b6" stroke-width="2"/>
            <text x="690" y="282" fill="#f9a8d4" font-size="10" text-anchor="middle">X-ray beam</text>
            <text x="654" y="306" fill="#cbd5e1" font-size="10.5" text-anchor="middle">Heat to fins, circulating water, later oil (Hirsh; Waite 1919)</text>
            <text x="654" y="322" fill="#cbd5e1" font-size="10.5" text-anchor="middle">Self-rectified 1916; shockproof Victor CDX 1918-1919</text>

            <rect x="24" y="362" width="832" height="62" fill="{_PANEL}" stroke="#10b981" stroke-width="1.5" rx="8"/>
            <text x="440" y="384" fill="#34d399" font-size="12" font-weight="700" text-anchor="middle">COOLIDGE TUBE PERMITTED</text>
            <text x="440" y="406" fill="#cbd5e1" font-size="10.5" text-anchor="middle">1 flexible quality and quantity | 2 greater stability | 3 smaller size | 4 longer life | 5 direct operation from a transformer</text>
        </svg>''')


_REGISTRY = {
    "rad_r01_discovery_and_pioneers": _svg_r01_timeline,
    "rad_r01_equipment_evolution": _svg_r01_tubes,
}


def generate_svg_schematic(ch_id, title=""):
    """Return an original inline SVG schematic by topic ID, or an empty string if unknown."""
    for key, fn in _REGISTRY.items():
        if key in ch_id:
            return fn()
    return ""


LAYMAN_ANALOGIES = {
    "rad_r01_discovery_and_pioneers": {
        "title": "A Shadow Play Before Anyone Knew the Lamp Was Dangerous",
        "analogy": "The first radiographs were shadow plays: a lamp nobody could see threw the shadow of bone onto a glowing screen. The pioneers learnt the rules of the play (put the plate close and parallel, keep the lamp far away) years before they learnt that the lamp itself burned, which is why the early safety ideas of Rollins and Price read like rules written after the fire."
    },
    "rad_r01_equipment_evolution": {
        "title": "From a Leaky Kettle to a Thermostat Boiler",
        "analogy": "The gas tube was like a kettle that boiled only when it had the right amount of air leaking in: as it aged it sealed itself and stopped working, so it had to be warmed or topped up with gas. Coolidge's tube was the modern boiler with a thermostat - heat a wire and you get exactly as many electrons as you ask for, every time."
    },
}

FLASHCARDS = {
    "rad_r01_discovery_and_pioneers": [
        {"q": "Who discovered X-rays and with what screen?", "a": "W.C. Roentgen, 1895, barium platinocyanide screen and a Crooke's tube in black paper (p18)."},
        {"q": "First dental radiograph?", "a": "Otto Walkhoff, 1896, 25 minutes; in fact the first bite-wing image (p20)."},
        {"q": "Father of Dental Radiology?", "a": "C. Edmund Kells (p21)."},
        {"q": "Rollins' three precautions?", "a": "Leaded glasses; leaded tube housing; irradiate only the area of interest (p27)."},
        {"q": "Bisecting angle technique introduced by?", "a": "Weston A Price, 1904, on the rule of isometry (p27)."}
    ],
    "rad_r01_equipment_evolution": [
        {"q": "Three components of the early X-ray machine?", "a": "Induction coil, interrupter, rheostat (p22)."},
        {"q": "Most universally used interrupter?", "a": "Electrolytic (Wehnelt, 1899) (p22)."},
        {"q": "1 H unit?", "a": "One-third of the skin erythema dose of a middle aged man, approximately 100 r (p24)."},
        {"q": "Coolidge tube electron source?", "a": "A heated coil of tungsten as the filament-cathode, 1913 (p24)."},
        {"q": "Father of Panoramic Radiography?", "a": "Y.V. Paatero (p29)."}
    ],
}
