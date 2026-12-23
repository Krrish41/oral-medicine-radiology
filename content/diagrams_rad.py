# -*- coding: utf-8 -*-
"""
Original inline SVG schematics, analogies and flashcards for Part B Radiology, DMR Reference Chapters 14 to 18.
Merged into the registries of diagrams_data.py. Zero textbook images, radiographs or Unicode emojis.
"""

_SVG_OPEN = '<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:\'Plus Jakarta Sans\',sans-serif; background:#0b1329; border-radius:12px;">'
_PANEL = "#101a33"
_ACCENT = "#3b82f6"
_ACCENT_TEXT = "#93c5fd"
_TITLE = "#bfdbfe"
_W = "#e2e8f0"
_G = "#94a3b8"
_Y = "#fbbf24"
_GREEN = "#10b981"
_RED = "#ef4444"
_V = "#a78bfa"


def _title(w, text):
    return f'<rect width="{w}" height="100%" fill="#0b1329" rx="12"/><text x="{w // 2}" y="32" fill="{_TITLE}" font-size="15" font-weight="700" text-anchor="middle">{text}</text>'


def _t(x, y, text, col="#cbd5e1", size=10, anchor="middle", weight=None):
    w = f' font-weight="{weight}"' if weight else ""
    return f'<text x="{x}" y="{y}" fill="{col}" font-size="{size}" text-anchor="{anchor}"{w}>{text}</text>'


def _box(x, y, w, h, text, col="#60a5fa", size=10.5):
    parts = text.split("|")
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="#13223e" stroke="{col}" stroke-width="1.5"/>'
    y0 = y + h / 2 + 4 - (len(parts) - 1) * 7
    for i, s in enumerate(parts):
        out += _t(x + w / 2, y0 + i * 14, s, _W, size)
    return out


def _panel(x, y, w, h, head):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{_PANEL}" stroke="{_ACCENT}" stroke-width="1.5" rx="8"/>'
            f'<text x="{x + w / 2}" y="{y + 22}" fill="{_ACCENT_TEXT}" font-size="12" font-weight="700" text-anchor="middle">{head}</text>')


def _line(x1, y1, x2, y2, col="#94a3b8", dash=False, width=1.5):
    d = ' stroke-dasharray="4,3"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{width}"{d}/>'


def _arr(x1, y1, x2, y2, col="#fbbf24", width=2):
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    pts = " ".join(f"{x2 - 9 * math.cos(a + s):.1f},{y2 - 9 * math.sin(a + s):.1f}" for s in (0.42, -0.42))
    return _line(x1, y1, x2, y2, col, False, width) + f'<polygon points="{x2},{y2} {pts}" fill="{col}"/>'


def _path(d, col="#e2e8f0", width=2, fill="none", dash=False):
    s = ' stroke-dasharray="5,4"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{width}"{s}/>'


def _circ(cx, cy, r, col="#e2e8f0", fill="none", width=1.5):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{col}" stroke-width="{width}"/>'


def _rect(x, y, w, h, col="#e2e8f0", fill="none", width=1.2):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{col}" stroke-width="{width}"/>'


def _svg(w, h, title, parts):
    return "".join([_SVG_OPEN.format(w=w, h=h), _title(w, title)] + parts + ["</svg>"])


def _flow(x, y, w, h, steps, gap=16, cols=None):
    """Vertical chain of boxes joined by arrows."""
    out = []
    for i, s in enumerate(steps):
        yy = y + i * (h + gap)
        c = cols[i] if cols else "#60a5fa"
        out.append(_box(x, yy, w, h, s, c))
        if i:
            out.append(_arr(x + w / 2, yy - gap, x + w / 2, yy - 1))
    return "".join(out)


# ---------------------------------------------------------------- DMR Chapter 14

