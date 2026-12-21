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


# ---------------------------------------------------------------- Chapter 2

def _svg_r02_atom():
    shells = [("K", 1, 2, 60), ("L", 2, 8, 100), ("M", 3, 18, 140)]
    parts = [_SVG_OPEN.format(w=880, h=430), _title(880, "ATOM, BINDING ENERGY, IONIZATION &amp; CHARACTERISTIC RADIATION (DMR p33-35)")]
    cx, cy = 230, 235
    parts.append(f'<rect x="24" y="50" width="420" height="360" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>')
    for name, n, cap, r in shells:
        parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#475569" stroke-width="1.5"/>')
        parts.append(f'<text x="{cx + r - 4}" y="{cy - 6}" fill="{_ACCENT_TEXT}" font-size="11" font-weight="700">{name}</text>')
        parts.append(f'<text x="{cx}" y="{cy - r - 6}" fill="#94a3b8" font-size="9.5" text-anchor="middle">n={n}, 2n&#178;={cap}</text>')
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="22" fill="#7c2d12" stroke="#f59e0b" stroke-width="1.5"/><text x="{cx}" y="{cy + 4}" fill="#fde68a" font-size="9.5" text-anchor="middle">p+ n</text>')
    parts.append(f'<circle cx="{cx - 60}" cy="{cy}" r="6" fill="#ef4444"/><text x="{cx - 60}" y="{cy + 22}" fill="#f87171" font-size="9" text-anchor="middle">vacancy</text>')
    parts.append(f'<circle cx="{cx + 42}" cy="{cy + 42}" r="6" fill="#60a5fa"/><circle cx="{cx - 70}" cy="{cy - 70}" r="6" fill="#60a5fa"/><circle cx="{cx + 99}" cy="{cy + 14}" r="6" fill="#60a5fa"/>')
    parts.append(f'<path d="M60 120 L{cx - 66} {cy - 6}" stroke="#f472b6" stroke-width="2.5" marker-end="url(#ar)"/><text x="64" y="112" fill="#f9a8d4" font-size="10">incoming energy</text>')
    parts.append(f'<path d="M{cx - 64} {cy + 6} L70 380" stroke="#60a5fa" stroke-width="2" stroke-dasharray="5,3"/><text x="70" y="396" fill="#93c5fd" font-size="10">ejected e- (negative ion)</text>')
    parts.append(f'<path d="M{cx - 99} {cy + 14} Q{cx - 90} {cy + 10} {cx - 66} {cy + 2}" stroke="#34d399" stroke-width="2" fill="none"/>')
    parts.append(f'<path d="M{cx - 100} {cy + 40} l-40 40" stroke="#fbbf24" stroke-width="2.5"/><text x="{cx - 150}" y="{cy + 98}" fill="#fde68a" font-size="10" text-anchor="middle">characteristic photon</text>')
    parts.append('<defs><marker id="ar" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#f472b6"/></marker></defs>')
    parts.append(f'''<rect x="462" y="50" width="394" height="170" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <text x="659" y="74" fill="{_ACCENT_TEXT}" font-size="12.5" font-weight="700" text-anchor="middle">TUNGSTEN BINDING ENERGIES</text>
            <rect x="500" y="92" width="280" height="26" fill="#1d4ed8" rx="4"/><text x="510" y="110" fill="#fff" font-size="11">K shell  70 keV (70,000 eV)</text>
            <rect x="500" y="126" width="48" height="26" fill="#3b82f6" rx="4"/><text x="556" y="144" fill="#e2e8f0" font-size="11">L shell  12 keV</text>
            <rect x="500" y="160" width="12" height="26" fill="#93c5fd" rx="3"/><text x="520" y="178" fill="#e2e8f0" font-size="11">M shell  3 keV</text>
            <text x="659" y="208" fill="#94a3b8" font-size="10" text-anchor="middle">Energy supplied must exceed the binding energy</text>
            <rect x="462" y="232" width="394" height="178" fill="{_PANEL}" stroke="#10b981" stroke-width="1.5" rx="8"/>
            <text x="659" y="256" fill="#34d399" font-size="12.5" font-weight="700" text-anchor="middle">IONIZATION versus EXCITATION</text>
            <text x="480" y="282" fill="#e2e8f0" font-size="11">Ionization: electron removed -&gt; ion pair</text>
            <text x="496" y="300" fill="#cbd5e1" font-size="10.5">atom = positive ion; electron = negative ion</text>
            <text x="496" y="318" fill="#cbd5e1" font-size="10.5">usually followed by X-radiation</text>
            <text x="480" y="346" fill="#e2e8f0" font-size="11">Excitation: electron raised to higher level</text>
            <text x="496" y="364" fill="#cbd5e1" font-size="10.5">returns emitting visible or UV radiation</text>
            <text x="496" y="382" fill="#cbd5e1" font-size="10.5">important cause of biological damage</text>
        </svg>''')
    return "".join(parts)


