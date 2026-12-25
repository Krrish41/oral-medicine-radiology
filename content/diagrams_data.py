# -*- coding: utf-8 -*-
"""
Original inline SVG schematics, intuitive analogies, and active-recall flashcards
for Oral Medicine and Radiology. Zero textbook images, radiographs or Unicode emojis.
Coverage: Part B Radiology, DMR Reference Chapters 1 to 13.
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
        ty = y - 60 - ((i + 2 if i < 5 else i) % 4) * 22 if up else y + 60 + (i % 4) * 22
        parts.append(f'<line x1="{x:.0f}" y1="{y}" x2="{x:.0f}" y2="{ty + (8 if up else -18):.0f}" stroke="{col}" stroke-dasharray="3,3"/>')
        parts.append(f'<circle cx="{x:.0f}" cy="{y}" r="6" fill="{col}"/>')
        side = "start" if i == 2 else "middle"  # Kells stands right beside Roentgen
        parts.append(f'<text x="{x:.0f}" y="{ty - 6:.0f}" fill="#e2e8f0" font-size="11" font-weight="700" text-anchor="{side}">{yr} {who}</text>')
        parts.append(f'<text x="{x:.0f}" y="{ty + 8:.0f}" fill="#cbd5e1" font-size="9.5" text-anchor="{side}">{what}</text>')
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
            <text x="74" y="259" fill="#94a3b8" font-size="10" text-anchor="middle">cold cathode</text>
            <rect x="300" y="174" width="44" height="32" fill="#475569" transform="rotate(-45 322 190)"/>
            <text x="320" y="263" fill="#94a3b8" font-size="10" text-anchor="middle">anode / target</text>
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
            <text x="526" y="258" fill="#fbbf24" font-size="10" text-anchor="middle">tungsten filament</text>
            <text x="526" y="271" fill="#94a3b8" font-size="9.5" text-anchor="middle">in focusing cup</text>
            <line x1="545" y1="190" x2="740" y2="190" stroke="#60a5fa" stroke-width="2" stroke-dasharray="6,4"/>
            <text x="640" y="182" fill="#93c5fd" font-size="10" text-anchor="middle">electrons in high vacuum</text>
            <rect x="742" y="170" width="18" height="40" fill="#cbd5e1"/>
            <rect x="760" y="166" width="54" height="48" fill="#b45309"/>
            <text x="795" y="253" fill="#fbbf24" font-size="9.5" text-anchor="middle">copper backing</text>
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
    parts.append(f'<circle cx="{cx - 60}" cy="{cy}" r="6" fill="#ef4444"/><text x="{cx - 49}" y="{cy + 25}" fill="#f87171" font-size="9">vacancy</text>')
    parts.append(f'<circle cx="{cx + 42}" cy="{cy + 42}" r="6" fill="#60a5fa"/><circle cx="{cx - 70}" cy="{cy - 70}" r="6" fill="#60a5fa"/><circle cx="{cx + 99}" cy="{cy + 14}" r="6" fill="#60a5fa"/>')
    parts.append(f'<path d="M60 120 L{cx - 66} {cy - 6}" stroke="#f472b6" stroke-width="2.5" marker-end="url(#ar)"/><text x="64" y="112" fill="#f9a8d4" font-size="10">incoming energy</text>')
    parts.append(f'<path d="M{cx - 64} {cy + 6} L70 380" stroke="#60a5fa" stroke-width="2" stroke-dasharray="5,3"/><text x="70" y="396" fill="#93c5fd" font-size="10">ejected e- (negative ion)</text>')
    parts.append(f'<path d="M{cx - 99} {cy + 14} Q{cx - 90} {cy + 10} {cx - 66} {cy + 2}" stroke="#34d399" stroke-width="2" fill="none"/>')
    parts.append(f'<path d="M{cx - 100} {cy + 40} l-40 40" stroke="#fbbf24" stroke-width="2.5"/><text stroke="#101a33" stroke-width="4" paint-order="stroke" x="{cx - 150}" y="{cy + 98}" fill="#fde68a" font-size="10" text-anchor="middle">characteristic photon</text>')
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


# ---------------------------------------------------------------- Chapter 3

def _atom_at(cx, cy, label):
    return (f'<circle cx="{cx}" cy="{cy}" r="16" fill="#7c2d12" stroke="#f59e0b" stroke-width="1.5"/>'
            f'<text x="{cx}" y="{cy + 4}" fill="#fde68a" font-size="9" text-anchor="middle">{label}</text>'
            f'<circle cx="{cx}" cy="{cy}" r="42" fill="none" stroke="#475569" stroke-width="1.4"/>'
            f'<circle cx="{cx}" cy="{cy}" r="70" fill="none" stroke="#475569" stroke-width="1.4"/>'
            f'<text x="{cx + 30}" y="{cy - 30}" fill="#93c5fd" font-size="9.5">K</text>'
            f'<text x="{cx + 50}" y="{cy - 52}" fill="#93c5fd" font-size="9.5">L</text>')


def _svg_r03_spectra():
    parts = [_SVG_OPEN.format(w=900, h=440), _title(900, "BREMSSTRAHLUNG AND CHARACTERISTIC RADIATION AT THE TUNGSTEN TARGET (DMR p43-44)")]
    parts.append('<defs><marker id="a3" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#e2e8f0"/></marker></defs>')
    parts.append(f'<rect x="24" y="50" width="280" height="370" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/><text x="164" y="74" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">A. BREMSSTRAHLUNG (braking)</text>')
    parts.append(_atom_at(170, 220, "W"))
    parts.append('<path d="M40 150 Q150 190 158 222 Q170 250 120 330" fill="none" stroke="#60a5fa" stroke-width="2.2" marker-end="url(#a3)"/><text x="54" y="140" fill="#93c5fd" font-size="10">incoming e-</text>')
    parts.append('<path d="M160 236 l80 90" stroke="#f472b6" stroke-width="2.5"/><text x="250" y="344" fill="#f9a8d4" font-size="10" text-anchor="middle">X-ray photon</text>')
    parts.append('<text x="164" y="378" fill="#cbd5e1" font-size="10" text-anchor="middle">slowed and deflected near nucleus</text><text x="164" y="396" fill="#cbd5e1" font-size="10" text-anchor="middle">wide range of energies = continuous</text>')
    parts.append(f'<rect x="316" y="50" width="280" height="370" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/><text x="456" y="74" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">B. CHARACTERISTIC (line)</text>')
    parts.append(_atom_at(456, 220, "W"))
    parts.append('<path d="M330 160 L410 212" stroke="#60a5fa" stroke-width="2.2" marker-end="url(#a3)"/><text x="350" y="150" fill="#93c5fd" font-size="10">incoming e-</text>')
    parts.append('<circle cx="414" cy="220" r="5" fill="#ef4444"/><path d="M418 224 L360 320" stroke="#ef4444" stroke-width="1.8" stroke-dasharray="4,3" marker-end="url(#a3)"/><text x="350" y="336" fill="#f87171" font-size="10">K electron ejected</text>')
    parts.append('<circle cx="386" cy="220" r="5" fill="#60a5fa"/><path d="M392 220 L408 220" stroke="#34d399" stroke-width="2" marker-end="url(#a3)"/>')
    parts.append('<path d="M500 190 l70 -60" stroke="#fbbf24" stroke-width="2.5"/><text x="540" y="120" fill="#fde68a" font-size="10" text-anchor="middle">photon = L-K difference</text>')
    parts.append('<text x="456" y="378" fill="#cbd5e1" font-size="10" text-anchor="middle">electron jumps refill the vacancy</text><text x="456" y="396" fill="#cbd5e1" font-size="10" text-anchor="middle">specific energies of the target</text>')
    parts.append(f'<rect x="608" y="50" width="268" height="370" fill="{_PANEL}" stroke="#10b981" stroke-width="1.5" rx="8"/><text x="742" y="74" fill="#34d399" font-size="12" font-weight="700" text-anchor="middle">SPECTRUM AT 100 kVp (Fig. 3.1)</text>')
    parts.append('<line x1="640" y1="360" x2="860" y2="360" stroke="#94a3b8"/><line x1="640" y1="360" x2="640" y2="110" stroke="#94a3b8"/>')
    parts.append('<path d="M645 358 Q690 170 740 230 Q800 300 850 358" fill="#1d4ed8" fill-opacity="0.35" stroke="#60a5fa" stroke-width="2"/>')
    parts.append('<line x1="772" y1="358" x2="772" y2="140" stroke="#fbbf24" stroke-width="3"/><line x1="790" y1="358" x2="790" y2="170" stroke="#fbbf24" stroke-width="3"/>')
    parts.append('<text x="718" y="286" fill="#93c5fd" font-size="10" text-anchor="middle">Bremsstrahlung</text><text x="800" y="130" fill="#fde68a" font-size="10" text-anchor="middle">characteristic</text>')
    parts.append('<text x="750" y="380" fill="#94a3b8" font-size="10" text-anchor="middle">photon energy (keV)</text><text x="742" y="404" fill="#cbd5e1" font-size="10" text-anchor="middle">vast preponderance of Bremsstrahlung</text>')
    parts.append('</svg>')
    return "".join(parts)


def _svg_r03_interactions():
    parts = [_SVG_OPEN.format(w=900, h=420), _title(900, "INTERACTION OF X-RAYS WITH MATTER (DMR p46-48)")]
    parts.append('<defs><marker id="a4" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#e2e8f0"/></marker></defs>')
    panels = [
        (24, "1. COHERENT (elastic)", "no energy lost; low energy photons", "crystallography; negligible fog"),
        (318, "2. PHOTOELECTRIC", "all energy to inner electron", "~30% of dental absorption; no scatter"),
        (612, "3. COMPTON (inelastic)", "outer electron; photon scattered", "longer wavelength; clinical scatter"),
    ]
    for x, t, l1, l2 in panels:
        parts.append(f'<rect x="{x}" y="50" width="282" height="350" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>')
        parts.append(f'<text x="{x + 141}" y="74" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">{t}</text>')
        parts.append(_atom_at(x + 160, 210, "atom"))
        parts.append(f'<text x="{x + 141}" y="356" fill="#cbd5e1" font-size="10" text-anchor="middle">{l1}</text><text x="{x + 141}" y="374" fill="#cbd5e1" font-size="10" text-anchor="middle">{l2}</text>')
    wave = "q6 -8 12 0 q6 8 12 0 q6 -8 12 0 q6 8 12 0"
    parts.append(f'<path d="M40 150 {wave}" fill="none" stroke="#f472b6" stroke-width="2"/><path d="M190 180 l80 -70" stroke="#f472b6" stroke-width="2" marker-end="url(#a4)"/><text x="250" y="104" fill="#f9a8d4" font-size="9.5" text-anchor="middle">same energy</text>')
    parts.append(f'<path d="M334 150 {wave}" fill="none" stroke="#f472b6" stroke-width="2"/><path d="M390 158 L432 186" stroke="#f472b6" stroke-width="2" marker-end="url(#a4)"/>')
    parts.append('<circle cx="441" cy="192" r="5" fill="#ef4444"/><path d="M439 199 L414 298" stroke="#ef4444" stroke-width="1.8" marker-end="url(#a4)"/><text x="412" y="318" fill="#f87171" font-size="9.5" text-anchor="middle">photoelectron</text>')
    parts.append('<path d="M458 176 l-36 -50" stroke="#fbbf24" stroke-width="2"/><text x="410" y="118" fill="#fde68a" font-size="9.5" text-anchor="middle">characteristic</text>')
    parts.append(f'<path d="M628 150 {wave}" fill="none" stroke="#f472b6" stroke-width="2"/><path d="M684 158 L750 144" stroke="#f472b6" stroke-width="2"/>')
    parts.append('<circle cx="760" cy="142" r="5" fill="#60a5fa"/><path d="M764 146 L840 300" stroke="#60a5fa" stroke-width="1.8" marker-end="url(#a4)"/><text x="830" y="318" fill="#93c5fd" font-size="9.5" text-anchor="middle">recoil electron</text>')
    parts.append('<path d="M760 136 q10 -10 20 0 q10 10 20 0 q10 -10 20 0 q10 10 20 0" fill="none" stroke="#fb923c" stroke-width="2"/><text x="820" y="114" fill="#fdba74" font-size="9.5" text-anchor="middle">scattered photon</text>')
    parts.append('<text x="450" y="412" fill="#94a3b8" font-size="10" text-anchor="middle">Pair production (not in the diagnostic range): photon of 1.02 MeV or more near a nucleus gives a positive and a negative electron -&gt; annihilation radiation</text>')
    parts.append('</svg>')
    return "".join(parts)


def _svg_r03_bands():
    return (_SVG_OPEN.format(w=860, h=420) + _title(860, "BAND THEORY OF FLUORESCENCE (DMR p48-49)") + f'''
            <defs><marker id="a5" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#fbbf24"/></marker></defs>
            <rect x="24" y="50" width="520" height="350" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <rect x="80" y="80" width="300" height="50" fill="#1e3a8a" stroke="#60a5fa"/><text x="230" y="110" fill="#e2e8f0" font-size="11" text-anchor="middle">CONDUCTION BAND (O to E1) - empty</text>
            <rect x="80" y="130" width="300" height="110" fill="#0b1329" stroke="#475569" stroke-dasharray="4,3"/><text x="301" y="190" fill="#94a3b8" font-size="11" text-anchor="middle">FORBIDDEN ZONE (E1 to E2)</text>
            <line x1="150" y1="160" x2="200" y2="160" stroke="#f59e0b" stroke-width="3"/><circle cx="175" cy="160" r="4" fill="#60a5fa"/><text x="175" y="152" fill="#fbbf24" font-size="9.5" text-anchor="middle">electron trap</text>
            <rect x="80" y="240" width="300" height="60" fill="#14532d" stroke="#34d399"/><text x="230" y="276" fill="#e2e8f0" font-size="11" text-anchor="middle">FILLED BAND (E2 to E3)</text>
            <circle cx="300" cy="256" r="5" fill="none" stroke="#fff" stroke-width="1.5"/><text x="330" y="260" fill="#e2e8f0" font-size="9.5">hole</text>
            <rect x="80" y="300" width="300" height="40" fill="#1f2937" stroke="#475569"/><text x="230" y="325" fill="#94a3b8" font-size="10.5" text-anchor="middle">INNER LEVELS (below E3)</text>
            <path d="M120 262 L120 108" stroke="#60a5fa" stroke-width="2" marker-end="url(#a5)"/><text x="104" y="226" fill="#93c5fd" font-size="9" text-anchor="end">lifted</text>
            <path d="M190 164 L296 252" stroke="#fbbf24" stroke-width="2" marker-end="url(#a5)"/>
            <path d="M420 200 q8 -8 16 0 q8 8 16 0 q8 -8 16 0 q8 8 16 0" fill="none" stroke="#34d399" stroke-width="2.5"/><text x="452" y="226" fill="#34d399" font-size="10" text-anchor="middle">visible light</text>
            <text x="284" y="372" fill="#cbd5e1" font-size="10.5" text-anchor="middle">Trapped electron + hole in filled band = one photon of visible light</text>
            <rect x="560" y="50" width="276" height="350" fill="{_PANEL}" stroke="#10b981" stroke-width="1.5" rx="8"/>
            <text x="698" y="74" fill="#34d399" font-size="12" font-weight="700" text-anchor="middle">SIX STEPS</text>
            <text x="578" y="104" fill="#e2e8f0" font-size="10.5">1 X-ray absorbed, secondary e-</text>
            <text x="578" y="130" fill="#e2e8f0" font-size="10.5">2 holes in FB, e- lifted to CB</text>
            <text x="578" y="156" fill="#e2e8f0" font-size="10.5">3 trapped e- fill holes: light</text>
            <text x="578" y="182" fill="#e2e8f0" font-size="10.5">4 or CB e- fall directly: light</text>
            <text x="578" y="208" fill="#e2e8f0" font-size="10.5">5 traps refilled from CB</text>
            <text x="578" y="234" fill="#e2e8f0" font-size="10.5">6 many photons: continuous</text>
            <line x1="578" y1="256" x2="818" y2="256" stroke="#334155"/>
            <text x="698" y="282" fill="#93c5fd" font-size="11" font-weight="700" text-anchor="middle">LUMINESCENCE TYPES</text>
            <text x="578" y="308" fill="#cbd5e1" font-size="10">Phosphorescent: after glow</text>
            <text x="578" y="330" fill="#cbd5e1" font-size="10">Fluorescent: instant (screens)</text>
            <text x="578" y="352" fill="#cbd5e1" font-size="10">Thermoluminescent: heated (TLD)</text>
        </svg>''')


# ---------------------------------------------------------------- Chapter 4

def _svg_r04_tubehead():
    return (_SVG_OPEN.format(w=900, h=440) + _title(900, "DENTAL X-RAY TUBE HEAD IN SECTION (DMR p52-55)") + f'''
            <rect x="40" y="60" width="560" height="300" rx="40" fill="#1f2937" stroke="#94a3b8" stroke-width="3"/>
            <rect x="56" y="76" width="528" height="268" rx="30" fill="#78350f" fill-opacity="0.35"/>
            <text x="110" y="100" fill="#fbbf24" font-size="10.5">insulating oil</text>
            <text x="320" y="84" fill="#e2e8f0" font-size="10.5" text-anchor="middle">metal housing (grounded)</text>
            <rect x="80" y="230" width="90" height="70" fill="#334155" stroke="#94a3b8"/><text x="125" y="262" fill="#e2e8f0" font-size="9.5" text-anchor="middle">step-down</text><text x="125" y="276" fill="#e2e8f0" font-size="9.5" text-anchor="middle">transformer</text>
            <rect x="460" y="230" width="100" height="70" fill="#334155" stroke="#94a3b8"/><text x="510" y="262" fill="#e2e8f0" font-size="9.5" text-anchor="middle">step-up</text><text x="510" y="276" fill="#e2e8f0" font-size="9.5" text-anchor="middle">transformer</text>
            <path d="M540 110 l10 -8 l10 8 l10 -8 l10 8" fill="none" stroke="#a78bfa" stroke-width="2"/><text x="560" y="130" fill="#c4b5fd" font-size="9.5" text-anchor="middle">bellows</text>
            <ellipse cx="320" cy="170" rx="150" ry="44" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/>
            <text x="320" y="122" fill="#cbd5e1" font-size="9.5" text-anchor="middle">leaded glass X-ray tube (vacuum)</text>
            <path d="M190 156 L206 156 L206 184 L190 184" fill="none" stroke="#94a3b8" stroke-width="3"/><path d="M193 165 q3 -5 6 0 q3 5 6 0" fill="none" stroke="#f59e0b" stroke-width="2"/>
            <text x="198" y="206" fill="#fbbf24" font-size="9" text-anchor="middle">cathode</text>
            <line x1="210" y1="170" x2="400" y2="170" stroke="#60a5fa" stroke-width="2" stroke-dasharray="5,4"/>
            <rect x="404" y="154" width="12" height="32" fill="#cbd5e1"/><rect x="416" y="150" width="50" height="40" fill="#b45309"/><text x="482" y="206" fill="#fbbf24" font-size="9" text-anchor="middle">anode (W in Cu)</text>
            <rect x="380" y="212" width="40" height="8" fill="#38bdf8"/><text x="358" y="236" fill="#7dd3fc" font-size="9" text-anchor="end">unleaded window</text>
            <path d="M410 186 L370 360 M410 186 L450 360" stroke="#f472b6" stroke-width="1.5" fill="none" opacity="0.8"/>
            <rect x="360" y="340" width="100" height="10" fill="#94a3b8"/><path d="M460 345 L484 370 M450 355 L484 384 M470 364 L484 398 M441 412 L484 414" fill="none" stroke="#94a3b8" stroke-width="0.9"/><text x="488" y="373" fill="#cbd5e1" font-size="9">tube head seal</text>
            <rect x="370" y="352" width="80" height="6" fill="#e5e7eb"/><text x="488" y="387" fill="#cbd5e1" font-size="9">aluminium disk 0.5 mm</text>
            <rect x="350" y="360" width="38" height="8" fill="#475569"/><rect x="432" y="360" width="38" height="8" fill="#475569"/><text x="488" y="401" fill="#cbd5e1" font-size="9">lead collimator</text>
            <rect x="380" y="368" width="60" height="64" fill="none" stroke="#3b82f6" stroke-width="3"/><text x="488" y="417" fill="#93c5fd" font-size="9">lead lined PID</text>
            <rect x="620" y="60" width="256" height="360" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <text x="748" y="84" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">KEY NUMBERS</text>
            <text x="636" y="112" fill="#e2e8f0" font-size="10.5">Inherent filtration: 0.5-1 mm Al</text>
            <text x="636" y="134" fill="#e2e8f0" font-size="10.5">Added: 0.5 mm increments</text>
            <text x="636" y="156" fill="#e2e8f0" font-size="10.5">Total, up to 70 kVp: 1.5 mm Al</text>
            <text x="636" y="178" fill="#e2e8f0" font-size="10.5">Total, above 70 kVp: 2.5 mm Al</text>
            <text x="636" y="206" fill="#e2e8f0" font-size="10.5">Circular beam: 2.75 inch</text>
            <text x="636" y="228" fill="#e2e8f0" font-size="10.5">Rectangular: just over size 2 film</text>
            <text x="636" y="256" fill="#e2e8f0" font-size="10.5">PID: short 8 inch, long 16 inch</text>
            <text x="636" y="278" fill="#e2e8f0" font-size="10.5">Long rectangular PID = best</text>
            <text x="636" y="306" fill="#e2e8f0" font-size="10.5">Conical plastic PID: scatter</text>
            <text x="636" y="334" fill="#e2e8f0" font-size="10.5">Bellows + micro switch:</text>
            <text x="652" y="352" fill="#cbd5e1" font-size="10">stops tube until oil cools</text>
            <text x="636" y="380" fill="#e2e8f0" font-size="10.5">Machine: control panel,</text>
            <text x="652" y="398" fill="#cbd5e1" font-size="10">extension arm, tube head</text>
        </svg>''')


def _svg_r04_line_focus():
    return (_SVG_OPEN.format(w=900, h=420) + _title(900, "X-RAY TUBE, LINE FOCUS PRINCIPLE AND HEEL EFFECT (DMR p55-58)") + f'''
            <rect x="24" y="50" width="440" height="350" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <text x="244" y="74" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">THE X-RAY TUBE</text>
            <ellipse cx="244" cy="190" rx="190" ry="70" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/>
            <path d="M80 165 L104 165 L104 215 L80 215" fill="none" stroke="#94a3b8" stroke-width="4"/>
            <path d="M84 182 q4 -6 8 0 q4 6 8 0 q4 -6 8 0" fill="none" stroke="#f59e0b" stroke-width="2"/>
            <text x="86" y="254" fill="#fbbf24" font-size="9.5" text-anchor="middle">W filament</text><text x="86" y="268" fill="#94a3b8" font-size="9" text-anchor="middle">Mo/Ni focusing cup</text>
            <line x1="108" y1="190" x2="330" y2="190" stroke="#60a5fa" stroke-width="2" stroke-dasharray="6,4"/>
            <text x="220" y="182" fill="#93c5fd" font-size="9.5" text-anchor="middle">electron stream (thermionic emission)</text>
            <polygon points="334,170 352,212 352,170" fill="#cbd5e1"/><rect x="352" y="166" width="60" height="48" fill="#b45309"/>
            <text x="396" y="254" fill="#fbbf24" font-size="9.5" text-anchor="middle">W target, Cu stem</text>
            <rect x="238" y="254" width="60" height="8" fill="#38bdf8"/><text x="268" y="278" fill="#7dd3fc" font-size="9.5" text-anchor="middle">window</text>
            <path d="M344 196 L268 258" stroke="#f472b6" stroke-width="2"/>
            <text x="244" y="310" fill="#cbd5e1" font-size="10" text-anchor="middle">Leaded glass stops leakage; red dot marks anode</text>
            <text x="244" y="328" fill="#cbd5e1" font-size="10" text-anchor="middle">Heat: conduction (Cu), convection (oil), radiation, rotating anode</text>
            <text x="244" y="346" fill="#cbd5e1" font-size="10" text-anchor="middle">Thorium in filament prolongs life; sun-tanning causes arcing</text>
            <rect x="480" y="50" width="396" height="350" fill="{_PANEL}" stroke="#10b981" stroke-width="1.5" rx="8"/>
            <text x="678" y="74" fill="#34d399" font-size="12" font-weight="700" text-anchor="middle">LINE FOCUS PRINCIPLE</text>
            <line x1="520" y1="140" x2="660" y2="140" stroke="#60a5fa" stroke-width="2"/><text x="560" y="130" fill="#93c5fd" font-size="9.5">electrons</text>
            <line x1="640" y1="100" x2="700" y2="180" stroke="#f59e0b" stroke-width="6"/>
            <text x="730" y="110" fill="#fbbf24" font-size="10">actual focal spot</text><text x="730" y="124" fill="#fbbf24" font-size="10">1 mm x 3 mm</text>
            <path d="M660 140 m-26 0 a26 26 0 0 1 16 -20" fill="none" stroke="#e2e8f0"/><text x="600" y="116" fill="#e2e8f0" font-size="10">20 deg</text>
            <line x1="640" y1="100" x2="640" y2="300" stroke="#475569" stroke-dasharray="3,3"/><line x1="700" y1="180" x2="700" y2="300" stroke="#475569" stroke-dasharray="3,3"/>
            <line x1="660" y1="300" x2="680" y2="300" stroke="#34d399" stroke-width="6"/>
            <text x="670" y="322" fill="#34d399" font-size="10.5" text-anchor="middle">effective focal spot 1 mm x 1 mm</text>
            <text x="560" y="300" fill="#94a3b8" font-size="9.5" text-anchor="middle">towards film</text>
            <rect x="760" y="210" width="100" height="70" fill="#13223e" stroke="#ef4444" rx="6"/>
            <text x="810" y="232" fill="#f87171" font-size="10.5" font-weight="700" text-anchor="middle">HEEL EFFECT</text>
            <text x="810" y="250" fill="#cbd5e1" font-size="9" text-anchor="middle">weaker beam on</text><text x="810" y="264" fill="#cbd5e1" font-size="9" text-anchor="middle">anode side</text>
            <text x="678" y="352" fill="#cbd5e1" font-size="10" text-anchor="middle">Angle of truncation = 20 degrees</text>
            <text x="678" y="370" fill="#cbd5e1" font-size="10" text-anchor="middle">Heel effect not seen with small dental films</text>
        </svg>''')


def _svg_r04_circuit():
    steps = ["1 Mains to control panel and arm", "2 Step-down: 3-5 V to filament", "3 Thermionic emission, e- cloud",
             "4 Exposure: high voltage on", "5 e- hit W: under 1% X-rays, 99% heat", "6 Heat to Cu stem and oil",
             "7 Window, seal, Al disk filter", "8 Collimator and PID shape beam"]
    parts = [_SVG_OPEN.format(w=900, h=440), _title(900, "DENTAL X-RAY CIRCUIT AND THE STEPS OF PRODUCTION (DMR p58-60)")]
    parts.append(f'''<rect x="24" y="50" width="540" height="370" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <rect x="44" y="190" width="70" height="50" fill="#334155" stroke="#94a3b8"/><text x="79" y="212" fill="#e2e8f0" font-size="9.5" text-anchor="middle">mains</text><text x="79" y="226" fill="#94a3b8" font-size="9" text-anchor="middle">110-220 V</text>
            <rect x="140" y="190" width="80" height="50" fill="#334155" stroke="#a78bfa"/><text x="180" y="212" fill="#c4b5fd" font-size="9.5" text-anchor="middle">auto-</text><text x="180" y="226" fill="#c4b5fd" font-size="9.5" text-anchor="middle">transformer</text>
            <line x1="114" y1="215" x2="140" y2="215" stroke="#e2e8f0" stroke-width="2"/>
            <line x1="220" y1="205" x2="250" y2="130" stroke="#e2e8f0" stroke-width="2"/><line x1="220" y1="225" x2="250" y2="300" stroke="#e2e8f0" stroke-width="2"/>
            <rect x="250" y="100" width="90" height="60" fill="#334155" stroke="#f59e0b"/><text x="295" y="124" fill="#fbbf24" font-size="9.5" text-anchor="middle">step-down</text><text x="295" y="140" fill="#fbbf24" font-size="9" text-anchor="middle">3-5 V</text>
            <circle cx="295" cy="182" r="12" fill="none" stroke="#fbbf24"/><text x="295" y="186" fill="#fbbf24" font-size="8" text-anchor="middle">mA</text>
            <rect x="250" y="270" width="90" height="60" fill="#334155" stroke="#ef4444"/><text x="295" y="294" fill="#f87171" font-size="9.5" text-anchor="middle">step-up</text><text x="295" y="310" fill="#f87171" font-size="9" text-anchor="middle">65-100 kV</text>
            <circle cx="220" cy="300" r="12" fill="none" stroke="#f87171"/><text x="220" y="304" fill="#f87171" font-size="8" text-anchor="middle">kVp</text>
            <rect x="190" y="340" width="60" height="26" fill="#13223e" stroke="#34d399"/><text x="220" y="357" fill="#34d399" font-size="9" text-anchor="middle">timer</text>
            <ellipse cx="460" cy="215" rx="80" ry="40" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/>
            <text x="410" y="219" fill="#fbbf24" font-size="9">cathode</text><text x="494" y="219" fill="#fbbf24" font-size="9">anode</text>
            <line x1="340" y1="130" x2="400" y2="205" stroke="#fbbf24" stroke-width="2"/><line x1="340" y1="300" x2="400" y2="225" stroke="#f87171" stroke-width="2"/><line x1="340" y1="300" x2="520" y2="230" stroke="#f87171" stroke-width="2"/>
            <circle cx="460" cy="300" r="14" fill="none" stroke="#93c5fd"/><text x="460" y="304" fill="#93c5fd" font-size="9" text-anchor="middle">A</text><text x="460" y="330" fill="#94a3b8" font-size="9" text-anchor="middle">ammeter</text>
            <circle cx="520" cy="300" r="14" fill="none" stroke="#93c5fd"/><text x="520" y="304" fill="#93c5fd" font-size="9" text-anchor="middle">V</text><text x="520" y="330" fill="#94a3b8" font-size="9" text-anchor="middle">voltmeter</text>
            <text x="294" y="400" fill="#cbd5e1" font-size="10" text-anchor="middle">Filament circuit (mA) controls quantity; high voltage circuit (kVp) controls quality</text>''')
    parts.append(f'<rect x="580" y="50" width="296" height="370" fill="{_PANEL}" stroke="#10b981" stroke-width="1.5" rx="8"/><text x="728" y="74" fill="#34d399" font-size="12" font-weight="700" text-anchor="middle">8 STEPS (Fig. 4.15)</text>')
    for i, s in enumerate(steps):
        parts.append(f'<text x="596" y="{104 + i * 30}" fill="#e2e8f0" font-size="10.5">{s}</text>')
    parts.append('<text x="728" y="352" fill="#fbbf24" font-size="10" text-anchor="middle">General radiation 70 percent;</text><text x="728" y="368" fill="#fbbf24" font-size="10" text-anchor="middle">characteristic only at 70 kVp and above</text><text x="728" y="394" fill="#93c5fd" font-size="10" text-anchor="middle">Hu = kVp x mA x sec</text>')
    parts.append('</svg>')
    return "".join(parts)


# ---------------------------------------------------------------- Chapter 5

def _svg_r05_direct_indirect():
    parts = [_SVG_OPEN.format(w=900, h=440), _title(900, "DIRECT AND INDIRECT ACTION; DOSE-RESPONSE CURVES (DMR p62-64)")]
    parts.append(f'<rect x="24" y="50" width="520" height="370" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>')
    parts.append(f'<text x="284" y="74" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">DNA TARGET</text>')
    pts1 = " ".join(f"{240 + 40 * __import__('math').sin(i / 6):.0f},{90 + i * 5}" for i in range(60))
    pts2 = " ".join(f"{240 - 40 * __import__('math').sin(i / 6):.0f},{90 + i * 5}" for i in range(60))
    parts.append(f'<polyline points="{pts1}" fill="none" stroke="#60a5fa" stroke-width="2.5"/><polyline points="{pts2}" fill="none" stroke="#a78bfa" stroke-width="2.5"/>')
    for i in range(4, 60, 6):
        parts.append(f'<line x1="200" y1="{90 + i * 5}" x2="280" y2="{90 + i * 5}" stroke="#334155" stroke-width="1.2"/>')
    parts.append('<path d="M60 150 q8 -8 16 0 q8 8 16 0 q8 -8 16 0 q8 8 16 0 L196 168" fill="none" stroke="#f472b6" stroke-width="2.2"/><text x="96" y="132" fill="#f9a8d4" font-size="10.5" text-anchor="middle">photon / electron</text>')
    parts.append('<text x="96" y="190" fill="#f87171" font-size="11" font-weight="700" text-anchor="middle">DIRECT HIT</text><circle cx="214" cy="170" r="8" fill="none" stroke="#ef4444" stroke-width="2.5"/>')
    parts.append('<circle cx="420" cy="300" r="20" fill="#0e7490" stroke="#67e8f9"/><text x="420" y="304" fill="#ecfeff" font-size="10" text-anchor="middle">H2O</text>')
    parts.append('<path d="M500 250 q-8 8 -16 0 q-8 -8 -16 0 L442 290" fill="none" stroke="#f472b6" stroke-width="2"/>')
    parts.append('<circle cx="360" cy="330" r="7" fill="#fbbf24"/><circle cx="380" cy="360" r="7" fill="#fbbf24"/><text x="344" y="392" fill="#fde68a" font-size="10">free radicals</text>')
    parts.append('<path d="M354 326 L282 300" stroke="#fbbf24" stroke-width="2" stroke-dasharray="4,3"/><circle cx="276" cy="298" r="8" fill="none" stroke="#fbbf24" stroke-width="2.5"/>')
    parts.append('<text x="440" y="250" fill="#fbbf24" font-size="11" font-weight="700" text-anchor="middle">INDIRECT</text><text x="460" y="372" fill="#fde68a" font-size="9.5" text-anchor="middle">-&gt; H2O2 (toxin)</text>')
    parts.append(f'<rect x="560" y="50" width="316" height="370" fill="{_PANEL}" stroke="#10b981" stroke-width="1.5" rx="8"/><text x="718" y="74" fill="#34d399" font-size="12" font-weight="700" text-anchor="middle">DOSE-RESPONSE CURVES</text>')
    parts.append('<line x1="600" y1="360" x2="860" y2="360" stroke="#94a3b8"/><line x1="600" y1="360" x2="600" y2="100" stroke="#94a3b8"/><text x="730" y="384" fill="#94a3b8" font-size="10" text-anchor="middle">dose</text><text x="590" y="230" fill="#94a3b8" font-size="10" text-anchor="end" transform="rotate(-90 590 230)">response</text>')
    parts.append('<path d="M600 360 L700 360 L850 150" fill="none" stroke="#f59e0b" stroke-width="2.5"/><text x="760" y="290" fill="#fbbf24" font-size="10">A threshold</text>')
    parts.append('<path d="M640 360 L850 120" fill="none" stroke="#60a5fa" stroke-width="2.5"/><text x="704" y="301" fill="#93c5fd" font-size="10">B linear</text>')
    parts.append('<path d="M600 340 L850 110" fill="none" stroke="#f472b6" stroke-width="2.5" stroke-dasharray="6,4"/><text x="742" y="190" fill="#f9a8d4" font-size="10" text-anchor="end">C linear non-threshold</text>')
    parts.append('<text x="718" y="408" fill="#cbd5e1" font-size="10" text-anchor="middle">Deterministic: threshold; stochastic: none</text>')
    parts.append('</svg>')
    return "".join(parts)


def _svg_r05_casarett():
    rungs = [
        ("1 Vegetative intermitotic", "MOST SENSITIVE", "basal cells of oral mucosa", "#ef4444"),
        ("2 Differentiating intermitotic", "less sensitive", "inner enamel epithelium", "#f97316"),
        ("3 Multipotential connective tissue", "intermediate", "fibroblasts, endothelium", "#eab308"),
        ("4 Reverting postmitotic", "radioresistant", "salivary acinar, ductal cells", "#22c55e"),
        ("5 Fixed postmitotic", "MOST RESISTANT", "neurons, striated muscle", "#3b82f6"),
    ]
    parts = [_SVG_OPEN.format(w=900, h=440), _title(900, "CASARETT'S RADIOSENSITIVITY LADDER AND CRITICAL ORGANS (DMR p66-67)")]
    for i, (name, sens, ex, col) in enumerate(rungs):
        y = 60 + i * 70
        parts.append(f'<rect x="30" y="{y}" width="500" height="58" fill="{_PANEL}" stroke="{col}" stroke-width="2" rx="8"/>')
        parts.append(f'<rect x="30" y="{y}" width="10" height="58" fill="{col}" rx="3"/>')
        parts.append(f'<text x="54" y="{y + 24}" fill="#e2e8f0" font-size="12" font-weight="700">{name}</text>')
        parts.append(f'<text x="54" y="{y + 44}" fill="#cbd5e1" font-size="10.5">e.g. {ex}</text>')
        parts.append(f'<text x="516" y="{y + 34}" fill="{col}" font-size="10.5" font-weight="700" text-anchor="end">{sens}</text>')
    parts.append(f'''<rect x="550" y="60" width="326" height="338" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <text x="713" y="84" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">CRITICAL ORGANS (full mouth IOPA)</text>
            <text x="566" y="116" fill="#e2e8f0" font-size="11" font-weight="700">Bone marrow: 13 mR</text>
            <text x="582" y="134" fill="#cbd5e1" font-size="10">200 R for damage; leukaemia risk in young</text>
            <text x="566" y="168" fill="#e2e8f0" font-size="11" font-weight="700">Thyroid: 40 mR</text>
            <text x="582" y="186" fill="#cbd5e1" font-size="10">10 R cancer; primary beam in ceph, CST</text>
            <text x="566" y="220" fill="#e2e8f0" font-size="11" font-weight="700">Gonads: male 0.3 mR</text>
            <text x="582" y="238" fill="#cbd5e1" font-size="10">female 0.03 to 0.001 mR; scatter only</text>
            <text x="566" y="272" fill="#e2e8f0" font-size="11" font-weight="700">Eye: a few mR</text>
            <text x="582" y="290" fill="#cbd5e1" font-size="10">cataract after 500 R</text>
            <line x1="566" y1="310" x2="860" y2="310" stroke="#334155"/>
            <text x="566" y="336" fill="#fbbf24" font-size="10.5">Hypoxia: radioresistance x 2 or 3</text>
            <text x="566" y="358" fill="#fbbf24" font-size="10.5">Doubling dose about 2 Sv</text>
            <text x="566" y="380" fill="#fbbf24" font-size="10.5">4% retardation per 100 mSv, 8-15 wk</text>
            <text x="280" y="422" fill="#94a3b8" font-size="10" text-anchor="middle">Arrow of increasing radioresistance runs down the ladder</text>
        </svg>''')
    return "".join(parts)


def _svg_r05_oral_sequelae():
    boxes = [
        (40, "Radiotherapy to head and neck", "#3b82f6"),
        (110, "Salivary fibrosis: flow down, pH down, viscosity up", "#a78bfa"),
        (180, "Radiation caries: cervical, superficial, pigmented", "#f59e0b"),
        (250, "Extraction or chronic denture sore", "#f97316"),
        (320, "Osteoradionecrosis: hypovascular, hypocellular", "#ef4444"),
    ]
    parts = [_SVG_OPEN.format(w=900, h=440), _title(900, "ORAL SEQUELAE OF RADIOTHERAPY AND ACUTE RADIATION SYNDROME (DMR p68-70)")]
    parts.append('<defs><marker id="a6" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#94a3b8"/></marker></defs>')
    for i, (y, t, c) in enumerate(boxes):
        parts.append(f'<rect x="30" y="{y + 20}" width="420" height="44" fill="{_PANEL}" stroke="{c}" stroke-width="2" rx="8"/><text x="240" y="{y + 47}" fill="#e2e8f0" font-size="11.5" text-anchor="middle">{t}</text>')
        if i < len(boxes) - 1:
            parts.append(f'<line x1="240" y1="{y + 64}" x2="240" y2="{y + 88}" stroke="#94a3b8" stroke-width="2" marker-end="url(#a6)"/>')
    parts.append('<text x="240" y="412" fill="#cbd5e1" font-size="10" text-anchor="middle">ORN: mandible more than maxilla; no periosteal reaction</text>')
    bands = [("0.25 Sv", "nil", "#334155"), ("0.25-1 Sv", "prodromal", "#475569"), ("1-2 Sv", "mild haematopoietic", "#eab308"),
             ("2-6 Sv", "severe haematopoietic", "#f97316"), ("6-10 Sv", "gastrointestinal", "#ef4444"), ("above 10 Sv", "CVS and CNS", "#7f1d1d")]
    parts.append(f'<rect x="470" y="60" width="406" height="360" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/><text x="673" y="84" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">TABLE 5.1 ACUTE RADIATION SYNDROME</text>')
    for i, (d, e, c) in enumerate(bands):
        y = 100 + i * 50
        parts.append(f'<rect x="490" y="{y}" width="{90 + i * 32}" height="36" fill="{c}" rx="4"/><text x="500" y="{y + 23}" fill="#fff" font-size="11" font-weight="700">{d}</text><text x="{590 + i * 32}" y="{y + 23}" fill="#e2e8f0" font-size="10.5">{e}</text>')
    parts.append('<text x="673" y="410" fill="#cbd5e1" font-size="10" text-anchor="middle">Text: marrow 2-7 Gy, GI 7-15 Gy, CVS/CNS above 50 Gy</text>')
    parts.append('</svg>')
    return "".join(parts)


def _svg_r05_fractionation():
    parts = [_SVG_OPEN.format(w=900, h=420), _title(900, "FRACTIONATION SCHEMES AND THE FOUR R'S (DMR p74-75)")]
    rows = [("Conventional", "180-200 cGy, 5/week, 40-70 Gy", 1, 1), ("Hyperfractionation", "2+ per day at 115-120 cGy", 2, 2), ("Concomitant boost", "daily 3.5 wk, then twice daily 2.5 wk", 1, 2)]
    parts.append(f'<rect x="24" y="50" width="852" height="250" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>')
    for r, (name, note, first, second) in enumerate(rows):
        y = 80 + r * 72
        parts.append(f'<text x="40" y="{y + 18}" fill="#e2e8f0" font-size="11.5" font-weight="700">{name}</text><text x="40" y="{y + 36}" fill="#94a3b8" font-size="9.5">{note}</text>')
        for day in range(30):
            week, wd = divmod(day, 5)
            x = 260 + week * 100 + wd * 16
            n = first if week < 3 or (week == 3 and wd < 3) else second
            if n == 1:
                parts.append(f'<rect x="{x}" y="{y}" width="10" height="34" fill="#3b82f6" rx="2"/>')
            else:
                parts.append(f'<rect x="{x}" y="{y + 2}" width="4" height="30" fill="#f59e0b"/><rect x="{x + 6}" y="{y + 2}" width="4" height="30" fill="#f59e0b"/>')
    for w in range(6):
        parts.append(f'<text x="{300 + w * 100}" y="290" fill="#94a3b8" font-size="9.5" text-anchor="middle">week {w + 1}</text>')
    rs = [("REPAIR", "sublethal damage"), ("REOXYGENATION", "of the tumour"), ("REPOPULATION", "between fractions"), ("REDISTRIBUTION", "into sensitive phase")]
    for i, (a, b) in enumerate(rs):
        x = 24 + i * 214
        parts.append(f'<rect x="{x}" y="314" width="202" height="80" fill="{_PANEL}" stroke="#10b981" stroke-width="1.5" rx="8"/><text x="{x + 101}" y="346" fill="#34d399" font-size="12.5" font-weight="700" text-anchor="middle">{a}</text><text x="{x + 101}" y="368" fill="#cbd5e1" font-size="10.5" text-anchor="middle">{b}</text>')
    parts.append('</svg>')
    return "".join(parts)


# ---------------------------------------------------------------- Chapter 6

def _svg_r06_units():
    steps = [("EXPOSURE", "Roentgen (R)", "Air kerma (Gy)", "#64748b"), ("ABSORBED DOSE", "Rad", "Gray: 1 Gy = 100 rad = 1 J/kg", "#3b82f6"),
             ("EQUIVALENT DOSE", "Rem", "Sievert: HT = sum WR x DT", "#8b5cf6"), ("EFFECTIVE DOSE", "-", "Sievert: E = sum HT x WT", "#10b981"),
             ("RADIOACTIVITY", "Curie", "Becquerel: 1 Ci = 3.7 x 10^10 Bq", "#f59e0b")]
    parts = [_SVG_OPEN.format(w=900, h=440), _title(900, "RADIATION QUANTITIES, UNITS AND SOURCES (DMR p76-80)")]
    for i, (q, old, si, c) in enumerate(steps):
        y = 56 + i * 72
        parts.append(f'<rect x="24" y="{y}" width="520" height="60" fill="{_PANEL}" stroke="{c}" stroke-width="2" rx="8"/>')
        parts.append(f'<text x="40" y="{y + 26}" fill="{c}" font-size="12.5" font-weight="700">{q}</text><text x="40" y="{y + 46}" fill="#94a3b8" font-size="10.5">old: {old}</text>')
        parts.append(f'<text x="530" y="{y + 36}" fill="#e2e8f0" font-size="11" text-anchor="end">{si}</text>')
    parts.append(f'''<rect x="560" y="56" width="316" height="204" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <text x="718" y="80" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">WEIGHTING AND RULES</text>
            <text x="576" y="108" fill="#e2e8f0" font-size="10.5">WR: photon 1; 5 keV neutron, proton 5;</text>
            <text x="576" y="126" fill="#e2e8f0" font-size="10.5">alpha 20</text>
            <text x="576" y="152" fill="#e2e8f0" font-size="10.5">Dental: 1 R = 1 rad = 1 rem</text>
            <text x="576" y="170" fill="#e2e8f0" font-size="10.5">(head bone: 1 R = 3 rad)</text>
            <text x="576" y="196" fill="#e2e8f0" font-size="10.5">MPD 0.05 Sv/yr; weekly 0.001 Sv</text>
            <text x="576" y="214" fill="#e2e8f0" font-size="10.5">Public 0.005 Sv/yr (MPD section)</text>
            <text x="576" y="240" fill="#fbbf24" font-size="11" font-weight="700">OAD = 5(N - 18)</text>
            <rect x="560" y="272" width="316" height="148" fill="{_PANEL}" stroke="#10b981" stroke-width="1.5" rx="8"/>
            <text x="718" y="296" fill="#34d399" font-size="12" font-weight="700" text-anchor="middle">SOURCES (Fig. 6.1)</text>
            <text x="576" y="322" fill="#e2e8f0" font-size="10.5">Natural: cosmic, terrestrial (K-40, U, Th)</text>
            <text x="576" y="342" fill="#e2e8f0" font-size="10.5">Internal: radon; about 67 percent</text>
            <text x="576" y="362" fill="#e2e8f0" font-size="10.5">Food and water: 11 percent</text>
            <text x="576" y="388" fill="#e2e8f0" font-size="10.5">Artificial: medical (largest), consumer</text>
            <text x="576" y="408" fill="#94a3b8" font-size="10">ALARA: 50 mSv worker, 1 mSv public</text>
        </svg>''')
    return "".join(parts)


def _svg_r06_position_distance():
    return (_SVG_OPEN.format(w=880, h=440) + _title(880, "POSITION-DISTANCE RULE AND SOURCES OF RADIATION (DMR p81-82)") + f'''
            <rect x="24" y="50" width="520" height="372" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <circle cx="284" cy="236" r="150" fill="none" stroke="#475569" stroke-dasharray="6,5"/>
            <text x="284" y="80" fill="#94a3b8" font-size="10" text-anchor="middle">6 feet radius</text>
            <path d="M284 236 L390.1 342.1 A150 150 0 0 0 434 236 Z" fill="#10b981" fill-opacity="0.25" stroke="#10b981"/>
            <path d="M284 236 L177.9 342.1 A150 150 0 0 1 134 236 Z" fill="#10b981" fill-opacity="0.25" stroke="#10b981"/>
            <text x="440" y="320" fill="#34d399" font-size="10.5">safe zone</text><text x="440" y="334" fill="#34d399" font-size="10.5">90-135 deg</text>
            <text x="84" y="320" fill="#34d399" font-size="10.5">safe zone</text>
            <circle cx="284" cy="236" r="26" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/><text x="284" y="240" fill="#e2e8f0" font-size="9.5" text-anchor="middle">patient</text>
            <rect x="270" y="110" width="28" height="44" fill="#334155" stroke="#94a3b8"/><text x="320" y="128" fill="#cbd5e1" font-size="9.5">tube head</text>
            <line x1="284" y1="154" x2="284" y2="212" stroke="#f472b6" stroke-width="3"/><text x="296" y="186" fill="#f9a8d4" font-size="9.5">primary (P)</text>
            <line x1="284" y1="262" x2="284" y2="330" stroke="#f472b6" stroke-width="2" stroke-dasharray="4,3"/><text x="290" y="320" fill="#f9a8d4" font-size="9">central ray</text>
            <path d="M260 226 L200 190 M308 226 L360 196 M264 252 L220 280" stroke="#fbbf24" stroke-width="2"/><text x="190" y="182" fill="#fde68a" font-size="9.5">scatter (S)</text>
            <path d="M270 118 L230 96 M298 118 L338 96" stroke="#ef4444" stroke-width="2"/><text x="214" y="90" fill="#f87171" font-size="9.5">leakage (L)</text>
            <rect x="560" y="50" width="296" height="372" fill="{_PANEL}" stroke="#10b981" stroke-width="1.5" rx="8"/>
            <text x="708" y="74" fill="#34d399" font-size="12" font-weight="700" text-anchor="middle">OPERATOR RULES</text>
            <text x="574" y="102" fill="#e2e8f0" font-size="10.5">Leave room or stand behind barrier</text>
            <text x="574" y="124" fill="#e2e8f0" font-size="10.5">Else 6 ft and 90-135 degrees</text>
            <text x="574" y="146" fill="#e2e8f0" font-size="10.5">No barrier: wear a lead apron</text>
            <text x="574" y="168" fill="#e2e8f0" font-size="10.5">Never hold film or tube head</text>
            <text x="574" y="190" fill="#e2e8f0" font-size="10.5">No fluorescent mirrors in mouth</text>
            <line x1="574" y1="206" x2="842" y2="206" stroke="#334155"/>
            <text x="708" y="230" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">PATIENT KEY NUMBERS</text>
            <text x="574" y="256" fill="#e2e8f0" font-size="10.5">E-speed film; long FSFD (-32% volume)</text>
            <text x="574" y="278" fill="#e2e8f0" font-size="10.5">PID end: 10 cm below 50 kVp, 18 cm above</text>
            <text x="574" y="300" fill="#e2e8f0" font-size="10.5">Beam at face: not over 2 3/4 inch</text>
            <text x="574" y="322" fill="#e2e8f0" font-size="10.5">60 kVp or more; rare earth -20%</text>
            <text x="574" y="344" fill="#e2e8f0" font-size="10.5">Timers 1/20 to 1/30 s (dead man)</text>
            <text x="574" y="366" fill="#e2e8f0" font-size="10.5">Apron 1/4 mm Pb; thyroid collar 0.2 mm</text>
            <text x="574" y="396" fill="#fbbf24" font-size="10">Apron is secondary to fast film,</text>
            <text x="574" y="412" fill="#fbbf24" font-size="10">collimation and filtration</text>
        </svg>''')


def _svg_r06_room():
    return (_SVG_OPEN.format(w=880, h=440) + _title(880, "DENTAL X-RAY ROOM LAYOUT AND BARRIERS (DMR p87, p96-97)") + f'''
            <rect x="60" y="70" width="480" height="320" fill="#0b1329" stroke="#94a3b8" stroke-width="14"/>
            <rect x="60" y="70" width="14" height="320" fill="#b45309"/><text x="48" y="230" fill="#fbbf24" font-size="10" text-anchor="middle" transform="rotate(-90 48 230)">PRIMARY WALL 35 cm brick</text>
            <text x="300" y="62" fill="#94a3b8" font-size="10" text-anchor="middle">secondary wall 23 cm brick (half primary)</text>
            <rect x="200" y="200" width="70" height="44" fill="#13223e" stroke="#e2e8f0"/><text x="235" y="239" fill="#e2e8f0" font-size="9.5" text-anchor="middle">chair</text>
            <rect x="290" y="206" width="30" height="30" fill="#334155" stroke="#94a3b8"/><text x="305" y="256" fill="#cbd5e1" font-size="9" text-anchor="middle">tube</text>
            <line x1="290" y1="221" x2="82" y2="221" stroke="#f472b6" stroke-width="3"/><text x="92" y="214" fill="#f9a8d4" font-size="9.5">beam aimed at wall</text>
            <rect x="420" y="383" width="80" height="14" fill="#38bdf8"/><text x="460" y="414" fill="#7dd3fc" font-size="9.5" text-anchor="middle">lead glass window</text>
            <rect x="533" y="150" width="14" height="70" fill="#a78bfa"/><text x="600" y="176" fill="#c4b5fd" font-size="9.5">interlocked door</text><text x="600" y="190" fill="#c4b5fd" font-size="9.5">(1 mm Pb)</text>
            <circle cx="600" cy="110" r="10" fill="#ef4444"/><text x="618" y="114" fill="#f87171" font-size="9.5">red warning light</text>
            <circle cx="470" cy="320" r="12" fill="#10b981"/><text x="470" y="346" fill="#34d399" font-size="9" text-anchor="middle">operator</text>
            <rect x="640" y="210" width="220" height="200" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <text x="750" y="232" fill="{_ACCENT_TEXT}" font-size="11.5" font-weight="700" text-anchor="middle">NUMBERS</text>
            <text x="652" y="256" fill="#e2e8f0" font-size="10">Doors/windows: 23 cm or 1.7 mm Pb</text>
            <text x="652" y="276" fill="#e2e8f0" font-size="10">Walls: 1 mm Pb or 3 in concrete</text>
            <text x="652" y="296" fill="#e2e8f0" font-size="10">Lead plywood: 0.25 mm Pb</text>
            <text x="652" y="316" fill="#e2e8f0" font-size="10">Room: 150 sq ft; CT 25 m2</text>
            <text x="652" y="336" fill="#e2e8f0" font-size="10">Openings above 6 ft (2 m)</text>
            <text x="652" y="356" fill="#e2e8f0" font-size="10">Safe light 1.2 m, 15 W</text>
            <text x="652" y="376" fill="#e2e8f0" font-size="10">Panel cable 2 m; above 125 kV</text>
            <text x="664" y="394" fill="#e2e8f0" font-size="10">separate control room</text>
        </svg>''')


def _svg_r06_tld_film_badge():
    quads = [("OPEN", "#e2e8f0"), ("Al", "#cbd5e1"), ("Cd", "#a78bfa"), ("CUPROUS", "#f59e0b"), ("CUPRIC", "#fb923c"), ("LEAD", "#64748b")]
    parts = [_SVG_OPEN.format(w=900, h=420), _title(900, "FILM BADGE AND THERMOLUMINESCENT DOSIMETER (DMR p93-96)")]
    parts.append(f'<rect x="24" y="50" width="340" height="350" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/><text x="194" y="74" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">FILM BADGE - 6 WINDOWS</text>')
    for i, (q, c) in enumerate(quads):
        x = 60 + (i % 3) * 92
        y = 100 + (i // 3) * 92
        parts.append(f'<rect x="{x}" y="{y}" width="80" height="80" fill="#13223e" stroke="{c}" stroke-width="2" rx="6"/><text x="{x + 40}" y="{y + 45}" fill="{c}" font-size="10.5" font-weight="700" text-anchor="middle">{q}</text>')
    parts.append('<text x="194" y="310" fill="#cbd5e1" font-size="10.5" text-anchor="middle">Dental film; densitometer reads blackening</text><text x="194" y="330" fill="#cbd5e1" font-size="10.5" text-anchor="middle">Open 4 x darker than tin = low energy</text><text x="194" y="350" fill="#fbbf24" font-size="10.5" text-anchor="middle">Accuracy 10-50%; permanent record</text><text x="194" y="370" fill="#cbd5e1" font-size="10.5" text-anchor="middle">Changed every 2 (or 4) weeks</text>')
    parts.append(f'''<rect x="380" y="50" width="496" height="350" fill="{_PANEL}" stroke="#10b981" stroke-width="1.5" rx="8"/>
            <text x="628" y="74" fill="#34d399" font-size="12" font-weight="700" text-anchor="middle">TLD PRINCIPLE (CaSO4 Teflon disks)</text>
            <defs><marker id="a7" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#fbbf24"/></marker></defs>
            <rect x="410" y="96" width="250" height="40" fill="#1e3a8a" stroke="#60a5fa"/><text x="535" y="121" fill="#e2e8f0" font-size="10.5" text-anchor="middle">conduction band</text>
            <line x1="450" y1="190" x2="520" y2="190" stroke="#f59e0b" stroke-width="3"/><text x="485" y="206" fill="#fbbf24" font-size="9.5" text-anchor="middle">trap (metastable)</text>
            <rect x="410" y="240" width="250" height="40" fill="#14532d" stroke="#34d399"/><text x="535" y="265" fill="#e2e8f0" font-size="10.5" text-anchor="middle">filled zone (holes)</text>
            <path d="M430 240 L430 140" stroke="#60a5fa" stroke-width="2" marker-end="url(#a7)"/><text x="424" y="226" fill="#93c5fd" font-size="9" text-anchor="end">1 X-ray</text>
            <path d="M440 140 L470 186" stroke="#60a5fa" stroke-width="2" marker-end="url(#a7)"/><text x="427" y="170" fill="#93c5fd" font-size="9" text-anchor="end">2 trapped</text>
            <path d="M510 186 L560 140" stroke="#ef4444" stroke-width="2" marker-end="url(#a7)"/><text x="616" y="162" fill="#f87171" font-size="9">3 heat</text><text x="616" y="174" fill="#f87171" font-size="9">200-300 C</text>
            <path d="M600 140 L620 238" stroke="#fbbf24" stroke-width="2" marker-end="url(#a7)"/><text x="640" y="200" fill="#fde68a" font-size="9">4 light</text>
            <text x="410" y="310" fill="#cbd5e1" font-size="10.5">Filters: open, copper, aluminium</text>
            <text x="410" y="330" fill="#cbd5e1" font-size="10.5">Reader: heater + photomultiplier + electronics</text>
            <text x="410" y="350" fill="#cbd5e1" font-size="10.5">Fading mostly in first 24 h (glow curve A to B)</text>
            <text x="410" y="370" fill="#fbbf24" font-size="10.5">Tissue equivalent, reusable; readout destructive</text>
            <text x="410" y="390" fill="#cbd5e1" font-size="10.5">Worn outside clothes, below apron; every 2 months</text>
            <rect x="690" y="96" width="170" height="184" fill="#13223e" stroke="#94a3b8" rx="8"/>
            <text x="775" y="118" fill="#e2e8f0" font-size="10" text-anchor="middle">TLD card (India)</text>
            <circle cx="730" cy="190" r="18" fill="#f8fafc" stroke="#94a3b8"/><circle cx="775" cy="190" r="18" fill="#f8fafc" stroke="#94a3b8"/><circle cx="820" cy="190" r="18" fill="#f8fafc" stroke="#94a3b8"/>
            <text x="730" y="230" fill="#cbd5e1" font-size="9" text-anchor="middle">open</text><text x="775" y="230" fill="#cbd5e1" font-size="9" text-anchor="middle">Cu</text><text x="820" y="230" fill="#cbd5e1" font-size="9" text-anchor="middle">Al</text>
            <text x="775" y="256" fill="#94a3b8" font-size="9" text-anchor="middle">13.2 mm, 0.8 mm, 280 mg</text>
        </svg>''')
    return "".join(parts)


# ---------------------------------------------------------------- Chapter 11

def _arrow_def(mid, color):
    return f'<defs><marker id="{mid}" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="{color}"/></marker></defs>'


def _svg_r11_paralleling():
    return (_SVG_OPEN.format(w=900, h=440) + _title(900, "PARALLELING (LONG CONE) TECHNIQUE AND SHADOW CASTING (DMR p161-165)") + _arrow_def("a11p", "#f472b6") + f'''
            <rect x="24" y="50" width="520" height="370" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <rect x="40" y="190" width="120" height="70" fill="#334155" stroke="#94a3b8" rx="6"/><text x="100" y="230" fill="#e2e8f0" font-size="10.5" text-anchor="middle">tube head</text>
            <rect x="160" y="200" width="150" height="50" fill="#1e293b" stroke="#94a3b8"/><text x="235" y="230" fill="#cbd5e1" font-size="10" text-anchor="middle">long PID 16 inch</text>
            <line x1="310" y1="210" x2="420" y2="210" stroke="#f472b6" stroke-width="2" marker-end="url(#a11p)"/>
            <line x1="310" y1="225" x2="420" y2="225" stroke="#f472b6" stroke-width="2.5" marker-end="url(#a11p)"/>
            <line x1="310" y1="240" x2="420" y2="240" stroke="#f472b6" stroke-width="2" marker-end="url(#a11p)"/>
            <text x="250" y="192" fill="#f9a8d4" font-size="9.5" text-anchor="middle">central ray 90 deg</text>
            <path d="M372 130 L392 130 L396 260 L384 330 L378 330 L368 260 Z" fill="#e2e8f0" stroke="#94a3b8"/>
            <text x="350" y="120" fill="#e2e8f0" font-size="10">tooth long axis</text>
            <line x1="382" y1="120" x2="382" y2="340" stroke="#fbbf24" stroke-dasharray="5,4"/>
            <rect x="470" y="140" width="10" height="190" fill="#38bdf8"/><text x="475" y="350" fill="#7dd3fc" font-size="10" text-anchor="middle">film parallel</text>
            <line x1="398" y1="372" x2="466" y2="372" stroke="#34d399" stroke-width="1.5"/><text x="432" y="392" fill="#34d399" font-size="9.5" text-anchor="middle">object-film distance increased</text>
            <text x="40" y="300" fill="#cbd5e1" font-size="10">Film away from tooth (palate vault)</text>
            <text x="40" y="318" fill="#cbd5e1" font-size="10">-> magnification, compensated by</text>
            <text x="40" y="336" fill="#cbd5e1" font-size="10">long target film distance</text>
            <rect x="560" y="50" width="316" height="370" fill="{_PANEL}" stroke="#10b981" stroke-width="1.5" rx="8"/>
            <text x="718" y="74" fill="#34d399" font-size="12" font-weight="700" text-anchor="middle">6 PRINCIPLES (Mason and Lincoln)</text>
            <text x="574" y="104" fill="#e2e8f0" font-size="10.5">1 Focal spot small  [P, B]</text>
            <text x="574" y="128" fill="#e2e8f0" font-size="10.5">2 Focal spot-object distance long  [P]</text>
            <text x="574" y="152" fill="#e2e8f0" font-size="10.5">3 Object-film distance short  [B]</text>
            <text x="574" y="176" fill="#e2e8f0" font-size="10.5">4 Object and film parallel  [P]</text>
            <text x="574" y="200" fill="#e2e8f0" font-size="10.5">5 Beam at right angles  [P]</text>
            <text x="574" y="224" fill="#e2e8f0" font-size="10.5">6 No movement  [P, B]</text>
            <line x1="574" y1="240" x2="862" y2="240" stroke="#334155"/>
            <text x="574" y="262" fill="{_ACCENT_TEXT}" font-size="10.5">P = paralleling: 1, 2, 4, 5, 6</text>
            <text x="574" y="284" fill="{_ACCENT_TEXT}" font-size="10.5">B = bisecting: 1, 3, 6</text>
            <text x="574" y="314" fill="#e2e8f0" font-size="10.5">XCP: extension, cone, paralleling</text>
            <text x="574" y="336" fill="#e2e8f0" font-size="10.5">Size 1 anterior vertical</text>
            <text x="574" y="358" fill="#e2e8f0" font-size="10.5">Size 2 posterior horizontal</text>
            <text x="574" y="388" fill="#fbbf24" font-size="10.5">Only 20 deg error from parallel allowed</text>
        </svg>''')


def _svg_r11_bisecting():
    return (_SVG_OPEN.format(w=900, h=440) + _title(900, "BISECTING ANGLE TECHNIQUE: RULE OF ISOMETRY (DMR p177-181)") + _arrow_def("a11b", "#f472b6") + f'''
            <rect x="24" y="50" width="470" height="370" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <line x1="330" y1="370" x2="330" y2="90" stroke="#38bdf8" stroke-width="5"/><text x="342" y="100" fill="#7dd3fc" font-size="10.5">B (film)</text>
            <line x1="330" y1="370" x2="190" y2="110" stroke="#e2e8f0" stroke-width="4"/><text x="150" y="104" fill="#e2e8f0" font-size="10.5">D (tooth long axis)</text>
            <line x1="330" y1="370" x2="262" y2="96" stroke="#fbbf24" stroke-width="2" stroke-dasharray="6,4"/><text x="236" y="86" fill="#fbbf24" font-size="10.5">C imaginary bisector</text>
            <text x="338" y="388" fill="#e2e8f0" font-size="11" font-weight="700">A (contact point)</text>
            <line x1="120" y1="240" x2="400" y2="170" stroke="#f472b6" stroke-width="2.5" marker-end="url(#a11b)"/>
            <text x="70" y="262" fill="#f9a8d4" font-size="10.5">central ray BD</text>
            <text x="70" y="278" fill="#f9a8d4" font-size="10.5">perpendicular to AC</text>
            <text x="44" y="330" fill="#cbd5e1" font-size="10">Angle BAC = angle DAC</text>
            <text x="44" y="348" fill="#cbd5e1" font-size="10">Common side AC -> two congruent</text>
            <text x="44" y="366" fill="#cbd5e1" font-size="10">right triangles: image = tooth</text>
            <text x="44" y="392" fill="{_ACCENT_TEXT}" font-size="10">Ciesenzky's rule of isometry</text>
            <rect x="510" y="50" width="366" height="175" fill="{_PANEL}" stroke="#ef4444" stroke-width="1.5" rx="8"/>
            <text x="693" y="74" fill="#f87171" font-size="12" font-weight="700" text-anchor="middle">ERRORS OF VERTICAL ANGULATION</text>
            <rect x="540" y="96" width="30" height="60" fill="#e2e8f0"/><rect x="590" y="116" width="30" height="40" fill="#94a3b8"/>
            <text x="580" y="176" fill="#e2e8f0" font-size="10" text-anchor="middle">FORESHORTENED</text>
            <text x="580" y="192" fill="#cbd5e1" font-size="9.5" text-anchor="middle">too steep / ray 90 to film</text>
            <rect x="720" y="106" width="30" height="50" fill="#e2e8f0"/><rect x="770" y="86" width="30" height="70" fill="#94a3b8"/>
            <text x="770" y="176" fill="#e2e8f0" font-size="10" text-anchor="middle">ELONGATED</text>
            <text x="770" y="192" fill="#cbd5e1" font-size="9.5" text-anchor="middle">too flat / ray 90 to tooth</text>
            <text x="693" y="214" fill="#94a3b8" font-size="9.5" text-anchor="middle">white = tooth, grey = image</text>
            <rect x="510" y="240" width="366" height="180" fill="{_PANEL}" stroke="#10b981" stroke-width="1.5" rx="8"/>
            <text x="693" y="262" fill="#34d399" font-size="12" font-weight="700" text-anchor="middle">TABLE p180 (UNIVERSAL)</text>
            <text x="526" y="288" fill="#e2e8f0" font-size="10.5">Max canine +45 to +55 | Mand -20 to -30</text>
            <text x="526" y="310" fill="#e2e8f0" font-size="10.5">Max incisor +40 to +50 | Mand -15 to -25</text>
            <text x="526" y="332" fill="#e2e8f0" font-size="10.5">Max premolar +30 to +40 | Mand -10 to -15</text>
            <text x="526" y="354" fill="#e2e8f0" font-size="10.5">Max molar +20 to +30 | Mand -5 to 0</text>
            <text x="526" y="382" fill="#fbbf24" font-size="10">Bite wing +10; paralleling: 90 to film</text>
            <text x="526" y="402" fill="#cbd5e1" font-size="10">Short PID 8 inch; film 1/8 inch past edge</text>
        </svg>''')


def _svg_r11_modifications():
    return (_SVG_OPEN.format(w=900, h=420) + _title(900, "ENDODONTIC LENGTH CALCULATION AND LE MASTER TECHNIQUE (DMR p200-201)") + f'''
            <rect x="24" y="50" width="420" height="350" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <text x="234" y="74" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">ROOT LENGTH FROM A DISTORTED FILM</text>
            <path d="M90 110 L150 110 L146 180 L132 320 L108 320 L94 180 Z" fill="#e2e8f0" stroke="#94a3b8"/>
            <line x1="120" y1="96" x2="120" y2="312" stroke="#f59e0b" stroke-width="3"/>
            <line x1="70" y1="110" x2="70" y2="320" stroke="#34d399"/><text x="62" y="220" fill="#34d399" font-size="9.5" text-anchor="end" transform="rotate(-90 62 220)">a radiographic tooth</text>
            <line x1="170" y1="96" x2="170" y2="312" stroke="#fbbf24"/><text x="182" y="210" fill="#fbbf24" font-size="9.5">b radiographic instrument</text>
            <text x="182" y="228" fill="#fbbf24" font-size="9.5">c actual instrument (known)</text>
            <rect x="44" y="336" width="380" height="50" fill="#13223e" stroke="#94a3b8" rx="6"/>
            <text x="234" y="356" fill="#e2e8f0" font-size="11" text-anchor="middle">Actual tooth length =</text>
            <text x="234" y="376" fill="#e2e8f0" font-size="11" text-anchor="middle">(a x c) / b</text>
            <rect x="460" y="50" width="416" height="350" fill="{_PANEL}" stroke="#10b981" stroke-width="1.5" rx="8"/>
            <text x="668" y="74" fill="#34d399" font-size="12" font-weight="700" text-anchor="middle">LE MASTER (MALAR SHADOW)</text>
            <path d="M520 110 Q640 90 760 130" fill="none" stroke="#94a3b8" stroke-width="10"/><text x="640" y="142" fill="#cbd5e1" font-size="10" text-anchor="middle">malar (zygomatic) bone</text>
            <path d="M610 200 L650 200 L646 300 L614 300 Z" fill="#e2e8f0" stroke="#94a3b8"/><text x="630" y="320" fill="#e2e8f0" font-size="9.5" text-anchor="middle">upper molar</text>
            <circle cx="700" cy="250" r="14" fill="#fde68a"/><text x="700" y="282" fill="#fde68a" font-size="9.5" text-anchor="middle">cotton roll</text>
            <line x1="716" y1="180" x2="730" y2="320" stroke="#38bdf8" stroke-width="5"/><text x="742" y="200" fill="#7dd3fc" font-size="9.5">film more parallel</text>
            <line x1="490" y1="210" x2="610" y2="240" stroke="#f472b6" stroke-width="2.5"/><text x="480" y="196" fill="#f9a8d4" font-size="9.5">decreased vertical angle</text>
            <text x="476" y="350" fill="#cbd5e1" font-size="10">Shallow palate: under 20 deg tilt accepted;</text>
            <text x="476" y="368" fill="#cbd5e1" font-size="10">else cotton rolls or +5 to 15 deg vertical</text>
            <text x="476" y="386" fill="#cbd5e1" font-size="10">Mandibular torus: film between torus and tongue</text>
        </svg>''')


def _svg_r11_bitewing():
    return (_SVG_OPEN.format(w=880, h=420) + _title(880, "BITE WING (INTERPROXIMAL) TECHNIQUE (DMR p204-207)") + _arrow_def("a11w", "#f472b6") + f'''
            <rect x="24" y="50" width="460" height="350" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <path d="M250 100 L310 100 L306 160 L254 160 Z" fill="#e2e8f0" stroke="#94a3b8"/><text x="330" y="124" fill="#e2e8f0" font-size="10">maxillary crown</text>
            <path d="M254 200 L306 200 L310 260 L250 260 Z" fill="#e2e8f0" stroke="#94a3b8"/><text x="330" y="236" fill="#e2e8f0" font-size="10">mandibular crown</text>
            <rect x="236" y="90" width="8" height="180" fill="#38bdf8"/><text x="200" y="290" fill="#7dd3fc" font-size="10" text-anchor="middle">film (lingual)</text>
            <rect x="244" y="174" width="70" height="12" fill="#fbbf24"/><text x="330" y="204" fill="#fde68a" font-size="10">bite tab (white side)</text>
            <line x1="420" y1="110" x2="320" y2="176" stroke="#f472b6" stroke-width="3" marker-end="url(#a11w)"/>
            <text x="380" y="96" fill="#f9a8d4" font-size="10.5">+10 deg</text>
            <line x1="330" y1="180" x2="396" y2="180" stroke="#64748b" stroke-dasharray="4,4"/><text x="400" y="184" fill="#94a3b8" font-size="9.5">occlusal plane</text>
            <text x="44" y="330" fill="#cbd5e1" font-size="10">+10 compensates for the bend of the upper</text>
            <text x="44" y="348" fill="#cbd5e1" font-size="10">film and the tilt of the maxillary teeth</text>
            <text x="44" y="376" fill="#fbbf24" font-size="10">Ray through the contacts, perpendicular to arch</text>
            <rect x="500" y="50" width="356" height="350" fill="{_PANEL}" stroke="#10b981" stroke-width="1.5" rx="8"/>
            <text x="678" y="74" fill="#34d399" font-size="12" font-weight="700" text-anchor="middle">FILM SIZES</text>
            <text x="516" y="104" fill="#e2e8f0" font-size="10.5">Size 0: child posterior, horizontal</text>
            <text x="516" y="128" fill="#e2e8f0" font-size="10.5">Size 1: mixed dentition (horiz.)</text>
            <text x="530" y="146" fill="#e2e8f0" font-size="10.5">or adult anterior (vertical)</text>
            <text x="516" y="170" fill="#e2e8f0" font-size="10.5">Size 2: adult posterior, horizontal</text>
            <text x="516" y="194" fill="#f87171" font-size="10.5">Size 3: long narrow - not recommended</text>
            <line x1="516" y1="210" x2="842" y2="210" stroke="#334155"/>
            <text x="678" y="234" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">PROJECTIONS</text>
            <text x="516" y="260" fill="#e2e8f0" font-size="10.5">Premolar: contact of PM2 and M1</text>
            <text x="516" y="284" fill="#e2e8f0" font-size="10.5">Molar: below lateral canthus, M1-M2</text>
            <text x="516" y="308" fill="#e2e8f0" font-size="10.5">Molar film 1-2 mm past last molar</text>
            <text x="516" y="338" fill="#fbbf24" font-size="10.5">Calculus: reduce exposure</text>
            <text x="516" y="362" fill="#fbbf24" font-size="10.5">Benn holder: 2 scales, reproducible</text>
        </svg>''')


def _svg_r11_occlusal():
    return (_SVG_OPEN.format(w=900, h=440) + _title(900, "OCCLUSAL PROJECTIONS: CENTRAL RAY ANGLES (DMR p209-218)") + _arrow_def("a11o", "#f472b6") + f'''
            <rect x="24" y="50" width="500" height="370" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <path d="M150 120 Q230 90 320 140 L330 200 L150 200 Z" fill="#13223e" stroke="#94a3b8"/><text x="230" y="170" fill="#cbd5e1" font-size="10" text-anchor="middle">maxilla</text>
            <path d="M150 214 L330 214 L320 290 Q240 330 160 300 Z" fill="#13223e" stroke="#94a3b8"/><text x="284" y="264" fill="#cbd5e1" font-size="10" text-anchor="middle">mandible</text>
            <rect x="140" y="203" width="200" height="8" fill="#38bdf8"/><text x="360" y="211" fill="#7dd3fc" font-size="10">occlusal film</text>
            <line x1="340" y1="70" x2="255" y2="198" stroke="#f472b6" stroke-width="2.5" marker-end="url(#a11o)"/><text x="350" y="78" fill="#f9a8d4" font-size="10">+65 bridge of nose</text>
            <line x1="420" y1="110" x2="300" y2="198" stroke="#fbbf24" stroke-width="2.5" marker-end="url(#a11o)"/><text x="400" y="104" fill="#fde68a" font-size="10">+45 tip of nose</text>
            <line x1="240" y1="368" x2="240" y2="218" stroke="#34d399" stroke-width="2.5" marker-end="url(#a11o)"/><text x="250" y="366" fill="#34d399" font-size="10">90 to film, 3 cm below chin</text>
            <line x1="430" y1="330" x2="320" y2="222" stroke="#a78bfa" stroke-width="2.5" marker-end="url(#a11o)"/><text x="400" y="350" fill="#c4b5fd" font-size="10">-55 tip of chin</text>
            <text x="44" y="380" fill="#cbd5e1" font-size="10">Maxillary: upper arch parallel to floor</text>
            <text x="44" y="398" fill="#cbd5e1" font-size="10">Mandibular: occlusal plane perpendicular</text>
            <rect x="540" y="50" width="336" height="370" fill="{_PANEL}" stroke="#10b981" stroke-width="1.5" rx="8"/>
            <text x="708" y="74" fill="#34d399" font-size="12" font-weight="700" text-anchor="middle">ANGLES TO REMEMBER</text>
            <text x="556" y="102" fill="#e2e8f0" font-size="10.5">Max cross-sectional  +65</text>
            <text x="556" y="124" fill="#e2e8f0" font-size="10.5">Max topographic ant.  +45</text>
            <text x="556" y="146" fill="#e2e8f0" font-size="10.5">Max topographic lat.  +60</text>
            <text x="556" y="168" fill="#e2e8f0" font-size="10.5">Vertex occlusal  90 vertical</text>
            <text x="556" y="190" fill="#e2e8f0" font-size="10.5">Mand cross-sectional  90 to film</text>
            <text x="556" y="212" fill="#e2e8f0" font-size="10.5">Mand topographic ant.  -55</text>
            <text x="556" y="234" fill="#e2e8f0" font-size="10.5">Mand topographic lat.  perpendicular</text>
            <line x1="556" y1="250" x2="862" y2="250" stroke="#334155"/>
            <text x="708" y="274" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">MODIFIED VIEWS</text>
            <text x="556" y="298" fill="#e2e8f0" font-size="10.5">Sinus floor +75 to +85 (+35 receding)</text>
            <text x="556" y="320" fill="#e2e8f0" font-size="10.5">Tuberosity 45 down, 45 forward, 2x time</text>
            <text x="556" y="342" fill="#e2e8f0" font-size="10.5">Wharton's duct -20, aim tip of nose</text>
            <text x="556" y="364" fill="#e2e8f0" font-size="10.5">Third molar/gland 110 to 115 to film</text>
            <text x="556" y="396" fill="#fbbf24" font-size="10">Vertex: screens, about 1 s, eye lens dose</text>
        </svg>''')


def _svg_r11_slob():
    def panel(x, title, bx, lx, tube_x, note):
        return (f'<rect x="{x}" y="50" width="420" height="290" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>'
                f'<text x="{x + 210}" y="74" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">{title}</text>'
                f'<rect x="{tube_x}" y="92" width="60" height="30" fill="#334155" stroke="#94a3b8"/><text x="{tube_x + 30}" y="112" fill="#e2e8f0" font-size="9.5" text-anchor="middle">tube</text>'
                f'<rect x="{x + 60}" y="260" width="300" height="12" fill="#38bdf8"/><text x="{x + 210}" y="292" fill="#7dd3fc" font-size="10" text-anchor="middle">film image</text>'
                f'<circle cx="{bx}" cy="240" r="12" fill="none" stroke="#fbbf24" stroke-width="3"/><text x="{bx}" y="226" fill="#fde68a" font-size="9.5" text-anchor="middle">B</text>'
                f'<circle cx="{lx}" cy="240" r="9" fill="#e2e8f0"/><text x="{lx}" y="214" fill="#e2e8f0" font-size="9.5" text-anchor="middle">L</text>'
                f'<text x="{x + 210}" y="322" fill="#cbd5e1" font-size="10.5" text-anchor="middle">{note}</text>')
    return (_SVG_OPEN.format(w=900, h=420) + _title(900, "BUCCAL OBJECT RULE (CLARK'S RULE) - SLOB (DMR p219-221)")
            + panel(24, "1. ORIGINAL FILM", 234, 234, 204, "Buccal (B) and lingual (L) superimposed")
            + panel(456, "2. TUBE SHIFTED MESIALLY (to the right)", 606, 726, 760, "L moves with the tube; B moves opposite")
            + f'''<rect x="24" y="352" width="852" height="52" fill="#13223e" stroke="#10b981" rx="8"/>
            <text x="450" y="374" fill="#34d399" font-size="12" font-weight="700" text-anchor="middle">SAME side = LINGUAL | OPPOSITE side = BUCCAL</text>
            <text x="450" y="394" fill="#cbd5e1" font-size="10" text-anchor="middle">Horizontal shift for root canals; vertical shift for the mandibular canal; right angle = periapical + occlusal</text>
        </svg>''')


# ---------------------------------------------------------------- Chapter 12

def _head_profile(x, y):
    """Simple right-facing head profile outline at offset (x, y)."""
    return (f'<path d="M{x + 40} {y + 200} Q{x - 10} {y + 100} {x + 60} {y + 30} Q{x + 150} {y - 20} {x + 230} {y + 40} '
            f'L{x + 236} {y + 90} L{x + 262} {y + 128} L{x + 240} {y + 136} L{x + 244} {y + 170} L{x + 232} {y + 180} '
            f'L{x + 236} {y + 214} Q{x + 200} {y + 236} {x + 150} {y + 224} L{x + 110} {y + 270}" fill="#13223e" stroke="#94a3b8" stroke-width="1.5"/>'
            f'<ellipse cx="{x + 200}" cy="{y + 92}" rx="9" ry="5" fill="#e2e8f0"/>'
            f'<ellipse cx="{x + 92}" cy="{y + 112}" rx="12" ry="18" fill="none" stroke="#e2e8f0" stroke-width="1.5"/>')


def _svg_r12_baselines():
    hx, hy = 70, 80
    return (_SVG_OPEN.format(w=880, h=420) + _title(880, "EXTRAORAL POSITIONING LINES (DMR p224-225, Fig. 12.1)") + f'''
            <rect x="24" y="50" width="500" height="350" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            {_head_profile(hx, hy)}
            <line x1="{hx + 92}" y1="{hy + 104}" x2="{hx + 250}" y2="{hy + 50}" stroke="#a78bfa" stroke-width="2"/>
            <line x1="{hx + 92}" y1="{hy + 108}" x2="{hx + 212}" y2="{hy + 92}" stroke="#f472b6" stroke-width="2.5"/>
            <line x1="{hx + 92}" y1="{hy + 118}" x2="{hx + 212}" y2="{hy + 104}" stroke="#fbbf24" stroke-width="2" stroke-dasharray="6,4"/>
            <line x1="{hx + 92}" y1="{hy + 128}" x2="{hx + 230}" y2="{hy + 128}" stroke="#34d399" stroke-width="2"/>
            <line x1="{hx + 92}" y1="{hy + 130}" x2="{hx + 250}" y2="{hy + 156}" stroke="#38bdf8" stroke-width="2"/>
            <text x="{hx + 92}" y="{hy + 152}" fill="#cbd5e1" font-size="9.5" text-anchor="middle">ear (meatus)</text>
            <text x="350" y="110" fill="#c4b5fd" font-size="10">1 glabellomeatal</text>
            <text x="350" y="176" fill="#f9a8d4" font-size="10">2 orbitomeatal (base line)</text>
            <text x="350" y="194" fill="#fde68a" font-size="10">Frankfort horizontal</text>
            <text x="350" y="212" fill="#34d399" font-size="10">3 inframeatal</text>
            <text x="350" y="240" fill="#7dd3fc" font-size="10">4 acanthomeatal</text>
            <rect x="540" y="50" width="316" height="350" fill="{_PANEL}" stroke="#10b981" stroke-width="1.5" rx="8"/>
            <text x="698" y="74" fill="#34d399" font-size="12" font-weight="700" text-anchor="middle">DEFINITIONS</text>
            <text x="554" y="100" fill="#e2e8f0" font-size="10">Orbitomeatal: outer canthus to tragus;</text>
            <text x="554" y="116" fill="#e2e8f0" font-size="10">the radiological base line</text>
            <text x="554" y="140" fill="#e2e8f0" font-size="10">Frankfort: lowest infraorbital margin to</text>
            <text x="554" y="156" fill="#e2e8f0" font-size="10">top of external auditory meatus</text>
            <text x="554" y="180" fill="#e2e8f0" font-size="10">Midsagittal: parallel to cassette in</text>
            <text x="554" y="196" fill="#e2e8f0" font-size="10">laterals, 90 deg in PA and AP</text>
            <line x1="554" y1="212" x2="842" y2="212" stroke="#334155"/>
            <text x="698" y="236" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">PARAMETERS</text>
            <text x="554" y="260" fill="#e2e8f0" font-size="10">FFD skull about 3 ft (90 cm)</text>
            <text x="554" y="280" fill="#e2e8f0" font-size="10">FFD ceph 5-6 ft (150-180 cm)</text>
            <text x="554" y="300" fill="#e2e8f0" font-size="10">FFD does not change contrast</text>
            <text x="554" y="320" fill="#e2e8f0" font-size="10">Film between two intensifying screens</text>
            <text x="554" y="348" fill="#fbbf24" font-size="10">Double sided apron; NO thyroid collar</text>
            <text x="554" y="372" fill="#cbd5e1" font-size="10">Immobilize: bands, clamps, craniostat</text>
        </svg>''')


def _svg_r12_sinus():
    return (_SVG_OPEN.format(w=900, h=420) + _title(900, "OCCIPITOMENTAL AND PA WATER'S POSITIONING (DMR p229-232)") + _arrow_def("a12s", "#f472b6") + f'''
            <rect x="24" y="50" width="420" height="350" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <text x="234" y="74" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">0 AND 30 DEGREE OM</text>
            <rect x="360" y="90" width="10" height="260" fill="#38bdf8"/><text x="365" y="370" fill="#7dd3fc" font-size="10" text-anchor="middle">cassette</text>
            <ellipse cx="250" cy="220" rx="100" ry="80" fill="#13223e" stroke="#94a3b8" transform="rotate(-45 250 220)"/>
            <text x="250" y="266" fill="#cbd5e1" font-size="10" text-anchor="middle">head tipped back</text>
            <line x1="180" y1="290" x2="340" y2="130" stroke="#fbbf24" stroke-dasharray="6,4"/><text x="150" y="326" fill="#fde68a" font-size="9.5">baseline 45 deg to film</text>
            <line x1="60" y1="200" x2="350" y2="200" stroke="#f472b6" stroke-width="2.5" marker-end="url(#a12s)"/><text stroke="#101a33" stroke-width="4" paint-order="stroke" x="60" y="190" fill="#f9a8d4" font-size="10">0 deg: horizontal through occiput</text>
            <line x1="60" y1="110" x2="350" y2="250" stroke="#a78bfa" stroke-width="2" marker-end="url(#a12s)"/><text x="60" y="100" fill="#c4b5fd" font-size="10">30 deg OM: down through lower orbit</text>
            <text x="44" y="384" fill="#cbd5e1" font-size="10">Nose and chin touch; middle third fractures</text>
            <rect x="460" y="50" width="416" height="350" fill="{_PANEL}" stroke="#10b981" stroke-width="1.5" rx="8"/>
            <text x="668" y="74" fill="#34d399" font-size="12" font-weight="700" text-anchor="middle">PA WATER'S</text>
            <rect x="800" y="90" width="10" height="260" fill="#38bdf8"/>
            <ellipse cx="700" cy="220" rx="96" ry="80" fill="#13223e" stroke="#94a3b8" transform="rotate(-37 700 220)"/>
            <text x="654" y="226" fill="#cbd5e1" font-size="10" text-anchor="middle">only chin touches</text>
            <line x1="620" y1="300" x2="790" y2="172" stroke="#fbbf24" stroke-dasharray="6,4"/><text x="560" y="318" fill="#fde68a" font-size="9.5">canthomeatal 37 deg to film</text>
            <line x1="500" y1="200" x2="790" y2="200" stroke="#f472b6" stroke-width="2.5" marker-end="url(#a12s)"/><text stroke="#101a33" stroke-width="4" paint-order="stroke" x="500" y="190" fill="#f9a8d4" font-size="10">vertex to acanthion, 90 to film</text>
            <text x="476" y="350" fill="#cbd5e1" font-size="10">Mouth open: sphenoid sinus on palate</text>
            <text x="476" y="368" fill="#cbd5e1" font-size="10">Under extended: petrous over lower antrum</text>
            <text x="476" y="386" fill="#fbbf24" font-size="10">70-80 kVp, 60-50 mA, 1.6 s, Bucky grid</text>
        </svg>''')


def _svg_r12_lateral_oblique():
    return (_SVG_OPEN.format(w=880, h=420) + _title(880, "LATERAL OBLIQUE OF THE MANDIBLE (DMR p236-238)") + _arrow_def("a12l", "#f472b6") + f'''
            <rect x="24" y="50" width="470" height="350" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <text x="259" y="74" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">VIEW FROM ABOVE</text>
            <path d="M160 300 Q150 150 260 120 Q370 150 360 300" fill="none" stroke="#e2e8f0" stroke-width="6"/>
            <text x="260" y="150" fill="#cbd5e1" font-size="10" text-anchor="middle">mandible (protruded)</text>
            <rect x="236" y="300" width="48" height="40" fill="#334155" stroke="#94a3b8" rx="4"/><text x="260" y="356" fill="#cbd5e1" font-size="9.5" text-anchor="middle">cervical spine</text>
            <rect x="372" y="150" width="10" height="170" fill="#38bdf8"/><text x="394" y="140" fill="#7dd3fc" font-size="10">cassette on cheek</text>
            <rect x="80" y="320" width="56" height="34" fill="#334155" stroke="#94a3b8"/><text x="108" y="372" fill="#e2e8f0" font-size="9.5" text-anchor="middle">tube</text>
            <line x1="136" y1="330" x2="370" y2="236" stroke="#f472b6" stroke-width="2.5" marker-end="url(#a12l)"/>
            <text x="44" y="150" fill="#f9a8d4" font-size="9.5">Via the key hole</text>
            <text x="44" y="164" fill="#f9a8d4" font-size="9.5">(spine-ramus gap)</text>
            <text x="44" y="110" fill="#cbd5e1" font-size="10">Ray from 2 cm below the</text>
            <text x="44" y="126" fill="#cbd5e1" font-size="10">opposite angle, -10 to -15 up</text>
            <rect x="510" y="50" width="346" height="350" fill="{_PANEL}" stroke="#10b981" stroke-width="1.5" rx="8"/>
            <text x="683" y="74" fill="#34d399" font-size="12" font-weight="700" text-anchor="middle">TILT / ROTATION</text>
            <text x="524" y="104" fill="#e2e8f0" font-size="10.5">Anterior body: 5 deg / 30 deg</text>
            <text x="540" y="122" fill="#cbd5e1" font-size="9.5">head turned slightly away from tube</text>
            <text x="524" y="150" fill="#e2e8f0" font-size="10.5">Posterior body: 5 deg / 10-15 deg</text>
            <text x="540" y="168" fill="#cbd5e1" font-size="9.5">never turn away (ramus behind spine)</text>
            <text x="524" y="196" fill="#e2e8f0" font-size="10.5">Ramus: 10 deg / 5 deg</text>
            <line x1="524" y1="214" x2="842" y2="214" stroke="#334155"/>
            <text x="524" y="240" fill="{_ACCENT_TEXT}" font-size="10.5">Intraoral machine: 65-70 kVp, 7-10 mA, 0.8 s</text>
            <text x="524" y="262" fill="{_ACCENT_TEXT}" font-size="10.5">Extraoral machine: 40 kVp, 40 mA, 1 s</text>
            <text x="524" y="292" fill="#e2e8f0" font-size="10.5">PA mandible: ray through spine at angles</text>
            <text x="524" y="314" fill="#e2e8f0" font-size="10.5">Rotated PA: head 10 deg to the side</text>
            <text x="540" y="332" fill="#cbd5e1" font-size="9.5">parotid stones, submasseteric infection</text>
            <text x="524" y="362" fill="#fbbf24" font-size="10">PA: 65-80 kVp, 60-80 mA, 1.6 s, Bucky</text>
        </svg>''')


def _svg_r12_tmj():
    def box(x, y, title, lines, color):
        out = f'<rect x="{x}" y="{y}" width="205" height="160" fill="{_PANEL}" stroke="{color}" stroke-width="1.5" rx="8"/><text x="{x + 102}" y="{y + 22}" fill="{color}" font-size="11.5" font-weight="700" text-anchor="middle">{title}</text>'
        for i, t in enumerate(lines):
            out += f'<text x="{x + 12}" y="{y + 48 + i * 20}" fill="#e2e8f0" font-size="10">{t}</text>'
        return out
    return (_SVG_OPEN.format(w=900, h=440) + _title(900, "TMJ AND SKULL BASE PROJECTIONS (DMR p239-244, Table 12.7)")
            + box(24, 50, "TRANSCRANIAL", ["Shows LATERAL aspect", "Lindblom: 1/2 in behind, 2 in up", "Grewcock: 2 in above meatus", "Gill: 1/2 in front, 2 in up", "Ray +20 to +25 caudally", "70 kVp, 07 mA, 1.5 s"], "#60a5fa")
            + box(243, 50, "TRANSPHARYNGEAL", ["Shows MEDIAL aspect", "McQueen Dell / infracranial", "Mouth open, inhale via nose", "Opposite sigmoid notch", "-5 to -10 cranially", "Parma: tube to skin"], "#34d399")
            + box(462, 50, "TRANSORBITAL", ["Shows ANTERIOR aspect", "Zimmer; true en face", "Film 45 deg behind head", "Canthomeatal 10 deg down", "Mouth wide open; ray +20", "Entry: pupil / medial canthus"], "#fbbf24")
            + box(681, 50, "REVERSE TOWNE'S", ["Shows POSTERIOR aspect", "As PA mandible, forehead", "Mouth wide open", "Baseline -30 deg", "High neck, intracapsular #", "70-80 kVp, 1.6 s, Bucky"], "#f472b6")
            + box(24, 230, "SUBMENTOVERTEX", ["Axial skull base", "Vertex touches cassette", "Baseline parallel to film", "Ray about 1 in from chin", "50 kVp, 20-30 mA, 0.4 s"], "#a78bfa")
            + box(243, 230, "JUG HANDLE", ["Zygomatic arches, axial", "SMV position", "Cone as close as possible", "Time one-third of SMV", "kVp less than 50"], "#c4b5fd")
            + f'''<rect x="462" y="230" width="424" height="160" fill="{_PANEL}" stroke="#94a3b8" stroke-width="1.5" rx="8"/>
            <text x="674" y="252" fill="#e2e8f0" font-size="11.5" font-weight="700" text-anchor="middle">CONDYLE SEEN FROM FOUR SIDES</text>
            <ellipse cx="674" cy="320" rx="46" ry="30" fill="#13223e" stroke="#e2e8f0" stroke-width="2"/>
            <text x="674" y="324" fill="#e2e8f0" font-size="10" text-anchor="middle">condyle</text>
            <text x="580" y="324" fill="#60a5fa" font-size="10" text-anchor="middle">lateral</text>
            <text x="770" y="324" fill="#34d399" font-size="10" text-anchor="middle">medial</text>
            <text x="674" y="280" fill="#fbbf24" font-size="10" text-anchor="middle">anterior</text>
            <text x="674" y="370" fill="#f472b6" font-size="10" text-anchor="middle">posterior</text>
            <text x="674" y="386" fill="#94a3b8" font-size="9.5" text-anchor="middle">Tomography shows all aspects; OPG lateral of both</text>
        </svg>''')


def _svg_r12_ceph():
    return (_SVG_OPEN.format(w=880, h=420) + _title(880, "CEPHALOSTAT: LATERAL CEPHALOGRAM SET-UP (DMR p245-249)") + _arrow_def("a12c", "#f472b6") + f'''
            <rect x="24" y="50" width="520" height="350" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <rect x="50" y="190" width="60" height="44" fill="#334155" stroke="#94a3b8" rx="4"/><text x="80" y="252" fill="#e2e8f0" font-size="9.5" text-anchor="middle">source</text>
            <rect x="122" y="196" width="10" height="32" fill="#fbbf24"/><text x="127" y="186" fill="#fde68a" font-size="9" text-anchor="middle">soft tissue filter</text>
            <line x1="110" y1="212" x2="460" y2="212" stroke="#f472b6" stroke-width="2.5" marker-end="url(#a12c)"/>
            <text x="250" y="204" fill="#f9a8d4" font-size="10" text-anchor="middle">central ray through the porion</text>
            <line x1="110" y1="300" x2="390" y2="300" stroke="#34d399"/><text x="250" y="318" fill="#34d399" font-size="10" text-anchor="middle">60 inches to the midsagittal plane</text>
            <circle cx="390" cy="212" r="58" fill="#13223e" stroke="#e2e8f0" stroke-width="1.5"/>
            <text stroke="#13223e" stroke-width="4" paint-order="stroke" x="390" y="180" fill="#cbd5e1" font-size="9.5" text-anchor="middle">head (teeth in occlusion)</text>
            <line x1="330" y1="212" x2="350" y2="212" stroke="#a78bfa" stroke-width="5"/><line x1="430" y1="212" x2="450" y2="212" stroke="#a78bfa" stroke-width="5"/>
            <text x="390" y="290" fill="#c4b5fd" font-size="9.5" text-anchor="middle">ear rods in both meati</text>
            <line x1="390" y1="140" x2="390" y2="154" stroke="#a78bfa" stroke-width="4"/><text x="390" y="134" fill="#c4b5fd" font-size="9.5" text-anchor="middle">nasion positioner</text>
            <rect x="470" y="120" width="10" height="190" fill="#38bdf8"/><text x="475" y="330" fill="#7dd3fc" font-size="10" text-anchor="middle">cassette</text>
            <text x="44" y="370" fill="#cbd5e1" font-size="10">Right side to cassette; midsagittal parallel to film</text>
            <text x="44" y="388" fill="#fbbf24" font-size="10">84 kVp, 13 mAs, 1.6 s (cephalometric machine)</text>
            <rect x="560" y="50" width="296" height="350" fill="{_PANEL}" stroke="#10b981" stroke-width="1.5" rx="8"/>
            <text x="708" y="74" fill="#34d399" font-size="12" font-weight="700" text-anchor="middle">OTHER SKULL VIEWS</text>
            <text x="574" y="102" fill="#e2e8f0" font-size="10.5">True lateral: ray to EAM;</text>
            <text x="588" y="120" fill="#cbd5e1" font-size="10">36-40 in to midcoronal plane</text>
            <text x="574" y="148" fill="#e2e8f0" font-size="10.5">PA ceph: nose only, baseline 10;</text>
            <text x="588" y="166" fill="#cbd5e1" font-size="10">ray at bridge of nose; 84 kVp, 1.5 s</text>
            <text x="574" y="194" fill="#e2e8f0" font-size="10.5">PA skull: forehead and nose;</text>
            <text x="588" y="212" fill="#cbd5e1" font-size="10">ray through occiput</text>
            <text x="574" y="240" fill="#e2e8f0" font-size="10.5">Towne's: AP, back of head;</text>
            <text x="588" y="258" fill="#cbd5e1" font-size="10">30 deg to canthomeatal line</text>
            <line x1="574" y1="276" x2="842" y2="276" stroke="#334155"/>
            <text x="574" y="300" fill="{_ACCENT_TEXT}" font-size="10.5">Skull vault #: PA, lateral, AP,</text>
            <text x="588" y="318" fill="{_ACCENT_TEXT}" font-size="10">tangential views</text>
            <text x="574" y="342" fill="{_ACCENT_TEXT}" font-size="10.5">Intracranial injuries: CT</text>
            <text x="574" y="372" fill="#fbbf24" font-size="10">PA skull: Paget's, myeloma, HPT</text>
        </svg>''')


# ---------------------------------------------------------------- Chapter 13

def _svg_r13_principle():
    return (_SVG_OPEN.format(w=900, h=440) + _title(900, "PANORAMIC PRINCIPLE, FOCAL TROUGH AND ROTATION CENTERS (DMR p252-255)") + _arrow_def("a13p", "#f472b6") + f'''
            <rect x="24" y="50" width="520" height="370" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <path d="M110 350 Q110 112 284 108 Q458 112 458 350 L398 350 Q398 136 284 132 Q170 136 170 350 Z" fill="#3b82f6" fill-opacity="0.28" stroke="#3b82f6" stroke-opacity="0.6"/>
            <path d="M140 350 Q140 124 284 120 Q428 124 428 350" fill="none" stroke="#e2e8f0" stroke-width="3"/>
            <text x="40" y="104" fill="{_ACCENT_TEXT}" font-size="10">focal trough:</text>
            <text x="40" y="118" fill="{_ACCENT_TEXT}" font-size="10">narrow anteriorly</text>
            <text x="40" y="372" fill="{_ACCENT_TEXT}" font-size="10">wide posteriorly</text>
            <text x="470" y="200" fill="#e2e8f0" font-size="9.5">arch</text>
            <circle cx="232" cy="292" r="6" fill="#fbbf24"/><circle cx="336" cy="292" r="6" fill="#fbbf24"/><circle cx="284" cy="206" r="6" fill="#fbbf24"/>
            <text x="336" y="262" fill="#fde68a" font-size="9.5" text-anchor="middle">3 rotation centers</text>
            <rect x="254" y="386" width="60" height="26" fill="#334155" stroke="#94a3b8"/><text x="284" y="403" fill="#e2e8f0" font-size="9" text-anchor="middle">tube (behind)</text>
            <rect x="214" y="58" width="140" height="10" fill="#38bdf8"/><text x="364" y="68" fill="#7dd3fc" font-size="9.5">film (in front),</text><text x="364" y="82" fill="#7dd3fc" font-size="9.5">moves opposite</text>
            <line x1="284" y1="386" x2="284" y2="74" stroke="#f472b6" stroke-width="2" stroke-dasharray="5,4" marker-end="url(#a13p)"/>
            <text x="296" y="374" fill="#f9a8d4" font-size="9.5">slit beam, slightly upward</text>
            <rect x="560" y="50" width="316" height="370" fill="{_PANEL}" stroke="#10b981" stroke-width="1.5" rx="8"/>
            <text x="718" y="74" fill="#34d399" font-size="12" font-weight="700" text-anchor="middle">ROTATION CENTERS</text>
            <text x="574" y="100" fill="#e2e8f0" font-size="10.5">Stationary: split image</text>
            <text x="574" y="122" fill="#e2e8f0" font-size="10.5">Single (Paatero): Rotagraph</text>
            <text x="574" y="144" fill="#e2e8f0" font-size="10.5">Two: Panorex</text>
            <text x="574" y="166" fill="#e2e8f0" font-size="10.5">Three: orthopantomograph</text>
            <text x="574" y="188" fill="#e2e8f0" font-size="10.5">Moving: ellipso-pantomography</text>
            <line x1="574" y1="204" x2="862" y2="204" stroke="#334155"/>
            <text x="718" y="228" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">EXPOSURE AND DOSE</text>
            <text x="574" y="252" fill="#e2e8f0" font-size="10.5">76 kVp, 15 mA, 15 s: 0.103 mR</text>
            <text x="574" y="274" fill="#e2e8f0" font-size="10.5">80 kVp, 15 mA, 15 s: 0.116 mR</text>
            <text x="574" y="296" fill="#e2e8f0" font-size="10.5">14 intraoral films: 0.712 mR</text>
            <text x="574" y="318" fill="#e2e8f0" font-size="10.5">OPG about 0.08 mSv = 1/3 FMX</text>
            <text x="574" y="348" fill="#fbbf24" font-size="10">Time fixed; mA and kV adjustable</text>
            <text x="574" y="370" fill="#cbd5e1" font-size="10">Closer center to teeth = narrower trough</text>
            <text x="574" y="392" fill="#cbd5e1" font-size="10">No thyroid collar; tongue on palate</text>
        </svg>''')


def _svg_r13_errors():
    def opg(x, title, smile_d, color, note1, note2):
        return (f'<rect x="{x}" y="50" width="280" height="300" fill="{_PANEL}" stroke="{color}" stroke-width="1.5" rx="8"/>'
                f'<text x="{x + 140}" y="74" fill="{color}" font-size="11.5" font-weight="700" text-anchor="middle">{title}</text>'
                f'<path d="M{x + 30} 130 Q{x + 140} 100 {x + 250} 130 L{x + 250} 290 Q{x + 140} 330 {x + 30} 290 Z" fill="#13223e" stroke="#94a3b8"/>'
                f'<path d="{smile_d}" fill="none" stroke="#fbbf24" stroke-width="3"/>'
                f'<text x="{x + 140}" y="372" fill="#e2e8f0" font-size="10" text-anchor="middle">{note1}</text>'
                f'<text x="{x + 140}" y="390" fill="#cbd5e1" font-size="9.5" text-anchor="middle">{note2}</text>')
    return (_SVG_OPEN.format(w=900, h=420) + _title(900, "PANORAMIC ERRORS: SMILE LINES AND GHOST IMAGES (DMR p256-263)")
            + opg(24, "CHIN UP", "M54 214 Q164 206 274 214", "#60a5fa", "Reverse (flat) smile line", "Palate over upper roots; condyles lost")
            + opg(310, "CHIN DOWN", "M340 190 Q450 280 560 190", "#f472b6", "Exaggerated smile line", "Hyoid over mandible; condyles cut off")
            + f'''<rect x="596" y="50" width="280" height="300" fill="{_PANEL}" stroke="#a78bfa" stroke-width="1.5" rx="8"/>
            <text x="736" y="74" fill="#c4b5fd" font-size="11.5" font-weight="700" text-anchor="middle">GHOST IMAGE</text>
            <path d="M626 130 Q736 100 846 130 L846 290 Q736 330 626 290 Z" fill="#13223e" stroke="#94a3b8"/>
            <circle cx="660" cy="250" r="12" fill="none" stroke="#e2e8f0" stroke-width="3"/><text x="660" y="280" fill="#e2e8f0" font-size="9" text-anchor="middle">real</text>
            <ellipse cx="800" cy="190" rx="34" ry="16" fill="none" stroke="#e2e8f0" stroke-width="3" stroke-opacity="0.45"/><text x="800" y="222" fill="#cbd5e1" font-size="9" text-anchor="middle">ghost</text>
            <text x="736" y="372" fill="#e2e8f0" font-size="10" text-anchor="middle">Opposite side, larger, higher</text>
            <text x="736" y="390" fill="#cbd5e1" font-size="9.5" text-anchor="middle">Horizontally blurred, reversed</text>
            <text x="450" y="412" fill="#fbbf24" font-size="10" text-anchor="middle">Forward = skinny incisors | Back = fat incisors | Slumped = central pyramid | Tongue down = dark band over upper apices</text>
        </svg>''')


def _svg_r13_landmarks():
    return (_SVG_OPEN.format(w=900, h=440) + _title(900, "NORMAL PANORAMIC LANDMARKS AND AIR SPACES (DMR p264-271)") + f'''
            <rect x="24" y="50" width="852" height="370" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <path data-keep="" d="M120 120 Q450 60 780 120 L780 200 L120 200 Z" fill="#13223e" stroke="#94a3b8"/>
            <path data-keep="" d="M120 210 L780 210 L760 330 Q450 400 140 330 Z" fill="#13223e" stroke="#94a3b8"/>
            <line x1="200" y1="168" x2="700" y2="168" stroke="#e2e8f0" stroke-width="5"/><text x="450" y="160" fill="#e2e8f0" font-size="10" text-anchor="middle">hard palate (radiopaque band)</text>
            <line x1="220" y1="186" x2="680" y2="186" stroke="#0b1329" stroke-width="6"/><text x="450" y="198" fill="#93c5fd" font-size="9.5" text-anchor="middle">palatoglossal air space (horizontal, above apices)</text>
            <ellipse cx="300" cy="140" rx="50" ry="18" fill="#0b1329" stroke="#60a5fa"/><text x="300" y="144" fill="#93c5fd" font-size="9" text-anchor="middle">maxillary sinus</text>
            <ellipse cx="600" cy="140" rx="50" ry="18" fill="#0b1329" stroke="#60a5fa"/>
            <path d="M232 150 Q240 176 252 150" fill="none" stroke="#fbbf24" stroke-width="3"/><text x="214" y="112" fill="#fde68a" font-size="9">zygomatic process "J/U"</text>
            <circle cx="140" cy="214" r="12" fill="#e2e8f0"/><text x="78" y="214" fill="#e2e8f0" font-size="9.5">condyle</text>
            <path d="M190 210 L200 240 L212 210" fill="none" stroke="#e2e8f0" stroke-width="2"/><text x="200" y="256" fill="#cbd5e1" font-size="9" text-anchor="middle">coronoid</text>
            <line x1="170" y1="230" x2="170" y2="330" stroke="#0b1329" stroke-width="14" stroke-opacity="0.9"/><text x="184" y="274" fill="#93c5fd" font-size="9">glossopharyngeal (vertical)</text>
            <path d="M200 290 Q450 320 700 290" fill="none" stroke="#0b1329" stroke-width="8"/><path d="M200 290 Q450 320 700 290" fill="none" stroke="#e2e8f0" stroke-width="1" stroke-dasharray="3,3"/>
            <text x="450" y="290" fill="#cbd5e1" font-size="9.5" text-anchor="middle">mandibular canal</text>
            <circle cx="330" cy="306" r="6" fill="#0b1329" stroke="#e2e8f0"/><text x="330" y="326" fill="#cbd5e1" font-size="9" text-anchor="middle">mental foramen</text>
            <path d="M300 364 Q450 384 600 364" fill="none" stroke="#fbbf24" stroke-width="3"/><text x="450" y="404" fill="#fde68a" font-size="9.5" text-anchor="middle">hyoid (bilateral U) at inferior border</text>
            <text x="36" y="362" fill="#e2e8f0" font-size="9">Radiolucent: sinus, canal,</text>
            <text x="36" y="376" fill="#e2e8f0" font-size="9">foramina, air spaces</text>
            <text x="36" y="394" fill="#e2e8f0" font-size="9">Radiopaque: palate, ridges,</text>
            <text x="36" y="408" fill="#e2e8f0" font-size="9">hyoid, soft palate, tongue</text>
        </svg>''')


# ------------------------------------------------------- Chapters 7 to 10

def _arrow(x1, y1, x2, y2, color="#fbbf24", width=2):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}"/>'
            f'<circle cx="{x2}" cy="{y2}" r="3.5" fill="{color}"/>')


def _box(x, y, w, h, label, color="#60a5fa", size=10, fill="#13223e"):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{color}" stroke-width="1.4" rx="6"/>'
            f'<text x="{x + w / 2}" y="{y + h / 2 + 4}" fill="#e2e8f0" font-size="{size}" text-anchor="middle">{label}</text>')


def _svg_r07_density_contrast():
    return (_SVG_OPEN.format(w=900, h=440) + _title(900, "CHARACTERISTIC (H AND D) CURVE AND SCALE OF CONTRAST (DMR p100-101)") + f'''
            <rect x="24" y="50" width="420" height="360" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <text x="234" y="72" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">FILM DENSITY AGAINST EXPOSURE</text>
            <line x1="80" y1="360" x2="420" y2="360" stroke="#94a3b8" stroke-width="1.6"/><line x1="80" y1="360" x2="80" y2="90" stroke="#94a3b8" stroke-width="1.6"/>
            <text x="250" y="388" fill="#cbd5e1" font-size="10" text-anchor="middle">Exposure</text>
            <text x="40" y="230" fill="#cbd5e1" font-size="10" transform="rotate(-90 40 230)" text-anchor="middle">Film density</text>
            <path d="M85 350 Q130 346 170 322 L330 150 Q365 118 410 112" fill="none" stroke="#e2e8f0" stroke-width="3"/>
            <line x1="170" y1="322" x2="330" y2="150" stroke="#fbbf24" stroke-width="5" stroke-opacity="0.85"/>
            <text x="282" y="262" fill="#fde68a" font-size="10">relatively straight portion</text>
            <text x="282" y="276" fill="#fde68a" font-size="10">greatest diagnostic value</text>
            <text x="282" y="290" fill="#fde68a" font-size="10">0.6 to 3 optical density units</text>
            <line x1="80" y1="338" x2="420" y2="338" stroke="#60a5fa" stroke-dasharray="4,4"/><text x="425" y="332" fill="#93c5fd" font-size="9" text-anchor="end">0.3 light limit</text>
            <line x1="80" y1="118" x2="420" y2="118" stroke="#f472b6" stroke-dasharray="4,4"/><text x="88" y="112" fill="#f9a8d4" font-size="9">2 dark limit</text>
            <text x="90" y="85" fill="#cbd5e1" font-size="9.5">Hurter and Driffield, 1890; D = log10(I0 / It)</text>
            <rect x="468" y="50" width="408" height="360" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <text x="672" y="72" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">STEPWEDGE (PENETROMETER)</text>
            <text x="672" y="100" fill="#fbbf24" font-size="10.5" font-weight="700" text-anchor="middle">40 kVp = SHORT SCALE (high contrast)</text>
            <g stroke="#94a3b8"><rect x="490" y="110" width="52" height="50" fill="#f8fafc"/><rect x="542" y="110" width="52" height="50" fill="#f8fafc"/><rect x="594" y="110" width="52" height="50" fill="#f8fafc"/><rect x="646" y="110" width="52" height="50" fill="#0b1329" data-keep=""/><rect x="698" y="110" width="52" height="50" fill="#0b1329" data-keep=""/><rect x="750" y="110" width="52" height="50" fill="#0b1329" data-keep=""/></g>
            <text x="672" y="178" fill="#cbd5e1" font-size="10" text-anchor="middle">black and white only</text>
            <text x="672" y="226" fill="#fbbf24" font-size="10.5" font-weight="700" text-anchor="middle">100 kVp = LONG SCALE (low contrast)</text>
            <g stroke="#94a3b8"><rect x="490" y="236" width="52" height="50" fill="#f1f5f9"/><rect x="542" y="236" width="52" height="50" fill="#cbd5e1"/><rect x="594" y="236" width="52" height="50" fill="#94a3b8"/><rect x="646" y="236" width="52" height="50" fill="#64748b"/><rect x="698" y="236" width="52" height="50" fill="#334155"/><rect x="750" y="236" width="52" height="50" fill="#1e293b"/></g>
            <text x="672" y="304" fill="#cbd5e1" font-size="10" text-anchor="middle">many shades of gray</text>
            <text x="672" y="340" fill="#e2e8f0" font-size="10" text-anchor="middle">mAs controls density; kVp controls contrast</text>
            <text x="672" y="358" fill="#cbd5e1" font-size="10" text-anchor="middle">Penetrometer = aluminum built up in steps</text>
            <text x="672" y="376" fill="#cbd5e1" font-size="10" text-anchor="middle">kVp above 90 = low subject contrast; 65-70 = high</text>
        </svg>''')


def _svg_r07_geometric():
    return (_SVG_OPEN.format(w=900, h=440) + _title(900, "PENUMBRA, MAGNIFICATION AND DISTORTION (DMR p102-106)") + f'''
            <rect x="24" y="50" width="440" height="360" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <text x="244" y="72" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">GEOMETRIC UNSHARPNESS  Ug = F x d / D</text>
            <rect x="60" y="88" width="60" height="16" fill="#f59e0b" rx="3"/><text x="90" y="82" fill="#fbbf24" font-size="10" text-anchor="middle">focal spot F</text>
            <rect x="215" y="195" width="34" height="34" fill="#64748b" stroke="#e2e8f0"/><text x="232" y="190" fill="#e2e8f0" font-size="10" text-anchor="middle">object</text>
            <line x1="60" y1="104" x2="400" y2="320" stroke="#a78bfa" stroke-width="1.4"/><line x1="120" y1="104" x2="450" y2="320" stroke="#a78bfa" stroke-width="1.4"/>
            <line x1="60" y1="104" x2="450" y2="320" stroke="#f472b6" stroke-width="1" stroke-dasharray="4,3"/><line x1="120" y1="104" x2="400" y2="320" stroke="#f472b6" stroke-width="1" stroke-dasharray="4,3"/>
            <rect x="40" y="320" width="410" height="8" fill="#e2e8f0"/><text x="440" y="346" fill="#e2e8f0" font-size="10" text-anchor="end">film</text>
            <rect x="400" y="320" width="50" height="8" fill="#fbbf24"/><text x="425" y="362" fill="#fde68a" font-size="10" text-anchor="middle">penumbra Ug</text>
            <line x1="40" y1="104" x2="40" y2="212" stroke="#94a3b8"/><text x="34" y="164" fill="#93c5fd" font-size="10" text-anchor="end">D</text>
            <line x1="40" y1="212" x2="40" y2="320" stroke="#94a3b8"/><text x="34" y="270" fill="#93c5fd" font-size="10" text-anchor="end">d</text>
            <text x="244" y="388" fill="#cbd5e1" font-size="10" text-anchor="middle">Small focal spot, small d, large D = sharp (lingual cusps sharper than buccal)</text>
            <rect x="488" y="50" width="388" height="360" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <text x="682" y="72" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">DISTORTION</text>
            <text x="582" y="100" fill="#fbbf24" font-size="10.5" font-weight="700" text-anchor="middle">FORESHORTENING</text>
            <line x1="540" y1="260" x2="640" y2="260" stroke="#e2e8f0" stroke-width="5"/><line x1="580" y1="236" x2="604" y2="140" stroke="#64748b" stroke-width="10"/>
            {_arrow(590, 112, 590, 256, "#f472b6")}
            <text x="582" y="290" fill="#cbd5e1" font-size="9.5" text-anchor="middle">ray perpendicular to film,</text><text x="582" y="303" fill="#cbd5e1" font-size="9.5" text-anchor="middle">object not parallel</text>
            <text x="782" y="100" fill="#fbbf24" font-size="10.5" font-weight="700" text-anchor="middle">ELONGATION</text>
            <line x1="730" y1="270" x2="840" y2="226" stroke="#e2e8f0" stroke-width="5"/><line x1="760" y1="256" x2="784" y2="140" stroke="#64748b" stroke-width="10"/>
            {_arrow(742, 112, 787, 252, "#f472b6")}
            <text x="782" y="290" fill="#cbd5e1" font-size="9.5" text-anchor="middle">ray perpendicular to object,</text><text x="782" y="303" fill="#cbd5e1" font-size="9.5" text-anchor="middle">not to the film</text>
            <text x="682" y="350" fill="#e2e8f0" font-size="10" text-anchor="middle">Vertical angle up = shortening; down = elongation</text>
            <text x="682" y="368" fill="#e2e8f0" font-size="10" text-anchor="middle">Horizontal angle off = overlapping</text>
            <text x="682" y="388" fill="#cbd5e1" font-size="10" text-anchor="middle">Longer PID, smaller OFD = less magnification</text>
        </svg>''')


def _svg_r07_accuracy():
    def film(x, title, color, overlap):
        width = 60 if overlap else 34
        teeth = "".join(f'<rect x="{x + 70 + i * 52}" y="130" width="{width}" height="60" fill="#e2e8f0" fill-opacity="0.9" stroke="#0b1329" rx="8"/>' for i in range(5))
        return (f'<rect x="{x}" y="60" width="400" height="320" fill="{_PANEL}" stroke="{color}" stroke-width="1.5" rx="8"/>'
                f'<text x="{x + 200}" y="84" fill="{color}" font-size="11.5" font-weight="700" text-anchor="middle">{title}</text>'
                f'<rect x="{x + 40}" y="110" width="320" height="130" fill="#13223e" stroke="#94a3b8"/>'
                + teeth +
                f'<path d="M{x + 56} 210 L{x + 344} 210" stroke="#fbbf24" stroke-width="3"/>')
    return (_SVG_OPEN.format(w=900, h=440) + _title(900, "ANATOMICAL ACCURACY: ACCURATE VERSUS INACCURATE FILM (DMR p107)")
            + film(24, "ACCURATE", "#10b981", False)
            + film(476, "INACCURATE", "#f472b6", True)
            + f'''<text x="224" y="270" fill="#cbd5e1" font-size="10" text-anchor="middle">contacts open in at least one projection</text>
            <text x="224" y="288" fill="#cbd5e1" font-size="10" text-anchor="middle">CEJs and cusps superimposed</text>
            <text x="224" y="306" fill="#cbd5e1" font-size="10" text-anchor="middle">buccal crest over lingual crest</text>
            <text x="224" y="324" fill="#cbd5e1" font-size="10" text-anchor="middle">no zygoma over maxillary molar roots</text>
            <text x="224" y="350" fill="#fde68a" font-size="10" text-anchor="middle">paralleling technique = more accuracy</text>
            <text x="676" y="270" fill="#cbd5e1" font-size="10" text-anchor="middle">contacts overlapped (horizontal angle off)</text>
            <text x="676" y="288" fill="#cbd5e1" font-size="10" text-anchor="middle">cusps and CEJs separated</text>
            <text x="676" y="306" fill="#cbd5e1" font-size="10" text-anchor="middle">alveolar crest doubled</text>
            <text x="676" y="324" fill="#cbd5e1" font-size="10" text-anchor="middle">zygoma over molar roots</text>
            <text x="450" y="412" fill="#93c5fd" font-size="10" text-anchor="middle">Coverage: film and beam alignment, film type, projection technique</text>
        </svg>''')


def _svg_r08_projection():
    def panel(x, title, note1, note2, body):
        return (f'<rect x="{x}" y="50" width="208" height="330" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.4" rx="8"/>'
                f'<text x="{x + 104}" y="74" fill="{_ACCENT_TEXT}" font-size="11" font-weight="700" text-anchor="middle">{title}</text>'
                + body +
                f'<text x="{x + 104}" y="332" fill="#e2e8f0" font-size="9.5" text-anchor="middle">{note1}</text>'
                f'<text x="{x + 104}" y="348" fill="#cbd5e1" font-size="9.5" text-anchor="middle">{note2}</text>')
    tooth = lambda x, y, h: f'<rect x="{x}" y="{y}" width="22" height="{h}" fill="#e2e8f0" rx="8"/>'
    return (_SVG_OPEN.format(w=936, h=420) + _title(936, "PROJECTION ERRORS (DMR p109-112)")
            + panel(24, "APICES CUT OFF", "Film too close / flat angle", "Film edge max 1/8 inch beyond crown",
                    f'<rect x="60" y="150" width="130" height="90" fill="#13223e" stroke="#94a3b8"/>{tooth(100, 112, 90)}<text x="125" y="258" fill="#f472b6" font-size="9.5" text-anchor="middle">roots beyond the film</text>')
            + panel(250, "OVERLAPPED CONTACTS", "Horizontal angle not through", "interproximal spaces",
                    f'<rect x="276" y="130" width="156" height="100" fill="#13223e" stroke="#94a3b8"/>{tooth(310, 146, 70)}{tooth(322, 146, 70)}{tooth(354, 146, 70)}{tooth(366, 146, 70)}<text x="354" y="258" fill="#f472b6" font-size="9.5" text-anchor="middle">crowns overlap</text>')
            + panel(476, "FORESHORTENING", "Vertical angle too steep (bisecting)", "or film not parallel (paralleling)",
                    f'<line x1="500" y1="250" x2="660" y2="250" stroke="#e2e8f0" stroke-width="5"/><rect x="570" y="190" width="22" height="60" fill="#e2e8f0" rx="8"/>{_arrow(580, 100, 580, 188, "#f472b6")}<text x="580" y="276" fill="#f472b6" font-size="9.5" text-anchor="middle">short image</text>')
            + panel(702, "ELONGATION", "Vertical angle too flat", "or film not parallel to long axis",
                    f'<line x1="726" y1="250" x2="886" y2="250" stroke="#e2e8f0" stroke-width="5"/><rect x="796" y="150" width="22" height="100" fill="#e2e8f0" rx="8"/>{_arrow(740, 110, 800, 190, "#f472b6")}<text x="806" y="276" fill="#f472b6" font-size="9.5" text-anchor="middle">long image</text>')
            + f'''<text x="468" y="402" fill="#fbbf24" font-size="10" text-anchor="middle">Bite wing: +10 degrees; front edge at midline of mandibular canine (distal canine) or second premolar (third molar)</text>
        </svg>''')


def _svg_r08_exposure():
    return (_SVG_OPEN.format(w=900, h=440) + _title(900, "LIGHT FILM AND DARK FILM: CAUSE TO CORRECTION (DMR p115-117)")
            + _box(340, 52, 220, 30, "FAULTY DENSITY", "#fbbf24", 11)
            + '<line x1="450" y1="82" x2="450" y2="100" stroke="#94a3b8"/><line x1="170" y1="100" x2="730" y2="100" stroke="#94a3b8"/><line x1="170" y1="100" x2="170" y2="116" stroke="#94a3b8"/><line x1="730" y1="100" x2="730" y2="116" stroke="#94a3b8"/>'
            + _box(60, 116, 220, 30, "LOW DENSITY (LIGHT)", "#60a5fa", 11)
            + _box(620, 116, 220, 30, "HIGH DENSITY (DARK)", "#f472b6", 11)
            + _box(24, 170, 292, 40, "Exposure short; distance long; kVp or mA low", "#60a5fa", 9.5)
            + _box(24, 222, 292, 40, "Wrong film side; line voltage drop; wrong screen", "#60a5fa", 9.5)
            + _box(24, 274, 292, 40, "Underdevelopment: short, cold, exhausted, dilute", "#60a5fa", 9.5)
            + _box(24, 326, 292, 40, "Excessive fixation", "#60a5fa", 9.5)
            + _box(584, 170, 292, 40, "Exposure long; kVp or mA high; distance short", "#f472b6", 9.5)
            + _box(584, 222, 292, 40, "Timer inaccurate (check with spinning top)", "#f472b6", 9.5)
            + _box(584, 274, 292, 40, "Overdevelopment: long, hot, overstrength", "#f472b6", 9.5)
            + _box(584, 326, 292, 40, "Light exposure; improper safe light", "#f472b6", 9.5)
            + f'''<text x="450" y="200" fill="#fbbf24" font-size="10.5" text-anchor="middle" font-weight="700">CORRECTIONS</text>
            <text x="450" y="222" fill="#cbd5e1" font-size="9.5" text-anchor="middle">Light: raise kVp about 5; mAs one factor;</text>
            <text x="450" y="236" fill="#cbd5e1" font-size="9.5" text-anchor="middle">developer to 70 F; separate circuit</text>
            <text x="450" y="268" fill="#cbd5e1" font-size="9.5" text-anchor="middle">Dark: reduce time, kVp or mA;</text>
            <text x="450" y="282" fill="#cbd5e1" font-size="9.5" text-anchor="middle">time temperature method; 70 F</text>
            <text x="450" y="320" fill="#93c5fd" font-size="9.5" text-anchor="middle">Safe light: Wratten 6B, 4 feet;</text>
            <text x="450" y="334" fill="#93c5fd" font-size="9.5" text-anchor="middle">fix 1-2 minutes before white light</text>
            <text x="450" y="412" fill="#fde68a" font-size="10" text-anchor="middle">High contrast = low kVp, overdevelopment; low contrast = high kVp, scatter, underdevelopment</text>
        </svg>''')


def _svg_r08_artifacts():
    def cell(x, title, cause, body):
        return (f'<rect x="{x}" y="56" width="168" height="260" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.4" rx="8"/>'
                f'<text x="{x + 84}" y="78" fill="{_ACCENT_TEXT}" font-size="10.5" font-weight="700" text-anchor="middle">{title}</text>'
                f'<rect x="{x + 24}" y="92" width="120" height="110" fill="#cbd5e1" stroke="#94a3b8"/>'
                f'<g transform="translate({x - 24} 0)">' + body + '</g>' +
                f'<text x="{x + 84}" y="226" fill="#e2e8f0" font-size="9" text-anchor="middle">{cause[0]}</text>'
                f'<text x="{x + 84}" y="240" fill="#cbd5e1" font-size="9" text-anchor="middle">{cause[1]}</text>'
                f'<text x="{x + 84}" y="254" fill="#cbd5e1" font-size="9" text-anchor="middle">{cause[2]}</text>')
    return (_SVG_OPEN.format(w=936, h=400) + _title(936, "MANUAL PROCESSING ARTIFACTS (DMR p118-123)")
            + cell(24, "STATIC (NAKED TREE)", ("Electrical discharge;", "low humidity; rapid film", "removal; humidify 50-75%"),
                   '<path d="M84 100 L84 150 M84 120 L64 140 M84 128 L108 146 M84 150 L74 190 M84 150 L102 188" stroke="#0b1329" stroke-width="2.4" fill="none" stroke-linecap="round" transform="translate(12 0)"/>')
            + cell(204, "BLACK CRESCENT", ("Rough handling;", "handle by the edges", "only"),
                   '<path d="M70 120 Q110 100 120 150" stroke="#0b1329" stroke-width="6" fill="none"/>')
            + cell(384, "AIR BELLS", ("Air trapped on film;", "agitate on immersion", "in developer"),
                   '<circle cx="86" cy="130" r="7" fill="#f8fafc" stroke="#64748b"/><circle cx="118" cy="160" r="5" fill="#f8fafc" stroke="#64748b"/><circle cx="104" cy="115" r="4" fill="#f8fafc" stroke="#64748b"/>')
            + cell(564, "RETICULATION", ("Sudden temperature", "change or weak fixer;", "orange peel crazing"),
                   '<path d="M70 110 L96 124 L88 150 L116 160 L100 186 M96 124 L124 120 M116 160 L138 150" stroke="#0b1329" stroke-width="1.5" fill="none"/>')
            + cell(744, "DARK FLOW MARKS", ("Alkali bromide drains;", "weak or hot developer;", "vertical agitation"),
                   '<path d="M80 100 L80 190 M100 100 L100 190 M120 100 L120 190" stroke="#0b1329" stroke-width="5" stroke-opacity="0.7" fill="none"/>')
            + f'''<text x="468" y="344" fill="#fbbf24" font-size="10" text-anchor="middle">Fixing time = twice developing; rinse 15-20 seconds; final wash at least 15-20 minutes</text>
            <text x="468" y="364" fill="#cbd5e1" font-size="10" text-anchor="middle">Fluoride on fingers: soap and water or vinegar; vertical white line on OPG = exposure switch released</text>
        </svg>''')


def _svg_r08_automatic():
    stages = [("FEED", 40), ("DEVELOPER", 170), ("CROSSOVER", 310), ("FIXER", 440), ("WASH", 570), ("DRYER", 700)]
    parts = [_SVG_OPEN.format(w=900, h=420), _title(900, "AUTOMATIC PROCESSOR: IN-LINE ROLLER TRANSPORT AND FAULT ZONES (DMR p124-126)")]
    for name, x in stages:
        w = 100 if name != "CROSSOVER" else 90
        parts.append(_box(x, 100, w, 90, name, "#60a5fa", 10))
        parts.append(f'<circle cx="{x + 25}" cy="176" r="8" fill="none" stroke="#94a3b8"/><circle cx="{x + w - 25}" cy="176" r="8" fill="none" stroke="#94a3b8"/>')
    parts.append('<line x1="20" y1="176" x2="840" y2="176" stroke="#fbbf24" stroke-dasharray="5,4" stroke-width="2"/><text x="440" y="90" fill="#fbbf24" font-size="10.5" text-anchor="middle">film path (rollers driven by a constant speed motor)</text>')
    notes = [(220, "Fixer splashed in = light or fogged films", "#f472b6"), (440, "Weak or depleted fixer = films not dry, smudges", "#f472b6"),
             (620, "Dirty rollers = scratches, pressure marks, dark spots", "#f472b6"), (750, "Hot dryer = drying pattern; cold = wet", "#f472b6")]
    for i, (x, t, c) in enumerate(notes):
        y = 230 + i * 28
        parts.append(f'<line x1="{x}" y1="190" x2="{x}" y2="{y - 10}" stroke="{c}" stroke-dasharray="3,3"/><text x="{x}" y="{y}" fill="#e2e8f0" font-size="9.5" text-anchor="middle">{t}</text>')
    parts.append('<text x="450" y="382" fill="#93c5fd" font-size="10" text-anchor="middle">Dark films: developer too hot (water 75-78 F), cover light leak, too much replenisher | Water flow 1/2 to 1 gallon per minute</text>')
    parts.append('<text x="450" y="402" fill="#cbd5e1" font-size="10" text-anchor="middle">Safe light 7 1/2 watt frosted bulb, 4 feet | Hand develop films of the same box to find batch defects</text>')
    parts.append('</svg>')
    return "".join(parts)


def _svg_r09_film():
    layers = [("SUPER COAT (protective gelatin)", "#94a3b8", 40), ("EMULSION: silver halide in gelatin", "#a78bfa", 56), ("SUBSTRATUM (adhesive)", "#60a5fa", 22),
              ("BASE: polyethylene terephthalate 0.2 mm, blue tint", "#38bdf8", 70), ("SUBSTRATUM (adhesive)", "#60a5fa", 22),
              ("EMULSION: silver halide in gelatin", "#a78bfa", 56), ("SUPER COAT (protective gelatin)", "#94a3b8", 40)]
    parts = [_SVG_OPEN.format(w=900, h=460), _title(900, "COMPOSITION OF A DOUBLE COATED DENTAL FILM (DMR p127-128)")]
    y = 56
    for label, col, h in layers:
        parts.append(f'<rect x="60" y="{y}" width="420" height="{h}" fill="#13223e" stroke="{col}" stroke-width="1.6"/><text x="270" y="{y + h / 2 + 4}" fill="#e2e8f0" font-size="10.5" text-anchor="middle">{label}</text>')
        y += h + 4
    parts.append(f'<rect x="520" y="56" width="356" height="330" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>')
    lines = ["Silver bromide 80-99 percent", "Silver iodide 1-10 percent (adds sensitivity)", "Sulphur contamination adds sensitivity", "Gelatin from cattle bone keeps grains dispersed",
             "Speed: A, B, C slow; D, E, F fast; G = 800", "Only D and E used intraorally", "Larger crystal = faster = less contrast", "Safe film = acetate polyester base"]
    for i, t in enumerate(lines):
        parts.append(f'<text x="540" y="{86 + i * 28}" fill="#cbd5e1" font-size="10.5">{t}</text>')
    parts.append('<text x="450" y="440" fill="#fbbf24" font-size="10.5" text-anchor="middle">Single coated = sharper but more exposure (industrial); double coated = less exposure (most dental films)</text>')
    parts.append('</svg>')
    return "".join(parts)


def _svg_r09_packet():
    return (_SVG_OPEN.format(w=900, h=440) + _title(900, "FILM PACKET AND RINN XCP FILM HOLDER (DMR p129-133)") + f'''
            <rect x="24" y="50" width="420" height="360" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <text x="234" y="72" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">EXPLODED FILM PACKET</text>
            <rect x="60" y="90" width="150" height="100" fill="#f8fafc" stroke="#94a3b8" rx="8"/><circle cx="80" cy="106" r="4" fill="#64748b"/>
            <text x="135" y="144" fill="#0b1329" font-size="9.5" text-anchor="middle">outer wrapper, tube side</text><text x="135" y="158" fill="#0b1329" font-size="9" text-anchor="middle">raised dot to incisal edge</text>
            <rect x="240" y="90" width="150" height="100" fill="#64748b" stroke="#94a3b8"/><path d="M250 100 L380 180 M250 180 L380 100" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3,3"/>
            <text stroke="#64748b" stroke-width="4" paint-order="stroke" x="315" y="144" fill="#f1f5f9" font-size="9.5" text-anchor="middle">lead foil (diamond pattern)</text>
            <rect x="60" y="214" width="150" height="100" fill="#0f172a" stroke="#94a3b8" data-keep=""/><text x="135" y="268" fill="#e2e8f0" font-size="9.5" text-anchor="middle">black paper wrap</text>
            <rect x="240" y="214" width="150" height="100" fill="#1d4ed8" stroke="#94a3b8" rx="8"/><circle cx="258" cy="230" r="4" fill="#e2e8f0"/><text x="315" y="268" fill="#e2e8f0" font-size="9.5" text-anchor="middle">film, embossed dot</text>
            <text x="234" y="346" fill="#cbd5e1" font-size="10" text-anchor="middle">Lead foil: stops rays to the tongue, back scatter, rigidity</text>
            <text x="234" y="364" fill="#f472b6" font-size="10" text-anchor="middle">Reversed packet = tyre track or herring bone</text>
            <text x="234" y="384" fill="#cbd5e1" font-size="10" text-anchor="middle">No 0 22x35; No 1 24x40; No 2 31x41; occlusal 57x76 mm</text>
            <rect x="468" y="50" width="408" height="360" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <text x="672" y="72" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">RINN XCP (PARALLELING)</text>
            <rect x="520" y="230" width="90" height="26" fill="#475569" stroke="#e2e8f0" rx="4"/><text x="565" y="248" fill="#e2e8f0" font-size="9.5" text-anchor="middle">bite block</text>
            <rect x="500" y="150" width="14" height="100" fill="#1d4ed8" stroke="#e2e8f0"/><text x="506" y="140" fill="#93c5fd" font-size="9.5" text-anchor="middle">film</text>
            <line x1="610" y1="243" x2="810" y2="243" stroke="#94a3b8" stroke-width="6"/><text x="710" y="268" fill="#cbd5e1" font-size="9.5" text-anchor="middle">indicator rod (stainless steel)</text>
            <rect x="760" y="210" width="40" height="66" fill="none" stroke="#fbbf24" stroke-width="2.5"/><text x="780" y="300" fill="#fde68a" font-size="9.5" text-anchor="middle">locator ring (rectangular)</text>
            <rect x="820" y="200" width="40" height="86" fill="#13223e" stroke="#a78bfa"/><text x="866" y="246" fill="#c4b5fd" font-size="9.5">cone</text>
            {_arrow(842, 160, 842, 198, "#f472b6")}
            <text x="672" y="340" fill="#e2e8f0" font-size="10" text-anchor="middle">Designed by Updegrave, Temple University</text>
            <text x="672" y="358" fill="#cbd5e1" font-size="10" text-anchor="middle">Locator ring prevents cone cutting; reduces exposure</text>
            <text x="672" y="376" fill="#cbd5e1" font-size="10" text-anchor="middle">Plastic XCP: steam autoclave only</text>
        </svg>''')


def _svg_r09_cassette():
    return (_SVG_OPEN.format(w=900, h=440) + _title(900, "CASSETTE AND INTENSIFYING SCREEN (DMR p135-137)") + f'''
            <rect x="24" y="50" width="420" height="360" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <text x="234" y="72" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">LOADED RIGID CASSETTE</text>
            <rect x="70" y="100" width="320" height="30" fill="#13223e" stroke="#94a3b8"/><text x="230" y="120" fill="#e2e8f0" font-size="10" text-anchor="middle">front cover (plastic or low density metal) faces the tube</text>
            <rect x="70" y="138" width="320" height="22" fill="#14532d" stroke="#10b981"/><text x="230" y="153" fill="#bbf7d0" font-size="10" text-anchor="middle">intensifying screen</text>
            <rect x="70" y="164" width="320" height="10" fill="#e2e8f0"/><text x="230" y="190" fill="#e2e8f0" font-size="10" text-anchor="middle">film (between the two screens)</text>
            <rect x="70" y="198" width="320" height="22" fill="#14532d" stroke="#10b981"/><text x="230" y="213" fill="#bbf7d0" font-size="10" text-anchor="middle">intensifying screen</text>
            <rect x="70" y="224" width="320" height="34" fill="#475569" stroke="#e2e8f0"/><text x="230" y="245" fill="#f1f5f9" font-size="10" text-anchor="middle">back plate: heavy metal lined with lead</text>
            {_arrow(230, 82, 230, 98, "#f472b6")}
            <text x="230" y="290" fill="#cbd5e1" font-size="10" text-anchor="middle">Light tight; screen and film in perfect contact</text>
            <text x="230" y="308" fill="#cbd5e1" font-size="10" text-anchor="middle">Loaded in the dark room; metal L or R on front cover</text>
            <text x="230" y="334" fill="#fde68a" font-size="10" text-anchor="middle">Screen film system 10 to 60 times more sensitive</text>
            <rect x="468" y="50" width="408" height="360" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <text x="672" y="72" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">SCREEN LAYERS</text>
            <rect x="520" y="96" width="300" height="26" fill="#13223e" stroke="#94a3b8"/><text x="670" y="113" fill="#e2e8f0" font-size="10" text-anchor="middle">coat (protects the phosphor layer)</text>
            <rect x="520" y="126" width="300" height="44" fill="#14532d" stroke="#10b981"/><text x="670" y="152" fill="#bbf7d0" font-size="10" text-anchor="middle">phosphor layer (X-ray photon to many light photons)</text>
            <rect x="520" y="174" width="300" height="26" fill="#f8fafc" stroke="#94a3b8"/><text x="670" y="191" fill="#0b1329" font-size="10" text-anchor="middle">reflecting layer: MgO or TiO2</text>
            <rect x="520" y="204" width="300" height="36" fill="#13223e" stroke="#94a3b8"/><text x="670" y="226" fill="#e2e8f0" font-size="10" text-anchor="middle">base 0.25 mm (cardboard or polyester)</text>
            <text x="672" y="276" fill="#e2e8f0" font-size="10" text-anchor="middle">Calcium tungstate = blue; rare earth = green (4 x more efficient)</text>
            <text x="672" y="294" fill="#cbd5e1" font-size="10" text-anchor="middle">Unsharpness 0.15 mm (high definition) to 0.45 mm (high speed)</text>
            <text x="672" y="312" fill="#cbd5e1" font-size="10" text-anchor="middle">Mottle: screen mottle and quantum mottle</text>
            <text x="672" y="334" fill="#fbbf24" font-size="10" text-anchor="middle">Lead screens: 250 kV or cobalt 60 only; 0.1 and 0.15 mm</text>
            <text x="672" y="356" fill="#cbd5e1" font-size="10" text-anchor="middle">Store film 50-70 F, humidity 30-50 percent</text>
        </svg>''')


def _svg_r09_grid():
    strips = "".join(f'<rect x="{90 + i * 38}" y="150" width="8" height="90" fill="#475569" stroke="#e2e8f0"/>' for i in range(9))
    return (_SVG_OPEN.format(w=900, h=440) + _title(900, "GRID, FILTER AND COLLIMATOR (DMR p138-144)") + f'''
            <rect x="24" y="50" width="420" height="360" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <text x="234" y="72" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">GRID BETWEEN PATIENT AND FILM</text>
            <rect x="70" y="90" width="340" height="36" fill="#13223e" stroke="#94a3b8"/><text x="240" y="113" fill="#e2e8f0" font-size="10" text-anchor="middle">patient (scatter produced)</text>
            {strips}
            <rect x="80" y="150" width="330" height="90" fill="none" stroke="#94a3b8"/>
            <rect x="70" y="250" width="340" height="10" fill="#e2e8f0"/><text x="240" y="276" fill="#e2e8f0" font-size="10" text-anchor="middle">film</text>
            {_arrow(145, 128, 145, 250, "#60a5fa")}{_arrow(260, 128, 260, 250, "#60a5fa")}
            <line x1="330" y1="128" x2="370" y2="188" stroke="#f472b6" stroke-width="2"/><text x="350" y="210" fill="#f9a8d4" font-size="9.5" text-anchor="middle">scatter absorbed</text>
            <text x="234" y="302" fill="#cbd5e1" font-size="10" text-anchor="middle">strip width d, interspace D, height h; grid ratio 8 to 10</text>
            <text x="234" y="320" fill="#cbd5e1" font-size="10" text-anchor="middle">Removes 80-90 percent scatter; K 1.5 to 3.5; exposure doubles</text>
            <text x="234" y="340" fill="#fde68a" font-size="10" text-anchor="middle">Potter Bucky moves at 90 degrees to the strips</text>
            <text x="234" y="360" fill="#cbd5e1" font-size="10" text-anchor="middle">Types: linear, focused, pseudo-focused, crossed</text>
            <rect x="468" y="50" width="408" height="360" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <text x="672" y="72" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">FILTRATION AND COLLIMATION</text>
            <rect x="500" y="96" width="140" height="44" fill="#13223e" stroke="#a78bfa"/><text x="570" y="122" fill="#c4b5fd" font-size="10" text-anchor="middle">tube head</text>
            <rect x="640" y="102" width="12" height="32" fill="#cbd5e1"/><text x="646" y="94" fill="#e2e8f0" font-size="9" text-anchor="middle">Al</text>
            <rect x="660" y="96" width="54" height="44" fill="#475569" stroke="#e2e8f0"/><rect x="678" y="104" width="18" height="28" fill="#0b1329"/><text x="687" y="152" fill="#cbd5e1" font-size="9" text-anchor="middle">collimator</text>
            {_arrow(687, 150, 687, 196, "#fbbf24")}
            <text x="672" y="226" fill="#e2e8f0" font-size="10" text-anchor="middle">Total = inherent (glass, oil, window) + added</text>
            <text x="672" y="244" fill="#cbd5e1" font-size="10" text-anchor="middle">1.5 mm Al to 70 kVp; 2.5 mm Al above; minimum 0.25 mm</text>
            <text x="672" y="262" fill="#cbd5e1" font-size="10" text-anchor="middle">Al 30-120 kV; Cu 100-250; Sn 200-600; Pb 600 kV-2 mV</text>
            <text x="672" y="280" fill="#cbd5e1" font-size="10" text-anchor="middle">Useful energies 35 to 55 keV; hardens the beam</text>
            <text x="672" y="306" fill="#fde68a" font-size="10" text-anchor="middle">Collimators: diaphragm, tubular, rectangular, slit (OPG)</text>
            <text x="672" y="324" fill="#cbd5e1" font-size="10" text-anchor="middle">Longer tube = smaller penumbra</text>
            <text x="672" y="350" fill="#cbd5e1" font-size="10" text-anchor="middle">Illuminator: uniform, dimmer, flicker free</text>
        </svg>''')


def _svg_r10_latent():
    def grain(x, title, fill, note, dot):
        return (f'<rect x="{x}" y="60" width="200" height="270" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.4" rx="8"/>'
                f'<text x="{x + 100}" y="84" fill="{_ACCENT_TEXT}" font-size="11" font-weight="700" text-anchor="middle">{title}</text>'
                f'<polygon points="{x + 100},110 {x + 160},150 {x + 140},215 {x + 60},215 {x + 40},150" fill="{fill}" stroke="#e2e8f0" stroke-width="1.6"/>'
                f'<g transform="translate({x - 24} 0)">{dot}</g><text x="{x + 100}" y="250" fill="#e2e8f0" font-size="9.5" text-anchor="middle">{note[0]}</text>'
                f'<text x="{x + 100}" y="266" fill="#cbd5e1" font-size="9.5" text-anchor="middle">{note[1]}</text>'
                f'<text x="{x + 100}" y="282" fill="#cbd5e1" font-size="9.5" text-anchor="middle">{note[2]}</text>')
    return (_SVG_OPEN.format(w=900, h=420) + _title(900, "LATENT IMAGE, DEVELOPMENT AND FIXATION OF A SILVER HALIDE GRAIN (DMR p145-146)")
            + grain(24, "1. EXPOSED GRAIN", "#334155", ("X-ray photon frees an electron;", "image site traps it (negative);", "interstitial Ag+ neutralizes: Ag atom"),
                    '<circle cx="124" cy="196" r="6" fill="#fbbf24"/><text x="177" y="200" fill="#fde68a" font-size="9">image site</text>')
            + grain(246, "2. DEVELOPER", "#0b1329", ("Reduces exposed halide to", "black metallic silver; unexposed", "unaffected (fog if too long)"),
                    '<circle cx="124" cy="170" r="4" fill="#e2e8f0"/><circle cx="144" cy="190" r="4" fill="#e2e8f0"/><circle cx="110" cy="195" r="4" fill="#e2e8f0"/>')
            + grain(468, "3. FIXER", "#0b1329", ("Removes unexposed silver halide", "(clear areas); black silver stays;", "hardens and shrinks the emulsion"),
                    '<circle cx="124" cy="170" r="4" fill="#e2e8f0"/><circle cx="144" cy="190" r="4" fill="#e2e8f0"/>')
            + grain(690, "4. WASH AND DRY", "#13223e", ("Remove thiosulphate or brown", "silver sulphide stains; rinse 30 s,", "wash not over 30 min, dry"),
                    '<circle cx="124" cy="180" r="4" fill="#e2e8f0"/>')
            + f'''<text x="450" y="356" fill="#fbbf24" font-size="10.5" text-anchor="middle">Developer: hydroquinone (contrast) + metol (detail) + sulphite + carbonate + bromide + glutaraldehyde</text>
            <text x="450" y="376" fill="#cbd5e1" font-size="10.5" text-anchor="middle">Fixer: thiosulphate + sulphite + acetic acid (pH 4 to 4.5) + alum hardener; fix twice the developing time</text>
            <text x="450" y="398" fill="#93c5fd" font-size="10" text-anchor="middle">Radiolucent = much silver = black; radiopaque = no silver deposit = white</text>
        </svg>''')


def _svg_r10_darkroom():
    return (_SVG_OPEN.format(w=900, h=440) + _title(900, "DARKROOM PLAN AND SAFE LIGHT (DMR p149-152)") + f'''
            <rect x="24" y="50" width="600" height="360" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <rect x="40" y="70" width="170" height="150" fill="#13223e" stroke="#60a5fa" stroke-dasharray="5,3"/><text x="125" y="92" fill="#93c5fd" font-size="10.5" font-weight="700" text-anchor="middle">DIMMEST ZONE</text><text x="125" y="108" fill="#cbd5e1" font-size="9.5" text-anchor="middle">load cassettes; open films</text>
            <rect x="228" y="70" width="180" height="150" fill="#1e293b" stroke="#fbbf24" stroke-dasharray="5,3"/><text x="318" y="92" fill="#fde68a" font-size="10.5" font-weight="700" text-anchor="middle">MEDIUM ZONE</text>
            <rect x="244" y="116" width="70" height="80" fill="#475569" stroke="#e2e8f0"/><text x="279" y="146" fill="#f1f5f9" font-size="9" text-anchor="middle">developer</text><text x="279" y="160" fill="#f1f5f9" font-size="9" text-anchor="middle">(left)</text>
            <rect x="322" y="116" width="70" height="80" fill="#475569" stroke="#e2e8f0"/><text x="357" y="146" fill="#f1f5f9" font-size="9" text-anchor="middle">fixer</text><text x="357" y="160" fill="#f1f5f9" font-size="9" text-anchor="middle">(right)</text>
            <rect x="426" y="70" width="180" height="150" fill="#334155" stroke="#f472b6" stroke-dasharray="5,3"/><text x="516" y="92" fill="#f9a8d4" font-size="10.5" font-weight="700" text-anchor="middle">BRIGHT ZONE</text><text x="516" y="108" fill="#cbd5e1" font-size="9.5" text-anchor="middle">wash; dry rack and drip pan</text>
            <circle cx="140" cy="262" r="10" fill="#dc2626"/><text x="170" y="266" fill="#fecaca" font-size="10">safe light: orange-red, 7 1/2-15 W, 4 feet above work area</text>
            <text x="324" y="300" fill="#cbd5e1" font-size="10" text-anchor="middle">Counter for unwrapping films: clean and dry, 3 feet from the tank</text>
            <text x="324" y="320" fill="#cbd5e1" font-size="10" text-anchor="middle">3 x 3 feet (single dentist) to 16-20 square feet; 70 F; humidity 50-70 percent</text>
            <text x="324" y="340" fill="#cbd5e1" font-size="10" text-anchor="middle">No fluorescent lights (after glow); light tight door; hot and cold water, utility sink</text>
            <text x="324" y="364" fill="#fbbf24" font-size="10" text-anchor="middle">Master tank 8 x 10 inch; insert tanks one gallon; stainless steel type 316, no solder</text>
            <rect x="648" y="50" width="228" height="360" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <text x="762" y="72" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">COIN TEST</text>
            <rect x="680" y="96" width="164" height="90" fill="#0f172a" stroke="#94a3b8"/><circle cx="762" cy="141" r="22" fill="#e2e8f0"/>
            <text x="762" y="212" fill="#cbd5e1" font-size="9.5" text-anchor="middle">coin on unwrapped film, safe light on,</text><text x="762" y="226" fill="#cbd5e1" font-size="9.5" text-anchor="middle">about 5 minutes; develop</text>
            <text x="762" y="252" fill="#f9a8d4" font-size="9.5" text-anchor="middle">coin image seen = unsafe light</text>
            <text x="762" y="280" fill="#93c5fd" font-size="9.5" text-anchor="middle">Filters: Moralite (not screen films),</text><text x="762" y="294" fill="#93c5fd" font-size="9.5" text-anchor="middle">Wratten 6B, Red GBX-2</text>
            <text x="762" y="322" fill="#cbd5e1" font-size="9.5" text-anchor="middle">Handling time under safe light</text><text x="762" y="336" fill="#cbd5e1" font-size="9.5" text-anchor="middle">about 5 minutes</text>
        </svg>''')


def _svg_r10_manual():
    temps = [(65, 6.0), (68, 5.0), (70, 4.5), (72, 4.0), (75, 3.0), (80, 2.5)]
    parts = [_SVG_OPEN.format(w=900, h=440), _title(900, "TIME TEMPERATURE METHOD: TABLE 10.1 AND STEPS (DMR p153-155)")]
    parts.append(f'<rect x="24" y="50" width="440" height="360" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>')
    parts.append('<line x1="80" y1="350" x2="440" y2="350" stroke="#94a3b8"/><line x1="80" y1="350" x2="80" y2="90" stroke="#94a3b8"/>')
    parts.append('<text x="260" y="384" fill="#cbd5e1" font-size="10" text-anchor="middle">Developer temperature (degrees F)</text><text x="44" y="220" fill="#cbd5e1" font-size="10" transform="rotate(-90 44 220)" text-anchor="middle">Developing time (minutes)</text>')
    pts = []
    for t, m in temps:
        x = 80 + (t - 62) * 20
        y = 350 - m * 36
        pts.append((x, y))
        parts.append(f'<circle cx="{x}" cy="{y}" r="5" fill="#fbbf24"/><text x="{x}" y="{y - 10}" fill="#fde68a" font-size="9.5" text-anchor="middle">{m}</text><text x="{x}" y="366" fill="#94a3b8" font-size="9" text-anchor="middle">{t}</text>')
    parts.append('<polyline points="' + " ".join(f"{x},{y}" for x, y in pts) + '" fill="none" stroke="#60a5fa" stroke-width="2"/>')
    parts.append('<text x="260" y="76" fill="#93c5fd" font-size="10.5" text-anchor="middle">Optimum 68 to 70 F; fixer about twice the developer time</text>')
    parts.append(f'<rect x="488" y="50" width="388" height="360" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>')
    steps = ["1 Replenish and stir (separate paddles)", "2 Check temperature 68-70 F; set timer", "3 Mount on hangers; label; safe light on",
             "4 Develop: immerse, agitate, then leave", "5 Rinse 20-30 s in circulating water", "6 Fix about double time; agitate 5 of 30 s",
             "7 Wash at least 10 minutes", "8 Dry; heated cabinet not above 120 F", "9 Envelope, view box, labelled mount"]
    for i, s in enumerate(steps):
        parts.append(f'<text x="508" y="{82 + i * 28}" fill="#e2e8f0" font-size="10.5">{s}</text>')
    parts.append('<text x="682" y="350" fill="#fbbf24" font-size="10" text-anchor="middle">Reference film: double packet after fresh solutions</text>')
    parts.append('<text x="682" y="368" fill="#cbd5e1" font-size="10" text-anchor="middle">Change fixer when developer is changed</text>')
    parts.append('<text x="682" y="388" fill="#cbd5e1" font-size="10" text-anchor="middle">Tank cleaning: 1.5 oz HCl in 128 oz water</text>')
    parts.append('</svg>')
    return "".join(parts)


def _svg_r10_other():
    return (_SVG_OPEN.format(w=900, h=440) + _title(900, "AUTOMATIC PROCESSING, CR AND DR WORKFLOWS (DMR p155-160)")
            + _box(40, 60, 100, 44, "feed", "#60a5fa", 10) + _box(160, 60, 110, 44, "developer", "#60a5fa", 10) + _box(290, 60, 100, 44, "crossover", "#60a5fa", 10)
            + _box(410, 60, 100, 44, "fixer", "#60a5fa", 10) + _box(530, 60, 100, 44, "wash", "#60a5fa", 10) + _box(650, 60, 100, 44, "dryer", "#60a5fa", 10)
            + '<line x1="30" y1="114" x2="770" y2="114" stroke="#fbbf24" stroke-dasharray="5,4"/>'
            + '<text x="450" y="130" fill="#e2e8f0" font-size="10.5" text-anchor="middle">Automatic: 4-7 minutes, uniform, dry film, more grain; developer 81-83 F; replenish 8 oz per gallon per day</text>'
            + f'''<rect x="24" y="156" width="420" height="250" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <text x="234" y="178" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">CR (COMPUTED RADIOGRAPHY)</text>
            {_box(44, 200, 110, 40, "IP cassette exposed", "#a78bfa", 9.5)}{_box(184, 200, 100, 40, "reader unit", "#a78bfa", 9.5)}{_box(314, 200, 110, 40, "workstation", "#a78bfa", 9.5)}
            <text x="234" y="272" fill="#cbd5e1" font-size="10" text-anchor="middle">Image read off; cassette cleared; image enhanced,</text>
            <text x="234" y="288" fill="#cbd5e1" font-size="10" text-anchor="middle">restored, analyzed, compressed or synthesized</text>
            <text x="234" y="312" fill="#fde68a" font-size="10" text-anchor="middle">Output: printer, dry laser imager, CD, LAN/WAN, e-mail</text>
            <rect x="468" y="156" width="408" height="250" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>
            <text x="672" y="178" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">DR (DIGITAL RADIOGRAPHY) AND OTHER METHODS</text>
            {_box(488, 200, 120, 40, "sensor", "#10b981", 9.5)}{_box(660, 200, 130, 40, "workstation", "#10b981", 9.5)}
            <line x1="608" y1="220" x2="660" y2="220" stroke="#10b981" stroke-dasharray="4,3"/><text x="634" y="214" fill="#bbf7d0" font-size="8.5" text-anchor="middle">cable or wireless</text>
            <text x="672" y="272" fill="#cbd5e1" font-size="10" text-anchor="middle">Monobath: alkaline combined solution; rub the packet</text>
            <text x="672" y="290" fill="#cbd5e1" font-size="10" text-anchor="middle">Day light: glove compartments; yellow dye film</text>
            <text x="672" y="308" fill="#cbd5e1" font-size="10" text-anchor="middle">Self developing: developer tab, fixer tab at 30 s, rinse 10 min</text>
            <text x="672" y="334" fill="#f9a8d4" font-size="10" text-anchor="middle">Self developing: no lead foil; poor quality; ready in about 1 minute</text>
        </svg>''')


_REGISTRY = {
    "rad_r07_density_contrast": _svg_r07_density_contrast,
    "rad_r07_geometric_characteristics": _svg_r07_geometric,
    "rad_r07_anatomical_accuracy_coverage": _svg_r07_accuracy,
    "rad_r08_projection_errors": _svg_r08_projection,
    "rad_r08_exposure_errors": _svg_r08_exposure,
    "rad_r08_processing_errors_manual": _svg_r08_artifacts,
    "rad_r08_automatic_processing_errors": _svg_r08_automatic,
    "rad_r09_film_classification_composition": _svg_r09_film,
    "rad_r09_intraoral_packet_holders": _svg_r09_packet,
    "rad_r09_extraoral_cassettes_screens": _svg_r09_cassette,
    "rad_r09_grids_filtration_collimation": _svg_r09_grid,
    "rad_r10_latent_image_chemistry": _svg_r10_latent,
    "rad_r10_darkroom_equipment": _svg_r10_darkroom,
    "rad_r10_manual_processing_methods": _svg_r10_manual,
    "rad_r10_automatic_other_processing": _svg_r10_other,
    "rad_r13_panoramic_principles": _svg_r13_principle,
    "rad_r13_panoramic_errors": _svg_r13_errors,
    "rad_r13_panoramic_landmarks": _svg_r13_landmarks,
    "rad_r12_extraoral_principles": _svg_r12_baselines,
    "rad_r12_sinus_projections": _svg_r12_sinus,
    "rad_r12_mandible_projections": _svg_r12_lateral_oblique,
    "rad_r12_skull_base_tmj_projections": _svg_r12_tmj,
    "rad_r12_skull_cephalometric_projections": _svg_r12_ceph,
    "rad_r11_paralleling_technique": _svg_r11_paralleling,
    "rad_r11_bisecting_angle_technique": _svg_r11_bisecting,
    "rad_r11_periapical_modifications": _svg_r11_modifications,
    "rad_r11_bitewing_radiography": _svg_r11_bitewing,
    "rad_r11_occlusal_radiography": _svg_r11_occlusal,
    "rad_r11_localization_techniques": _svg_r11_slob,
    "rad_r06_alara_dosimetry_units_limits": _svg_r06_units,
    "rad_r06_operator_patient_protection": _svg_r06_position_distance,
    "rad_r06_environment_room_layout": _svg_r06_room,
    "rad_r06_monitoring_dosimeters": _svg_r06_tld_film_badge,
    "rad_r05_mechanisms_direct_indirect": _svg_r05_direct_indirect,
    "rad_r05_somatic_genetic_radiosensitivity": _svg_r05_casarett,
    "rad_r05_tissue_effects_ars_embryo": _svg_r05_oral_sequelae,
    "rad_r05_radiotherapy": _svg_r05_fractionation,
    "rad_r04_machine_tubehead_filtration": _svg_r04_tubehead,
    "rad_r04_xray_tube_cathode_anode": _svg_r04_line_focus,
    "rad_r04_circuits_transformers_production": _svg_r04_circuit,
    "rad_r03_physical_properties_spectra": _svg_r03_spectra,
    "rad_r03_interactions_with_matter": _svg_r03_interactions,
    "rad_r03_luminescence_chemical_biological_uses": _svg_r03_bands,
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
    "rad_r07_density_contrast": {
        "title": "Brightness and Contrast Knobs on a Screen",
        "analogy": "Density is the brightness knob and contrast is the contrast knob on a screen: mAs and time make the whole picture darker or lighter, while kVp decides whether you see only stark black and white (short scale) or many soft greys (long scale)."
    },
    "rad_r07_geometric_characteristics": {
        "title": "A Shadow Cast by a Lamp Instead of a Pinpoint",
        "analogy": "A large bulb throws a shadow with a soft edge (penumbra); move the object away from the wall or the lamp farther back and the edge sharpens. Tilt the wall and the shadow stretches or shrinks - foreshortening and elongation."
    },
    "rad_r07_anatomical_accuracy_coverage": {
        "title": "Photographing a Row of Books Straight On",
        "analogy": "Shoot the bookshelf square on and every spine is separate and lined up (open contacts, superimposed cusps); shoot it from an angle and the books overlap and the next shelf's edge cuts across them (overlapping and zygoma over the roots)."
    },
    "rad_r08_projection_errors": {
        "title": "Aiming a Camera at a Standing Figure",
        "analogy": "Point the camera too steeply down and the figure shrinks; too flat and it stretches; frame it too low and the head is cut off (apices missing); turn the camera sideways and two people overlap (contacts). Always aim through the gap between them."
    },
    "rad_r08_exposure_errors": {
        "title": "Underexposed and Overexposed Photographs",
        "analogy": "A light film is a photo taken with too little light or developed in tired chemicals; a dark film is too much light or too long in the developer. Before blaming the camera settings check the timer and the chemistry, just as you would with a photograph."
    },
    "rad_r08_processing_errors_manual": {
        "title": "Kitchen Mistakes on a Photograph",
        "analogy": "Every artifact is a kitchen mistake: too hot a bath crazes the surface (reticulation), trapped bubbles leave unbaked spots (air bells), dry winter air sparks a static crackle, and unwashed fingers leave their own prints."
    },
    "rad_r08_automatic_processing_errors": {
        "title": "A Conveyor Belt Car Wash",
        "analogy": "In a conveyor car wash a dirty roller scratches every car the same way, tired soap leaves streaks and a jam stops the whole line. When many films show the same mark in the same place, clean the rollers and renew the chemistry."
    },
    "rad_r09_film_classification_composition": {
        "title": "A Sandwich With Silver Crumbs",
        "analogy": "The film is a sandwich: a clear plastic base in the middle, glue (substratum) on each face, a gelatin spread full of silver halide crumbs (emulsion) and a protective glaze on top (super coat). Bigger crumbs catch light faster but give a coarser picture."
    },
    "rad_r09_intraoral_packet_holders": {
        "title": "A Lead-Backed Envelope and a Rigid Frame",
        "analogy": "The packet is a light-tight envelope with a lead-lined back so no X-ray escapes to the tongue; the XCP is a rigid frame that keeps the envelope straight and the beam square to it, like a picture frame with a sight on top."
    },
    "rad_r09_extraoral_cassettes_screens": {
        "title": "A Book With Glow-in-the-Dark Pages",
        "analogy": "The cassette is a book whose two inside pages (the screens) glow when X-rays hit them, and the film is the photographic paper between the pages; because the glow does most of the exposing, far fewer X-rays are needed, as long as the book closes flat with no gap."
    },
    "rad_r09_grids_filtration_collimation": {
        "title": "Blinds, Sunglasses and a Peephole",
        "analogy": "A grid is Venetian blinds that let straight light through and stop slanting stray light; a filter is sunglasses that cut the weak rays you do not need; a collimator is a peephole that limits the beam to the size of the film."
    },
    "rad_r10_latent_image_chemistry": {
        "title": "Invisible Ink and a Developer",
        "analogy": "Exposure writes the picture in invisible ink (the latent image); the developer is the reagent that turns the written crystals black, the fixer washes away the unwritten ones, and the washing removes the chemicals so the picture does not stain with age."
    },
    "rad_r10_darkroom_equipment": {
        "title": "A Photographer's Darkroom With a Red Lamp",
        "analogy": "The red lamp works because film barely sees red, but even a red lamp fogs film if it is too bright, too close or left on too long - the coin test is simply leaving a coin on a film and seeing whether its shadow appears."
    },
    "rad_r10_manual_processing_methods": {
        "title": "Baking by the Clock",
        "analogy": "Time temperature processing is baking by the recipe: a fixed temperature and a fixed time, never opening the oven door - so if the cake comes out wrong, you know the batter (the exposure) was at fault, not the oven."
    },
    "rad_r10_automatic_other_processing": {
        "title": "A Self Service Photo Booth",
        "analogy": "The automatic processor is a photo booth: fast, uniform and dry, but a little grainier than hand-developed prints; CR and DR are the digital camera versions - no chemicals at all, only a plate reader or a sensor and a computer."
    },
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
    "rad_r06_alara_dosimetry_units_limits": {
        "title": "Rainfall, Soaking and Damage",
        "analogy": "Exposure is how much rain falls in the air (roentgen, air kerma); absorbed dose is how much water a particular sponge soaks up (gray); equivalent dose adjusts for how damaging that kind of rain is - hail counts more than drizzle (sievert with WR); effective dose adds up the damage across the whole house, room by room (sievert with WT)."
    },
    "rad_r06_operator_patient_protection": {
        "title": "Standing Out of the Splash Zone",
        "analogy": "Think of the beam as a hose spraying the patient: the operator stays out of the line of the jet (never in the primary beam), steps well back (6 feet) and stands where the patient's head blocks the splash (90 to 135 degrees). For the patient, a narrower nozzle (collimator), a cleaner jet (filtration) and a faster film mean less water is needed at all."
    },
    "rad_r06_environment_room_layout": {
        "title": "A Firing Range With a Backstop",
        "analogy": "An X-ray room is planned like a firing range: the thick backstop (primary wall, 35 cm brick) is wherever the gun can point, the side walls only need to stop ricochets (secondary walls, half as thick), the viewing window is placed out of the line of fire, and a red light outside warns that shooting is in progress."
    },
    "rad_r06_monitoring_dosimeters": {
        "title": "A Photograph Versus a Rechargeable Battery",
        "analogy": "The film badge is a photograph: it darkens with exposure and you can keep it forever, though it is not very precise. The TLD is like a battery that stores the energy it received and gives it all back as light when warmed - accurate and reusable, but once read, the record is gone."
    },
    "rad_r05_mechanisms_direct_indirect": {
        "title": "A Sniper and a Poisoned Well",
        "analogy": "Direct action is a sniper's bullet hitting the DNA itself. Indirect action is poisoning the well: radiation splits the water that surrounds everything in the cell, and the free radicals released drift off and damage the DNA second-hand - which, because cells are mostly water, is how most of the chemical damage happens."
    },
    "rad_r05_somatic_genetic_radiosensitivity": {
        "title": "Busy Factories Break First",
        "analogy": "Radiation hurts cells the way a power cut hurts factories: the busiest, always-producing lines (dividing basal cells, marrow) stop first, while old workshops that never take new orders (neurons, muscle) barely notice. Casarett simply ranked the workshops from busiest to quietest."
    },
    "rad_r05_tissue_effects_ars_embryo": {
        "title": "Dominoes After the Saliva Stops",
        "analogy": "After radiotherapy the first domino is the salivary gland: saliva dries, thickens and turns acidic. The teeth then decay rapidly, an extraction follows, and the poorly supplied irradiated bone cannot heal - the last domino is osteoradionecrosis."
    },
    "rad_r05_radiotherapy": {
        "title": "Weeding a Lawn a Little Every Day",
        "analogy": "Both grass and weeds wilt under the same weedkiller, but the grass recovers overnight and the weeds do not. Spraying a little every weekday (fractionation) lets the lawn (normal tissue) bounce back between doses while the weeds (tumour) are steadily cleared."
    },
    "rad_r04_machine_tubehead_filtration": {
        "title": "A Garden Hose With a Filter and a Nozzle",
        "analogy": "The tube head is a sealed tap housing: the oil keeps it cool and insulated, the aluminium disk is a strainer that catches the weak, useless droplets that would only wet the skin, the collimator is a nozzle that narrows the spray, and a long rectangular PID is a straight pipe that keeps the spray from fanning out."
    },
    "rad_r04_xray_tube_cathode_anode": {
        "title": "A Tilted Ruler Seen End-On",
        "analogy": "Hold a ruler flat and it looks long; tilt it steeply away from you and it shrinks to a short stub. The focal spot is that ruler: long enough to spread the heat, tilted at 20 degrees so the film sees only a small square source, which keeps the image sharp."
    },
    "rad_r04_circuits_transformers_production": {
        "title": "Warming the Runners, Then Firing the Starting Gun",
        "analogy": "The low voltage filament circuit warms up the runners (electrons) so a crowd gathers at the start line; the high voltage circuit is the starting gun and the steep track that sends them sprinting to the target. More runners (mA) means more hits; a steeper track (kVp) means harder hits."
    },
    "rad_r03_physical_properties_spectra": {
        "title": "Cars Braking and Seats Being Refilled",
        "analogy": "Bremsstrahlung is a car braking hard as it swerves round the nucleus: the harder and sharper the swerve, the more energy flies off, so every value is possible - a continuous spectrum. Characteristic radiation is a passenger thrown from a front-row seat: the seat is refilled from the row behind, and the energy released always equals the fixed gap between those rows."
    },
    "rad_r03_interactions_with_matter": {
        "title": "A Ball Hitting a Room Full of Players",
        "analogy": "A coherent photon is a ball that bounces off a wall without slowing. A photoelectric photon is a ball caught completely by a goalkeeper (the inner electron), who is knocked off the line. A Compton photon is a ball that clips a loosely standing outfielder, knocks him away and carries on slower in a new direction - and it is those deflected balls that fly into the crowd as scatter."
    },
    "rad_r03_luminescence_chemical_biological_uses": {
        "title": "Glow Stars, Torches and Heat-Activated Ink",
        "analogy": "A phosphorescent sticker glows on after the lights go out, a fluorescent screen lights up only while the beam is on, and a thermoluminescent badge is like invisible ink that shows its record only when you warm it - which is how a TLD reads the dose it has stored."
    },
    "rad_r02_lasers_in_dentistry": {
        "title": "A Marching Band Instead of a Crowd",
        "analogy": "An ordinary bulb is a crowd walking in every direction at different paces. A laser is a marching band: every photon in step (coherent), one uniform (single colour), all heading the same way (directional) - so all the energy arrives together in one bright spot."
    },
    "rad_r11_paralleling_technique": {
        "title": "A Shadow on a Wall Held Square to the Lamp",
        "analogy": "Hold your hand parallel to a wall and shine a torch straight at both: the shadow keeps the true shape. If the wall has to stand a little away from the hand, step the torch far back so its rays arrive almost parallel, and the shadow stops swelling - that is the paralleling technique and its 16 inch cone."
    },
    "rad_r11_bisecting_angle_technique": {
        "title": "Splitting the Difference Between Hand and Wall",
        "analogy": "When the wall (film) cannot be held parallel to the hand (tooth), aim the torch square to an imaginary line halfway between them. Aim square to the wall and the shadow shrinks; aim square to the hand and it stretches - only the halfway line gives a shadow of the right length."
    },
    "rad_r11_periapical_modifications": {
        "title": "A Ruler That Shrinks With the Photo",
        "analogy": "If a photo is printed slightly stretched, measure a ruler of known length that lies beside the object in the same photo: whatever stretch the photo gave the object it gave the ruler too. The endodontic file in the canal is that ruler, and the ratio corrects the tooth length."
    },
    "rad_r11_bitewing_radiography": {
        "title": "A Bookmark Between Two Pages",
        "analogy": "The bite wing film is a bookmark held between the upper and lower teeth by a little tab: one picture catches the edges of both pages at once - the crowns and crests of upper and lower teeth - which is exactly where interproximal decay hides."
    },
    "rad_r11_occlusal_radiography": {
        "title": "Photographing a Horseshoe From Above",
        "analogy": "A periapical film looks at a few teeth from the side; the occlusal film lies flat like a sandwich filling and photographs the whole horseshoe of the arch from above or below, so it shows width - how far a cyst bulges, where a stone sits in the floor of the mouth."
    },
    "rad_r11_localization_techniques": {
        "title": "Moving Your Head to See Which Post Is Closer",
        "analogy": "Look at two fence posts, one behind the other, then step to the side: the far post seems to move with you and the near post seems to slide the other way. For the tube the far (lingual) object follows the tube and the near (buccal) object goes opposite - SLOB."
    },
    "rad_r12_extraoral_principles": {
        "title": "Photographing a Building From Across the Street",
        "analogy": "Intraoral films are close-up snapshots pressed against the wall; extraoral films photograph the whole building from across the street. You see more, but everything is a little larger and fuzzier, so you stand further back (a longer film focus distance) and agree on fixed reference lines - the base line - so every photo is taken from the same angle."
    },
    "rad_r12_sinus_projections": {
        "title": "Tilting a Lampshade Until the Shadow Clears the Window",
        "analogy": "The dense petrous bone is a lampshade whose shadow falls across the window you want to look through (the antrum). Tipping the head back by just the right amount - 37 degrees in Water's - slides that shadow below the window sill; too little and it covers the bottom of the window, too much and the window itself looks squashed."
    },
    "rad_r12_mandible_projections": {
        "title": "Shooting Through a Gap in the Fence",
        "analogy": "The lateral oblique aims from below the far side of the jaw, up through the gap between the spine and the opposite mandible - like photographing one side of a garden through a gap in the fence. Rotate the head the wrong way and the fence post (the cervical spine) blocks the view of the ramus."
    },
    "rad_r12_skull_base_tmj_projections": {
        "title": "Looking at a Doorknob From Four Sides",
        "analogy": "The condyle is a doorknob buried in a wall: from the side (transcranial) you see its outer face, from the inside of the room (transpharyngeal) its inner face, from the front through a window (transorbital) its front, and from behind with the door open (reverse Towne's) its back. Only a CT-like slice series (tomography) walks all the way round it."
    },
    "rad_r12_skull_cephalometric_projections": {
        "title": "A Passport Photo Booth for the Skull",
        "analogy": "The cephalostat is a passport photo booth: ear rods and a nose rest put every head in exactly the same place, and the camera stands far away (60 inches) so the picture is nearly life size. Because every photo is taken the same way, this year's picture can be laid over last year's to measure growth."
    },
    "rad_r13_panoramic_principles": {
        "title": "Panning a Camera Round a Horseshoe",
        "analogy": "Imagine photographing a horseshoe-shaped stage with a camera that swings round behind the audience while the film slides the other way in step: only the actors standing in a curved strip on the stage (the focal trough) stay sharp, everyone in front or behind blurs - which is why the patient's teeth must sit exactly in that strip."
    },
    "rad_r13_panoramic_errors": {
        "title": "A Smile That Tells You How the Head Was Held",
        "analogy": "The occlusal plane on an OPG is a face's smile: tip the chin down and the smile grins wider (exaggerated), tip it up and the smile goes flat or frowns (reverse). The width of the front teeth is a second clue - too far forward and they look thin, too far back and they look fat."
    },
    "rad_r13_panoramic_landmarks": {
        "title": "Reading a Map With Lakes and Roads",
        "analogy": "Read the OPG like a map: dark lakes are spaces filled with air or soft content (sinuses, canal, foramina, air spaces), bright roads and ridges are dense bone (palate, oblique ridges, inferior border, hyoid). Knowing where each lake and road normally lies is what lets you spot a new one."
    },
}

FLASHCARDS = {
    "rad_r07_density_contrast": [
        {"q": "Which exposure factor directly controls contrast?", "a": "kVp (p101)."},
        {"q": "Useful optical density range?", "a": "About 0.3 to 2; D = 0, 1, 2 transmit 100, 10, 1 percent of light (p100)."},
        {"q": "Who described the characteristic curve?", "a": "Hurter and Driffield, 1890 (p100)."},
        {"q": "Short scale versus long scale?", "a": "Short scale = low kVp, high contrast; long scale = high kVp, many grays (p101)."},
        {"q": "How does kVp affect density?", "a": "Directly as the square of kVp; 10 kVp rise doubles output (p99)."}
    ],
    "rad_r07_geometric_characteristics": [
        {"q": "Penumbra formula?", "a": "Ug = F x d / D (p103)."},
        {"q": "Five types of unsharpness?", "a": "Geometric, motion, film, fog, intensifying screen (p102)."},
        {"q": "Effect of a longer PID?", "a": "Less magnification (p105)."},
        {"q": "Foreshortening cause?", "a": "Ray perpendicular to film but object not parallel to it (p106)."},
        {"q": "Rule for magnification?", "a": "S1/S2 = S-O distance / S-F distance (p106)."}
    ],
    "rad_r07_anatomical_accuracy_coverage": [
        {"q": "Criteria of anatomical accuracy?", "a": "CEJs superimposed; cusps superimposed; contacts open; crest superimposed; no zygoma over molar roots (p107)."},
        {"q": "Technique with greater periapical accuracy?", "a": "Paralleling (p107)."},
        {"q": "What does DQE encompass?", "a": "Contrast, blur, speed and noise (p107)."},
        {"q": "Four groups of factors in Table 7.2?", "a": "Radiation beam; object; technique; recording of the image (p108)."},
        {"q": "Coverage depends on?", "a": "Film and beam alignment, film type, projection technique (p107)."}
    ],
    "rad_r08_projection_errors": [
        {"q": "Bite wing vertical angulation?", "a": "Always +10 degrees (p112)."},
        {"q": "Cause of herring bone?", "a": "Film reversed - lead foil facing the cone (p113)."},
        {"q": "Define phalangioma.", "a": "Patient's finger seen in front of the film, bisecting angle finger holding (p124)."},
        {"q": "Adumbration?", "a": "Cervical burn out from off horizontal angle; mimics cervical caries (p115)."},
        {"q": "Bite wing front edge position?", "a": "Midline of mandibular canine; midline of second premolar for the third molar region (p111)."}
    ],
    "rad_r08_exposure_errors": [
        {"q": "How is the timer checked?", "a": "With a spinning top (p116)."},
        {"q": "Increase in kVp for an underexposed film?", "a": "About 5 kVp (p115)."},
        {"q": "Safe light filter and distance?", "a": "Wratten 6B for screen films; 4 feet (p117)."},
        {"q": "Film storage?", "a": "70 F or refrigerator; 50 percent humidity (p118)."},
        {"q": "High contrast causes?", "a": "Insufficient penetration, overdevelopment, high contrast film or screens, long exposure (p116)."}
    ],
    "rad_r08_processing_errors_manual": [
        {"q": "Fixing time relative to developing?", "a": "Twice the developing time (p118)."},
        {"q": "Static electricity humidity?", "a": "Dark room humidity 50 to 75 percent; antistatic coating on screens (p121)."},
        {"q": "Rinse time to avoid stains?", "a": "15 to 20 seconds (p121)."},
        {"q": "Faded image fixing and wash?", "a": "Fix three times the clearing time; wash 15-20 minutes (p123)."},
        {"q": "Vertical white line on OPG?", "a": "Exposure switch released then pressed again (p123-124)."}
    ],
    "rad_r08_automatic_processing_errors": [
        {"q": "Most likely developer contaminant?", "a": "Fixer splashed or dripped in (p124)."},
        {"q": "Incoming water for dark films?", "a": "75 to 78 F (p124)."},
        {"q": "Safe light for automatic darkroom?", "a": "7 1/2 watt frosted bulb, 4 feet (p125)."},
        {"q": "Water flow requirement?", "a": "1/2 to 1 gallon per minute (p125)."},
        {"q": "Detect a bad film batch?", "a": "Hand develop films of the same box (p126)."}
    ],
    "rad_r09_film_classification_composition": [
        {"q": "Film base?", "a": "Polyethylene terephthalate, 0.2 mm, bluish tint (p127)."},
        {"q": "Silver halide composition?", "a": "Silver bromide 80-99 percent, silver iodide 1-10 percent (p128)."},
        {"q": "Intraoral film speeds?", "a": "D and E only (p128)."},
        {"q": "G speed film?", "a": "800 speed, halves patient exposure (p127)."},
        {"q": "Factors determining speed?", "a": "Halide crystal size, emulsion thickness, radiosensitive dyes (p128)."}
    ],
    "rad_r09_intraoral_packet_holders": [
        {"q": "Periapical film sizes?", "a": "No 0 22x35; No 1 24x40; No 2 31x41 mm (p129)."},
        {"q": "Occlusal film size?", "a": "57 x 76 mm (p129)."},
        {"q": "Lead foil functions?", "a": "Stops rays to the tongue, back scatter, rigidity (p130-131)."},
        {"q": "Rinn XCP designer and parts?", "a": "Updegrave, Temple University; bite block, indicator rod, locator ring (p132-133)."},
        {"q": "Plastic XCP sterilization?", "a": "Steam autoclave only (p134)."}
    ],
    "rad_r09_extraoral_cassettes_screens": [
        {"q": "Screen film sensitivity gain?", "a": "Ten to sixty times (p136)."},
        {"q": "Rare earth versus calcium tungstate?", "a": "Green versus blue; four times more efficient (p136)."},
        {"q": "Screen unsharpness range?", "a": "0.15 to 0.45 mm (p137)."},
        {"q": "Lead screens are used with?", "a": "250 kV or cobalt 60; 0.1 and 0.15 mm (p137)."},
        {"q": "Film storage?", "a": "50-70 F; 30-50 percent humidity; first in first out (p138)."}
    ],
    "rad_r09_grids_filtration_collimation": [
        {"q": "Grid scatter removal and K?", "a": "80-90 percent; K 1.5 to 3.5 (p140)."},
        {"q": "Preferred grid ratio?", "a": "8 to 10 (p140)."},
        {"q": "Total filtration?", "a": "1.5 mm Al to 70 kVp; 2.5 mm above (p141)."},
        {"q": "Useful X-ray energies?", "a": "35 to 55 keV (p141)."},
        {"q": "Collimator in OPG?", "a": "Slit collimator (p144)."}
    ],
    "rad_r10_latent_image_chemistry": [
        {"q": "Latent image sites?", "a": "Sulphur and iodide irregularities that trap electrons (p145)."},
        {"q": "Hydroquinone versus metol?", "a": "Contrast, temperature sensitive versus detail, temperature insensitive (p147)."},
        {"q": "Replenisher rate?", "a": "8 ounces per gallon for 30 periapical or 5 panoramic films (p148)."},
        {"q": "Fixer pH and exhaustion?", "a": "pH 4 to 4.5; exhausted when clearing time doubles (p148-149)."},
        {"q": "Farmer's reducer mix?", "a": "1 part A (75 g/1000 ml), 4 parts B (240 g/1000 ml), 27 parts water (p149)."}
    ],
    "rad_r10_darkroom_equipment": [
        {"q": "Safe light specification?", "a": "Orange-red, 7 1/2-15 W bulb, 4 feet; Moralite, Wratten 6B, GBX-2 (p151)."},
        {"q": "Coin test?", "a": "Coin on film about 5 minutes under safe light; image of the coin = unsafe (p151-152)."},
        {"q": "Master tank size?", "a": "8 x 10 inch; developer left, fixer right (p152)."},
        {"q": "Tank material?", "a": "Stainless steel ISI 316 with 23 percent molybdenum; no solder (p152)."},
        {"q": "Darkroom environment?", "a": "70 F; humidity 50-70 percent (p150)."}
    ],
    "rad_r10_manual_processing_methods": [
        {"q": "Developing time at 68 F and 70 F?", "a": "5.0 and 4.5 minutes (p154)."},
        {"q": "Fixation time and agitation?", "a": "About double development; agitate 5 of every 30 seconds (p154)."},
        {"q": "Maximum drying temperature?", "a": "120 F (p154)."},
        {"q": "Tank cleaner?", "a": "1.5 ounces HCl in 128 ounces water (p155)."},
        {"q": "Rapid processing time?", "a": "About 15 seconds at room temperature (p155)."}
    ],
    "rad_r10_automatic_other_processing": [
        {"q": "Automatic processing time?", "a": "Less than 4-7 minutes (p155)."},
        {"q": "Developer temperature for the 4 minute cycle?", "a": "83 F; 80 F for 5.5 minute cycle (p156)."},
        {"q": "Monobath drawback?", "a": "Alkaline fixer oxidizes rapidly; fixing starts while developing proceeds (p157)."},
        {"q": "CR versus DR?", "a": "IP cassette plus reader versus sensor connected to the workstation (p157-158)."},
        {"q": "Self developing film steps?", "a": "Developer tab, fixer tab after 30 seconds, rinse 10 minutes (p160)."}
    ],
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
    "rad_r03_physical_properties_spectra": [
        {"q": "Define X-rays (DMR).", "a": "Weightless packages of pure energy (photons) without electrical charge travelling in waves along a straight line with a specific frequency and speed (p43)."},
        {"q": "Four categories of properties?", "a": "Physical, chemical, biological, physiochemical (p43)."},
        {"q": "Synonyms of continuous spectrum?", "a": "General, Bremsstrahlung or braking radiation (p43)."},
        {"q": "Factors in attenuation?", "a": "Thickness and atomic number increase it; photon energy decreases it (p45)."},
        {"q": "Highest and lowest X-ray absorbers in Table 3.1?", "a": "Enamel highest, air lowest (p45)."}
    ],
    "rad_r03_interactions_with_matter": [
        {"q": "Three diagnostic interactions?", "a": "Coherent, photoelectric, Compton (p46)."},
        {"q": "Photoelectron kinetic energy?", "a": "Photon energy minus binding energy (p46)."},
        {"q": "Share of photoelectric absorption in dental beam?", "a": "About 30 percent (p46-47)."},
        {"q": "Compton electron involved?", "a": "Free or loosely bound outer shell electron (p47)."},
        {"q": "Pair production threshold?", "a": "1.02 MeV or more (p48)."}
    ],
    "rad_r03_luminescence_chemical_biological_uses": [
        {"q": "Three types of luminescent material?", "a": "Phosphorescent, fluorescent, thermoluminescent (p48-49)."},
        {"q": "Define electron trap.", "a": "Extra energy level in the forbidden zone from impurities and faults (p49)."},
        {"q": "Five ionization devices?", "a": "Ionization, thimble and condenser chambers, Geiger Muller and scintillation counters (p49)."},
        {"q": "Somatic versus genetic effect?", "a": "Somatic in the individual, cumulative; genetic - mutations seen in offspring (p50)."},
        {"q": "Define film contrast.", "a": "The difference between the degrees of density (p50)."}
    ],
    "rad_r04_machine_tubehead_filtration": [
        {"q": "Three parts of the dental X-ray machine?", "a": "Control panel, extension arm, tube head (p52)."},
        {"q": "Inherent filtration value?", "a": "About 0.5 to 1 mm aluminium (p54)."},
        {"q": "Minimum total filtration?", "a": "1.5 mm Al at or below 70 kVp; 2.5 mm Al above 70 kVp (p54)."},
        {"q": "Circular collimated beam diameter?", "a": "2.75 inches (p55)."},
        {"q": "PID lengths?", "a": "Short 8 inches, long 16 inches (p55)."}
    ],
    "rad_r04_xray_tube_cathode_anode": [
        {"q": "Two parts of the cathode?", "a": "Tungsten filament and molybdenum or nickel focusing cup (p56)."},
        {"q": "What prolongs filament life?", "a": "Thorium added to the filament (p56)."},
        {"q": "Line focus principle numbers?", "a": "20 degrees; actual 1 x 3 mm, effective 1 x 1 mm (p57)."},
        {"q": "Methods of heat dissipation?", "a": "Conduction, convection, radiation, rotating anode (p57)."},
        {"q": "Heel effect?", "a": "Lower intensity on the anode side from self absorption in the target (p58)."}
    ],
    "rad_r04_circuits_transformers_production": [
        {"q": "Filament circuit voltage and control?", "a": "3-5 V, mA setting (p58)."},
        {"q": "High voltage circuit?", "a": "65,000 to 1,00,000 V, kVp setting (p59)."},
        {"q": "Three transformers?", "a": "Step down, step up, autotransformer (p59)."},
        {"q": "Heat unit formula?", "a": "Hu = kVp x mA x sec (p59)."},
        {"q": "Energy conversion at the target?", "a": "Less than 1 percent X-rays, 99 percent heat (p60)."}
    ],
    "rad_r05_mechanisms_direct_indirect": [
        {"q": "Deterministic versus stochastic?", "a": "Deterministic: severity with dose, threshold. Stochastic: probability with dose, no threshold (p63)."},
        {"q": "Three dose-response curves?", "a": "Threshold, linear, linear non-threshold (p63)."},
        {"q": "Target in direct action?", "a": "DNA or RNA in the nucleus (p63)."},
        {"q": "Indirect action product toxin?", "a": "Hydrogen peroxide from free radicals (p64)."},
        {"q": "Three effects on cell kinetics?", "a": "Mitotic delay, cell death, recovery (p64)."}
    ],
    "rad_r05_somatic_genetic_radiosensitivity": [
        {"q": "Define doubling dose.", "a": "Radiation needed to produce in the next generation as many additional mutations as arise spontaneously; about 2 Sv (p65)."},
        {"q": "Casarett most sensitive and most resistant?", "a": "Vegetative intermitotic; fixed postmitotic (p66)."},
        {"q": "Radioresponsiveness?", "a": "The time or rate at which radiation changes appear clinically (p66)."},
        {"q": "Hypoxia and radioresistance?", "a": "Radioresistance rises by a factor of 2 or 3 (p67)."},
        {"q": "Thyroid dose per FMX?", "a": "40 mR; 10 R produces thyroid cancer (p67)."}
    ],
    "rad_r05_tissue_effects_ars_embryo": [
        {"q": "Three types of radiation caries?", "a": "Cervical (crown amputation), generalized superficial, dark pigmentation (p69)."},
        {"q": "Why ORN in mandible?", "a": "Single blood supply (p69)."},
        {"q": "Taste loss pattern?", "a": "Week 2-3; posterior two-thirds bitter and acid, anterior third sweet and salty (p68)."},
        {"q": "GI syndrome dose (Table 5.1)?", "a": "6-10 Sv; death in two weeks for 80-100 percent (p69)."},
        {"q": "Most sensitive period of gestation?", "a": "Organogenesis, 18 to 45 days (p71)."}
    ],
    "rad_r05_radiotherapy": [
        {"q": "Conventional fractionation?", "a": "180-200 cGy daily, 5 per week, total 40-70 Gy (p74)."},
        {"q": "Four R's?", "a": "Repair, reoxygenation, repopulation, redistribution (p74)."},
        {"q": "Tolerance doses for shielding?", "a": "Cord 45 Gy, temporal lobe 60 Gy, mandible and TMJ 70 Gy (p74)."},
        {"q": "Radiotherapy contraindicated in?", "a": "Osteogenic sarcoma, fibrosarcoma, resistant sarcomas, melanoma (p71-72)."},
        {"q": "Uses of 131I and 32P?", "a": "Thyroid cancer; polycythaemia vera (p72)."}
    ],
    "rad_r06_alara_dosimetry_units_limits": [
        {"q": "ALARA occupational and public limits?", "a": "50 mSv (5 rem) workers; 10 mSv reproductive age and pregnancy; public 1 mSv annual, not over 5 mSv in one year (p76)."},
        {"q": "1 Gy equals?", "a": "1 joule/kg = 100 rad (p79)."},
        {"q": "Radiation weighting factors?", "a": "Photons 1; 5 keV neutrons and high energy protons 5; alpha 20 (p79)."},
        {"q": "MPD and OAD?", "a": "0.05 Sv/year; OAD = 5(N - 18) (p80)."},
        {"q": "FMX effective dose round D-speed versus rectangular E-speed?", "a": "150 versus 33 microsievert (p78)."}
    ],
    "rad_r06_operator_patient_protection": [
        {"q": "Position-distance rule?", "a": "At least 6 feet, or 90 to 135 degrees to the central ray (p82)."},
        {"q": "Why lead?", "a": "Higher atomic number, density and linear attenuation coefficient (p81)."},
        {"q": "Beam diameter at the face?", "a": "Not more than 2 3/4 inch (p84)."},
        {"q": "Apron and thyroid collar lead?", "a": "1/4 mm and 0.2 mm (p86)."},
        {"q": "Effect of longer FSFD?", "a": "32 percent reduction in exposed tissue volume (p83)."}
    ],
    "rad_r06_environment_room_layout": [
        {"q": "Primary and scatter wall thickness (room layout)?", "a": "35 cm and 23 cm brick (p96)."},
        {"q": "Alternative to lead in walls?", "a": "Barium plaster or barium concrete (p87)."},
        {"q": "Secondary barrier thickness?", "a": "Half the primary wall (p87)."},
        {"q": "Minimum dental X-ray room?", "a": "150 sq feet (p96)."},
        {"q": "Control panel in a separate room when?", "a": "Above 125 kV (p97)."}
    ],
    "rad_r06_monitoring_dosimeters": [
        {"q": "Five classes of monitors?", "a": "Electrical, chemical, light, thermoluminescence, heat (p88)."},
        {"q": "Film badge filters?", "a": "Open, aluminium, cadmium, cuprous, cupric, lead (p94)."},
        {"q": "Film badge accuracy?", "a": "Only 10 to 50 percent (p94)."},
        {"q": "TLD reader parts?", "a": "Heater, photomultiplier tube, electronic system (p95)."},
        {"q": "TLD heating temperature?", "a": "200-300 degrees C (p95)."}
    ],
    "rad_r11_paralleling_technique": [
        {"q": "Principles satisfied by paralleling?", "a": "1, 2, 4, 5 and 6 of the six principles of shadow casting (p163)."},
        {"q": "Target film distance in paralleling?", "a": "Long, 16 inch - hence long cone technique (p163)."},
        {"q": "Expand XCP.", "a": "Extension, cone, paralleling (p163)."},
        {"q": "Permissible error from parallelism?", "a": "20 degrees (p177)."},
        {"q": "Who gave the shadow casting principles?", "a": "Mason and Lincoln (p161)."}
    ],
    "rad_r11_bisecting_angle_technique": [
        {"q": "Rule of isometry?", "a": "Two triangles are equal if they have two equal angles and share a common side (Ciesenzky) (p177)."},
        {"q": "Central ray in bisecting?", "a": "Perpendicular to the imaginary bisector (p180-181)."},
        {"q": "Too steep vertical angulation gives?", "a": "Foreshortening; too flat gives elongation (p181)."},
        {"q": "Universal maxillary canine angulation?", "a": "+45 to +55 degrees (p180)."},
        {"q": "Maxillary line of concentration?", "a": "1/4th inch above the ala tragus line (p183)."}
    ],
    "rad_r11_periapical_modifications": [
        {"q": "Endodontic actual tooth length?", "a": "Radiographic tooth length x actual instrument length / radiographic instrument length (p200)."},
        {"q": "Film placement with mandibular torus?", "a": "Between the torus and the tongue (p196)."},
        {"q": "Le Master technique?", "a": "Cotton roll on the film against palatal molar surfaces, decreased vertical angulation to avoid the malar shadow (p201)."},
        {"q": "Edentulous patient technique?", "a": "Modified bisected angle technique (p200)."},
        {"q": "Endoray?", "a": "Endodontic holder with a basket for instrument handles (p199)."}
    ],
    "rad_r11_bitewing_radiography": [
        {"q": "Bite wing vertical angulation?", "a": "+10 degrees (p204)."},
        {"q": "Bite wing film not recommended?", "a": "Size 3 - contacts overlap (p204)."},
        {"q": "Child bite wing film?", "a": "Size 0, horizontal (p204)."},
        {"q": "Why reduce exposure for calculus?", "a": "Relatively low density (p204)."},
        {"q": "Reproducible bite wing holder?", "a": "Benn holder with two localization scales (p208)."}
    ],
    "rad_r11_occlusal_radiography": [
        {"q": "Maxillary cross-sectional angulation?", "a": "+65 degrees through the bridge of the nose (p210)."},
        {"q": "Maxillary topographic anterior?", "a": "+45 degrees through the tip of the nose (p211)."},
        {"q": "Mandibular cross-sectional entry?", "a": "3 cm below the chin, right angles to the film (p214)."},
        {"q": "Mandibular topographic anterior?", "a": "-55 degrees through the tip of the chin (p215)."},
        {"q": "Tuberosity view exposure?", "a": "Twice that of other maxillary occlusals (p217)."}
    ],
    "rad_r11_localization_techniques": [
        {"q": "SLOB?", "a": "Same side Lingual, Opposite side Buccal (p221)."},
        {"q": "Synonyms of buccal object rule?", "a": "Tube shift technique, Clark's rule (p219)."},
        {"q": "Angle changed for root canals?", "a": "Horizontal; vertical for the mandibular canal (p219)."},
        {"q": "Right angle technique films?", "a": "Periapical and occlusal (p221)."},
        {"q": "Stereoscopy tube shift?", "a": "10 percent of the focal-film distance; twice the dose (p221-222)."}
    ],
    "rad_r12_extraoral_principles": [
        {"q": "Radiological base line?", "a": "Orbitomeatal (canthomeatal) line, outer canthus to tragus (p224)."},
        {"q": "Frankfort horizontal?", "a": "Lowest point of infraorbital margin to highest point of external auditory meatus (p225)."},
        {"q": "FFD for skull and ceph?", "a": "About 3 feet (90 cm); 5-6 feet (150-180 cm) (p225)."},
        {"q": "Three drawbacks of extraoral films?", "a": "Magnification, poor detail from screens, reduced contrast from scatter (p224)."},
        {"q": "Thyroid collar for extraoral films?", "a": "Not recommended - it blocks the beam and obscures information (p226)."}
    ],
    "rad_r12_sinus_projections": [
        {"q": "Caldwell central ray?", "a": "23 degrees to the canthomeatal line, 3 cm above the EOP to the glabella (p228)."},
        {"q": "OM baseline angle?", "a": "45 degrees to the film; nose and chin touch (p229)."},
        {"q": "30 degree OM ray?", "a": "30 degrees to the horizontal through the lower border of the orbit (p230)."},
        {"q": "Water's canthomeatal angle?", "a": "37 degrees to the film; chin only touches (p232)."},
        {"q": "Sphenoid sinus on Water's?", "a": "Open the mouth - projected on the palate (p232)."}
    ],
    "rad_r12_mandible_projections": [
        {"q": "Symphysis on PA mandible?", "a": "Poorly seen - spine superimposed (p234)."},
        {"q": "Rotated PA rotation?", "a": "10 degrees to the side of interest (p235)."},
        {"q": "Lateral oblique central ray?", "a": "From 2 cm below the opposite angle, -10 to -15 upward (p236)."},
        {"q": "Rotation for anterior body lateral oblique?", "a": "30 degrees; sagittal plane 5 degrees to vertical (p236)."},
        {"q": "Views for condylar neck fracture?", "a": "OPG, lateral oblique, reverse Towne's, transorbital (p250)."}
    ],
    "rad_r12_skull_base_tmj_projections": [
        {"q": "SMV exposure?", "a": "50 kVp, 20-30 mA, 0.4 s (p239)."},
        {"q": "Jug handle exposure time?", "a": "About one-third of the SMV (p240)."},
        {"q": "Gill's approach entry?", "a": "1/2 inch anterior and 2 inch above the external auditory meatus (p242)."},
        {"q": "Transpharyngeal also called?", "a": "Infracranial or McQueen Dell technique (p242)."},
        {"q": "Transorbital film position?", "a": "Behind the head at 45 degrees to the sagittal plane (Zimmer) (p243)."}
    ],
    "rad_r12_skull_cephalometric_projections": [
        {"q": "Lateral ceph centre?", "a": "Porion; source 60 inches from the midsagittal plane (p245)."},
        {"q": "Lateral ceph exposure?", "a": "84 kVp, 13 mAs, 1.6 s (p245)."},
        {"q": "True lateral distance?", "a": "36 to 40 inches to the midcoronal plane (p246)."},
        {"q": "PA ceph baseline?", "a": "10 degrees; only the nose touches (p247)."},
        {"q": "Towne's angle?", "a": "30 degrees to the canthomeatal line (p249)."}
    ],
    "rad_r13_panoramic_principles": [
        {"q": "Define the focal trough.", "a": "A three dimensional curved zone in which structures are clearly demonstrated on a panoramic film (p252)."},
        {"q": "Where is the trough narrowest?", "a": "Anteriorly; it is wide posteriorly (p253)."},
        {"q": "Two-center machine?", "a": "Panorex (p254)."},
        {"q": "OPG exposure and dose at 76 kVp?", "a": "15 mA, 15 s; 0.103 mR (p255)."},
        {"q": "Effective dose of OPG?", "a": "About 0.08 mSv - one-third of a full mouth survey (p264)."}
    ],
    "rad_r13_panoramic_errors": [
        {"q": "Define ghost image.", "a": "Radiopaque artifact when a radiodense object is penetrated twice by the beam (p256)."},
        {"q": "Ghost position?", "a": "Opposite side, higher, larger, reversed (p256)."},
        {"q": "Chin tipped up sign?", "a": "Reverse smile line; palate over maxillary roots (p258-259)."},
        {"q": "Skinny anterior teeth?", "a": "Patient too far forward (p260)."},
        {"q": "Cassette too high?", "a": "Lower border of the mandible cut off (p263)."}
    ],
    "rad_r13_panoramic_landmarks": [
        {"q": "Zygomatic process of maxilla on OPG?", "a": "J or U shaped radiopacity above the first molar (p267)."},
        {"q": "Hyoid on OPG?", "a": "Bilateral U shaped radiopacity at or below the inferior border (p269)."},
        {"q": "Palatoglossal air space?", "a": "Horizontal radiolucent band above the maxillary apices (p269)."},
        {"q": "Glossopharyngeal air space?", "a": "Vertical radiolucent band over the ramus (p269)."},
        {"q": "Genial tubercles?", "a": "Ring shaped radiopacity around the lingual foramen (p269)."}
    ],
}


# ---------------------------------------------------------------- Part A: Oral Medicine (TOM Reference)
import importlib.util as _ilu, os as _os
_spec_om = _ilu.spec_from_file_location('omr_diagrams_om', _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'diagrams_om.py'))
_mod_om = _ilu.module_from_spec(_spec_om)
_spec_om.loader.exec_module(_mod_om)
_REGISTRY.update(_mod_om.REGISTRY)
LAYMAN_ANALOGIES.update(_mod_om.LAYMAN_ANALOGIES)
FLASHCARDS.update(_mod_om.FLASHCARDS)


# ---------------------------------------------------------------- Part B: Radiology, DMR Reference Chapters 14 to 18
_spec_rad = _ilu.spec_from_file_location('omr_diagrams_rad', _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'diagrams_rad.py'))
_mod_rad = _ilu.module_from_spec(_spec_rad)
_spec_rad.loader.exec_module(_mod_rad)
_REGISTRY.update(_mod_rad.REGISTRY)
LAYMAN_ANALOGIES.update(_mod_rad.LAYMAN_ANALOGIES)
FLASHCARDS.update(_mod_rad.FLASHCARDS)