def _svg_r14_tomo():
    p = [_panel(24, 50, 540, 370, "TUBE AND FILM MOVE IN OPPOSITE DIRECTIONS ABOUT THE FULCRUM")]
    p += [_rect(120, 92, 46, 22, _Y, "#3a2f10"), _t(143, 107, "Tube 1", "#fde68a"), _rect(420, 92, 46, 22, _V, "#241f45"), _t(443, 107, "Tube 2", "#ddd6fe")]
    p += [_arr(180, 103, 405, 103, _Y)]
    p += [f'<ellipse cx="293" cy="235" rx="150" ry="75" fill="#17233f" stroke="{_G}"/>', _line(143, 235, 443, 235, _GREEN, True), _t(500, 239, "plane of", "#6ee7b7"), _t(500, 252, "interest", "#6ee7b7")]
    p += [_line(143, 114, 443, 356, _Y), _line(443, 114, 143, 356, _V)]
    p += [_circ(293, 185, 6, _RED, _RED), _t(293, 175, "T (top)", "#fca5a5"), _circ(293, 235, 7, _GREEN, _GREEN), _t(372, 229, "C (fulcrum)", "#6ee7b7"), _circ(293, 285, 6, "#60a5fa", "#60a5fa"), _t(293, 304, "B (bottom)", "#93c5fd")]
    p += [_line(410, 356, 480, 356, _Y, False, 5), _t(445, 376, "Film 1", "#fde68a"), _line(108, 356, 178, 356, _V, False, 5), _t(143, 376, "Film 2", "#ddd6fe"), _arr(400, 370, 190, 370, _V)]
    p += [_t(293, 404, "C stays constant on the film = sharp; T and B change places = blurred", _W)]
    p += [_panel(584, 50, 292, 370, "ANGLE AND LAYER THICKNESS")]
    p += [_path("M700 100 L730 180 L760 100", _Y), _rect(640, 168, 180, 40, _GREEN, "#0f3b33"), _t(730, 192, "Small angle: thick layer", _W)]
    p += [_path("M640 250 L730 320 L820 250", _Y), _rect(640, 313, 180, 14, _GREEN, "#0f3b33"), _t(730, 345, "Wide angle: thin layer", _W)]
    p += [_t(730, 376, "Compound movement blurs best"), _t(730, 394, "Linear movement leaves parasite lines")]
    return _svg(900, 440, "PRINCIPLE OF CONVENTIONAL TOMOGRAPHY (DMR p272-273)", p)


def _svg_r14_ct():
    p = [_panel(24, 50, 420, 370, "GANTRY (APERTURE USUALLY 70 cm)")]
    p += [_circ(234, 240, 150, _G, "#17233f", 2), _circ(234, 240, 95, _G, "#0b1329", 2)]
    p += [_rect(212, 100, 44, 26, _Y, "#3a2f10"), _t(234, 117, "Tube", "#fde68a")]
    p += [f'<polygon points="234,126 150,345 318,345" fill="{_Y}" fill-opacity="0.13" stroke="{_Y}" stroke-dasharray="4,3"/>']
    p += [f'<ellipse cx="234" cy="235" rx="52" ry="62" fill="#24365e" stroke="{_W}"/>', _t(234, 239, "Patient", _W)]
    p += [_path("M140 338 Q234 392 328 338", _GREEN, 9), _t(234, 401, "Detector arc (tube to detector 110 cm)", "#6ee7b7")]
    p += [_path("M75 130 A190 190 0 0 1 120 88", _V), _t(82, 82, "Rotates", "#ddd6fe"), _t(234, 415, "Tilt plus or minus 30 degrees for coronal images")]
    p += [_panel(464, 50, 412, 370, "FROM BEAM TO PICTURE")]
    p += [_flow(530, 84, 280, 40, ["Collimated beam sets slice thickness", "Detector: X-ray to electric signal", "Amplified, converted to digital pulses", "Computer reconstructs 512 x 512 matrix", "Gray scale image on the console"], 18, [_Y, _GREEN, "#60a5fa", "#60a5fa", _V])]
    p += [_t(670, 390, "Scintillation: sodium iodide, caesium iodide. Gas: xenon 20-30 atm"), _t(670, 408, "Tube 80-140 kV, 20-60 kW, focal spot 0.6-1.2 sq. mm")]
    return _svg(900, 440, "THE CT SYSTEM (DMR p274-277)", p)