def _svg_r02_spectrum():
    bands = [
        ("Electric", "10^15 A", "#1e3a8a"), ("Radio", "10^13-10^8 A", "#1d4ed8"), ("Micro", "3x10^-2 - 3x10^-4 m", "#2563eb"),
        ("Infrared", "40,000-1,00,000 A", "#b91c1c"), ("Visible", "4,000-7,700 A", "#16a34a"), ("UV", "200-380 nm", "#7c3aed"),
        ("X-rays", "1-2 to 0.001 A", "#0891b2"), ("Gamma", "0.001 A", "#be185d"), ("Cosmic", "0.0001 A", "#a16207"),
    ]
    parts = [_SVG_OPEN.format(w=900, h=440), _title(900, "ELECTROMAGNETIC SPECTRUM &amp; INVERSE SQUARE LAW (DMR p36-40)")]
    w = 92
    for i, (name, wl, col) in enumerate(bands):
        x = 36 + i * w
        parts.append(f'<rect x="{x}" y="60" width="{w - 4}" height="54" fill="{col}" rx="4"/>')
        parts.append(f'<text x="{x + (w - 4) / 2:.0f}" y="84" fill="#fff" font-size="11" font-weight="700" text-anchor="middle">{name}</text>')
        parts.append(f'<text x="{x + (w - 4) / 2:.0f}" y="102" fill="#e2e8f0" font-size="8.5" text-anchor="middle">{wl}</text>')
    parts.append('''<defs><marker id="ar2" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#fbbf24"/></marker></defs>
            <line x1="60" y1="134" x2="840" y2="134" stroke="#fbbf24" stroke-width="2" marker-end="url(#ar2)"/>
            <text x="450" y="152" fill="#fde68a" font-size="10.5" text-anchor="middle">Shorter wavelength -&gt; higher frequency -&gt; more energy and penetration (E = h nu = hc / lambda)</text>''')
    parts.append(f'''<rect x="36" y="170" width="828" height="250" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <text x="450" y="194" fill="{_ACCENT_TEXT}" font-size="12.5" font-weight="700" text-anchor="middle">INVERSE SQUARE LAW: I = k / d&#178; (Fig. 2.6 concept)</text>
            <circle cx="120" cy="300" r="7" fill="#f59e0b"/><text x="120" y="330" fill="#fbbf24" font-size="10" text-anchor="middle">point source</text>
            <line x1="120" y1="300" x2="560" y2="220" stroke="#64748b" stroke-dasharray="4,3"/><line x1="120" y1="300" x2="560" y2="380" stroke="#64748b" stroke-dasharray="4,3"/>
            <rect x="330" y="260" width="20" height="80" fill="#3b82f6" opacity="0.85"/>
            <text x="340" y="360" fill="#93c5fd" font-size="10" text-anchor="middle">distance D</text>
            <text x="340" y="376" fill="#93c5fd" font-size="10" text-anchor="middle">intensity I</text>
            <g fill="#1d4ed8" opacity="0.6" stroke="#93c5fd"><rect x="540" y="220" width="20" height="80"/><rect x="540" y="300" width="20" height="80"/></g>
            <text x="560" y="400" fill="#93c5fd" font-size="10" text-anchor="middle">distance 2D: same beam over 4 x area</text>
            <rect x="640" y="250" width="200" height="100" fill="#13223e" stroke="#10b981" rx="8"/>
            <text x="740" y="280" fill="#34d399" font-size="12" font-weight="700" text-anchor="middle">Double the distance</text>
            <text x="740" y="304" fill="#e2e8f0" font-size="11" text-anchor="middle">intensity falls to</text>
            <text x="740" y="330" fill="#fbbf24" font-size="16" font-weight="700" text-anchor="middle">1/4</text>
        </svg>''')
    return "".join(parts)