def _svg_r14_param():
    p = [_panel(24, 50, 420, 370, "INCREMENT (10 mm SLICES)")]
    for i in range(6):
        p.append(_rect(70 + i * 52, 90, 52, 60, "#60a5fa", "#1e3a6e"))
    p += [_t(226, 172, "Increment 10 mm: contiguous slices", _W)]
    for i in range(9):
        p.append(f'<rect x="{70 + i * 26}" y="{200 + (i % 2) * 22}" width="52" height="60" fill="{_V}" fill-opacity="0.28" stroke="{_V}"/>')
    p += [_t(226, 304, "Increment 5 mm: 50 percent overlap", _W), _t(226, 330, "Clinically useful overlap 30-50 percent"), _t(226, 348, "Lower noise, small structures easier to see"), _t(226, 372, "Spiral CT: overlap chosen afterwards, no extra dose", "#6ee7b7"), _t(226, 390, "Sequential CT: overlap increases the dose", "#fca5a5")]
    p += [_panel(464, 50, 412, 370, "PITCH = TABLE FEED PER ROTATION / COLLIMATION")]

    def helix(x0, y, step, n, col):
        d = f"M{x0} {y}"
        for i in range(n):
            x = x0 + i * step
            d += f" C{x + step * .1:.0f} {y - 55} {x + step * .55:.0f} {y - 55} {x + step * .5:.0f} {y} S{x + step:.0f} {y + 55} {x + step:.0f} {y}"
        return _path(d, col, 2.4)
    p += [helix(500, 140, 38, 9, _Y), _t(670, 208, "Small feed: more rotations, slower", _W), helix(500, 262, 85, 4, _GREEN), _t(670, 330, "Large feed: fewer rotations, faster, less dose", _W)]
    p += [_t(670, 358, "Good quality: pitch 1 to 2", _Y, 11, "middle", 700), _t(670, 378, "Rotation 0.4 s; mAs = mA x rotation time"), _t(670, 396, "Too large a feed impairs image quality", "#fca5a5")]
    return _svg(900, 440, "INCREMENT AND PITCH IN SPIRAL CT (DMR p278-279)", p)


def _svg_r14_hu():
    p = [_panel(24, 50, 560, 370, "HOUNSFIELD SCALE (TABLE 14.1)")]
    p += ['<defs><linearGradient id="r14hu" x1="0" x2="1"><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#fff"/></linearGradient></defs>', f'<rect x="50" y="150" width="508" height="34" fill="url(#r14hu)" stroke="{_G}"/>']
    marks = [(50, "Air", "-1000"), (108, "Lung", "-300"), (166, "Fat", "-90"), (224, "Water", "0"), (282, "Muscle", "35-70"), (340, "Trabecular", "300-500"), (408, "Cortical", "600-3000"), (482, "Dentine", "1600-2400"), (554, "Enamel", "2500-3000")]
    for i, (x, a, b) in enumerate(marks):
        up = i % 2 == 0
        y = 138 if up else 200
        an = "start" if i == 0 else ("end" if i == 8 else "middle")
        p += [_line(x, 184 if not up else 150, x, 190 if not up else 143, _Y), _t(x, y - 14 if up else y + 4, a, _W, 10, an, 700), _t(x, y - 2 if up else y + 17, b, _Y, 9.5, an)]
    p += [_path("M224 245 L224 255 L408 255 L408 245", _GREEN), _t(316, 288, "WINDOW WIDTH = range of CT numbers shown", "#6ee7b7", 10.5, "middle", 700), _arr(316, 274, 316, 257, _V), _t(316, 308, "WINDOW LEVEL = usually its center (violet arrow)", "#ddd6fe", 10.5, "middle", 700)]
    p += [_t(304, 336, "Wide window: less contrast. Narrow window: high contrast, noisier"), _t(304, 362, "H = 1000 x (mu tissue - mu water) / mu water", _Y, 12, "middle", 700), _t(304, 392, "Marks are in order, not drawn to scale", _G)]
    p += [_panel(604, 50, 272, 200, "PIXEL AND VOXEL")]
    p += [_rect(640, 100, 34, 34, "#60a5fa", "#1e3a6e"), _t(657, 152, "Pixel", _W), _t(657, 166, "about 0.1 mm")]
    p += [f'<polygon points="740,110 830,110 846,94 756,94" fill="#2b4d8c" stroke="#60a5fa"/><rect x="740" y="110" width="90" height="28" fill="#1e3a6e" stroke="#60a5fa"/><polygon points="830,110 846,94 846,122 830,138" fill="#16305e" stroke="#60a5fa"/>', _t(790, 156, "Voxel", _W), _t(790, 170, "length 1 to 2 mm")]
    p += [_t(740, 200, "Two densities in one voxel are averaged:"), _t(740, 215, "partial volume effect", _Y, 10.5, "middle", 700)]
    p += [_panel(604, 262, 272, 158, "BONE QUALITY (TABLE 14.2)")]
    for i, (a, b) in enumerate([("D1", "1250"), ("D2", "850-1250"), ("D3", "350-850"), ("D4", "150-350"), ("D5", "below 150")]):
        p += [_rect(640, 294 + i * 23, 26, 16, _G, ["#f8fafc", "#cbd5e1", "#94a3b8", "#64748b", "#334155"][i]), _t(690, 307 + i * 23, a, _W, 11, "middle", 700), _t(780, 307 + i * 23, b + " HU", _Y, 11)]
    return _svg(900, 440, "HOUNSFIELD UNITS, WINDOWING, PIXEL AND VOXEL (DMR p282-284)", p)