def _svg_r02_laser():
    return (_SVG_OPEN.format(w=860, h=360) + _title(860, "LASER: STIMULATED EMISSION AND DENTAL TYPES (DMR p40-42)") + f'''
            <rect x="24" y="50" width="520" height="290" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <text x="284" y="74" fill="{_ACCENT_TEXT}" font-size="12.5" font-weight="700" text-anchor="middle">STIMULATED EMISSION</text>
            <circle cx="180" cy="160" r="30" fill="#13223e" stroke="#f59e0b" stroke-width="2"/><text x="180" y="164" fill="#fde68a" font-size="10" text-anchor="middle">excited</text>
            <path d="M50 160 q10 -10 20 0 q10 10 20 0 q10 -10 20 0 q10 10 20 0" fill="none" stroke="#f472b6" stroke-width="2"/>
            <text x="90" y="140" fill="#f9a8d4" font-size="10" text-anchor="middle">incident photon</text>
            <path d="M215 150 q10 -10 20 0 q10 10 20 0 q10 -10 20 0 q10 10 20 0" fill="none" stroke="#f472b6" stroke-width="2"/>
            <path d="M215 172 q10 -10 20 0 q10 10 20 0 q10 -10 20 0 q10 10 20 0" fill="none" stroke="#f472b6" stroke-width="2"/>
            <text x="260" y="200" fill="#f9a8d4" font-size="10" text-anchor="middle">two identical photons</text>
            <rect x="330" y="120" width="190" height="80" fill="#13223e" stroke="#94a3b8" rx="6"/>
            <text x="425" y="144" fill="#e2e8f0" font-size="10" text-anchor="middle">pumped medium</text>
            <line x1="340" y1="170" x2="510" y2="170" stroke="#f472b6" stroke-width="5"/>
            <text x="425" y="190" fill="#f9a8d4" font-size="10" text-anchor="middle">amplified beam</text>
            <text x="284" y="246" fill="#cbd5e1" font-size="11" text-anchor="middle">Four characteristics:</text>
            <text x="284" y="266" fill="#cbd5e1" font-size="10.5" text-anchor="middle">1 directional, narrow, parallel  |  2 coherent (one frequency)</text>
            <text x="284" y="284" fill="#cbd5e1" font-size="10.5" text-anchor="middle">3 single colour  |  4 very bright, high intensity</text>
            <text x="284" y="316" fill="#94a3b8" font-size="10" text-anchor="middle">Operates in infrared, visible or ultraviolet region</text>
            <rect x="560" y="50" width="276" height="135" fill="{_PANEL}" stroke="#10b981" stroke-width="1.5" rx="8"/>
            <text x="698" y="74" fill="#34d399" font-size="12" font-weight="700" text-anchor="middle">SOFT TISSUE LASER</text>
            <text x="698" y="104" fill="#e2e8f0" font-size="16" font-weight="700" text-anchor="middle">800-990 nm</text>
            <text x="698" y="130" fill="#cbd5e1" font-size="10.5" text-anchor="middle">Argon, CO2</text>
            <text x="698" y="152" fill="#94a3b8" font-size="10" text-anchor="middle">epulis, frenectomy, biopsy,</text>
            <text x="698" y="168" fill="#94a3b8" font-size="10" text-anchor="middle">pigmented gingiva, LAUP</text>
            <rect x="560" y="205" width="276" height="135" fill="{_PANEL}" stroke="#f59e0b" stroke-width="1.5" rx="8"/>
            <text x="698" y="229" fill="#fbbf24" font-size="12" font-weight="700" text-anchor="middle">HARD TISSUE LASER</text>
            <text x="698" y="259" fill="#e2e8f0" font-size="16" font-weight="700" text-anchor="middle">2500-3000 nm</text>
            <text x="698" y="285" fill="#cbd5e1" font-size="10.5" text-anchor="middle">Er:YAG, erbium</text>
            <text x="698" y="307" fill="#94a3b8" font-size="10" text-anchor="middle">etching, enameloplasty, crown</text>
            <text x="698" y="323" fill="#94a3b8" font-size="10" text-anchor="middle">lengthening, ostectomy, apicectomy</text>
        </svg>''')