def _svg_r14_gen():
    p = [_panel(24, 50, 420, 400, "IMAGE GENERATION")]
    p += [_flow(74, 84, 320, 38, ["Needle-like beam scans the object linearly", "Attenuation profile (projection) recorded", "Rotate by a small angle; repeat through 180 degrees"], 16)]
    p += [_arr(160, 230, 130, 262), _arr(310, 230, 340, 262)]
    p += [_box(44, 264, 178, 44, "Simple back projection", _RED), _box(248, 264, 178, 44, "High-pass filter (kernel)|= convolution", _GREEN), _arr(133, 308, 133, 340, _RED), _arr(337, 308, 337, 340, _GREEN), _box(44, 342, 178, 40, "BLURRED image", _RED), _box(248, 342, 178, 40, "Back project: SHARP image", _GREEN)]
    p += [_t(234, 412, "Kernel gives overshoot and undershoot at the edges"), _t(234, 430, "Blur of simple back projection shows after 3 projections")]
    p += [_panel(464, 50, 412, 400, "CT ARTIFACTS")]
    p += [_box(484, 86, 176, 34, "SYSTEM RELATED", _Y), _box(680, 86, 176, 34, "PATIENT RELATED", _V)]
    p += [_flow(484, 140, 176, 58, ["X-ray tube|ageing, damaged anode", "Detectors|alignment, calibration", "Operator|wrong size wedges"], 14, [_Y] * 3), _flow(680, 140, 176, 58, ["Motion|heart, breathing, peristalsis", "High density|fillings, clips, hair pins", "Poor positioning|off the isocentre"], 14, [_V] * 3)]
    p += [_t(670, 380, "Rings: rotating system misaligned (p276)", _W), _t(670, 398, "Streaks: translate/rotate system misaligned; metal", _W), _t(670, 422, "Bolus material makes the subject circular", "#6ee7b7")]
    return _svg(900, 470, "CT IMAGE GENERATION AND ARTIFACTS (DMR p285-286)", p)


def _svg_r14_generations():
    p = []
    data = [("FIRST: rotate translate", "1-2 detectors, pencil beam", "2.5 min"), ("SECOND: rotate translate", "3-52 detectors, fan 3-10 degrees", "10 sec"), ("THIRD: rotate-rotate", "256-1000 detectors, fan 50-55 degrees", "0.5 sec, ring artifact"), ("FOURTH: rotate-fixed", "600-4800 stationary detectors", "1 sec, streak artifact")]
    for i, (h, a, b) in enumerate(data):
        x = 20 + i * 218
        cx = x + 104
        p.append(_panel(x, 50, 208, 330, h))
        p.append(f'<ellipse cx="{cx}" cy="205" rx="38" ry="46" fill="#24365e" stroke="{_W}"/>')
        if i < 3:
            p += [_rect(cx - 13, 92, 26, 18, _Y, "#3a2f10")]
        if i == 0:
            p += [_line(cx, 110, cx, 292, _Y, False, 3), _rect(cx - 7, 292, 14, 12, _GREEN, "#0f3b33"), _arr(cx - 60, 100, cx - 20, 100, _V), _arr(cx - 60, 298, cx - 20, 298, _V)]
        elif i == 1:
            p += [f'<polygon points="{cx},110 {cx - 20},292 {cx + 20},292" fill="{_Y}" fill-opacity="0.25" stroke="{_Y}"/>'] + [_rect(cx - 24 + k * 10, 292, 8, 12, _GREEN, "#0f3b33") for k in range(5)] + [_arr(cx - 70, 100, cx - 20, 100, _V), _arr(cx - 78, 298, cx - 30, 298, _V)]
        elif i == 2:
            p += [f'<polygon points="{cx},110 {cx - 70},276 {cx + 70},276" fill="{_Y}" fill-opacity="0.18" stroke="{_Y}"/>', _path(f"M{cx - 74} 276 Q{cx} 326 {cx + 74} 276", _GREEN, 8), _path(f"M{cx + 60} 120 A95 95 0 0 1 {cx + 88} 170", _V), _path(f"M{cx - 60} 306 A95 95 0 0 1 {cx - 92} 256", _V)]
        else:
            p += [f'<circle cx="{cx}" cy="205" r="92" fill="none" stroke="{_GREEN}" stroke-width="8" stroke-dasharray="7,3"/>', _rect(cx - 11, 124, 22, 14, _Y, "#3a2f10"), f'<polygon points="{cx},138 {cx - 50},280 {cx + 50},280" fill="{_Y}" fill-opacity="0.18" stroke="{_Y}"/>', _path(f"M{cx + 20} 130 A75 75 0 0 1 {cx + 62} 162", _V)]
        p += [_t(cx, 340, a, _W, 9.5), _t(cx, 358, b, _Y, 10, "middle", 700)]
    p += [_t(450, 402, "Yellow = X-ray tube and beam; green = detectors; violet = movement", _G), _t(450, 420, "Fifth: electron beam, 1284 detectors, 33 ms. All current scanners are of the third generation design.", _W, 10.5)]
    return _svg(900, 440, "GENERATIONS OF CT SCANNERS (DMR p286-288)", p)


def _svg_r14_3d():
    p = [_panel(24, 50, 852, 150, "ONE VIRTUAL BEAM THROUGH FOUR VOXELS (ILLUSTRATIVE VALUES)")]
    p += [_t(80, 138, "Viewer", _W), _arr(110, 134, 800, 134, _Y)]
    for i, (hu, f) in enumerate([(40, "#334155"), (180, "#64748b"), (90, "#475569"), (900, "#f1f5f9")]):
        p += [_rect(220 + i * 140, 104, 60, 60, _W, f), _t(250 + i * 140, 138, f"{hu} HU", "#0b1329" if i == 3 else _W, 11, "middle", 700)]
    p += [_t(450, 188, "front of the volume on the left, back on the right", _G)]
    d = [("SHADED SURFACE DISPLAY", ["Threshold, for example 150 HU", "Shows 180 HU: first above threshold", "Density information is lost", "Hardly suitable for diagnosis"], _RED), ("MAXIMUM INTENSITY PROJECTION", ["Shows 900 HU: highest density", "Front or back does not matter", "Calcification and contrast separate", "MinIP: lowest, bronchial tree"], _Y), ("VOLUME RENDERING", ["Uses all weighted values", "Opacity and color to each CT number", "Entire Hounsfield scale", "Perspective form = virtual endoscopy"], _GREEN)]
    for i, (h, ls, c) in enumerate(d):
        x = 24 + i * 289
        p.append(_panel(x, 216, 274, 170, h))
        for k, s in enumerate(ls):
            p.append(_t(x + 137, 268 + k * 28, s, c if k == 1 and i < 2 or k == 0 and i == 2 else "#cbd5e1", 11))
    p += [_t(450, 412, "Interpolation first turns each rectangular voxel into cuboidal voxels (cuberilles), so any plane can be shown", _W, 10.5)]
    return _svg(900, 430, "SSD, MIP AND VRT COMPARED (DMR p290-293)", p)


def _svg_r14_dentascan():
    p = [_panel(24, 50, 480, 370, "AXIAL IMAGE AT THE LEVEL OF THE ROOTS")]
    p += [_path("M90 370 Q90 110 264 110 Q438 110 438 370", _W, 2), _path("M160 370 Q160 180 264 180 Q368 180 368 370", _W, 2)]
    p += [_path("M125 370 Q125 145 264 145 Q403 145 403 370", _Y, 3), _path("M112 370 Q112 130 264 130 Q416 130 416 370", "#60a5fa", 1.3, "none", True), _path("M140 370 Q140 160 264 160 Q388 160 388 370", "#60a5fa", 1.3, "none", True)]
    for a in [(84, 330, 166, 330), (88, 280, 172, 292), (104, 215, 184, 248), (150, 148, 206, 208), (214, 108, 234, 190), (314, 108, 294, 190), (378, 148, 322, 208), (424, 215, 344, 248), (440, 280, 356, 292), (444, 330, 362, 330)]:
        p.append(_line(*a, _GREEN, False, 2))
    p += [_t(264, 270, "Yellow: curved center line", "#fde68a", 11), _t(264, 290, "Blue: panoramic planes, 5 to 7", "#93c5fd", 11), _t(264, 310, "Green: paraxial cuts, perpendicular", "#6ee7b7", 11), _t(264, 406, "1 mm slices, bone algorithm, 15 cm FOV, 512 x 512, 140 kV, 70 mA")]
    p += [_panel(524, 50, 352, 370, "ONE PARAXIAL (CROSS-SECTIONAL) IMAGE")]
    p += [_path("M650 130 Q700 100 750 130 L765 260 Q760 340 700 345 Q640 340 635 260 Z", _W, 5, "#17233f"), _circ(700, 295, 12, _Y, "#3a2f10"), _t(700, 320, "canal", "#fde68a")]
    p += [_arr(800, 200, 800, 112, _GREEN), _arr(800, 200, 800, 282, _GREEN), _t(812, 200, "height", "#6ee7b7", 10, "start"), _arr(700, 172, 646, 172, _V), _arr(700, 172, 754, 172, _V), _t(700, 164, "width", "#ddd6fe")]
    p += [_t(700, 372, "Height and width = bone quantity", _W), _t(700, 389, "Resorption = bone volume; bone and fat = quality", _W), _t(700, 406, "Best for vertical root fracture", _Y)]
    return _svg(900, 440, "DENTASCAN REFORMATTING (DMR p293-295)", p)