_REGISTRY = {
    "rad_r01_discovery_and_pioneers": _svg_r01_timeline,
    "rad_r01_equipment_evolution": _svg_r01_tubes,
    "rad_r02_atomic_structure_ionization": _svg_r02_atom,
    "rad_r02_electromagnetic_radiation_spectrum": _svg_r02_spectrum,
    "rad_r02_lasers_in_dentistry": _svg_r02_laser,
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
    "rad_r02_atomic_structure_ionization": {
        "title": "A Building With Guarded Floors",
        "analogy": "Think of the atom as a building whose ground floor (the K shell) is guarded most tightly: throwing an electron out from there costs 70 keV in tungsten, from the third floor only 3 keV. When someone from an upper floor drops down to fill an empty ground floor seat, the height difference is released as a flash of light whose colour belongs to that building alone - characteristic radiation."
    },
    "rad_r02_electromagnetic_radiation_spectrum": {
        "title": "Ripples and Pebbles, and a Spreading Torch",
        "analogy": "Electromagnetic radiation behaves like ripples when you ask about bending and reflection, and like a stream of pebbles (photons) when you ask about energy. A torch beam spreads out as it travels: at twice the distance the same light covers four times the area, so each patch gets a quarter - the inverse square law."
    },
    "rad_r02_lasers_in_dentistry": {
        "title": "A Marching Band Instead of a Crowd",
        "analogy": "An ordinary bulb is a crowd walking in every direction at different paces. A laser is a marching band: every photon in step (coherent), one uniform (single colour), all heading the same way (directional) - so all the energy arrives together in one bright spot."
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
    "rad_r02_atomic_structure_ionization": [
        {"q": "Maximum electrons in a shell?", "a": "2n squared, n = quantum number; K = 1 ... Q = 7 (p34)."},
        {"q": "Tungsten binding energies?", "a": "K 70 keV, L 12 keV, M 3 keV (p34)."},
        {"q": "What is an ion pair?", "a": "Positive atom and the ejected negative electron (p34)."},
        {"q": "Define excitation.", "a": "The process of raising an electron to a higher level (p35)."},
        {"q": "Electron mass relative to proton?", "a": "Approximately 1/1800 (p33)."}
    ],
    "rad_r02_electromagnetic_radiation_spectrum": [
        {"q": "Velocity of EM radiation?", "a": "3 x 10^8 m/s, 186,000 miles/s (p36)."},
        {"q": "Inverse square law?", "a": "I = k/d squared; double distance, one quarter intensity (p37)."},
        {"q": "Four particulate radiations?", "a": "Electrons (beta, cathode rays), alpha, protons, neutrons (p35)."},
        {"q": "Types of X-rays by wavelength?", "a": "Grenz 1-2 A, soft 1-0.5 A, medium 0.5-0.1 A, hard 0.1 A (p40)."},
        {"q": "UVC range and effect?", "a": "200-290 nm, germicidal (p40)."}
    ],
    "rad_r02_lasers_in_dentistry": [
        {"q": "Expand LASER.", "a": "Light Amplification by Stimulated Emission of Radiation (p40)."},
        {"q": "Soft versus hard tissue laser wavelengths?", "a": "800-990 nm versus 2500-3000 nm (p41)."},
        {"q": "Four characteristics of laser light?", "a": "Directional, coherent, single colour, very bright (p41)."},
        {"q": "What is LAUP?", "a": "Laser Assisted Uvula Palatoplasty for sleep apnoea (p41)."}
    ],
}