def _svg_r14_cbct():
    p = [_panel(24, 50, 416, 370, "CONVENTIONAL CT: FAN BEAM"), _panel(460, 50, 416, 370, "CBCT: CONE BEAM")]
    p += [_rect(212, 84, 40, 22, _Y, "#3a2f10"), f'<polygon points="232,106 132,262 332,262" fill="{_Y}" fill-opacity="0.16" stroke="{_Y}"/>', f'<ellipse cx="232" cy="192" rx="46" ry="36" fill="#24365e" stroke="{_W}"/>', _path("M126 262 Q232 306 338 262", _GREEN, 8), _t(232, 306, "Row of detectors in an arc")]
    p += [_rect(648, 84, 40, 22, _Y, "#3a2f10"), f'<polygon points="668,106 578,246 758,246" fill="{_Y}" fill-opacity="0.16" stroke="{_Y}"/>', f'<ellipse cx="668" cy="246" rx="90" ry="20" fill="{_Y}" fill-opacity="0.12" stroke="{_Y}"/>', f'<ellipse cx="668" cy="186" rx="42" ry="34" fill="#24365e" stroke="{_W}"/>', f'<polygon points="560,250 750,250 780,284 590,284" fill="#0f3b33" stroke="{_GREEN}"/>', _t(668, 306, "Two-dimensional sensor")]
    for i, (a, b) in enumerate([("150 kVp, 200 mA; 1 slice per second", "80 kVp, 5 mA; 12-24 seconds"), ("Slice usually 1-2 mm", "Slice 0.1 mm; voxel 0.1-0.5 mm"), ("Higher contrast, soft tissue", "Lower contrast, hard tissue well seen"), ("Dose: reference", "Dose: 3-20 percent of CT"), ("Dearer, costly service", "360 pulsed projections; about 2 lp/mm")]):
        p += [_t(232, 330 + i * 19, a, _Y if i == 3 else _W, 10.5), _t(668, 330 + i * 19, b, _Y if i == 3 else _W, 10.5)]
    return _svg(900, 440, "FAN BEAM CT AGAINST CONE BEAM CT (DMR p295-297)", p)


def _svg_r14_tact():
    p = [_panel(24, 50, 560, 370, "SIX STEPS OF A TACT SLICE")]
    st = ["1. Identify the fiducial point|on each projection", "2. Compute the center|of gravity of the points", "3. Join each point to|the center of gravity", "4. Choose the slice as a|fraction of the depth", "5. Shift each projection|by that fraction", "6. Average all the|shifted images"]
    for i, s in enumerate(st):
        x, y = 54 + (i % 2) * 260, 90 + (i // 2) * 100
        p.append(_box(x, y, 232, 54, s, _GREEN if i == 5 else "#60a5fa", 11))
        if i % 2 == 0:
            p.append(_arr(x + 232, y + 27, x + 258, y + 27))
        elif i < 5:
            p.append(_arr(x, y + 54, 290, y + 98))
    p += [_t(304, 384, "Based on optical aperture theory; three iterations are optimal", _Y, 11), _t(304, 404, "Geometry is worked out after acquisition, unlike tomosynthesis")]
    p += [_panel(604, 50, 272, 370, "SPECT/CT AND PET/CT")]
    p += [_box(640, 90, 200, 48, "SPECT or PET|function (physiology)", _Y, 11), _t(740, 162, "+", _W, 20, "middle", 700), _box(640, 176, 200, 48, "X-ray CT|anatomy, attenuation map", "#60a5fa", 11), _arr(740, 224, 740, 262), _box(640, 264, 200, 48, "Blended image|activity placed on anatomy", _GREEN, 11)]
    p += [_t(740, 346, "Single patient couch"), _t(740, 364, "Low resolution CT: attenuation correction only"), _t(740, 382, "16-slice helical CT: diagnostic")]
    return _svg(900, 440, "TACT AND HYBRID SCANNERS (DMR p299-300)", p)


REGISTRY = {
    "rad_r14_conventional_tomography": _svg_r14_tomo,
    "rad_r14_ct_principle_equipment": _svg_r14_ct,
    "rad_r14_ct_scan_parameters_dose": _svg_r14_param,
    "rad_r14_ct_display_hounsfield": _svg_r14_hu,
    "rad_r14_ct_generation_artifacts": _svg_r14_gen,
    "rad_r14_ct_generations": _svg_r14_generations,
    "rad_r14_three_dimensional_ct": _svg_r14_3d,
    "rad_r14_dentascan": _svg_r14_dentascan,
    "rad_r14_cone_beam_ct": _svg_r14_cbct,
    "rad_r14_tact_hybrid_glossary": _svg_r14_tact,
}

LAYMAN_ANALOGIES = {
    "rad_r14_conventional_tomography": {"title": "Watching One Fence Post From a Moving Car", "analogy": "Keep your eyes on one post as you drive past and it stays sharp while the hedge in front and the hills behind smear away. The post is the fulcrum; everything nearer or farther is blurred."},
    "rad_r14_ct_principle_equipment": {"title": "Slicing a Loaf Instead of Squashing It", "analogy": "A plain radiograph squashes the whole loaf flat and you try to find a raisin in it. CT cuts the loaf into slices and shows each slice on its own."},
    "rad_r14_ct_scan_parameters_dose": {"title": "Peeling an Apple in One Spiral", "analogy": "Pitch is how fast you move the knife along the apple as you peel. Move slowly and the peel overlaps; move quickly and you finish sooner but may leave gaps."},
    "rad_r14_ct_display_hounsfield": {"title": "A Thermometer for Density", "analogy": "Hounsfield units work like a thermometer with water at zero: air is far below, bone far above. Windowing is zooming in on one part of the thermometer so that small differences there become visible."},
    "rad_r14_ct_generation_artifacts": {"title": "Guessing a Statue From its Shadows", "analogy": "Shine a torch at a statue from every side and record each shadow; put the shadows back together and you recover its shape. Without sharpening each shadow first, the result is a smudge."},
    "rad_r14_ct_generations": {"title": "From One Torch to a Ring of Eyes", "analogy": "First generation is one torch and one eye stepping round the room; third is a torch with a wide row of eyes walking round together; fourth is a torch walking inside a full ring of eyes that stay still."},
    "rad_r14_three_dimensional_ct": {"title": "Three Ways to Look Into a Glass Box", "analogy": "SSD shows only the first solid thing you meet, MIP shows only the brightest thing wherever it is, and VRT tints everything like coloured glass so you see all of it at once."},
    "rad_r14_dentascan": {"title": "Unrolling a Curved Street", "analogy": "The jaw is a curved street. Dentascan draws a line down its middle, straightens it into a panoramic view, and cuts across it like a surveyor at each house number."},
    "rad_r14_cone_beam_ct": {"title": "A Torch Cone Instead of a Slit", "analogy": "CT sweeps a thin slit of light slice by slice; CBCT shines a whole cone and photographs the head once at each degree of the circle, so one turn is enough."},
    "rad_r14_tact_hybrid_glossary": {"title": "Weather Map Over a Road Map", "analogy": "The nuclear scan is the weather map showing where the storm is; the CT is the road map. Lay one on the other and you know which street the storm is over."},
}

FLASHCARDS = {
    "rad_r14_conventional_tomography": [
        {"q": "Fulcrum in tomography?", "a": "The plane of interest about which tube and film move in opposite directions (p272)."},
        {"q": "Angle and layer thickness?", "a": "Wide angle = thin layer; small angle = thick layer (p272)."},
        {"q": "Parasite lines?", "a": "Streaks of a linear tomogram from objects outside the focal plane (p272)."},
        {"q": "Best blurring movement?", "a": "Compound: circular, spiral, hypocycloidal, trispiral (p273)."}],
    "rad_r14_ct_principle_equipment": [
        {"q": "Gantry aperture and tilt?", "a": "Usually 70 cm; plus or minus 30 degrees (p275)."},
        {"q": "Tube voltage and power?", "a": "80-140 kV, 20-60 kW (p276)."},
        {"q": "Detector types?", "a": "Scintillation (sodium iodide, caesium iodide); gas ionization (xenon 20-30 atm) (p276)."},
        {"q": "Source to detector distance?", "a": "Usually 110 cm (p276)."},
        {"q": "Exposure arc?", "a": "180 to 360 degrees (p274)."}],
    "rad_r14_ct_scan_parameters_dose": [
        {"q": "Pitch formula?", "a": "Table feed per rotation / collimation; good quality 1 to 2 (p278)."},
        {"q": "Useful overlap?", "a": "30-50 percent (p278)."},
        {"q": "Reid's base line?", "a": "Lower border of the orbits to the superior border of the external auditory meatus (p280)."},
        {"q": "Fasting before CT?", "a": "4 hours (p280)."},
        {"q": "CARE Dose saving?", "a": "As much as 56 percent (p281)."}],
    "rad_r14_ct_display_hounsfield": [
        {"q": "Air, water, dense bone?", "a": "-1000, 0, +1000 (p282)."},
        {"q": "D2 bone?", "a": "850-1250 HU (p282)."},
        {"q": "Partial volume effect?", "a": "The voxel shows the average of two densities (p282)."},
        {"q": "Window width?", "a": "Range of CT numbers displayed; wider = less contrast (p283-284)."},
        {"q": "Voxel length?", "a": "About 1 to 2 mm (p282)."}],
    "rad_r14_ct_generation_artifacts": [
        {"q": "Convolution?", "a": "High-pass filtering of each profile before back projection (p285)."},
        {"q": "Two groups of artifacts?", "a": "System related and patient related (p285)."},
        {"q": "Bolus material?", "a": "Makes the subject circular for reconstruction (p286)."},
        {"q": "Smallest density difference?", "a": "Less than 1 percent (p286)."}],
    "rad_r14_ct_generations": [
        {"q": "Third generation?", "a": "Rotate-rotate, 256-1000 detectors, 0.5 sec, ring artifacts (p286-287)."},
        {"q": "Fourth generation?", "a": "Rotate-fixed, 600-4800 detectors, 1 sec, streak artifacts (p286, p288)."},
        {"q": "Enablers of helical CT?", "a": "Slip rings and the switched mode power supply (p289)."},
        {"q": "First multislice CT?", "a": "CT TWIN, Elscint, 1993 (p289)."},
        {"q": "Dual source CT?", "a": "Siemens, RSNA 2005; dual energy imaging (p289)."}],
    "rad_r14_three_dimensional_ct": [
        {"q": "SSD threshold example?", "a": "150 HU; density information lost (p291)."},
        {"q": "MIP shows?", "a": "The highest density voxel along the beam (p291-292)."},
        {"q": "VRT assigns?", "a": "Opacity and color to each CT number (p292)."},
        {"q": "Virtual endoscopy?", "a": "Perspective volume rendering of cavities (p292-293)."}],
    "rad_r14_dentascan": [
        {"q": "Developed by?", "a": "Schwarz, 1987 (p293)."},
        {"q": "Scan parameters?", "a": "1 mm slices, bone algorithm, 15 cm FOV, 512 x 512, 140 kV, 70 mA (p293)."},
        {"q": "Best for which fracture?", "a": "Vertical root fracture (p295)."},
        {"q": "Bone quantity?", "a": "Height and bucco-lingual dimension of the ridge (p295)."}],
    "rad_r14_cone_beam_ct": [
        {"q": "Dose against CT?", "a": "3-20 percent (p297)."},
        {"q": "Exposure factors?", "a": "80 kVp, 5 mA, 12-24 seconds (p297)."},
        {"q": "Number of projections?", "a": "360 (p295)."},
        {"q": "Slice thickness?", "a": "0.1 mm against 1-2 mm in CT (p297)."}],
    "rad_r14_tact_hybrid_glossary": [
        {"q": "TACT theory?", "a": "Optical aperture theory (p299)."},
        {"q": "Iterations?", "a": "Three appear optimal (p299)."},
        {"q": "Why SPECT/CT?", "a": "Attenuation maps and physiology placed on anatomy (p299)."},
        {"q": "Prone position?", "a": "Ventral surface against the bed (p300)."}],
}
