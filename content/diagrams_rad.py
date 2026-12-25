# -*- coding: utf-8 -*-
"""
Original inline SVG schematics, analogies and flashcards for Part B Radiology, DMR Reference Chapters 14 to 20 and 36.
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


def _keep(shapes):
    """These shapes keep their colour on white paper too: here it says something (a film, a lesion on a film, black pigment)."""
    for tag in ("path", "ellipse", "rect", "circle"):
        shapes = shapes.replace(f"<{tag} ", f'<{tag} data-keep="" ')
    return shapes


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


# ---------------------------------------------------------------- DMR Chapter 15

def _spin(x, y, ang, col="#60a5fa", r=11):
    import math
    dx, dy = math.sin(math.radians(ang)) * 21, -math.cos(math.radians(ang)) * 21
    return _arr(x - dx, y - dy, x + dx, y + dy, col, 1.8) + _circ(x, y, r - 3, col, "#13223e")


def _svg_r15_principle():
    p = []
    heads = ["1. NO FIELD", "2. IN THE FIELD (B0)", "3. RF PULSE AT 90 DEGREES", "4. RELAXATION"]
    for i, h in enumerate(heads):
        p.append(_panel(20 + i * 217, 50, 209, 330, h))
    for (x, y, a) in [(60, 115, 40), (125, 110, 200), (190, 125, 95), (70, 185, 300), (135, 190, 150), (192, 195, 20)]:
        p.append(_spin(x, y, a))
    p += [_t(124, 250, "Randomly oriented", _W), _t(124, 268, "Net magnetic force = 0", "#fca5a5"), _t(124, 300, "Body about 70 percent water;"), _t(124, 316, "hydrogen = solitary proton")]
    for i in range(5):
        p.append(_spin(265 + i * 28, 120, 0, _GREEN))
    for i in range(3):
        p.append(_spin(293 + i * 28, 185, 180, _RED))
    p += [_t(341, 160, "Parallel (lower energy)", "#6ee7b7"), _t(341, 225, "Antiparallel (higher energy)", "#fca5a5"), _arr(300, 300, 300, 242, _Y, 4), _t(365, 268, "Net vector", "#fde68a"), _t(365, 283, "(slight excess)", "#fde68a"), _t(341, 322, "Field 0.5-1.5 T"), _t(341, 340, "63.9 MHz at 1.5 T")]
    p += [_line(510, 240, 510, 110, _G, True), _line(510, 240, 630, 240, _G, True), _arr(510, 240, 510, 135, _Y, 2), _arr(510, 240, 612, 240, _RED, 4), _path("M516 145 Q600 150 607 225", _V), _t(604, 150, "tips", "#ddd6fe"), _t(502, 122, "z", _G), _t(630, 258, "x-y plane", _G), _t(558, 292, "Radio waves at the", _W), _t(558, 308, "Larmor frequency", _W), _t(558, 326, "pulsed by the body coil")]
    p += [_path("M690 160 q6 -60 12 0 t12 0 q6 -44 12 0 t12 0 q6 -30 12 0 t12 0 q6 -18 12 0 t12 0 q6 -8 12 0 t12 0", _GREEN), _t(775, 215, "Energy released as a signal", _W), _t(775, 231, "(free induction decay)", "#6ee7b7"), _box(700, 250, 150, 30, "Receiver coil", _GREEN), _arr(775, 280, 775, 298), _box(700, 300, 150, 30, "Computer: MR image", _V)]
    p += [_t(450, 408, "Larmor frequency = gyromagnetic ratio x field strength (B0)", _Y, 13, "middle", 700)]
    return _svg(900, 440, "PRINCIPLE OF MRI (DMR p302-305)", p)


def _svg_r15_coils():
    p = [_panel(24, 50, 430, 370, "SCANNER IN CROSS-SECTION")]
    for r, c in [(152, _G), (124, _V), (96, _Y), (70, _GREEN)]:
        p.append(_circ(190, 245, r, c, "none", 12))
    p += [f'<ellipse cx="190" cy="245" rx="44" ry="32" fill="#24365e" stroke="{_W}"/>', _t(190, 249, "Patient", _W), _path("M160 212 Q190 200 220 212", _RED, 5)]
    for y, x2, s, c in [(105, 262, "Main magnet (B0)", _G), (150, 276, "Shim coils", _V), (195, 274, "Gradient coils x, y, z", _Y), (240, 260, "RF body coil", _GREEN)]:
        p += [_line(x2, y, 362, y, c), _t(366, y - 6, s.split(" ")[0], c, 10, "start", 700), _t(366, y + 8, " ".join(s.split(" ")[1:]), c, 10, "start")]
    p += [_line(220, 212, 362, 295, _RED), _t(366, 292, "Surface", "#fca5a5", 10, "start", 700), _t(366, 306, "coil", "#fca5a5", 10, "start")]
    p += [_panel(474, 50, 402, 370, "WHAT EACH PART DOES")]
    rows = [("Main magnet", "Permanent 0.3 T; resistive 0.6 T;", "superconducting above 0.5 T", _G), ("Shim coils", "Correct unevenness of the", "main field", _V), ("Gradient coils", "Spatial localization; thin", "slices of 3-10 mm", _Y), ("RF coils", "Transmit and receive;", "body 50-60 cm, head 28 cm", _GREEN), ("Surface coil", "High SNR for a local region;", "sensitivity not uniform", _RED)]
    for i, (a, b, c, col) in enumerate(rows):
        y = 86 + i * 64
        p += [_box(490, y, 120, 48, a, col), _t(626, y + 21, b, _W, 11, "start"), _t(626, y + 37, c, _W, 11, "start")]
    return _svg(900, 440, "MRI EQUIPMENT: MAGNET AND COILS (DMR p305-308)", p)


def _svg_r15_t1t2():
    p = [_panel(20, 50, 285, 240, "T1 RECOVERY (SPIN-LATTICE)"), _panel(315, 50, 285, 240, "T2 DECAY (SPIN-SPIN)"), _panel(610, 50, 270, 240, "TR AND TE")]
    p += [_line(55, 255, 290, 255), _line(55, 255, 55, 88), _path("M55 255 C85 120 130 105 285 102", _Y, 2.5), _path("M55 255 C140 200 210 170 285 160", "#60a5fa", 2.5), _t(150, 96, "Fat (T1 200-300 msec)", "#fde68a"), _t(232, 203, "Water (longest T1)", "#93c5fd"), _t(172, 276, "Time after the RF pulse")]
    p += [_line(350, 255, 585, 255), _line(350, 255, 350, 88), _path("M350 100 C420 170 500 200 582 210", "#60a5fa", 2.5), _path("M350 100 C365 220 420 245 520 252", _RED, 2.5), _t(490, 172, "T2 (molecular)", "#93c5fd"), _t(452, 222, "T2-star (faster)", "#fca5a5"), _t(467, 276, "Time")]
    p += [_t(700, 92, "Short TE", _W), _t(815, 92, "Long TE", _W)]
    for x, y, s, c in [(650, 100, "T1-|weighted", _Y), (764, 100, "Not used in|practice", _G), (650, 180, "Density|weighted", _GREEN), (764, 180, "T2-|weighted", "#60a5fa")]:
        p.append(_box(x, y, 104, 70, s, c))
    p += [_t(630, 130, "Short", _W), _t(630, 144, "TR", _W), _t(630, 210, "Long", _W), _t(630, 224, "TR", _W), _t(745, 272, "Short TR below 1000 ms, long above 1500 ms")]
    p += [_panel(20, 300, 860, 122, "SIGNAL OF TISSUES (T1W / T2W)")]
    for i, (a, b) in enumerate([("Fat", "Bright / Bright"), ("Water, CSF", "Dark / Bright"), ("Tumor", "Dark / Bright"), ("Inflammation", "Dark / Bright"), ("Muscle", "Dark / Dark"), ("Compact bone", "Dark / Dark"), ("Air", "None / None")]):
        p.append(_box(32 + i * 120, 336, 114, 50, a + "|" + b, _V, 10))
    p += [_t(450, 408, "T1 = fat image, shows anatomy. T2 = water image, shows disease.", _Y, 11.5, "middle", 700)]
    return _svg(900, 440, "T1 AND T2 RELAXATION AND WEIGHTING (DMR p308-311, p335)", p)


def _svg_r15_process():
    p = [_panel(24, 50, 300, 370, "FLIP ANGLE")]
    p += [_line(110, 300, 110, 95, _G), _line(110, 300, 290, 300, _G), _t(110, 88, "z (B0)", _G), _t(270, 318, "x-y plane", _G), _arr(110, 300, 110, 140, _Y, 3), _arr(110, 300, 220, 190, _GREEN, 3), _arr(110, 300, 265, 300, _RED, 3), _path("M110 200 A100 100 0 0 1 181 229", _V), _t(172, 197, "flip angle", "#ddd6fe"), _t(256, 184, "partial", "#6ee7b7"), _t(228, 290, "90 degrees", "#fca5a5"), _t(174, 350, "Stronger or longer pulse", _W), _t(174, 366, "= greater flip angle", _W), _t(174, 394, "Transverse part gives the FID signal")]
    p += [_panel(338, 50, 260, 370, "STEPS OF THE PROCESS")]
    p += [_flow(356, 84, 224, 42, ["Align nuclei in uniform field", "Disrupt with tuned RF pulses", "Localize position by gradients", "Read out signal after a set time", "Fourier transform: image"], 20, ["#60a5fa", _Y, _GREEN, "#60a5fa", _V])]
    p += [_panel(612, 50, 264, 370, "MAGNETIC SUSCEPTIBILITY")]
    for i, (a, b, c) in enumerate([("Diamagnetic", "Weakly repels: most tissues", _G), ("Paramagnetic", "Attracts: blood products", _GREEN), ("Superparamagnetic", "Stronger: hemosiderin", _Y), ("Ferromagnetic", "Stays magnetized: iron alloys", _RED)]):
        p.append(_box(628, 86 + i * 66, 232, 50, a + "|" + b, c))
    p += [_t(744, 366, "Cortical bone, calcification: no signal", "#fca5a5"), _t(744, 386, "Pulsatile flow: ghost artifacts"), _t(744, 404, "Fat and water: chemical shift bands")]
    return _svg(900, 440, "SIGNAL FACTORS AND THE MR IMAGING PROCESS (DMR p311-313)", p)


def _echo(x, y, col="#10b981", h=19):
    return _path(f"M{x - 24} {y} q4 -{h * 0.4:.0f} 8 0 q4 {h * 0.8:.0f} 8 0 q4 -{h * 2} 8 0 q4 {h * 2} 8 0 q4 -{h * 0.8:.0f} 8 0 q4 {h * 0.4:.0f} 8 0", col, 2)


def _svg_r15_sequences():
    p = []

    def pulse(x, y, s, col):
        hh = 52 if s == "180" else 34
        return _rect(x - 7, y - hh, 14, hh, col, "#13223e", 1.8) + _t(x, y - hh - 6, s, col, 11, "middle", 700)
    for i, (h, y) in enumerate([("SPIN-ECHO", 50), ("INVERSION-RECOVERY (STIR when TI is short)", 176), ("GRADIENT-ECHO", 302)]):
        p.append(_panel(24, y, 852, 120, h))
    p += [_line(60, 146, 600, 146), pulse(110, 146, "90", _Y), pulse(250, 146, "180", _RED), _echo(390, 146), _t(390, 104, "echo", "#6ee7b7"), _arr(180, 158, 112, 158, _G, 1), _arr(180, 158, 248, 158, _G, 1), _t(180, 168, "half TE", _G), _arr(320, 158, 252, 158, _G, 1), _arr(320, 158, 388, 158, _G, 1), _t(320, 168, "half TE", _G)]
    p += [_t(740, 100, "T2 decay; field unevenness cancelled", _W), _t(740, 120, "Vessels black (outflow effect)"), _t(740, 140, "Slow, motion sensitive", "#fca5a5")]
    p += [_line(60, 272, 600, 272), pulse(90, 272, "180", _RED), pulse(250, 272, "90", _Y), pulse(360, 272, "180", _RED), _echo(470, 272), _t(470, 230, "echo", "#6ee7b7"), _arr(170, 283, 92, 283, _G, 1), _arr(170, 283, 248, 283, _G, 1), _t(170, 293, "inversion time (TI)", _G)]
    p += [_t(740, 226, "T1 weighting or suppression of a tissue", _W), _t(740, 246, "STIR: TI about 150 ms suppresses"), _t(740, 266, "fat at 1.5 T", "#fde68a")]
    p += [_line(60, 384, 600, 384), pulse(110, 384, "RF", _Y), _rect(170, 384, 70, 22, _V, "#241f45"), _t(205, 399, "- gradient", "#ddd6fe"), _rect(240, 360, 130, 24, _GREEN, "#0f3b33"), _t(305, 376, "+ gradient", "#6ee7b7"), _echo(450, 384, _GREEN, 16), _t(450, 346, "echo", "#6ee7b7"), _t(205, 356, "dephase", _G), _t(305, 350, "rephase", _G)]
    p += [_t(740, 352, "No 180 degree pulse: very fast", _W), _t(740, 372, "T2-star decay; not compensated", "#fca5a5"), _t(740, 392, "Shows calcium and blood products")]
    return _svg(900, 440, "BASIC PULSE SEQUENCES (DMR p315-318)", p)


def _svg_r15_fast():
    p = [_panel(24, 50, 852, 170, "FAST SPIN-ECHO: ECHO TRAIN AFTER ONE EXCITATION")]
    p += [_line(60, 150, 840, 150), _rect(83, 116, 14, 34, _Y, "#13223e", 1.8), _t(90, 108, "90", _Y, 11)]
    for i in range(5):
        x = 170 + i * 135
        p += [_rect(x - 7, 98, 14, 52, _RED, "#13223e", 1.8), _t(x, 92, "180", _RED, 11), _echo(x + 67, 150, _GREEN, 24 - i * 4)]
    p += [_t(450, 200, "Acquisition time = TR x phase encoding steps x measurements / ETL (echo-train length)", _Y, 13, "middle", 700)]
    p += [_panel(24, 232, 400, 188, "FILLING OF K-SPACE")]
    for j, (x, s) in enumerate([(44, "Line by line"), (172, "Half (HASTE)"), (300, "Spiral")]):
        p += [_rect(x, 268, 104, 104, _G, "#13223e"), _t(x + 52, 390, s, _W)]
        for i in range(9):
            if j == 0 or (j == 1 and i < 5):
                p.append(_line(x + 6, 276 + i * 11, x + 98, 276 + i * 11, "#60a5fa"))
    p += [_path("M352 320 q8 -8 12 2 q0 16 -14 14 q-20 -4 -14 -24 q10 -20 32 -10 q20 14 8 38 q-18 22 -46 8 q-24 -20 -10 -50 q20 -26 52 -14", _V)]
    p += [_t(224, 410, "Middle of K-space decides the contrast (effective TE)")]
    p += [_panel(438, 232, 438, 188, "SPEED AND USE")]
    for i, (a, b) in enumerate([("SSFSE / HASTE", "1 s or less: myelography, urography, MRCP"), ("Fast gradient-echo", "2-3 s per slice: contrast inflow, abdomen"), ("Echo-planar", "70 ms, up to 128 echoes: functional imaging"), ("GRASE", "FSE + EPI: faster than FSE, T2 decay"), ("Spiral", "Real-time imaging of the heart")]):
        p += [_t(454, 280 + i * 27, a, "#fde68a", 11, "start", 700), _t(580, 280 + i * 27, b, _W, 11, "start")]
    return _svg(900, 440, "FAST PULSE SEQUENCES (DMR p318-320)", p)


def _svg_r15_contrast():
    p = [_box(330, 48, 240, 36, "MR contrast medium in the tissue", _V)]
    cols = [("1. PROTON DENSITY", "Fewer protons per voxel", "PFOB, barium sulphate,", "fatty emulsions", "Signal loss", _G), ("2. T1 AND T2 SHORTENED", "Protons relax faster", "Gadolinium, manganese,", "ferric solutions", "BRIGHT on T1 (positive)", _GREEN), ("3. SUSCEPTIBILITY", "Faster dephasing", "Iron oxide (SPIO):", "taken up by the RES", "DARK on T2 (negative)", _RED), ("4. FREQUENCY SHIFT", "Less measurable signal", "Dysprosium", "", "Not used clinically", _G)]
    for i, (h, a, b, c, d, col) in enumerate(cols):
        x = 24 + i * 215
        p += [_line(450, 84, x + 103, 108, _G), _panel(x, 108, 207, 160, h), _t(x + 103, 154, a, _W, 11), _t(x + 103, 180, b), _t(x + 103, 195, c), _box(x + 14, 214, 179, 38, d, col, 11)]
    p += [_panel(24, 282, 422, 138, "DOSE OF GADOLINIUM MEDIA")]
    for i, s in enumerate(["Intravenous 0.1-0.3 mmol/kg; 0.2 ml/kg of a 0.5 mol/L solution", "MR angiography: up to 0.5 mmol/kg", "Arthrography: ideal 2.0-2.5 mmol Gd/L (dilute 1:100 to 1:500)", "Plasma half-life about 90 min; excreted by the kidney"]):
        p.append(_t(40, 326 + i * 23, s, _W, 11, "start"))
    p += [_panel(454, 282, 422, 138, "SAFETY")]
    for i, s in enumerate(["Free Gd ion blocks calcium channels: bound to DTPA, DOTA", "Mild effects 1-2 percent: warmth, headache, nausea", "Anaphylactic shock about 1 in 50,000", "Relaxivity: R1 = 1/T1, R2 = 1/T2; higher value, lower dose"]):
        p.append(_t(470, 326 + i * 23, s, _W, 11, "start"))
    return _svg(900, 440, "HOW MR CONTRAST MEDIA WORK (DMR p320-324)", p)


def _svg_r15_groups():
    p = [_box(310, 46, 280, 34, "MR CONTRAST MEDIA: NINE GROUPS", _V, 12)]
    g = [("1. Extracellular", "Gd-DTPA (Magnevist)", "Most used; defective barrier", _GREEN), ("2. Blood-pool", "SPIO, USPIO, macromolecules", "Stay inside the vessels", _GREEN), ("3. Hepatocyte", "Mn-DPDP (Teslascan)", "Not taken up by metastases", _GREEN), ("4. RES specific", "Ferumoxides (Endorem)", "Normal liver dark, tumor bright", _GREEN), ("5. Lymph node", "Ferumoxtran (USPIO)", "24-36 hrs; normal node dark", _Y), ("6. Tumor-specific", "Metal porphyrins", "Photodynamic therapy; animals", _RED), ("7. Antigen-specific", "Emitter + spacer + antibody", "Animal experiments only", _RED), ("8. Hyperpolarized gas", "Helium-3, Xenon-129", "Pulmonary ventilation", "#60a5fa"), ("9. Compartment fillers", "Dilute Gd in joint; water", "Arthrography, bowel", "#60a5fa")]
    for i, (a, b, c, col) in enumerate(g):
        x, y = 24 + (i % 3) * 288, 98 + (i // 3) * 106
        p += [_rect(x, y, 276, 92, col, "#101a33", 1.8), _t(x + 138, y + 24, a, col, 13, "middle", 700), _t(x + 138, y + 50, b, _W, 11), _t(x + 138, y + 72, c, "#cbd5e1", 11)]
    p += [_t(450, 428, "Iron oxide: healthy liver and nodes turn dark; what stays bright is suspicious", _Y, 11.5, "middle", 700)]
    return _svg(900, 440, "GROUPS OF MR CONTRAST MEDIA (DMR p323-325)", p)


def _svg_r15_safety():
    p = []
    rows = [("STATIC FIELD", "Missile effect; pacemakers; implants: torque, heating", "Bar magnet test; screen every patient", _RED), ("GRADIENT FIELD", "Noise, muscle contraction, light flashes", "Hearing protection", _Y), ("RF FIELD", "Tissue heating; burns from conductive loops", "SAR in watts/kg; insulate wires, no loops", _Y), ("QUENCHING", "Helium escapes and replaces oxygen", "Oxygen monitor; evacuate at once", _RED), ("CLAUSTROPHOBIA", "Closed bore, long imaging time", "Air movement, patient education", "#60a5fa"), ("PREGNANCY", "Dividing cells, mainly first trimester", "Image only after the first trimester", _V)]
    p += [_t(110, 66, "Source", _ACCENT_TEXT, 12, "middle", 700), _t(385, 66, "Hazard", _ACCENT_TEXT, 12, "middle", 700), _t(725, 66, "Precaution", _ACCENT_TEXT, 12, "middle", 700)]
    for i, (a, b, c, col) in enumerate(rows):
        y = 78 + i * 50
        p += [_box(24, y, 172, 40, a, col, 11), _box(216, y, 340, 40, b, _G, 11), _arr(556, y + 20, 574, y + 20, _GREEN), _box(576, y, 300, 40, c, _GREEN, 11)]
    p += [_t(450, 396, "Below 2.0 T: no biological effect observed. Above 2.0 T: reversible fatigue, headache, hypotension", _Y, 12, "middle", 700), _t(450, 420, "Dental crowns and appliances cause artifacts; cortical bone gives no signal", "#cbd5e1", 11)]
    return _svg(900, 440, "MRI SAFETY (DMR p326-327)", p)


def _svg_r15_planes():
    p = [_panel(24, 50, 500, 370, "THE THREE BODY PLANES")]
    for i, (h, s) in enumerate([("Axial", "Right angles to the long axis"), ("Coronal", "Side to side"), ("Sagittal", "Front to back")]):
        cx = 108 + i * 166
        p += [f'<ellipse cx="{cx}" cy="215" rx="55" ry="75" fill="#17233f" stroke="{_W}" stroke-width="1.5"/>', _rect(cx - 16, 284, 32, 34, _W, "#17233f"), _t(cx, 345, h, "#fde68a", 13, "middle", 700), _t(cx, 365, s)]
    p += [f'<polygon points="30,228 80,205 190,205 150,228" fill="{_Y}" fill-opacity="0.4" stroke="{_Y}"/>']
    p += [f'<rect x="212" y="125" width="124" height="195" fill="{_GREEN}" fill-opacity="0.25" stroke="{_GREEN}"/>']
    p += [f'<polygon points="425,145 455,125 455,305 425,325" fill="{_V}" fill-opacity="0.45" stroke="{_V}"/>']
    p += [_t(274, 398, "First two views: head from the front; third: turned slightly")]
    p += [_panel(540, 50, 336, 370, "PIXEL AND VOXEL")]
    x0, y0, s = 600, 150, 40
    for i in range(5):
        p += [_line(x0 + i * s, y0, x0 + i * s, y0 + 4 * s, "#60a5fa"), _line(x0, y0 + i * s, x0 + 4 * s, y0 + i * s, "#60a5fa"), _line(x0 + i * s, y0, x0 + i * s + 36, y0 - 26, "#60a5fa")]
        p += [_line(x0 + 4 * s, y0 + i * s, x0 + 4 * s + 36, y0 + i * s - 26, "#60a5fa")]
    p += [_line(x0 + 36, y0 - 26, x0 + 4 * s + 36, y0 - 26, "#60a5fa"), _line(x0 + 4 * s + 36, y0 - 26, x0 + 4 * s + 36, y0 + 4 * s - 26, "#60a5fa")]
    p += [f'<rect x="{x0 + s}" y="{y0 + s}" width="{s}" height="{s}" fill="{_Y}" fill-opacity="0.6"/>', _t(708, 104, "Slice of tissue", "#93c5fd", 11)]
    p += [_t(708, 338, "Pixel: two-dimensional picture element", "#fde68a", 11), _t(708, 358, "Voxel: the same square with the slice depth", _W, 11), _t(708, 378, "Voxel too large: partial voluming", "#fca5a5", 11), _t(708, 398, "1 tesla = 10,000 gauss", _W, 11)]
    return _svg(900, 440, "MRI GLOSSARY: PLANES, PIXEL AND VOXEL (DMR p328-338)", p)


REGISTRY.update({
    "rad_r15_mri_principles": _svg_r15_principle,
    "rad_r15_mri_magnets_coils": _svg_r15_coils,
    "rad_r15_mri_relaxation_weighting": _svg_r15_t1t2,
    "rad_r15_mri_signal_factors_process": _svg_r15_process,
    "rad_r15_mri_basic_sequences": _svg_r15_sequences,
    "rad_r15_mri_fast_sequences": _svg_r15_fast,
    "rad_r15_mr_contrast_mechanism": _svg_r15_contrast,
    "rad_r15_mr_contrast_groups": _svg_r15_groups,
    "rad_r15_mri_safety_trends": _svg_r15_safety,
    "rad_r15_mri_glossary": _svg_r15_planes,
})

LAYMAN_ANALOGIES.update({
    "rad_r15_mri_principles": {"title": "Pushing a Swing in Time", "analogy": "A child on a swing gains height only if you push at the swing's own rhythm. Protons take up radio energy only at their own rhythm, the Larmor frequency; stop pushing and they give the energy back."},
    "rad_r15_mri_magnets_coils": {"title": "An Orchestra Hall", "analogy": "The main magnet is the hall, shim coils tune out the echoes, gradient coils tell you which seat a note came from, and the RF coil is both the conductor's call and the microphone."},
    "rad_r15_mri_relaxation_weighting": {"title": "Runners After the Whistle", "analogy": "T1 is how quickly tired runners get back to the start line; T2 is how quickly a neat group breaks up into stragglers. Fat gets back quickly; water stays in step for longest."},
    "rad_r15_mri_signal_factors_process": {"title": "Finding a Voice in a Crowd", "analogy": "Everyone is asked to face one way, startled with a shout, and then each answers. The gradients make every row answer in a different pitch, and the Fourier transform sorts the pitches back into seats."},
    "rad_r15_mri_basic_sequences": {"title": "Turning the Runners Round", "analogy": "Runners of different speeds spread out. Shout turn round at half time and the fastest, now last, catches up so that all cross the start line together. That moment is the spin echo."},
    "rad_r15_mri_fast_sequences": {"title": "One Shopping Trip, Many Items", "analogy": "Conventional spin-echo goes to the shop once for each item. Fast spin-echo brings back a whole basket, the echo train, on each trip."},
    "rad_r15_mr_contrast_mechanism": {"title": "A Coach You Never See", "analogy": "Gadolinium is like a coach off camera: you never see the coach, only that the players nearby recover faster and shine."},
    "rad_r15_mr_contrast_groups": {"title": "Parcels With Different Addresses", "analogy": "Every agent is a parcel with an address: the general street (extracellular), the main road only (blood-pool), the liver, the lymph node or the lung. The address decides what lights up or goes dark."},
    "rad_r15_mri_safety_trends": {"title": "A Magnet That Never Sleeps", "analogy": "The magnet is on even when no scan is running. A pair of scissors in a pocket becomes a dart, so everything is checked at the door."},
    "rad_r15_mri_glossary": {"title": "A Phrase Book Before the Journey", "analogy": "Reading an MRI report without these terms is like travelling without a phrase book. Learn the pairs first and the rest follows."},
})

FLASHCARDS.update({
    "rad_r15_mri_principles": [
        {"q": "Larmor frequency at 1.5 T?", "a": "63.9 MHz (p304)."},
        {"q": "Net magnetization?", "a": "Slight excess of parallel protons that generates the signal (p303-304)."},
        {"q": "Resonance?", "a": "Transfer of vibration energy from one system to another (p304)."},
        {"q": "Nobel Prize for NMR?", "a": "Bloch and Purcell, 1946 work (p302)."},
    ],
    "rad_r15_mri_magnets_coils": [
        {"q": "Gradient coils?", "a": "x, y and z fields for spatial localization (p306)."},
        {"q": "Shim coils?", "a": "Compensate for inhomogeneity of B0 (p306)."},
        {"q": "Body and head coil size?", "a": "50-60 cm; typically 28 cm (p308)."},
        {"q": "Surface coil limit?", "a": "Sensitivity not uniform (p308)."},
        {"q": "Permanent magnet limit?", "a": "0.3 T (p333)."},
    ],
    "rad_r15_mri_relaxation_weighting": [
        {"q": "T1?", "a": "Spin-lattice, longitudinal (p308)."},
        {"q": "T2?", "a": "Spin-spin, transverse (p310)."},
        {"q": "CSF on T1 and T2?", "a": "Black; white (p310)."},
        {"q": "Short TR, short TE?", "a": "T1-weighted (p311)."},
        {"q": "Long TR, short TE?", "a": "Density weighted (p311)."},
    ],
    "rad_r15_mri_signal_factors_process": [
        {"q": "Flip angle?", "a": "Rotation of the net vector away from the z-axis (p311)."},
        {"q": "Superparamagnetic example?", "a": "Hemosiderin (p312)."},
        {"q": "Chemical shift?", "a": "Change of resonance frequency by the electron cloud (p312)."},
        {"q": "Fourier transform?", "a": "Converts the signal into an image (p313)."},
    ],
    "rad_r15_mri_basic_sequences": [
        {"q": "Spin-echo pulses?", "a": "90 degrees, then 180 degrees at half TE (p315-316)."},
        {"q": "Outflow effect?", "a": "Vessels black on spin-echo (p316)."},
        {"q": "STIR inversion time?", "a": "About 150 ms at 1.5 T (p317)."},
        {"q": "Gradient-echo contrast?", "a": "T2-star; no 180 degree pulse (p317)."},
    ],
    "rad_r15_mri_fast_sequences": [
        {"q": "ETL?", "a": "Number of echoes in an echo-train (p318)."},
        {"q": "HASTE uses?", "a": "MR myelography, urography, MRCP (p319)."},
        {"q": "EPI image time?", "a": "70 ms (p319)."},
        {"q": "GRASE?", "a": "Fast spin-echo plus echo-planar (p320)."},
    ],
    "rad_r15_mr_contrast_mechanism": [
        {"q": "Positive medium?", "a": "Gadolinium: bright on T1 (p321)."},
        {"q": "Negative medium?", "a": "SPIO: dark on T2 (p322)."},
        {"q": "Gadolinium dose?", "a": "0.1-0.3 mmol/kg (p323)."},
        {"q": "Why chelated?", "a": "Free ion blocks calcium channels (p322)."},
        {"q": "Anaphylaxis?", "a": "About 1:50,000 (p324)."},
    ],
    "rad_r15_mr_contrast_groups": [
        {"q": "Most used group?", "a": "Extracellular Gd complexes (p323)."},
        {"q": "Hepatocyte agent?", "a": "Mn-DPDP, Teslascan (p324)."},
        {"q": "Normal node after USPIO?", "a": "Signal decays (dark) (p325)."},
        {"q": "Gases for the lung?", "a": "Helium-3, Xenon-129 (p325)."},
    ],
    "rad_r15_mri_safety_trends": [
        {"q": "Contraindications?", "a": "Pacemaker, insulin pump, ferromagnetic implants (p326)."},
        {"q": "Biological effects?", "a": "Above 2.0 T, reversible (p326)."},
        {"q": "SAR?", "a": "RF energy absorbed, watts/kg (p327)."},
        {"q": "Quench danger?", "a": "Helium replaces oxygen (p327)."},
        {"q": "Fetal MRI?", "a": "Only after the first trimester (p326)."},
    ],
    "rad_r15_mri_glossary": [
        {"q": "1 tesla?", "a": "10,000 gauss (p331)."},
        {"q": "Aliasing?", "a": "Wrap around of anatomy beyond the field of view (p328)."},
        {"q": "K-space?", "a": "Matrix of raw data before processing (p331)."},
        {"q": "Hydrogen gyromagnetic ratio?", "a": "42.58 MHz/Tesla (p331)."},
        {"q": "Crosstalk?", "a": "Interference between adjacent slices (p329)."},
    ],
})


# ---------------------------------------------------------------- DMR Chapter 16

def _svg_r16_scan():
    p = [_panel(24, 50, 420, 300, "ROTATIONAL"), _panel(456, 50, 420, 300, "LINEAR")]
    p += [_circ(234, 200, 95, _G, "none", 1.2), f'<ellipse cx="234" cy="200" rx="44" ry="54" fill="#24365e" stroke="{_W}"/>', _circ(234, 200, 5, _RED, _RED), _t(234, 272, "fixed axis", "#fca5a5")]
    for x, y in [(150, 100), (310, 100)]:
        p += [_rect(x - 16, y - 9, 32, 18, _Y, "#3a2f10"), _line(x, y + 9, 468 - x, 291, _Y, True)]
    p += [_arr(180, 92, 285, 92, _V), _line(125, 300, 190, 300, _GREEN, False, 5), _line(278, 300, 343, 300, _GREEN, False, 5), _t(234, 316, "moving film", "#6ee7b7"), _t(234, 334, "Two to four scanograms, viewed on a stereoscope", _W, 11)]
    p += [_rect(530, 88, 40, 20, _Y, "#3a2f10"), _t(550, 80, "beam", "#fde68a"), _arr(580, 98, 760, 98, _V), _line(550, 108, 550, 285, _Y), _rect(520, 140, 290, 110, _W, "#24365e"), _t(690, 199, "Maxillofacial complex", _W, 11), _line(510, 292, 590, 292, _GREEN, False, 6), _arr(600, 292, 770, 292, _V), _t(690, 312, "film moves with the beam", "#6ee7b7"), _t(666, 334, "Posteroanterior and lateral scans", _W, 11)]
    p += [_t(450, 378, "Narrow fan beam + moving film = higher contrast and detail than a standard radiograph", _Y, 12, "middle", 700), _t(450, 402, "Rotational: periodontal and periapical disease. Linear: a panoramic view that has been straightened out", "#cbd5e1", 11)]
    return _svg(900, 440, "SCANOGRAPHY (DMR p340)", p)


def _svg_r16_nuclear():
    p = [_panel(24, 50, 300, 370, "THE PATIENT IS THE SOURCE")]
    p += [f'<ellipse cx="174" cy="165" rx="58" ry="72" fill="#24365e" stroke="{_W}"/>', _circ(208, 190, 13, _Y, "#3a2f10", 2), _t(174, 150, "Patient", _W)]
    for dy in (-24, 0, 24):
        p.append(_arr(222, 190 + dy / 3, 290, 190 + dy, _Y))
    p += [_t(174, 258, "Tracer in the target tissue", "#fde68a", 11), _t(174, 276, "gives off gamma rays")]
    for i, (a, b) in enumerate([("99m Tc", "salivary, thyroid, bone, liver"), ("131 I", "thyroid"), ("67 Ga", "tumors, inflammation"), ("81 Kr", "lung")]):
        p += [_t(44, 312 + i * 24, a, "#93c5fd", 11, "start", 700), _t(104, 312 + i * 24, b, _W, 11, "start")]
    p += [_panel(338, 50, 260, 370, "GAMMA CAMERA"), _flow(358, 84, 220, 42, ["Gamma rays from the patient", "Scintillation crystal fluoresces", "Photomultiplier tube amplifies", "Signal digitized", "Computer image (scintigram)"], 20, [_Y, _GREEN, "#60a5fa", "#60a5fa", _V])]
    p += [_panel(612, 50, 264, 370, "USES AND LIMITS")]
    for i, (s, c) in enumerate([("Salivary gland function", _W), ("Bone metastases", _W), ("Bone grafts", _W), ("Condylar hyperplasia: growth", _W), ("Thyroid; blood-brain barrier", _W)]):
        p.append(_t(744, 102 + i * 24, s, c, 11))
    p += [_box(632, 220, 224, 40, "Sensitivity very great", _GREEN), _box(632, 270, 224, 40, "Specificity very low", _RED), _box(632, 320, 224, 40, "Resolution poor", _RED), _t(744, 390, "Salivary scan FIRST, sialogram later", _Y, 11.5, "middle", 700)]
    return _svg(900, 440, "RADIONUCLIDE IMAGING (DMR p340-342)", p)


def _svg_r16_us():
    p = [_panel(24, 50, 300, 370, "PULSE AND ECHO")]
    p += [_rect(134, 84, 80, 34, _Y, "#3a2f10"), _t(174, 105, "Transducer", "#fde68a"), _line(50, 122, 298, 122, _W), _t(272, 116, "skin", _G), f'<ellipse cx="174" cy="225" rx="70" ry="45" fill="#0b1329" stroke="#60a5fa" stroke-width="2"/>', _t(174, 229, "Cyst (fluid)", "#93c5fd")]
    p += [_arr(160, 122, 160, 176, _Y), _arr(190, 176, 190, 124, _GREEN), _arr(125, 122, 125, 300, _Y), _arr(228, 300, 228, 124, _GREEN), _t(174, 322, "Yellow: sound sent. Green: echo", _W), _t(174, 346, "Greater impedance difference"), _t(174, 361, "= more sound reflected"), _t(174, 392, "Piezoelectric (quartz) crystal", "#fde68a"), _t(174, 408, "sends and receives", "#fde68a")]
    p += [_panel(338, 50, 260, 180, "A-SCAN: AMPLITUDE"), _line(360, 195, 580, 195, _G), _path("M360 195 L385 195 L390 110 L395 195 L460 195 L465 120 L470 195 L535 195 L540 135 L545 195 L580 195", _GREEN), _t(428, 160, "no echo"), _t(428, 174, "in fluid"), _t(468, 218, "Spikes: distance, cyst or solid", _W)]
    p += [_panel(338, 240, 260, 180, "B-SCAN: BRIGHTNESS"), _rect(400, 274, 136, 96, _G, "#0b1329")]
    import math
    for i in range(26):
        a = i * math.pi / 13
        p.append(_circ(round(468 + 44 * math.cos(a), 1), round(322 + 28 * math.sin(a), 1), 2.6 if i % 2 else 1.8, _W, _W))
    p += [_t(468, 390, "Spots form a two dimensional image", _W), _t(468, 407, "Salivary gland and thyroid swellings")]
    p += [_panel(612, 50, 264, 370, "FACTS")]
    for i, (s, c) in enumerate([("Ultrasound: above 20 kHz", "#fde68a"), ("Diagnostic: 1 to 20 MHz", "#fde68a"), ("Continuous type: two transducers,", _W), ("heart sounds and blood flow", _W), ("Choice for solid or cystic lesions", "#6ee7b7"), ("Parotid: calculus, biopsy site", _W), ("Neck: nodes, carotid artery", _W), ("Not ionizing, inexpensive", "#6ee7b7"), ("Absorbed by bone", "#fca5a5"), ("Very operator dependent", "#fca5a5")]):
        p.append(_t(744, 104 + i * 32, s, c, 11.5))
    return _svg(900, 440, "DIAGNOSTIC ULTRASOUND (DMR p342-344)", p)


def _svg_r16_tmj():
    p = []

    def joint(x, head, perf):
        o = [_panel(x, 50, 280, 300, head)]
        o += [_path(f"M{x + 20} 150 Q{x + 60} 100 {x + 125} 104 Q{x + 180} 108 {x + 200} 160 Q{x + 225} 190 {x + 262} 165", _W, 4)]
        o += [_path(f"M{x + 52} 158 Q{x + 85} 122 {x + 130} 124 Q{x + 172} 128 {x + 188} 178", "#fde68a", 9)]
        o += [_path(f"M{x + 66} 186 Q{x + 95} 152 {x + 130} 154 Q{x + 162} 157 {x + 172} 196", "#fde68a", 9)]
        o += [_path(f"M{x + 56} 173 Q{x + 90} 137 {x + 130} 139 Q{x + 168} 142 {x + 181} 188", "#475569", 9)]
        if perf:
            o += [_line(x + 121, 126, x + 121, 152, "#fde68a", False, 8), _t(x + 140, 92, "perforation", "#fca5a5"), _line(x + 121, 124, x + 135, 96, _RED)]
        o += [_path(f"M{x + 92} 300 L{x + 96} 235 Q{x + 78} 215 {x + 88} 190 Q{x + 122} 158 {x + 156} 192 Q{x + 166} 215 {x + 146} 235 L{x + 142} 300", _W, 2.5, "#24365e"), _t(x + 120, 222, "Condyle", _W)]
        return o
    p += joint(24, "NORMAL ARTHROGRAM", False) + [_t(240, 240, "Dark band = disk", "#93c5fd"), _t(240, 256, "Yellow = contrast", "#fde68a"), _t(164, 334, "Radiolucent disk between two opaque spaces", _W)]
    p += joint(316, "BOTH SPACES FILL FROM ONE INJECTION", True) + [_t(456, 334, "Communication = pathological", "#fca5a5")]
    p += [_panel(608, 50, 268, 300, "ARTHROSCOPY"), _t(742, 100, "Direct view inside the joint", _W, 11)]
    for i, s in enumerate(["Wash out with saline", "Introduce steroids", "Divide adhesions", "Remove loose bodies"]):
        p.append(_box(630, 116 + i * 46, 224, 36, s, _GREEN))
    p += [_t(742, 320, "Last investigation before open surgery", "#fde68a")]
    p += [_t(450, 380, "Arthrography: 0.5 to 1 ml of iodine compound, LOWER space first, then upper; films closed and in stages of opening", _Y, 11.5, "middle", 700), _t(450, 404, "Avoid in iodine hypersensitivity and acute joint infection; too much contrast may rupture the capsule", "#fca5a5", 11)]
    return _svg(900, 440, "TMJ ARTHROGRAPHY AND ARTHROSCOPY (DMR p344-345)", p)


def _svg_r16_xero():
    p = []
    st = ["1. UNIFORM CHARGE", "2. EXPOSURE", "3. TONER", "4. EDGE ENHANCED"]
    for i, h in enumerate(st):
        x = 20 + i * 217
        p += [_panel(x, 50, 209, 200, h), _rect(x + 15, 190, 179, 14, _Y, "#3a2f10")]
        if i == 0:
            p += [_t(x + 27 + k * 22, 184, "+", _RED, 14, "middle", 700) for k in range(8)] + [_t(x + 104, 226, "Selenium-coated plate", "#fde68a")]
        else:
            ks = [2, 3, 4, 5]
            p += [_t(x + 27 + k * 22, 184, "+", _RED, 14, "middle", 700) for k in ks]
        if i == 1:
            p += [_rect(x + 62, 118, 88, 36, _W, "#24365e"), _t(x + 106, 140, "Thick part", _W)] + [_arr(x + a, 84, x + a, 172, _V, 1.5) for a in (27, 45, 170, 188)] + [_t(x + 104, 226, "Charge stays under thick part", "#cbd5e1")]
        if i == 2:
            p += [_circ(x + 71 + k * 13, 166 - (k % 3) * 9, 4, _G, _G) for k in range(6)] + [_t(x + 104, 120, "Charged powder", _W), _t(x + 104, 226, "drawn to the charge pattern", "#cbd5e1")]
        if i == 3:
            p += [_rect(x + 60, 158, 92, 12, _G, _G), _rect(x + 60, 134, 10, 36, _W, _W), _rect(x + 142, 134, 10, 36, _W, _W), _t(x + 106, 110, "More toner at the borders", _W), _t(x + 104, 226, "same effect as mach bands", "#cbd5e1")]
    p += [_panel(20, 262, 425, 158, "TWO KINDS OF IMAGE"), _box(36, 296, 190, 52, "Positive voltage behind plate|dense parts DARK", _V), _box(240, 296, 190, 52, "Negative voltage behind plate|dense parts WHITE", _GREEN), _t(232, 374, "Print on paper is a mirror image (reversed 180 degrees)", _W, 11), _t(232, 398, "Systems: Medical 125 and Dental 110", "#fde68a", 11)]
    p += [_panel(455, 262, 425, 158, "FOR AND AGAINST"), _t(667, 308, "One third the exposure; dry image in about 20 seconds", "#6ee7b7", 11), _t(667, 330, "Wide latitude: bone and soft tissue on one film", "#6ee7b7", 11), _t(667, 352, "Alveolar crest, caries, fine ducts well seen", "#6ee7b7", 11), _t(667, 378, "Edge artifacts; expensive processor", "#fca5a5", 11), _t(667, 400, "High dose for extraoral techniques", "#fca5a5", 11)]
    return _svg(900, 440, "XERORADIOGRAPHY (DMR p345-348)", p)


def _svg_r16_media():
    p = [_panel(24, 50, 330, 370, "GLAND FILLED WITH CONTRAST MEDIUM")]
    p += [_path("M40 235 C90 250 130 205 185 215 C225 222 255 205 285 190", _Y, 5)]
    for d in ["M150 213 C165 170 185 150 195 115", "M185 215 C205 185 235 165 245 125", "M215 218 C250 210 285 165 300 150", "M165 212 C180 250 205 275 210 320", "M205 217 C235 245 265 265 275 305", "M240 214 C275 225 300 240 315 245", "M178 160 C168 145 158 135 152 120", "M228 172 C250 160 262 150 272 130", "M193 265 C178 280 170 295 168 315", "M250 260 C245 280 246 300 246 322"]:
        p.append(_path(d, _Y, 2.4))
    p += [_t(78, 268, "Main duct", "#fde68a"), _line(78, 256, 88, 238, _G), _t(189, 352, "Fine ducts show only if the", _W), _t(189, 367, "medium is thin enough to reach them", _W), _t(189, 396, "Added teaching sketch, not a book figure", _G)]
    p += [_panel(368, 50, 508, 262, "WATER SOLUBLE OR FAT SOLUBLE?"), _t(560, 94, "Water soluble", "#93c5fd", 12, "middle", 700), _t(762, 94, "Fat soluble (oil)", "#fde68a", 12, "middle", 700)]
    for i, (a, b, c) in enumerate([("Viscosity", "Low", "High"), ("Pressure", "Lower", "Higher"), ("Pain", "Less", "Usual"), ("If it escapes", "No granuloma", "Foreign body reaction"), ("Opacity", "Not as good", "Satisfactory"), ("Excretion", "Very rapid", "Slow"), ("Example", "Hydropaque, Renografin", "Ethidol")]):
        y = 120 + i * 27
        p += [_t(384, y, a, _G, 11, "start", 700), _t(560, y, b, _W, 11), _t(762, y, c, _W, 11), _line(384, y + 9, 860, y + 9, "#24365e")]
    p += [_panel(368, 322, 508, 98, "CONTRAINDICATIONS"), _t(622, 366, "Iodine sensitivity; acute inflammation of the gland", "#fca5a5", 11.5), _t(622, 388, "Do thyroid function tests before sialography", _W, 11.5), _t(622, 408, "Earlier nausea after contrast is not a contraindication")]
    return _svg(900, 440, "SIALOGRAPHY: INDICATIONS AND CONTRAST MEDIA (DMR p348-350)", p)


def _svg_r16_steps():
    p = [_panel(24, 50, 270, 370, "STEPS"), _flow(44, 84, 230, 42, ["1. Plain film", "2a. Find and probe the duct", "2b. Cannula: tissue stop fits tight", "2c. Inject slowly, fluoroscopy", "3. Remove cannula, lemon or gum"], 18, ["#60a5fa", _Y, _Y, _Y, _GREEN]), _t(159, 396, "Films 5 minutes later: normal", "#6ee7b7", 11), _t(159, 411, "gland has emptied 100 percent", "#6ee7b7", 11)]
    for x, h, rows, col in [(308, "PAROTID", [("Orifice", "Cheek papilla by the", "first or second molar"), ("Cannula", "Side hole", ""), ("Tip", "Turn the cheek outward:", "duct is tortuous"), ("Volume", "0.76 to 1.00 ml", ""), ("Views", "AP mouth open; reverse", "basilar (deep part)")], _Y), (596, "SUBMANDIBULAR", [("Orifice", "Papilla at the side of", "the lingual frenum"), ("Cannula", "End terminal hole", ""), ("Tip", "Probe about 5 cm, to back", "border of mylohyoid"), ("Volume", "0.0 to 0.75 ml (as printed)", ""), ("Views", "Lateral oblique; occlusal", "(sialolith)")], "#60a5fa")]:
        p.append(_panel(x, 50, 280, 270, h))
        for i, (a, b, c) in enumerate(rows):
            y = 102 + i * 43
            p += [_t(x + 14, y, a, col, 11, "start", 700), _t(x + 76, y, b, _W, 11, "start"), _t(x + 76, y + 14, c, _W, 11, "start")]
    p += [_panel(308, 332, 568, 88, "STOP INJECTING WHEN"), _t(592, 376, "gland is full   -   dye extravasates   -   patient feels mild discomfort", "#fca5a5", 12, "middle", 700), _t(592, 402, "Water soluble medium: parenchymal phase. Fat soluble medium: evacuation phase")]
    return _svg(900, 440, "SIALOGRAPHY: PROCEDURE (DMR p350-351)", p)


REGISTRY.update({
    "rad_r16_scanography": _svg_r16_scan,
    "rad_r16_nuclear_medicine": _svg_r16_nuclear,
    "rad_r16_diagnostic_ultrasound": _svg_r16_us,
    "rad_r16_tmj_arthrography_arthroscopy": _svg_r16_tmj,
    "rad_r16_xeroradiography": _svg_r16_xero,
    "rad_r16_sialography_indications_media": _svg_r16_media,
    "rad_r16_sialography_procedure": _svg_r16_steps,
})

LAYMAN_ANALOGIES.update({
    "rad_r16_scanography": {"title": "A Photocopier for the Face", "analogy": "A photocopier moves a thin bar of light along the page. Scanography moves a thin fan of X-rays along the jaws, so little stray radiation blurs the picture."},
    "rad_r16_nuclear_medicine": {"title": "Fireflies in the Dark", "analogy": "The tracer is like fireflies that gather only where there is food. You see where the activity is, not the shape of the room."},
    "rad_r16_diagnostic_ultrasound": {"title": "Shouting Into a Valley", "analogy": "Shout and wait for the echo: the delay tells you how far the cliff is and the loudness tells you how hard it is. The crystal both shouts and listens."},
    "rad_r16_tmj_arthrography_arthroscopy": {"title": "Testing a Tyre Under Water", "analogy": "Fill one side of the disk with contrast; if it appears on the other side, there is a hole. Arthroscopy is putting a camera inside to look at the hole."},
    "rad_r16_xeroradiography": {"title": "Dust on a Charged Balloon", "analogy": "Rub a balloon and dust sticks where the charge is. X-rays rub off some of the charge and powder sticks to what is left, thickest along the edges."},
    "rad_r16_sialography_indications_media": {"title": "Pouring Paint Into a Tree of Pipes", "analogy": "Thin paint runs into the smallest pipes and washes out quickly; thick oil paint shows up better but needs force and stains whatever it leaks into."},
    "rad_r16_sialography_procedure": {"title": "Filling and Emptying a Sponge", "analogy": "Fill the sponge gently until it is just full, take its picture, then squeeze with a lemon and see whether it empties in 5 minutes."},
})

FLASHCARDS.update({
    "rad_r16_scanography": [
        {"q": "Scanography?", "a": "Narrow fan beam scans the area onto a moving film (p340)."},
        {"q": "Unit?", "a": "Soredex Scanora (p340)."},
        {"q": "Rotational use?", "a": "Periodontal disease and periapical lesions (p340)."},
        {"q": "Laser optical storage source?", "a": "Laser diode (p351)."},
    ],
    "rad_r16_nuclear_medicine": [
        {"q": "Source of radiation?", "a": "The patient (p341)."},
        {"q": "Salivary gland tracer?", "a": "99m Tc-pertechnetate (p342)."},
        {"q": "Bone scan shows?", "a": "Altered bone metabolism (p342)."},
        {"q": "Scan or sialogram first?", "a": "Scan (p342)."},
    ],
    "rad_r16_diagnostic_ultrasound": [
        {"q": "Diagnostic frequency?", "a": "1 to 20 MHz (p343)."},
        {"q": "A-scan?", "a": "Amplitude spikes (p343)."},
        {"q": "B-scan?", "a": "Brightness spots (p343)."},
        {"q": "Investigation of choice for?", "a": "Solid versus cystic lesions (p344)."},
    ],
    "rad_r16_tmj_arthrography_arthroscopy": [
        {"q": "Contrast volume?", "a": "0.5 to 1 ml, lower space first (p345)."},
        {"q": "Disk on arthrogram?", "a": "Radiolucent void (p345)."},
        {"q": "Perforation sign?", "a": "Both spaces fill from one injection (p345)."},
        {"q": "Arthroscopy place?", "a": "Last investigation before open surgery (p345)."},
    ],
    "rad_r16_xeroradiography": [
        {"q": "Receptor?", "a": "Selenium-coated charged plate (p347)."},
        {"q": "Exposure?", "a": "One third of conventional (p348)."},
        {"q": "Hallmark?", "a": "Edge enhancement (p345)."},
        {"q": "Positive image?", "a": "Dense parts dark (p347)."},
    ],
    "rad_r16_sialography_indications_media": [
        {"q": "Contraindications?", "a": "Iodine sensitivity, acute inflammation (p349)."},
        {"q": "Water soluble media?", "a": "Hydropaque, Renografin (p350)."},
        {"q": "Fat soluble medium?", "a": "Ethidol (p350)."},
        {"q": "Which opacifies better?", "a": "Fat soluble (p349)."},
    ],
    "rad_r16_sialography_procedure": [
        {"q": "Parotid volume?", "a": "0.76 to 1.00 ml (p350)."},
        {"q": "Cannula tips?", "a": "Side hole parotid, end hole submandibular (p350)."},
        {"q": "Normal emptying?", "a": "100 percent in 5 minutes (p351)."},
        {"q": "Sialolith view?", "a": "Occlusal (p351)."},
    ],
})


# ---------------------------------------------------------------- DMR Chapter 17

def _svg_r17_methods():
    p = []
    for i, (h, steps, note, col) in enumerate([("DIRECT", ["X-ray source", "Sensor in the mouth", "Cable to computer", "Image within seconds"], "Endodontics, implants", _GREEN), ("STORAGE PHOSPHOR (PSP)", ["X-ray source", "Reusable phosphor plate", "High-speed scanner", "Image on the screen"], "Wireless, flexible plate", _V), ("INDIRECT", ["X-ray source", "Conventional film, processed", "Scanned by CCD camera", "Image on the screen"], "Uses an existing film", _Y)]):
        x = 24 + i * 290
        p += [_panel(x, 50, 272, 310, h), _flow(x + 26, 84, 220, 42, steps, 20, [_G, col, col, "#60a5fa"]), _t(x + 136, 344, note, "#cbd5e1", 11)]
    p += [_t(450, 386, "Exposure time 50 to 80 percent less than with E-speed film", _Y, 13, "middle", 700), _t(450, 410, "Extraoral: PSP (computed radiography, CR) is most used; CCD (DR) is very expensive", "#cbd5e1", 11)]
    return _svg(900, 440, "THREE WAYS TO OBTAIN A DIGITAL IMAGE (DMR p352-353)", p)


def _svg_r17_formation():
    g = [[9, 9, 9, 9, 9, 9], [9, 9, 4, 3, 9, 9], [9, 4, 1, 1, 4, 9], [9, 3, 1, 0, 3, 9], [9, 5, 2, 2, 5, 9], [9, 9, 6, 6, 9, 9]]
    p = [_panel(20 + i * 217, 50, 209, 230, h) for i, h in enumerate(["A. X-RAY SHADOW", "B. ON THE PIXEL GRID", "C. NUMBERS", "D. SCREEN IMAGE"])]
    p += [_rect(46, 90, 156, 156, _G, "#e2e8f0"), '<ellipse cx="124" cy="170" rx="50" ry="56" fill="#475569"/><ellipse cx="124" cy="166" rx="26" ry="30" fill="#0b1329"/>']
    p += [_rect(263, 90, 156, 156, _G, "#e2e8f0"), '<ellipse cx="341" cy="170" rx="50" ry="56" fill="#475569"/><ellipse cx="341" cy="166" rx="26" ry="30" fill="#0b1329"/>']
    p += [_line(263 + i * 26, 90, 263 + i * 26, 246, _ACCENT) + _line(263, 90 + i * 26, 419, 90 + i * 26, _ACCENT) for i in range(7)]
    for r in range(6):
        for c in range(6):
            v = g[r][c]; s = 25 + v * 24
            p += [_rect(480 + c * 26, 90 + r * 26, 26, 26, "#334155", "#13223e"), _t(493 + c * 26, 108 + r * 26, str(v), _W, 12), f'<rect x="{697 + c * 26}" y="{90 + r * 26}" width="26" height="26" fill="rgb({s},{s},{s})"/>']
    for i, s in enumerate(["continuous (analog)", "charge in each well", "sampled and quantized", "each number = one gray"]):
        p.append(_t(124 + i * 217, 266, s, "#cbd5e1", 11))
    p += [_panel(20, 292, 425, 128, "ANALOG-TO-DIGITAL CONVERSION"), _box(36, 326, 190, 46, "1. Sampling|range of voltages = one value", _Y, 10), _arr(228, 349, 240, 349), _box(242, 326, 188, 46, "2. Quantization|each signal given a number", _GREEN, 10), _t(232, 400, "The computer puts each pixel in its place with its gray", _W)]
    p += [_panel(455, 292, 425, 128, "RESOLUTION")]
    for i in range(5):
        p.append(_rect(480 + i * 32, 328, 16, 40, _W, _W))
    p += [_t(560, 388, "line + space = one line pair", "#cbd5e1"), _t(764, 338, "At least two pixels", "#fde68a", 11), _t(764, 354, "resolve one line pair", "#fde68a", 11), _t(764, 380, "Smaller pixel = finer detail", _W, 11), _t(667, 410, "Numbers and grays are illustrative", _G)]
    return _svg(900, 440, "HOW A DIGITAL IMAGE IS FORMED (DMR p354-355)", p)


def _svg_r17_detectors():
    p = [_panel(24, 50, 420, 180, "CCD: BUCKET BRIGADE")]
    for i in range(5):
        p += [_rect(50 + i * 58, 100, 46, 40, "#60a5fa", "#13223e"), _circ(66 + i * 58, 124, 4, _Y, _Y), _circ(80 + i * 58, 118, 4, _Y, _Y)]
        p.append(_arr(97 + i * 58, 120, 107 + i * 58, 120, _GREEN, 1.6))
    p += [_box(342, 94, 90, 50, "Amplifier|then ADC", _V, 10), _t(234, 170, "Charge packets pass from pixel to pixel along the row", _W, 11), _t(234, 192, "Silicon wafer; pixel 20 to 70 microns", "#cbd5e1", 11), _t(234, 212, "Scintillating layer raises X-ray absorption", "#cbd5e1", 11)]
    p += [_panel(24, 242, 420, 178, "CMOS: EACH PIXEL READ ON ITS OWN")]
    for i in range(5):
        x = 70 + i * 70
        p += [_rect(x, 282, 46, 32, "#60a5fa", "#13223e"), _circ(x + 23, 298, 4, _Y, _Y), _line(x + 23, 314, x + 23, 326, _GREEN), _box(x - 2, 326, 50, 22, "transistor", _GREEN, 9)]
    p += [_t(234, 372, "Read by a frame grabber", _W, 11), _t(234, 390, "Believed 25% more resolution; cheaper, more durable", "#6ee7b7", 11), _t(234, 410, "CID: like CCD, but no computer needed", "#cbd5e1", 11)]
    p += [_panel(456, 50, 420, 270, "PSP: STORE, THEN RELEASE"), _flow(490, 84, 352, 34, ["X-rays lift electrons of europium", "Trapped at halogen vacancies = latent image", "Red light (about 600 nm) frees them", "Light of 300 to 500 nm given off", "Photomultiplier tube, then ADC"], 15, [_Y, "#60a5fa", _RED, _GREEN, _V])]
    p += [_panel(456, 332, 420, 88, "REMEMBER"), _t(666, 374, "Erase PSP plates first: ghost images. Scan soon after exposure", "#fde68a", 11), _t(666, 394, "Flat panel: indirect = screen and light; direct = selenium", _W, 11), _t(666, 412, "Flat panel pixels are under 100 microns", "#cbd5e1")]
    return _svg(900, 440, "DIGITAL DETECTORS (DMR p355-358)", p)


def _svg_r17_compare():
    p = []
    for i, (h, rows, note) in enumerate([("SPATIAL RESOLUTION (INTRAORAL)", [("Film", 200, _Y), ("CCD = CMOS", 140, "#60a5fa"), ("PSP", 80, _V)], "Panoramic: all three are equal"), ("EXPOSURE LATITUDE", [("PSP", 200, _V), ("CCD = CMOS", 95, "#60a5fa"), ("Film", 60, _Y)], "PSP can hide overexposure"), ("SPEED OF IMAGE", [("CCD = CMOS", 200, "#60a5fa"), ("PSP = film", 70, _V)], "Useful in endodontics, implants")]):
        x = 24 + i * 290
        p.append(_panel(x, 50, 272, 200, h))
        for j, (n, w, c) in enumerate(rows):
            p += [_t(x + 20, 92 + j * 44, n, _W, 11, "start"), f'<rect x="{x + 20}" y="{98 + j * 44}" width="{w}" height="14" rx="4" fill="{c}"/>']
        p.append(_t(x + 136, 238, note, "#cbd5e1", 11))
    p += [_panel(24, 262, 852, 134, "HANDLING")]
    for i, (h, a, b, c, col) in enumerate([("Film", "Can be bent to fit", "Dark room, chemicals", "Copies always inferior", "#fde68a"), ("CCD / CMOS", "Rigid, bulky, cable; sleeve", "Activate the computer first", "Image almost immediate", "#93c5fd"), ("PSP", "Do not bend; erase first", "Plastic envelope; dim light", "Scanned, then displayed", "#ddd6fe")]):
        x = 166 + i * 284
        p += [_t(x, 306, h, col, 12, "middle", 700), _t(x, 328, a, _W, 11), _t(x, 348, b, _W, 11), _t(x, 368, c, _W, 11)]
    p += [_t(450, 418, "Bars show the order only, not measured values", _G)]
    return _svg(900, 440, "FILM, CCD/CMOS AND PSP COMPARED (DMR p356-357)", p)


def _svg_r17_processing():
    p = [_box(310, 48, 280, 36, "DIGITAL IMAGE PROCESSING", _V, 12)]
    for i, (h, a, items, col) in enumerate([("RESTORATION", "Correct raw data", ["System defects", "Geometric", "transformation"], "#60a5fa"), ("ENHANCEMENT", "Easier to look at", ["Contrast", "Filtering", "Subtraction", "Color"], _GREEN), ("ANALYSIS", "Extract information", ["Measurement", "Segmentation", "Feature extraction", "Classification"], _Y), ("COMPRESSION", "Smaller files", ["Lossless: reversible", "Lossy: irreversible"], _RED), ("SYNTHESIS", "New images, 3D", ["Tomosynthesis", "TACT", "Localized CT"], _V)]):
        x = 20 + i * 173
        p += [_line(450, 84, x + 84, 110, _G), _rect(x, 110, 168, 190, col, "#101a33", 1.8), _t(x + 84, 134, h, _W, 12, "middle", 700), _t(x + 84, 156, a, "#cbd5e1", 11)]
        p += [_t(x + 84, 190 + j * 24, s, _W, 11.5) for j, s in enumerate(items)]
    p += [_panel(20, 314, 425, 106, "DISPLAY"), _t(232, 358, "CRT: computer monitor. TFT: laptop, flat panel", _W, 11.5), _t(232, 380, "Split screen: compare before and after", _W, 11.5), _t(232, 402, "Magnification: measure root length", _W, 11.5)]
    p += [_panel(455, 314, 425, 106, "DRUM SCAN SYSTEM FOR FILMS"), _t(667, 358, "Drum scan (reading, writing) + mini computer", _W, 11.5), _t(667, 380, "Better contrast, fine marrow spaces seen", "#6ee7b7", 11.5), _t(667, 402, "Artifacts and noise in periapical films", "#fca5a5", 11.5)]
    return _svg(900, 440, "DIGITAL IMAGE DISPLAY AND PROCESSING (DMR p359-362)", p)


def _svg_r17_subtraction():
    p = []

    def img(x, head, lvl, note):
        o = [_panel(x, 50, 250, 250, head), _rect(x + 20, 84, 210, 170, _G, "#1e293b")]
        o += [_rect(x + 20, lvl[0], 105, 254 - lvl[0], "#64748b", "#64748b"), _rect(x + 125, lvl[1], 105, 254 - lvl[1], "#64748b", "#64748b")]
        o += [_path(f"M{x + 108} 96 L{x + 142} 96 L{x + 138} 160 L{x + 125} 236 L{x + 112} 160 Z", _W, 1.5, "#cbd5e1"), _t(x + 125, 280, note, _W, 11)]
        return o
    p += img(24, "1. BASELINE (REFERENCE)", (180, 140), "digitized, made positive") + [_t(287, 176, "-", _Y, 26, "middle", 700)]
    p += img(300, "2. FOLLOW-UP", (150, 170), "same angle, aligned") + [_t(563, 176, "=", _Y, 26, "middle", 700)]
    p += [_panel(576, 50, 300, 250, "3. SUBTRACTION IMAGE"), _rect(596, 84, 260, 170, _G, "#64748b"), _rect(596, 150, 118, 30, "#f1f5f9", "#f1f5f9"), _rect(738, 140, 118, 30, "#0b1329", "#0b1329"), _t(655, 169, "GAIN: light", "#0b1329", 11, "middle", 700), _t(797, 159, "LOSS: dark", _W, 11, "middle", 700), _t(726, 230, "unchanged anatomy cancels out", _W, 11), _t(726, 280, "only the change is left", _W, 11)]
    p += [_t(450, 334, "Loss of bone = dark areas. Gain of bone = light areas.", _Y, 14, "middle", 700), _t(450, 362, "Uses: bone level before and after periodontal therapy; periapical region; superior surface of the condyle", _W, 11.5), _t(450, 386, "Noise = normal structures that hide the change", "#cbd5e1", 11.5), _t(450, 414, "Illustrative sketch", _G)]
    return _svg(900, 440, "DIGITAL SUBTRACTION RADIOGRAPHY (DMR p360-361)", p)


def _svg_r17_merits():
    p = [_panel(24, 50, 420, 230, "ADVANTAGES"), _panel(456, 50, 420, 230, "DISADVANTAGES")]
    for i, s in enumerate(["Reduced exposure to radiation", "Speed of viewing", "Superior gray scale resolution", "Enhancement and enlargement", "No chemical processing losses", "Three dimensional visualization", "Patient education"]):
        p += [_circ(70, 94 + i * 25, 4, _GREEN, _GREEN), _t(86, 98 + i * 25, s, _W, 12, "start")]
    for i, (a, b) in enumerate([("Costly set-up", ""), ("Image quality still debated", ""), ("Sensor thicker than film", "less comfortable"), ("Infection control", "plastic wrapper each time"), ("Legal issues", "image can be manipulated")]):
        p += [_circ(502, 94 + i * 34, 4, _RED, _RED), _t(518, 98 + i * 34, a, _W, 12, "start"), _t(700, 98 + i * 34, b, "#cbd5e1", 11, "start")]
    p += [_panel(24, 292, 852, 128, "OTHER CLINICAL APPLICATIONS")]
    for i, s in enumerate(["Microscope|camera", "Intraoral|camera", "Fiberoptic probe|0.7 mm in the canal", "PPR: accurate|trial file length", "Digital|photography"]):
        p.append(_box(40 + i * 165, 332, 155, 62, s, _V, 11.5))
    return _svg(900, 440, "DIGITAL RADIOGRAPHY: FOR AND AGAINST (DMR p359-360)", p)


REGISTRY.update({
    "rad_r17_digital_methods_equipment": _svg_r17_methods,
    "rad_r17_digital_image_formation": _svg_r17_formation,
    "rad_r17_detector_types": _svg_r17_detectors,
    "rad_r17_receptor_comparison": _svg_r17_compare,
    "rad_r17_display_processing": _svg_r17_processing,
    "rad_r17_subtraction_radiography": _svg_r17_subtraction,
    "rad_r17_merits_other_applications": _svg_r17_merits,
})

LAYMAN_ANALOGIES.update({
    "rad_r17_digital_methods_equipment": {"title": "Phone Photo, Scanned Print, or Memory Card", "analogy": "Direct imaging is a phone photo seen at once. Indirect is scanning an old print. A phosphor plate is a memory card you take out and put in a reader."},
    "rad_r17_digital_image_formation": {"title": "A Picture in Floor Tiles", "analogy": "Lay tiles in rows and paint each one a single shade by number. From far away it looks like a photograph; up close you see only tiles. Smaller tiles, finer picture."},
    "rad_r17_detector_types": {"title": "Passing Buckets or Opening Taps", "analogy": "A CCD passes buckets of water down a line of people to one measuring jug. A CMOS sensor gives every person a jug. A phosphor plate freezes the water until red light melts it."},
    "rad_r17_receptor_comparison": {"title": "Three Kinds of Shoes", "analogy": "Film bends to your foot and shows the finest detail but takes time; the sensor is instant but stiff; the phosphor plate fits like film and forgives every step, even the ones that were too heavy."},
    "rad_r17_display_processing": {"title": "Editing a Photograph", "analogy": "Restoration removes the dust, enhancement adjusts the light, analysis measures what is in it, compression makes it small enough to send, and synthesis builds a new view from many shots."},
    "rad_r17_subtraction_radiography": {"title": "Spot the Difference", "analogy": "Lay two nearly identical pictures over each other and remove everything that matches. Only the difference is left, light where bone came and dark where it went."},
    "rad_r17_merits_other_applications": {"title": "Moving From Letters to Email", "analogy": "Faster, cheaper to copy and easy to send, but you must buy the computer first, keep backups, and accept that a message can be altered."},
})

FLASHCARDS.update({
    "rad_r17_digital_methods_equipment": [
        {"q": "Exposure reduction?", "a": "50 to 80 percent less than E-speed film (p352)."},
        {"q": "Three intraoral methods?", "a": "Direct, indirect, storage phosphor (p352)."},
        {"q": "Commonest extraoral system?", "a": "PSP (p353)."},
        {"q": "Components?", "a": "X-ray source, sensor, display (p353)."},
    ],
    "rad_r17_digital_image_formation": [
        {"q": "Pixel?", "a": "Well holding electrons; equivalent of a silver crystal (p354)."},
        {"q": "ADC steps?", "a": "Sampling, quantization (p355)."},
        {"q": "Pixels per line pair?", "a": "At least two (p355)."},
        {"q": "Digital term for density?", "a": "Brightness (p353)."},
    ],
    "rad_r17_detector_types": [
        {"q": "CCD reading?", "a": "Bucket brigade (p358)."},
        {"q": "CMOS reading?", "a": "A transistor for each pixel (p358)."},
        {"q": "PSP material?", "a": "Europium doped barium fluorohalide (p358)."},
        {"q": "Ghost images?", "a": "Plate not erased (p358)."},
        {"q": "Direct flat panel?", "a": "Selenium (p358)."},
    ],
    "rad_r17_receptor_comparison": [
        {"q": "Best intraoral resolution?", "a": "Film (p357)."},
        {"q": "Widest latitude?", "a": "PSP (p357)."},
        {"q": "Fastest?", "a": "CCD and CMOS (p357)."},
        {"q": "Risk with PSP?", "a": "Unnoticed overexposure (p361)."},
    ],
    "rad_r17_display_processing": [
        {"q": "CRT and TFT?", "a": "Monitor; laptop and flat panel (p359)."},
        {"q": "Segmentation?", "a": "Separates foreground from background (p359)."},
        {"q": "Lossy?", "a": "Irreversible compression (p359)."},
        {"q": "Micro-CT?", "a": "In vitro study of mineral tissue (p359)."},
    ],
    "rad_r17_subtraction_radiography": [
        {"q": "Bone loss?", "a": "Dark (p361)."},
        {"q": "Bone gain?", "a": "Light (p361)."},
        {"q": "Noise?", "a": "Normal structures without diagnostic information (p361)."},
        {"q": "Main use?", "a": "Bone level before and after periodontal therapy (p361)."},
    ],
    "rad_r17_merits_other_applications": [
        {"q": "Legal issue?", "a": "Image can be manipulated (p360)."},
        {"q": "Sensor hygiene?", "a": "Disposable plastic wrapper (p360)."},
        {"q": "Root canal probe?", "a": "0.7 mm fiberoptic (p360)."},
        {"q": "PPR use?", "a": "Trial file length (p360)."},
    ],
})


# ---------------------------------------------------------------- DMR Chapter 18

def _svg_r18_exposure():
    p = [_panel(24, 50, 560, 370, "RELATIVE EXPOSURE (PERIAPICAL FILM = 1)")]
    rows = [("Tomography, one slice", "0.2-0.6", 14, _G), ("Periapical", "1", 26, _GREEN), ("Panoramic", "1-2", 44, _GREEN), ("Occlusal", "2.5", 64, _GREEN), ("Bitewings", "10, as printed", 110, _Y), ("Full mouth periapical", "14-17", 150, _Y), ("Skull", "30", 200, _Y), ("CT, head", "25-800", 280, _RED)]
    for i, (n, v, w, c) in enumerate(rows):
        y = 92 + i * 38
        p += [_t(182, y + 14, n, _W, 11.5, "end"), f'<rect x="194" y="{y}" width="{w}" height="20" rx="4" fill="{c}"/>', _t(204 + w, y + 14, v, _W, 11.5, "start")]
    p += [_t(304, 410, "Bars show the order, not the scale. MRI: no value given", _G)]
    p += [_panel(600, 50, 276, 178, "WHAT CHANGES THE DOSE"), _box(616, 86, 244, 52, "D-speed instead of F-speed:|more than doubled", _RED), _box(616, 150, 244, 52, "Round instead of rectangular|collimation: 2.5 times (periapical)", _RED, 10)]
    p += [_panel(600, 242, 276, 178, "SIX GOALS")]
    for i, s in enumerate(["Patient protection", "Operator protection", "Patient education", "Operator competence", "Operator efficiency", "High quality radiographs"]):
        p += [_circ(640, 281 + i * 23, 3.5, _GREEN, _GREEN), _t(654, 285 + i * 23, s, _W, 11.5, "start")]
    return _svg(900, 440, "PRESCRIBING DENTAL RADIOGRAPHS (DMR p363-364)", p)


def _svg_r18_coin():
    p = [_panel(24, 50, 420, 370, "COIN TEST FOR THE SAFELIGHT")]
    p += [_rect(184, 84, 100, 26, _RED, "#3f1220"), _t(234, 101, "Safelight", "#fca5a5"), _line(200, 112, 170, 168, _RED, True), _line(268, 112, 298, 168, _RED, True), _rect(154, 176, 160, 46, _W, "#24365e"), f'<ellipse cx="234" cy="196" rx="28" ry="12" fill="{_Y}"/>', _t(234, 242, "Coin on an unexposed film, then develop", _W, 11)]
    p += [_rect(60, 270, 150, 84, _GREEN, "#cbd5e1", 2), _t(135, 374, "No outline: safe", "#6ee7b7", 12, "middle", 700), _rect(258, 270, 150, 84, _RED, "#64748b", 2), _circ(333, 312, 24, "#e2e8f0", "#e2e8f0"), _t(333, 374, "Coin outline: NOT safe", "#fca5a5", 12, "middle", 700), _t(234, 402, "Safelight intensity too great")]
    p += [_panel(456, 50, 420, 236, "HOW OFTEN?")]
    for i, (a, b, c) in enumerate([("X-ray machine", "Yearly", _V), ("Film", "Each new box", _Y), ("Cassettes, screens", "Periodically", "#60a5fa"), ("Darkroom", "Every six months", _GREEN), ("Processing", "Daily", _RED)]):
        y = 82 + i * 39
        p += [_box(474, y, 170, 32, a, c, 11), _arr(646, y + 16, 672, y + 16), _t(684, y + 20, b, _W, 12, "start", 700)]
    p += [_panel(456, 298, 420, 122, "FRESH FILM TEST"), _t(666, 342, "Process an unexposed film from the new box", _W, 11.5), _t(666, 366, "Clear with a slight blue tint = fresh", "#6ee7b7", 11.5), _t(666, 390, "Fogged = expired, badly stored or exposed", "#fca5a5", 11.5)]
    return _svg(900, 440, "QUALITY CONTROL TESTS (DMR p364-365)", p)


def _svg_r18_step():
    p = [_panel(24, 50, 560, 262, "STEPWEDGE FILMS")]
    for r, (n, sh, res, c) in enumerate([("Day 1: standard", 0, "optimum contrast and density", _W), ("Later day: match", 0, "continue processing", "#6ee7b7"), ("Later day: lighter", 3, "over two steps: replace solutions", "#fca5a5")]):
        y = 88 + r * 72
        p.append(_t(40, y + 24, n, _W, 11.5, "start"))
        for i in range(8):
            v = min(245, 20 + (i + sh) * 26)
            p.append(f'<rect x="{180 + i * 48}" y="{y}" width="48" height="36" fill="rgb({v},{v},{v})" stroke="#334155"/>')
        p.append(_t(372, y + 54, res, c, 11.5))
    p += [_panel(600, 50, 276, 262, "DAILY ROUTINE"), _flow(616, 84, 244, 38, ["Day 1: expose 20 films", "Process one = standard", "Each day: process one more", "Compare the densities"], 18, [_Y, _GREEN, "#60a5fa", _V])]
    p += [_panel(24, 324, 420, 96, "OTHER DAILY CHECKS"), _t(234, 368, "Fixer: clearing test. Manual: thermometer, timer", _W, 11.5), _t(234, 392, "Automatic processor: test films", _W, 11.5)]
    p += [_panel(456, 324, 420, 96, "QUALITY ADMINISTRATION"), _t(666, 364, "Written plan, duties, schedule, logs, revision, training", _W, 11.5), _t(666, 384, "The dentist is finally responsible", "#fde68a", 11.5), _t(666, 406, "Dosimetry report: deep, eye and shallow dose")]
    return _svg(900, 440, "QUALITY CONTROL OF PROCESSING (DMR p365-366)", p)


def _svg_r18_infection():
    p = []
    for i, (h, rows, c) in enumerate([("BEFORE EXPOSURE", ["Cover or disinfect: machine,", "chair, work area, lead apron", "Lay out film, holder, cotton rolls,", "paper towel, container", "Adjust chair and head rest", "Place lead apron", "THEN wash hands, put on gloves"], "#60a5fa"), ("DURING EXPOSURE", ["Holder: work area to mouth", "and back to work area", "Never on an uncovered counter", "", "Dry each film with a", "paper towel", "Drop it in the container"], _Y), ("AFTER EXPOSURE", ["Gloves still on:", "discard contaminated items,", "holders to contaminated area", "", "Gloves off:", "wash hands, then", "remove the lead apron"], _GREEN)]):
        x = 24 + i * 290
        p += [_rect(x, 50, 272, 216, c, "#101a33", 1.8), _t(x + 136, 74, h, c, 12.5, "middle", 700)]
        p += [_t(x + 136, 104 + j * 24, s, _W, 11.5) for j, s in enumerate(rows)]
    p += [_arr(298, 160, 312, 160), _arr(588, 160, 602, 160)]
    p += [_panel(24, 280, 420, 140, "THREE ROUTES"), _t(234, 328, "Direct contact: saliva, blood, secretions, lesions", _W, 11.5), _t(234, 354, "Indirect contact: contaminated objects", _W, 11.5), _t(234, 380, "Airborne: spatter and aerosols", _W, 11.5)]
    p += [_panel(456, 280, 420, 140, "ALL THREE NEEDED FOR INFECTION"), _box(470, 320, 124, 44, "Susceptible|host", _RED), _box(604, 320, 124, 44, "Enough|pathogen", _RED), _box(738, 320, 124, 44, "Portal of|entry", _RED), _t(666, 396, "Same precautions for every patient, no exceptions", "#fde68a", 11.5)]
    return _svg(900, 440, "INFECTION CONTROL IN RADIOGRAPHY (DMR p367)", p)


def _svg_r18_barrier():
    p = []
    for i, (h, st, cols) in enumerate([("WITH BARRIER ENVELOPES", ["Towel on the surface; gloves on", "Tear open envelope, film packet drops out", "GLOVES OFF, wash hands", "LIGHTS OFF, door secured", "Unwrap and process with clean hands"], [_G, "#60a5fa", _GREEN, _RED, _V]), ("WITHOUT BARRIER ENVELOPES", ["Towel on the surface; gloves on", "LIGHTS OFF, door secured", "Slide out foil and paper, film drops out", "GLOVES OFF, wash hands", "Process with clean hands"], [_G, _RED, "#60a5fa", _GREEN, _V])]):
        x = 24 + i * 432
        p += [_panel(x, 50, 420, 320, h), _flow(x + 60, 84, 300, 40, st, 16, cols)]
    p += [_t(450, 396, "Gloves touch the wrapper; clean hands touch the film", _Y, 13.5, "middle", 700), _t(450, 420, "Collect processed films in a mount, cup or envelope labeled with the patient's name", "#cbd5e1", 11)]
    return _svg(900, 440, "FILM HANDLING IN THE DARKROOM (DMR p368-369)", p)


def _svg_r18_legal():
    p = [_panel(24, 50, 420, 370, "FROM PRESCRIPTION TO RECORD"), _flow(94, 84, 280, 42, ["Dentist prescribes", "Gives the requisite information", "Informed consent obtained", "Exposure and processing", "Interpretation, entered in the record"], 20, ["#60a5fa", "#60a5fa", _Y, _GREEN, _V]), _t(234, 400, "Consent always comes before exposure", "#fde68a", 11.5)]
    p += [_panel(456, 50, 420, 116, "THE RECORD MUST SHOW"), _t(666, 96, "Informed consent", _W, 11.5), _t(666, 118, "Number and type of films", _W, 11.5), _t(666, 140, "Rationale of exposure; interpretation", _W, 11.5)]
    p += [_panel(456, 178, 420, 100, "OWNERSHIP"), _box(474, 212, 186, 48, "Property of|the DENTIST", _GREEN, 11), _box(672, 212, 186, 48, "PATIENT has|reasonable access", "#60a5fa", 11)]
    p += [_panel(456, 290, 420, 130, "IF THE PATIENT REFUSES"), _t(666, 338, "Diagnosis and treatment are compromised", _W, 11.5), _t(666, 362, "In most cases the dentist cannot treat", "#fca5a5", 11.5), _t(666, 388, "No signed document removes liability", "#fca5a5", 12, "middle", 700)]
    return _svg(900, 440, "LEGAL ISSUES IN DENTAL RADIOGRAPHY (DMR p369)", p)


REGISTRY.update({
    "rad_r18_prescription": _svg_r18_exposure,
    "rad_r18_quality_control_tests": _svg_r18_coin,
    "rad_r18_processing_quality_admin": _svg_r18_step,
    "rad_r18_infection_control_exposure": _svg_r18_infection,
    "rad_r18_film_handling_barrier": _svg_r18_barrier,
    "rad_r18_legal_issues": _svg_r18_legal,
})

LAYMAN_ANALOGIES.update({
    "rad_r18_prescription": {"title": "Choosing the Right Map", "analogy": "A street map shows every house but only one street; an atlas shows the whole country without the houses. Periapical films are the street map, a panoramic view is the atlas."},
    "rad_r18_quality_control_tests": {"title": "Servicing a Car", "analogy": "Some checks are yearly, some every few months and some each morning. Miss the small ones and the journey fails even with a good engine."},
    "rad_r18_processing_quality_admin": {"title": "The First Cup of Tea", "analogy": "Keep the first perfect cup as your standard. When today's cup is clearly weaker, it is time for fresh leaves."},
    "rad_r18_infection_control_exposure": {"title": "Painting a Room", "analogy": "Cover the furniture before you open the paint, touch only the brush while painting, and clean your hands before you uncover anything."},
    "rad_r18_film_handling_barrier": {"title": "A Parcel With a Muddy Wrapper", "analogy": "Use gloves to take off the muddy wrapper, let the clean gift drop out, take the gloves off, and only then pick up the gift."},
    "rad_r18_legal_issues": {"title": "A Library Book", "analogy": "The library owns the book and the reader may read it. The dentist owns the radiograph and the patient may see it."},
})

FLASHCARDS.update({
    "rad_r18_prescription": [
        {"q": "Full mouth relative exposure?", "a": "14-17 (p363)."},
        {"q": "Panoramic relative exposure?", "a": "1-2 (p363)."},
        {"q": "Round collimation effect?", "a": "Periapical values up 2.5 times (p363)."},
        {"q": "Occlusal view shows?", "a": "Salivary stones, jaw expansion, anomalies (p363)."},
    ],
    "rad_r18_quality_control_tests": [
        {"q": "X-ray machine tests?", "a": "Yearly (p364)."},
        {"q": "Fresh film appearance?", "a": "Clear, slight blue tint (p364)."},
        {"q": "Coin outline seen?", "a": "Safelight not safe (p365)."},
        {"q": "Darkroom tests?", "a": "Every six months (p365)."},
    ],
    "rad_r18_processing_quality_admin": [
        {"q": "Developer test?", "a": "Reference or stepwedge radiograph (p365)."},
        {"q": "Fixer test?", "a": "Clearing test (p365)."},
        {"q": "Replace solutions when?", "a": "More than two steps of difference (p365)."},
        {"q": "Final responsibility?", "a": "The dentist (p365)."},
    ],
    "rad_r18_infection_control_exposure": [
        {"q": "Conditions for infection?", "a": "Host, pathogen, portal of entry (p367)."},
        {"q": "Before gloves?", "a": "Chair, head rest, lead apron (p367)."},
        {"q": "After exposure of a film?", "a": "Dry it, put it in the container (p367)."},
        {"q": "Extra precautions for some patients?", "a": "No (p367)."},
    ],
    "rad_r18_film_handling_barrier": [
        {"q": "Barrier: lights off when?", "a": "After gloves are off and hands washed (p368)."},
        {"q": "No barrier: lights off when?", "a": "Before opening the packets (p368)."},
        {"q": "Gloves and film?", "a": "Never touch (p368)."},
        {"q": "Lead foil?", "a": "Rotated away and discarded (p368)."},
    ],
    "rad_r18_legal_issues": [
        {"q": "Owner of the radiograph?", "a": "The dentist (p369)."},
        {"q": "Patient's right?", "a": "Reasonable access (p369)."},
        {"q": "Consent?", "a": "Before exposure (p369)."},
        {"q": "Signed refusal?", "a": "Does not remove liability (p369)."},
    ],
})


# ---------------------------------------------------------------- DMR Chapter 19

_BONE = "#cbd5e1"


def _tag(x, y, n, col=_Y):
    """Numbered marker used with a side legend."""
    return _circ(x, y, 10, col, "#0b1329", 1.8) + _t(x, y + 4, str(n), col, 11, "middle", 700)


def _legend(x, y, rows, gap=24, size=11.5, start=1):
    out = ""
    for i, (s, c) in enumerate(rows):
        yy = y + i * gap
        out += _tag(x, yy, start + i, c) + _t(x + 18, yy + 4, s, _W, size, "start")
    return out


def _svg_r19_tooth():
    p = [_panel(24, 50, 330, 370, "MATURE TOOTH")]
    p += [_path("M120 170 C112 120 140 92 189 98 C238 92 266 120 258 170 Z", "#ffffff", 2, "#f1f5f9")]
    p += [_path("M132 170 C128 134 150 116 189 122 C228 116 250 134 246 170 C240 250 214 350 204 376 C196 388 182 388 174 376 C164 350 138 250 132 170 Z", "#94a3b8", 1.5, "#94a3b8")]
    p += [_path("M168 158 C172 144 206 144 210 158 C208 230 196 320 190 362 C184 320 170 230 168 158 Z", "#1e293b", 1, "#1e293b")]
    p += [f'<ellipse cx="140" cy="194" rx="7" ry="17" fill="#0b1329" opacity="0.6"/><ellipse cx="238" cy="194" rx="7" ry="17" fill="#0b1329" opacity="0.6"/>']
    p += [_path("M44 226 L112 226 L140 330", _BONE, 2), _path("M334 226 L266 226 L238 330", _BONE, 2)]
    p += [_tag(150, 108, 1), _tag(220, 256, 2, _GREEN), _tag(189, 200, 3, "#60a5fa"), _line(106, 194, 134, 194, _RED), _tag(96, 194, 4, _RED), _tag(66, 226, 5, _V)]
    p += [_panel(366, 50, 210, 370, "DEVELOPING ROOT")]
    p += [_path("M422 96 L432 270 L446 318 L456 262 L462 130 Z", "#94a3b8", 1.5, "#94a3b8"), _path("M520 96 L510 270 L496 318 L486 262 L480 130 Z", "#94a3b8", 1.5, "#94a3b8")]
    p += [_keep(_circ(471, 334, 27, _BONE, "#1e293b", 2.5)), _tag(471, 334, 6, "#60a5fa"), _t(471, 384, "Knife-edge root walls,", _W, 11), _t(471, 400, "canal diverges", _W, 11)]
    p += [_panel(588, 50, 288, 370, "KEY")]
    p += [_legend(612, 96, [("Enamel: most radiopaque", _Y), ("Dentin: less radiopaque", _GREEN), ("Pulp: relatively radiolucent", "#60a5fa"), ("Cervical burn out", _RED), ("Alveolar crest", _V), ("Dental papilla in bony crypt", "#60a5fa")], 30)]
    p += [_t(732, 300, "Cementum: not usually apparent", "#fde68a", 11.5), _t(732, 330, "Pulp shrinks with age", _W, 11.5), _t(732, 350, "Dentin forms from the apex coronally", _W, 11.5), _t(732, 384, "Burn out mimics cervical caries", "#fca5a5", 11.5)]
    return _svg(900, 440, "THE TOOTH ON A RADIOGRAPH (DMR p371-372)", p)


def _svg_r19_support():
    p = [_panel(24, 50, 440, 370, "SOCKET AND CREST")]
    for x in (130, 330):
        p += [_path(f"M{x - 40} 130 C{x - 44} 92 {x + 44} 92 {x + 40} 130 Z", "#ffffff", 1.5, "#f1f5f9"), _path(f"M{x - 40} 130 L{x + 40} 130 L{x + 14} 360 Q{x} 376 {x - 14} 360 Z", "#94a3b8", 1.5, "#94a3b8")]
        p += [_path(f"M{x - 52} 172 L{x - 24} 366 Q{x} 396 {x + 24} 366 L{x + 52} 172", "#ffffff", 2.6)]
    p += [_line(182, 172, 278, 172, "#ffffff", False, 2.6), _line(162, 130, 298, 130, _Y, True), _arr(230, 132, 230, 169, _Y), _t(230, 122, "Cementoenamel junction", "#fde68a", 10.5), _t(236, 156, "1.5-2 mm", "#fde68a", 11, "start", 700)]
    p += [_tag(230, 192, 1, _V), _tag(192, 250, 2, _GREEN), _tag(268, 300, 3, "#60a5fa"), _t(230, 340, "Cancellous", _G, 11), _t(230, 354, "bone", _G, 11)]
    p += [_line(268, 290, 296, 262, "#60a5fa"), _line(182, 250, 167, 250, _GREEN)]
    p += [_panel(476, 50, 400, 150, "KEY")]
    p += [_legend(500, 92, [("Alveolar crest: flat behind, pointed in front", _V), ("Lamina dura: thin dense radiopaque line", _GREEN), ("Ligament space: thin radiolucent line", "#60a5fa")], 28)]
    p += [_t(676, 184, "Rounded crest angle = periodontal disease", "#fca5a5", 11.5)]
    p += [_panel(476, 212, 400, 208, "TRABECULAR PATTERN")]
    import random
    rnd = random.Random(19)
    for i, (n, d, k, ln, hz) in enumerate([("Anterior maxilla", "fine, granular, dense", 70, 9, 0), ("Posterior maxilla", "similar, larger spaces", 40, 12, 0), ("Anterior mandible", "coarse, horizontal", 22, 24, 1), ("Posterior mandible", "larger spaces, variable", 12, 26, 0)]):
        x, y = 494 + (i % 2) * 190, 244 + (i // 2) * 88
        p.append(_keep(_rect(x, y, 74, 62, _G, "#1e293b")))
        for _ in range(k):
            a, b = rnd.uniform(x + 3, x + 71 - ln), rnd.uniform(y + 6, y + 56)
            dy = rnd.uniform(-3, 3) if hz else rnd.uniform(-ln, ln)
            p.append(_line(f"{a:.0f}", f"{b:.0f}", f"{a + ln:.0f}", f"{min(y + 60, max(y + 3, b + dy)):.0f}", _BONE, False, 1 if k > 30 else 2))
        w = d.split(", ")
        p += [_t(x + 82, y + 20, n.split()[0], _W, 11, "start", 700), _t(x + 82, y + 34, n.split()[1], _W, 11, "start", 700), _t(x + 82, y + 49, w[0], "#cbd5e1", 9.5, "start"), _t(x + 82, y + 61, ", ".join(w[1:]), "#cbd5e1", 9.5, "start")]
    return _svg(900, 440, "SUPPORTING STRUCTURES OF THE TEETH (DMR p372-374)", p)


def _root(x, top, w, h, up=True):
    """Simple maxillary (roots up) tooth outline."""
    return _path(f"M{x - w} {top + h} L{x - w * 0.3:.0f} {top + 6} Q{x} {top - 6} {x + w * 0.3:.0f} {top + 6} L{x + w} {top + h} L{x + w} {top + h + 44} L{x - w} {top + h + 44} Z", "#94a3b8", 1.4, "#64748b")


def _svg_r19_max_ant():
    p = [_panel(24, 50, 520, 370, "MAXILLARY ANTERIOR REGION")]
    p += [_path("M272 82 C220 82 190 120 186 176 Q230 192 272 178 Z", _G, 1.5, "#050a18"), _path("M296 82 C348 82 378 120 382 176 Q338 192 296 178 Z", _G, 1.5, "#050a18")]
    p += [_rect(272, 80, 24, 100, _BONE, "#94a3b8"), _path("M186 178 Q230 194 284 182 Q338 194 382 178", "#ffffff", 4), _path("M270 180 L284 206 L298 180 Z", "#ffffff", 1.5, "#e2e8f0")]
    p += [_path("M190 132 Q222 118 226 150 Q214 160 190 154 Z", _BONE, 1, "#94a3b8"), _path("M378 132 Q346 118 342 150 Q354 160 378 154 Z", _BONE, 1, "#94a3b8")]
    p += [_circ(258, 172, 5, _Y, "#050a18"), _circ(310, 172, 5, _Y, "#050a18")]
    for x, t, w, h in ((246, 226, 24, 120), (322, 226, 24, 120), (184, 236, 19, 110), (384, 236, 19, 110), (112, 212, 23, 134), (456, 212, 23, 134)):
        p.append(_root(x, t, w, h))
    p += [_line(284, 212, 284, 372, "#050a18", False, 4), _line(281, 212, 281, 372, _BONE, False, 1), _line(287, 212, 287, 372, _BONE, False, 1)]
    p += [f'<ellipse cx="284" cy="268" rx="9" ry="15" fill="#050a18" stroke="{_Y}" stroke-width="1.5"/>', f'<ellipse cx="149" cy="266" rx="12" ry="28" fill="#050a18" stroke="{_RED}" stroke-dasharray="3,3"/>', f'<ellipse cx="462" cy="186" rx="9" ry="13" fill="#050a18" stroke="{_GREEN}" stroke-width="1.5"/>']
    p += [_tag(310, 252, 1), _tag(326, 166, 2), _tag(302, 398, 3, "#60a5fa"), _line(293, 392, 285, 372, "#60a5fa"), _tag(149, 224, 4, _RED), _tag(228, 108, 5, "#60a5fa"), _tag(284, 112, 6, _V), _tag(168, 184, 7, _V), _tag(264, 206, 8, _V), _tag(206, 142, 9, _V), _tag(486, 186, 10, _GREEN)]
    p += [_panel(556, 50, 320, 370, "KEY")]
    p += [_legend(580, 92, [("Incisive foramen (mimics a cyst)", _Y), ("Superior foramina", _Y), ("Median palatine suture", "#60a5fa"), ("Lateral fossa (globulomaxillary trap)", _RED), ("Nasal cavity", "#60a5fa"), ("Nasal septum", _V), ("Floor of the nasal cavity", _V), ("Anterior nasal spine, V-shaped", _V), ("Inferior nasal concha", _V), ("Nasolacrimal canal, above canine", _GREEN)], 28)]
    p += [_t(716, 384, "Violet: radiopaque. Others: radiolucent", "#cbd5e1", 11), _t(716, 404, "Schematic, not to scale", _G, 10)]
    return _svg(900, 440, "MAXILLARY LANDMARKS I (DMR p375-379)", p)


def _svg_r19_max_post():
    p = [_panel(24, 50, 540, 370, "MAXILLARY POSTERIOR REGION")]
    p += [_path("M146 188 C160 110 250 92 340 100 C410 106 440 160 436 216 C400 236 360 210 330 232 C296 250 270 214 236 232 C200 240 158 226 146 188 Z", "#ffffff", 2.4, "#050a18")]
    p += [_path("M40 170 Q100 196 158 160", "#ffffff", 3), _path("M250 104 L262 222", _BONE, 2.2)]
    p += [_path("M296 104 Q330 150 398 158", _BONE, 1.2), _path("M290 110 Q326 160 396 168", _BONE, 1.2)]
    for x, t, w, h in ((92, 214, 21, 126), (158, 238, 19, 102), (210, 244, 19, 96)):
        p.append(_root(x, t, w, h))
    for x in (276, 346, 414):
        p.append(_path(f"M{x - 30} 340 L{x - 22} 236 L{x - 8} 300 L{x} 222 L{x + 8} 300 L{x + 22} 236 L{x + 30} 340 L{x + 30} 384 L{x - 30} 384 Z", "#94a3b8", 1.4, "#64748b"))
    p += [_path("M252 150 L252 188 Q276 214 300 188 L300 150", _Y, 5)]
    p += [_path("M300 166 L548 150 L548 178 L302 190 Z", "#64748b", 1, "#94a3b8")]
    p += [_path("M440 214 Q478 260 458 334 L446 334", _BONE, 2, "#475569"), _path("M478 206 L516 206 L512 296 L484 296 Z", _BONE, 1.5, "#94a3b8"), _path("M494 296 L494 330 Q494 344 480 338", _BONE, 4)]
    p += [_tag(200, 136, 1, "#60a5fa"), _tag(262, 128, 2, _V), _tag(350, 134, 3, "#60a5fa"), _tag(134, 146, 4, _V), _tag(276, 178, 5), _tag(430, 168, 6, _V), _tag(456, 276, 7, _V), _tag(498, 240, 8, _V), _tag(512, 330, 9, _V)]
    p += [_panel(576, 50, 300, 370, "KEY")]
    p += [_legend(600, 92, [("Maxillary sinus, radiolucent", "#60a5fa"), ("Septum", _V), ("Nutrient canal", "#60a5fa"), ("Inverted Y, above the canine", _V), ("Zygomatic process: J or U", _Y), ("Zygoma: diffuse band", _V), ("Tuberosity: bulge", _V), ("Pterygoid plates: no trabeculae", _V), ("Hamulus: hook", _V)], 28)]
    p += [_t(726, 362, "Roots above the sinus floor:", "#fca5a5", 11.5), _t(726, 378, "usually an illusion of projection", "#fca5a5", 11.5), _t(726, 404, "Schematic, not to scale", _G, 10)]
    return _svg(900, 440, "MAXILLARY LANDMARKS II (DMR p380-384)", p)


def _svg_r19_mandible():
    p = [_panel(24, 50, 560, 370, "MANDIBLE, INNER AND OUTER FEATURES TOGETHER")]
    p += [_path("M60 250 L400 238 C430 230 436 170 440 104 Q456 86 474 112 Q490 146 508 112 Q530 92 550 116 L540 320 Q530 366 470 366 L120 366 Q64 350 60 250 Z", _BONE, 2, "#24314f")]
    for x in (88, 118, 148, 184, 222, 262, 314, 368):
        w = 11 if x < 240 else 20
        p.append(_path(f"M{x - w} 246 L{x - w} 208 Q{x} 196 {x + w} 208 L{x + w} 246 L{x + 3} 288 L{x - 3} 288 Z", "#94a3b8", 1.2, "#64748b"))
    p += [_path("M446 160 Q438 236 372 262", _Y, 5), _path("M470 190 Q452 262 376 284", _GREEN, 5), _path("M376 284 Q250 322 130 350", _V, 4)]
    p += [_path("M508 214 Q470 326 236 312", "#ffffff", 9), _path("M508 214 Q470 326 236 312", "#050a18", 6), _circ(228, 306, 8, _RED, "#050a18", 2)]
    p += [f'<ellipse cx="372" cy="340" rx="62" ry="15" fill="#050a18" opacity="0.7" stroke="#60a5fa" stroke-dasharray="4,3"/>', _line(120, 366, 470, 366, "#ffffff", False, 5)]
    p += [_tag(446, 108, 1, _V), _tag(424, 206, 2, _Y), _tag(444, 262, 3, _GREEN), _tag(180, 336, 4, _V), _tag(488, 270, 5, "#60a5fa"), _tag(212, 326, 6, _RED), _tag(372, 340, 7, "#60a5fa"), _tag(300, 382, 8, "#e2e8f0")]
    p += [_panel(596, 50, 280, 236, "KEY")]
    p += [_legend(618, 88, [("Coronoid: seen on maxillary film", _V), ("External oblique ridge (upper)", _Y), ("Internal oblique ridge (lower)", _GREEN), ("Mylohyoid ridge", _V), ("Mandibular canal", "#60a5fa"), ("Mental foramen (lesion trap)", _RED), ("Submandibular fossa", "#60a5fa"), ("Inferior border", "#e2e8f0")], 25, 11)]
    p += [_panel(596, 296, 280, 124, "MIDLINE, BELOW THE INCISORS"), _circ(646, 366, 14, _BONE, "#24314f", 5), _circ(646, 366, 3.5, "#050a18", "#050a18"), _t(674, 352, "Genial tubercles: ring", _W, 11, "start"), _t(674, 370, "Lingual foramen: dot", _W, 11, "start"), _t(674, 388, "Mental ridge: band", _W, 11, "start"), _t(674, 406, "Mental fossa: above the ridge", _W, 11, "start")]
    return _svg(900, 440, "MANDIBULAR LANDMARKS (DMR p384-389)", p)


def _svg_r19_materials():
    p = [_panel(24, 50, 852, 236, "FROM COMPLETELY RADIOLUCENT TO COMPLETELY RADIOPAQUE")]
    rows = [("Silicates", "completely|radiolucent", 10, "#fff"), ("Porcelain", "radiolucent", 45, "#fff"), ("Composites", "radiolucent, may|be radiopaque", 80, "#fff"), ("Ca hydroxide", "radiopaque, may|be radiolucent", 150, "#000"), ("Gutta percha", "radiopaque", 200, "#000"), ("Silver points", "completely|radiopaque", 250, "#000"), ("Steel, gold", "completely|radiopaque", 250, "#000"), ("Amalgam", "completely|radiopaque", 250, "#000")]
    for i, (n, d, v, c) in enumerate(rows):
        x = 38 + i * 103
        p += [f'<rect x="{x}" y="96" width="101" height="96" fill="rgb({v},{v},{v})" stroke="#475569"/>', _t(x + 50, 149, n, c, 12, "middle", 700)]
        for j, s in enumerate(d.split("|")):
            p.append(_t(x + 50, 214 + j * 15, s, _W, 10.5))
    p += [_t(450, 268, "Shades show the group only; the book gives no measured order within a group", _G, 10.5)]
    for i, (n, d) in enumerate([("THICKNESS", "First factor"), ("DENSITY", "Second factor"), ("ATOMIC NUMBER", "Third factor")]):
        x = 24 + i * 290
        p += [_panel(x, 300, 272, 100, n), _t(x + 136, 354, d, _W, 13)]
    return _svg(900, 420, "RESTORATIVE MATERIALS ON THE FILM (DMR p389-390)", p)


def _svg_r19_sequence():
    p = [_panel(24, 50, 852, 218, "PANORAMIC FILM: SIX STAGES, A TO F")]
    st = [("A. OVERVIEW", ["Age: chronological,", "developmental", "Trace all outlines"], _Y), ("B. TEETH", ["Number, stage,", "position, crowns,", "roots"], "#60a5fa"), ("C. APICES", ["Lamina dura intact?", "Radiolucency or", "radiopacity?"], _RED), ("D. PERIODONTIUM", ["Ligament width,", "crest, bone loss,", "furcation, calculus"], _GREEN), ("E. MANDIBLE", ["Shape, outline,", "lower border,", "condylar heads"], _V), ("F. OTHERS", ["Antra,", "nasal cavity,", "styloid process"], _G)]
    for i, (h, ls, c) in enumerate(st):
        x = 38 + i * 140
        p += [_rect(x, 96, 124, 140, c, "#13223e", 1.8), _t(x + 62, 120, h, c, 11.5, "middle", 700)] + [_t(x + 62, 152 + j * 24, s, _W, 11) for j, s in enumerate(ls)]
        if i:
            p.append(_arr(x - 15, 166, x - 2, 166))
    p += [_panel(24, 280, 420, 140, "VIEWING CONDITIONS")] + [_t(44, 322 + i * 21, s, _W, 11.5, "start") for i, s in enumerate(["Reduced ambient light; films mounted", "View box: even light, same size as the film", "Intense light for dark regions", "Magnifying glass for small regions"])]
    p += [_panel(456, 280, 420, 140, "INTRAORAL FILMS")] + [_t(476, 322 + i * 21, s, _W, 11.5, "start") for i, s in enumerate(["Periapical first, bitewing second", "Landmarks, trabeculae, compare the other side", "Alveolar process, then each tooth", "Ligament space and lamina dura"])]
    return _svg(900, 440, "HOW TO VIEW A RADIOGRAPH (DMR p391-392)", p)


def _svg_r19_five():
    p = [_panel(24, 50, 330, 200, "STEP 1: EPICENTER")]
    p += [_rect(44, 92, 290, 140, _G, "#17233f"), _line(44, 172, 334, 172, "#ffffff", False, 9), _line(44, 172, 334, 172, "#050a18", False, 6), _circ(110, 128, 17, _GREEN, "none"), _circ(110, 208, 17, _RED, "none"), _circ(296, 172, 10, _V, "#241f45")]
    p += [_t(136, 132, "Above canal: odontogenic", "#6ee7b7", 11, "start"), _t(136, 212, "Below: unlikely odontogenic", "#fca5a5", 11, "start"), _t(210, 160, "In canal: neural, vascular", "#ddd6fe", 11)]
    p += [_panel(366, 50, 510, 200, "STEP 2: BORDER")]
    bs = [("Punched out", "myeloma"), ("Corticated", "cyst"), ("Sclerotic", "PCD"), ("Soft tissue rim", "odontoma"), ("Blending", "fibrous dysplasia"), ("Invasive", "malignancy")]
    for i, (n, e) in enumerate(bs):
        x, y = 416 + i * 82, 136
        p.append(_rect(x - 36, 94, 72, 84, "#475569", "#64748b"))
        if i == 0:
            p.append(_circ(x, y, 21, "#050a18", "#050a18"))
        elif i == 1:
            p.append(_circ(x, y, 21, "#ffffff", "#050a18", 2))
        elif i == 2:
            p.append(_circ(x, y, 22, "#f1f5f9", "#050a18", 8))
        elif i == 3:
            p += [_circ(x, y, 24, "#ffffff", "#050a18", 1.5), _circ(x, y, 16, "#f1f5f9", "#f1f5f9")]
        elif i == 4:
            p += [f'<circle cx="{x}" cy="{y}" r="{r}" fill="#1e293b" opacity="0.28"/>' for r in (30, 24, 18, 12)]
        else:
            p.append(_path(f"M{x - 26} {y - 8} L{x - 10} {y - 14} L{x - 6} {y - 32} L{x + 6} {y - 16} L{x + 28} {y - 22} L{x + 16} {y} L{x + 30} {y + 18} L{x + 8} {y + 14} L{x - 4} {y + 32} L{x - 10} {y + 12} L{x - 30} {y + 16} L{x - 16} {y + 2} Z", "#050a18", 1, "#050a18"))
        p += [_t(x, 198, n, _W, 10.5, "middle", 700), _t(x, 214, e, "#cbd5e1", 9.5)]
    p += [_t(621, 238, "First four: well-defined. Last two: ill-defined. PCD = periapical cemental dysplasia", "#fde68a", 10)]
    p += [_panel(24, 262, 200, 158, "STEP 3: INSIDE")] + [_t(124, 306 + i * 22, s, _W, 11) for i, s in enumerate(["Radiolucent", "Mixed", "Radiopaque", "Septa: soap bubble,", "tennis racket"])]
    p += [_panel(234, 262, 232, 158, "STEP 4: NEIGHBOURS")] + [_t(350, 306 + i * 22, s, _W, 11) for i, s in enumerate(["Teeth displaced: slow growth", "Lamina dura lost: malignancy", "Canal pushed up: fibrous", "dysplasia", "Cortex and periosteum"])]
    p += [_panel(476, 262, 400, 158, "STEP 5: DECISIONS"), _box(488, 300, 80, 40, "Normal?", _GREEN), _box(582, 300, 100, 40, "Developmental|or acquired?", _Y, 9.5), _box(696, 300, 76, 40, "Classify", "#60a5fa"), _box(786, 300, 78, 40, "Proceed", _V), _arr(568, 320, 581, 320), _arr(682, 320, 695, 320), _arr(772, 320, 785, 320), _t(676, 366, "Cyst, benign, malignant, inflammatory, dysplasia,", _W, 11), _t(676, 384, "vascular, metabolic, trauma", _W, 11), _t(676, 407, "Proceed: other radiographs, biopsy, observation", "#ddd6fe", 11)]
    return _svg(900, 440, "FIVE STEP ANALYSIS OF AN INTRAOSSEOUS LESION (DMR p392-394)", p)


def _svg_r19_appear():
    p = []
    names = [("PUNCHED OUT", "Multiple myeloma"), ("SOAP BUBBLE", "Ameloblastoma"), ("TENNIS RACKET", "Odontogenic myxoma"), ("SUNRAY", "Osteosarcoma, Ewing's"), ("ONION PEEL", "Garre's, Ewing's"), ("HAIR ON END", "Thalassemia, sickle cell"), ("HEART SHAPED", "Incisive canal cyst"), ("DRIVEN SNOW", "Pindborg tumor (CEOT)")]
    import math
    import random
    rnd = random.Random(7)
    for i, (n, d) in enumerate(names):
        x, y = 24 + (i % 4) * 215, 50 + (i // 4) * 188
        cx, cy = x + 103, y + 86
        p += [_panel(x, y, 207, 178, n), _rect(x + 28, y + 36, 150, 104, "#475569", "#475569"), _t(cx, y + 163, d, _W, 11.5)]
        if i == 0:
            p += [_circ(cx + a, cy + b, r, "#050a18", "#050a18") for a, b, r in ((-40, -20, 13), (6, -26, 10), (42, -4, 14), (-14, 14, 12), (-50, 26, 9), (22, 32, 11))]
        elif i == 1:
            p += [_circ(cx + a, cy + b, r, "#f1f5f9", "#0b1329", 2) for a, b, r in ((-34, -8, 25), (8, -22, 20), (38, 4, 24), (4, 20, 18), (-24, 30, 13))]
        elif i == 2:
            p.append(f'<ellipse cx="{cx}" cy="{cy}" rx="62" ry="40" fill="#0b1329" stroke="#f1f5f9" stroke-width="2"/>')
            for k in range(-2, 3):
                hy = 40 * math.sqrt(1 - (k * 22 / 62) ** 2)
                p.append(_line(cx + k * 22, f"{cy - hy:.0f}", cx + k * 22, f"{cy + hy:.0f}", "#f1f5f9"))
            for k in (-1, 0, 1):
                hx = 62 * math.sqrt(1 - (k * 20 / 40) ** 2)
                p.append(_line(f"{cx - hx:.0f}", cy + k * 20, f"{cx + hx:.0f}", cy + k * 20, "#f1f5f9"))
        elif i == 3:
            p.append(_rect(x + 28, cy + 22, 150, 32, "#e2e8f0", "#94a3b8"))
            for k in range(11):
                a = math.pi * (0.08 + 0.84 * k / 10)
                p.append(_line(f"{cx - 16 * math.cos(a):.0f}", f"{cy + 22 - 8 * math.sin(a):.0f}", f"{cx - 64 * math.cos(a):.0f}", f"{cy + 22 - 62 * math.sin(a):.0f}", "#f8fafc", False, 2))
        elif i == 4:
            p.append(_rect(x + 28, cy + 26, 150, 28, "#e2e8f0", "#94a3b8"))
            p += [_path(f"M{cx - 60} {cy + 24 - k * 3} Q{cx} {cy + 6 - k * 22} {cx + 60} {cy + 24 - k * 3}", "#f8fafc", 3) for k in range(1, 5)]
        elif i == 5:
            p.append(_path(f"M{cx - 70} {cy + 46} Q{cx} {cy - 24} {cx + 70} {cy + 46}", "#f8fafc", 4))
            for k in range(15):
                u = k / 14
                bx = cx - 70 + 140 * u
                by = (1 - u) ** 2 * (cy + 46) + 2 * u * (1 - u) * (cy - 24) + u ** 2 * (cy + 46)
                p.append(_line(f"{bx:.0f}", f"{by:.0f}", f"{bx + (u - 0.5) * 22:.0f}", f"{by - 26:.0f}", "#f8fafc", False, 2))
        elif i == 6:
            p.append(_path(f"M{cx} {cy + 42} C{cx - 66} {cy} {cx - 44} {cy - 48} {cx} {cy - 18} C{cx + 44} {cy - 48} {cx + 66} {cy} {cx} {cy + 42} Z", "#f1f5f9", 2, "#0b1329"))
        else:
            p.append(f'<ellipse cx="{cx}" cy="{cy}" rx="64" ry="42" fill="#0b1329" stroke="#94a3b8"/>')
            for _ in range(60):
                a, r = rnd.uniform(0, 6.28), math.sqrt(rnd.random())
                p.append(_circ(f"{cx + 56 * r * math.cos(a):.0f}", f"{cy + 35 * r * math.sin(a):.0f}", rnd.choice((1.5, 2, 3)), "#f8fafc", "#f8fafc", 0.5))
    p.append(_t(450, 432, "Schematic patterns only; see Table 19.2 for every lesion listed under each name", _G, 10.5))
    return _svg(900, 446, "EIGHT NAMED APPEARANCES (DMR p395)", p)


REGISTRY.update({
    "rad_r19_landmark_classification_tooth": _svg_r19_tooth,
    "rad_r19_supporting_structures": _svg_r19_support,
    "rad_r19_maxilla_anterior": _svg_r19_max_ant,
    "rad_r19_maxilla_posterior": _svg_r19_max_post,
    "rad_r19_mandible_landmarks": _svg_r19_mandible,
    "rad_r19_restorative_materials": _svg_r19_materials,
    "rad_r19_interpretation_sequence": _svg_r19_sequence,
    "rad_r19_five_step_analysis": _svg_r19_five,
    "rad_r19_lesion_appearance_tables": _svg_r19_appear,
})

LAYMAN_ANALOGIES.update({
    "rad_r19_landmark_classification_tooth": {"title": "A Candle in Frosted Glass", "analogy": "Thick glass blocks the most light and the hollow inside lets it through. Enamel is the thick glass, dentin the frosted layer and the pulp the hollow."},
    "rad_r19_supporting_structures": {"title": "A Post in a Lined Hole", "analogy": "The lining of the hole is the lamina dura, the thin gap around the post is the ligament space, and the ground surface is the alveolar crest. A post that carries a heavy load needs a thicker lining."},
    "rad_r19_maxilla_anterior": {"title": "Looking Up at a House From the Front Gate", "analogy": "The two nasal fossae are the windows, the septum is the post between them, the nasal floor is the sill and the spine is the bracket below the middle of the sill."},
    "rad_r19_maxilla_posterior": {"title": "A Ceiling With a Dip", "analogy": "A lamp in front of a sagging ceiling can look as if it goes through it. Roots in front of a dipping sinus floor look as if they enter the sinus, but they do not."},
    "rad_r19_mandible_landmarks": {"title": "Two Stair Rails", "analogy": "One rail is fixed outside the stairs and one inside. From the side you see two lines: the upper one is the external oblique ridge and the lower one is the internal."},
    "rad_r19_restorative_materials": {"title": "Shadows of Kitchen Things", "analogy": "A steel spoon throws a solid shadow and a clear glass almost none. Metals are the spoon, silicate is the glass."},
    "rad_r19_interpretation_sequence": {"title": "A Pilot's Checklist", "analogy": "The pilot reads the same list in the same order before every flight, even after a thousand flights. Read every film the same way."},
    "rad_r19_five_step_analysis": {"title": "Describing a Stranger to the Police", "analogy": "Where were they, what was their outline, what were they wearing, whom did they push, and only then who might it be. The five steps go in the same order."},
    "rad_r19_lesion_appearance_tables": {"title": "Shapes in the Clouds", "analogy": "Many different clouds can look like a sheep. A named appearance is a memory aid; several lesions can share one shape."},
})

FLASHCARDS.update({
    "rad_r19_landmark_classification_tooth": [
        {"q": "Densest structure in the body?", "a": "Enamel (p371)."},
        {"q": "Tooth tissue not usually apparent?", "a": "Cementum (p371)."},
        {"q": "Cervical burn out mimics?", "a": "Cervical or root caries (p371)."},
        {"q": "Radiolucency at a developing apex?", "a": "Dental papilla in its bony crypt (p372)."},
    ],
    "rad_r19_supporting_structures": [
        {"q": "Crest level?", "a": "1.5 to 2 mm below the cementoenamel junction (p373)."},
        {"q": "Lamina dura in heavy occlusion?", "a": "Wider and denser (p373)."},
        {"q": "Ligament space is thinnest?", "a": "Middle of the root (p373)."},
        {"q": "Trabeculae, anterior mandible?", "a": "Coarse, few, more horizontal (p374)."},
    ],
    "rad_r19_maxilla_anterior": [
        {"q": "Lateral fossa mimics?", "a": "Globulomaxillary cyst (p377)."},
        {"q": "V-shaped midline opacity?", "a": "Anterior nasal spine (p378)."},
        {"q": "Septum is made of?", "a": "Vomer, ethmoid, cartilage (p377)."},
        {"q": "Nasolacrimal canal on film?", "a": "Above the canine, steep vertical angulation (p378)."},
    ],
    "rad_r19_maxilla_posterior": [
        {"q": "Inverted Y is formed by?", "a": "Nasal floor and anterior sinus border (p381)."},
        {"q": "Zygomatic process shape?", "a": "J or U above the first molar (p383)."},
        {"q": "Hamulus arises from?", "a": "Medial pterygoid plate (p383)."},
        {"q": "Sinus at birth?", "a": "Size of a small pea (p380)."},
    ],
    "rad_r19_mandible_landmarks": [
        {"q": "Upper oblique ridge on film?", "a": "External (p387)."},
        {"q": "Symphysis fuses by?", "a": "End of the first year (p386)."},
        {"q": "Coronoid is seen on?", "a": "Maxillary molar film (p389)."},
        {"q": "Genial tubercle muscles?", "a": "Genioglossus, geniohyoid (p384)."},
    ],
    "rad_r19_restorative_materials": [
        {"q": "Three factors?", "a": "Thickness, density, atomic number (p389)."},
        {"q": "Silicate?", "a": "Completely radiolucent (p390)."},
        {"q": "Calcium hydroxide base?", "a": "Generally radiopaque, may be radiolucent (p389)."},
        {"q": "Porcelain?", "a": "Radiolucent (p390)."},
    ],
    "rad_r19_interpretation_sequence": [
        {"q": "Interpretation?", "a": "Explanation of what is viewed (p390)."},
        {"q": "Read first?", "a": "Periapical, then bitewing (p391)."},
        {"q": "Most important finding may be?", "a": "Absence of a normal structure (p391)."},
        {"q": "Panoramic stage A?", "a": "General overview (p391)."},
    ],
    "rad_r19_five_step_analysis": [
        {"q": "Below the canal?", "a": "Unlikely to be odontogenic (p392)."},
        {"q": "Wide radiopaque border?", "a": "Sclerotic margin (p393)."},
        {"q": "Canal displaced superiorly?", "a": "Fibrous dysplasia (p393)."},
        {"q": "Expansion without cortex?", "a": "Rapidly growing lesion (p394)."},
    ],
    "rad_r19_lesion_appearance_tables": [
        {"q": "Driven snow?", "a": "Pindborg tumor (p395)."},
        {"q": "Candlestick?", "a": "Pyknodysostosis (p395)."},
        {"q": "Codman's triangle?", "a": "Osteosarcoma (p395)."},
        {"q": "Salt and pepper?", "a": "Hyperparathyroidism (p395)."},
    ],
})


# ---------------------------------------------------------------- DMR Chapter 20

def _ell(cx, cy, rx, ry, col="#e2e8f0", fill="none", width=1.5, extra=""):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{col}" stroke-width="{width}"{extra}/>'


def _svg_r20_hu():
    p = [_panel(24, 50, 560, 370, "HOUNSFIELD SCALE (TABLE 20.1)")]
    y0 = lambda hu: 380 - (hu + 1000) * 0.14
    for hu in (-1000, -500, 0, 500, 1000):
        p += [_line(92, f"{y0(hu):.0f}", 566, f"{y0(hu):.0f}", "#334155", hu != 0, 1), _t(84, f"{y0(hu) + 4:.0f}", str(hu), "#fde68a", 11, "end")]
    bars = [("Air", -1000, -990, "-990 to -1000", _G), ("Lungs", -950, -550, "-550 to -950", "#60a5fa"), ("Fat", -100, -80, "-80 to -100", _Y), ("Water", -4, 4, "-4 to +4", "#60a5fa"), ("Blood", 50, 60, "50 to 60", _RED), ("Liver", 50, 70, "50 to 70", _RED), ("Spongy", 50, 200, "50 to 200", _GREEN), ("Compact", 250, 1040, "250 upwards", _W)]
    for i, (n, a, b, v, c) in enumerate(bars):
        x = 102 + i * 59
        top, h = y0(b), max(4, (b - a) * 0.14)
        p.append(f'<rect x="{x}" y="{top:.0f}" width="38" height="{h:.0f}" fill="{c}"/>')
        ty = top - (32 if n == "Fat" else 20) if n != "Compact" else top + h + 16  # the words of Fat stand clear of the zero line
        p += [_t(x + 19, f"{ty:.0f}", n, _W, 10.5, "middle", 700), _t(x + 19, f"{ty + 13:.0f}", v, "#cbd5e1", 8.5)]
    p += [_t(304, 408, "Kidneys 20 to 40, pancreas 30 to 50 HU", _G, 10.5)]
    p += [_panel(600, 50, 276, 196, "WINDOWING"), '<defs><linearGradient id="r20w" x1="0" x2="1"><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#fff"/></linearGradient></defs>', _rect(620, 112, 70, 34, _G, "#000"), f'<rect x="690" y="112" width="96" height="34" fill="url(#r20w)" stroke="{_G}"/>', _rect(786, 112, 70, 34, _G, "#fff")]
    p += [_arr(738, 92, 738, 110, _V), _t(738, 88, "Level = center", "#ddd6fe", 11), _line(690, 158, 786, 158, _GREEN, False, 2), _line(690, 152, 690, 164, _GREEN), _line(786, 152, 786, 164, _GREEN), _t(738, 180, "Width = range shown", "#6ee7b7", 11), _t(738, 206, "Wide window: less contrast", _W, 11), _t(738, 226, "Eye sees about 80 grays", _W, 11)]
    p += [_panel(600, 258, 276, 162, "CT NUMBER"), _t(738, 304, "1000 x (mu - mu water) / mu water", _Y, 12, "middle", 700), _t(738, 332, "Water 0, air -1000", _W, 11.5), _t(738, 354, "Scanners: -1024 to +3071 HU", _W, 11.5), _t(738, 384, "Scout: beam fixed, couch moves", "#93c5fd", 11.5), _t(738, 402, "Line width 1.5 - 2 mm", "#93c5fd", 11.5)]
    return _svg(900, 440, "HOUNSFIELD SCALE AND WINDOWING (DMR p397-399)", p)


def _svg_r20_mpr():
    p = [_panel(24, 50, 270, 330, "AXIAL STACK")]
    for i in range(7):
        y = 290 - i * 26
        p.append(f'<polygon points="70,{y} 200,{y} 250,{y - 34} 120,{y - 34}" fill="#1e3a6e" fill-opacity="0.85" stroke="#60a5fa"/>')
    p += [_t(159, 330, "Same rows and columns aligned", _W, 11.5), _t(159, 352, "First result of every CT", "#cbd5e1", 11)]
    p += [_arr(300, 215, 326, 215), _panel(332, 50, 270, 330, "MPR: ANY PLANE")]
    for i, (n, c) in enumerate([("Axial", "#60a5fa"), ("Sagittal", _GREEN), ("Coronal", _Y), ("Oblique", _V)]):
        x, y = 350 + (i % 2) * 122, 90 + (i // 2) * 116
        p += [_rect(x, y, 112, 104, c, "#0b1329", 1.8), _t(x + 56, y + 94, n, c, 11.5, "middle", 700)]
        cx, cy = x + 56, y + 44
        p.append([_ell(cx, cy, 28, 34, _BONE, "#334155"), _path(f"M{cx - 26} {cy + 26} Q{cx - 40} {cy - 34} {cx + 4} {cy - 34} Q{cx + 36} {cy - 30} {cx + 30} {cy + 4} L{cx + 22} {cy + 30} Z", _BONE, 1.5, "#334155"), _path(f"M{cx} {cy - 34} Q{cx + 36} {cy - 28} {cx + 26} {cy + 8} Q{cx + 16} {cy + 34} {cx} {cy + 34} Q{cx - 16} {cy + 34} {cx - 26} {cy + 8} Q{cx - 36} {cy - 28} {cx} {cy - 34} Z", _BONE, 1.5, "#334155"), _ell(cx, cy, 22, 36, _BONE, "#334155", 1.5, f' transform="rotate(38 {cx} {cy})"')][i])
    p += [_t(467, 344, "Four-quadrant display is standard", _W, 11.5), _t(467, 364, "STS: thin slices into slabs, for vessels", "#cbd5e1", 10.5)]
    p += [_arr(608, 215, 634, 215), _panel(640, 50, 236, 330, "3D DISPLAY")]
    p += [_path("M700 110 Q758 74 816 110 Q838 150 820 190 L806 206 L800 250 Q758 276 716 250 L710 206 L696 190 Q678 150 700 110 Z", "#ffffff", 1.5, "#94a3b8"), _ell(734, 172, 17, 14, "#0b1329", "#0b1329"), _ell(782, 172, 17, 14, "#0b1329", "#0b1329"), _path("M758 190 L748 212 L768 212 Z", "#0b1329", 1, "#0b1329"), _line(728, 232, 788, 232, "#0b1329", False, 3)]
    p += [_t(758, 304, "Needs position and", _W, 11.5), _t(758, 320, "viewing direction", _W, 11.5), _t(758, 348, "Best: skeleton and", "#cbd5e1", 11), _t(758, 364, "contrast-filled vessels", "#cbd5e1", 11)]
    p += [_t(450, 408, "Measure on 2D: distance, area, angle, volume, density over the ROI", _Y, 13, "middle", 700)]
    return _svg(900, 430, "FROM AXIAL SLICES TO 3D (DMR p399)", p)


def _svg_r20_relax():
    p = []
    for i, (h, l1, l2, c1, c2) in enumerate([("T1 RECOVERY", "Short T1 (fat): more signal", "Long T1 (water)", _Y, "#60a5fa"), ("T2 DECAY", "Long T2 (water): more signal", "Short T2", "#60a5fa", _Y)]):
        x = 24 + i * 290
        p += [_panel(x, 50, 278, 230, h), _line(x + 36, 86, x + 36, 246, _W), _line(x + 36, 246, x + 262, 246, _W), _t(x + 150, 266, "Time")]
        if i == 0:
            p += [_path(f"M{x + 36} 246 C{x + 76} 130 {x + 130} 104 {x + 256} 98", c1, 2.6), _path(f"M{x + 36} 246 C{x + 96} 214 {x + 170} 172 {x + 256} 150", c2, 2.6), _line(x + 122, 120, x + 122, 199, _GREEN, True, 2), _t(x + 130, 164, "T1 contrast", "#6ee7b7", 11, "start"), _t(x + 166, 90, l1, "#fde68a", 10.5), _t(x + 206, 194, l2, "#93c5fd", 10.5)]
        else:
            p += [_path(f"M{x + 36} 92 C{x + 96} 122 {x + 170} 158 {x + 256} 176", c1, 2.6), _path(f"M{x + 36} 92 C{x + 70} 196 {x + 130} 232 {x + 256} 240", c2, 2.6), _line(x + 130, 141, x + 130, 224, _GREEN, True, 2), _t(x + 138, 192, "T2 contrast", "#6ee7b7", 11, "start"), _t(x + 172, 110, l1, "#93c5fd", 10.5), _t(x + 66, 232, l2, "#fde68a", 10.5)]
    p += [_panel(604, 50, 272, 230, "GRADIENTS"), _flow(630, 90, 220, 38, ["Slice selection", "Frequency encoding: long axis", "Phase encoding: short axis"], 20, [_Y, _GREEN, _V]), _t(740, 266, "K space, then Fast Fourier Transform", _W, 10.5)]
    p += [_panel(24, 292, 852, 128, "TR AND TE (TABLE 20.2)")]
    for i, (n, tr, te, lk, c) in enumerate([("T1 WEIGHTED", "TR short 250-700 ms", "TE short 10-25 ms", "Fat bright, water dark", _Y), ("T2 WEIGHTED", "TR long 2000 ms or more", "TE long 60 ms or more", "Water bright, fat intermediate", "#60a5fa"), ("PROTON DENSITY", "TR long 2000 ms or more", "TE short 10-25 ms", "Many protons = bright", _GREEN)]):
        cx = 166 + i * 284
        p += [_t(cx, 342, n, c, 12.5, "middle", 700), _t(cx, 362, tr, _W, 11.5), _t(cx, 380, te, _W, 11.5), _t(cx, 402, lk, "#cbd5e1", 11.5)]
    return _svg(900, 440, "MRI CONTRAST AND WEIGHTING (DMR p400-402)", p)


def _svg_r20_neck():
    p = [_panel(24, 50, 440, 370, "NODE LEVELS I TO VI")]
    p += [_path("M70 210 L80 176 Q150 196 250 170 L262 104 L300 100 L306 176 Q330 250 380 290 L420 330 L420 396 L120 396 L124 330 Q138 280 118 236 Q90 232 70 210 Z", _BONE, 1.8, "#1b2540")]
    p += [_path("M302 140 L330 160 Q270 270 176 384 L146 384 Q220 260 302 140 Z", _RED, 1.5, "#4c1d2b"), _t(184, 362, "SCM", "#fca5a5", 10.5)]
    p += [_circ(130, 216, 24, _Y, "#3a2f10"), _t(130, 221, "I", "#fde68a", 14, "middle", 700)]
    for y, x, s in ((192, 268, "II"), (254, 234, "III"), (316, 206, "IV")):
        p += [_circ(x, y, 21, "#60a5fa", "#14284f"), _t(x, y + 5, s, "#bfdbfe", 14, "middle", 700)]
    p += [_circ(316, 300, 24, _GREEN, "#0f3b33"), _t(316, 305, "V", "#6ee7b7", 14, "middle", 700), _circ(150, 296, 20, _V, "#241f45"), _t(150, 301, "VI", "#ddd6fe", 13, "middle", 700)]
    p += [_t(244, 412, "II, III, IV: upper, middle, lower third of the internal jugular chain", _W, 10.5)]
    p += [_panel(476, 50, 400, 218, "AXIAL CT AT THE TRACHEA")]
    p += [_ell(676, 168, 150, 74, _BONE, "#1b2540"), _circ(676, 130, 16, _W, "#050a18"), _path("M656 118 Q644 140 656 156 M696 118 Q708 140 696 156", _GREEN, 9), _path("M640 190 Q676 168 712 190 L700 214 L652 214 Z", _W, 1.5, "#cbd5e1")]
    for sx in (-1, 1):
        p += [_circ(676 + sx * 46, 154, 8, _RED, "#7f1d1d"), _circ(676 + sx * 68, 158, 13 if sx < 0 else 10, "#60a5fa", "#1e3a8a"), _ell(676 + sx * 98, 146, 14, 25, _RED, "#4c1d2b")]
    p += [_line(684, 118, 716, 84, _G), _t(720, 86, "Trachea", _W, 10.5, "start"), _line(704, 136, 760, 100, _G), _t(764, 102, "Thyroid", _W, 10.5, "start"), _line(630, 160, 592, 224, _G), _t(586, 252, "Common carotid", "#fca5a5", 10.5), _line(608, 166, 540, 206, _G), _t(520, 220, "Jugular", "#93c5fd", 10.5), _line(788, 150, 826, 150, _G), _t(830, 154, "SCM", _W, 10.5, "start"), _t(796, 256, "Jugular lateral to carotid", "#cbd5e1", 10.5)]
    p += [_panel(476, 280, 400, 140, "NUMBERS AND CLUES")] + [_t(496, 322 + i * 22, s, _W, 11.5, "start") for i, s in enumerate(["Node over 10 mm: often abnormal", "Jugulodigastric node: normal up to 15 mm", "Vessel: constant size; node: size changes", "Delphian nodes = pretracheal (level VI)"])]
    return _svg(900, 440, "CT ANATOMY OF THE NECK (DMR p401-404)", p)


def _svg_r20_naso():
    p = [_panel(24, 50, 560, 370, "AXIAL SECTION, NASOPHARYNX (SCHEMATIC)")]
    p += [_path("M304 110 C270 120 262 170 258 200 L240 226 L262 236 L280 250 L328 250 L346 236 L368 226 L350 200 C346 170 338 120 304 110 Z", _W, 1.8, "#050a18"), _t(304, 196, "Airway", _W, 11)]
    p += [_path("M250 262 Q304 246 358 262 L346 306 L262 306 Z", _W, 1.5, "#cbd5e1"), _t(304, 288, "Clivus", "#0b1329", 11.5, "middle", 700)]
    for s in (-1, 1):
        X = lambda v: 304 + s * v
        p += [_ell(X(40), 192, 11, 15, _GREEN, "#0f3b33"), _path(f"M{X(74)} 150 Q{X(62)} 200 {X(90)} 246 L{X(106)} 240 Q{X(88)} 200 {X(92)} 152 Z", _Y, 1.2, "#5b4a12"), _ell(X(124), 192, 25, 44, _RED, "#4c1d2b"), _rect(min(X(158), X(172)), 140, 14, 120, _W, "#e2e8f0"), _ell(X(196), 190, 18, 48, _RED, "#4c1d2b")]
        p += [_circ(X(118), 262, 6, _W, "#ffffff"), _circ(X(88), 278, 9, _RED, "#7f1d1d"), _circ(X(108), 292, 11, "#60a5fa", "#1e3a8a"), _ell(X(184), 292, 30, 22, _V, "#2e2554")]
    p += [_tag(264, 192, 1, _GREEN), _tag(236, 234, 2, _RED), _tag(222, 178, 3), _tag(186, 262, 4, _W), _tag(412, 292, 5, "#60a5fa"), _tag(180, 192, 6, _RED), _tag(108, 190, 7, _RED), _tag(120, 292, 8, _V)]
    p += [_t(304, 346, "Tumor from the pharynx pushes on 3 from the medial side", "#6ee7b7", 11.5), _t(304, 368, "Parotid or pterygoid tumor: from the lateral side", "#ddd6fe", 11.5), _t(304, 390, "Carotid space tumor: from behind, capping deformity", "#fde68a", 11.5)]
    p += [_panel(596, 50, 280, 236, "KEY"), _legend(618, 88, [("Torus tubarius, inverted J", _GREEN), ("Fossa of Rosenmuller", _RED), ("Prestyloid fat, lucent", _Y), ("Styloid process", _W), ("Carotid space", "#60a5fa"), ("Lateral pterygoid", _RED), ("Masseter, outside the ramus", _RED), ("Parotid gland", _V)], 25, 11)]
    p += [_panel(596, 298, 280, 122, "VALSALVA TEST"), _t(736, 344, "Fossa expands: lymphoid tissue", "#6ee7b7", 11.5), _t(736, 368, "Fossa unchanged: tumor", "#fca5a5", 11.5), _t(736, 398, "Fossa lies below foramen lacerum", _W, 11)]
    return _svg(900, 440, "NASOPHARYNX AND PARAPHARYNGEAL SPACE (DMR p404-406)", p)


def _svg_r20_floor():
    p = [_panel(24, 50, 540, 370, "CORONAL SECTION")]
    p += [_path("M170 178 Q190 100 294 98 Q398 100 418 178 Q400 224 294 226 Q188 224 170 178 Z", "#fca5a5", 1.8, "#5b2333"), _t(294, 128, "Tongue", _W, 12)]
    for s in (-1, 1):
        X = lambda v: 294 + s * v
        p += [_path(f"M{X(6)} 300 L{X(8)} 160 Q{X(60)} 146 {X(76)} 176 L{X(24)} 300 Z", _RED, 1.5, "#7f1d1d"), _ell(X(20), 318, 17, 15, _Y, "#5b4a12"), _path(f"M{X(184)} 270 Q{X(110)} 340 {X(0)} 344", _GREEN, 7), _ell(X(38), 368, 26, 13, "#60a5fa", "#1e3a6e"), _ell(X(104), 268, 26, 20, _V, "#2e2554")]
        p += [_path(f"M{X(176)} 168 L{X(214)} 168 L{X(222)} 300 Q{X(212)} 338 {X(190)} 326 Z", _W, 2, "#94a3b8"), _circ(X(66), 262, 4, _Y, _Y)]
    p += [_line(294, 146, 294, 336, "#fde68a", False, 4)]
    p += [_tag(294, 196, 1), _tag(330, 200, 2, _RED), _tag(274, 318, 3), _tag(424, 312, 4, _GREEN), _tag(332, 368, 5, "#60a5fa"), _tag(190, 268, 6, _V), _tag(360, 246, 7), _tag(494, 236, 8, _W)]
    p += [_t(294, 408, "Schematic, not to scale", _G, 10)]
    p += [_panel(576, 50, 300, 240, "KEY"), _legend(598, 90, [("Lingual septum, fibrofatty", _Y), ("Genioglossus, fanned", _RED), ("Geniohyoid, denser", _Y), ("Mylohyoid: floor of the mouth", _GREEN), ("Anterior belly of digastric", "#60a5fa"), ("Sublingual gland", _V), ("Duct, nerves and vein", _Y), ("Mandible", _W)], 25, 11)]
    p += [_panel(576, 302, 300, 118, "READING THE SEPTUM"), _t(726, 348, "Displaced, compressed or invaded", _W, 11.5), _t(726, 368, "= suspect contralateral spread", "#fca5a5", 11.5), _t(726, 396, "Smooth tongue base: lingual tonsil", "#6ee7b7", 11.5)]
    return _svg(900, 440, "TONGUE AND FLOOR OF THE MOUTH (DMR p406-408)", p)


def _svg_r20_salivary():
    p = [_panel(24, 50, 540, 370, "AXIAL SECTION THROUGH THE PAROTID")]
    p += [_path("M120 120 Q90 200 118 262 L160 262 Q140 190 160 122 Z", _RED, 1.5, "#4c1d2b"), _path("M176 112 L208 112 L216 268 Q200 284 184 268 Z", _W, 1.8, "#cbd5e1"), _path("M230 130 Q290 180 236 256 Q222 190 230 130 Z", _RED, 1.5, "#4c1d2b")]
    p += [_path("M92 224 Q70 330 150 366 Q210 384 262 330 Q286 300 262 284 Q222 292 190 296 Q140 290 112 268 Z", _V, 1.8, "#2e2554")]
    p += [_ell(204, 316, 14, 12, "#60a5fa", "#1e3a8a"), _circ(234, 312, 8, _RED, "#7f1d1d"), _circ(174, 322, 5, _Y, _Y), _path("M174 322 Q138 318 104 290", _Y, 2, "none", True)]
    p += [_path("M330 150 Q350 220 326 290 L306 280 Q322 220 312 152 Z", _Y, 1.2, "#5b4a12"), _path("M150 380 Q190 398 250 380 Q220 366 178 368 Z", _RED, 1.2, "#4c1d2b"), _circ(286, 302, 6, _W, "#ffffff")]
    p += [_line(188, 276, 188, 340, _GREEN, True), _t(334, 344, "Nerve 8.5 mm behind the ramus", "#6ee7b7", 11, "start"), _t(334, 362, "in the lower axial sections", "#6ee7b7", 11, "start")]
    p += [_tag(126, 180, 1, _RED), _tag(196, 180, 2, _W), _tag(246, 190, 3, _RED), _tag(130, 336, 4, _V), _tag(214, 344, 5, "#60a5fa"), _tag(248, 294, 6, _RED), _tag(160, 302, 7), _tag(350, 212, 8)]
    p += [_t(456, 120, "Lateral is to the left", _G, 10.5), _t(456, 136, "Schematic, not to scale", _G, 10.5)]
    p += [_panel(576, 50, 300, 236, "KEY"), _legend(598, 88, [("Masseter", _RED), ("Ramus of the mandible", _W), ("Medial pterygoid", _RED), ("Parotid, deep lobe medially", _V), ("Retromandibular vein", "#60a5fa"), ("External carotid artery", _RED), ("Facial nerve, just lateral to 5", _Y), ("Parapharyngeal fat", _Y)], 25, 11)]
    p += [_panel(576, 298, 300, 122, "CT NUMBERS"), _t(726, 342, "Parotid -10 to 10 HU", "#ddd6fe", 12.5, "middle", 700), _t(726, 364, "10-20 HU after contrast", _W, 11), _t(726, 392, "Submandibular 35-60 HU", "#6ee7b7", 12.5, "middle", 700)]
    return _svg(900, 440, "SALIVARY GLANDS ON CT (DMR p408-410)", p)


def _svg_r20_sinus():
    p = [_panel(24, 50, 540, 370, "CORONAL SECTION")]
    for s in (-1, 1):
        X = lambda v: 294 + s * v
        p += [_circ(X(120), 160, 52, _BONE, "#24314f", 2)]
        p += [_path(f"M{X(18)} 112 L{X(62)} 116 L{X(64)} 206 L{X(34)} 206 Z", _W, 1.6, "#050a18"), _line(X(20), 144, X(63), 146, _BONE), _line(X(26), 176, X(64), 178, _BONE)]
        p += [_path(f"M{X(70)} 218 L{X(172)} 210 Q{X(196)} 250 {X(150)} 320 L{X(92)} 334 Q{X(66)} 290 {X(70)} 218 Z", _W, 2, "#050a18")]
        p += [_path(f"M{X(56)} 214 Q{X(26)} 222 {X(30)} 246 Q{X(46)} 252 {X(44)} 232", _GREEN, 5), _path(f"M{X(66)} 270 Q{X(24)} 272 {X(28)} 306 Q{X(48)} 316 {X(48)} 292", _GREEN, 5), _line(X(64), 112, X(66), 206, "#60a5fa", False, 4)]
    p += [_line(294, 118, 294, 332, _BONE, False, 4), _path("M276 108 L294 78 L312 108 Z", _W, 1.5, "#e2e8f0"), _line(254, 110, 334, 110, _Y, False, 4), _path("M196 340 Q294 324 392 340 L392 352 Q294 338 196 352 Z", _W, 1.5, "#cbd5e1")]
    p += [_tag(316, 90, 1, _W), _tag(262, 100, 2), _tag(252, 160, 3, "#60a5fa"), _tag(362, 186, 4, "#60a5fa"), _tag(438, 142, 5, _G), _tag(420, 262, 6, _W), _tag(350, 236, 7, _GREEN), _tag(238, 300, 8, _GREEN), _tag(294, 364, 9, _W)]
    p += [_t(294, 404, "Schematic, not to scale", _G, 10)]
    p += [_panel(576, 50, 300, 256, "KEY"), _legend(598, 86, [("Crista galli", _W), ("Cribriform plate", _Y), ("Ethmoid cells", "#60a5fa"), ("Lamina papyracea", "#60a5fa"), ("Orbit", _G), ("Maxillary sinus", _W), ("Middle turbinate", _GREEN), ("Inferior turbinate", _GREEN), ("Hard palate", _W)], 25, 11)]
    p += [_panel(576, 318, 300, 102, "ALWAYS CHECK"), _t(726, 360, "Fluid level, thick mucosa, mass", _W, 11.5), _t(726, 380, "Bone displaced or destroyed", _W, 11.5), _t(726, 402, "Retroantral fat lost = spread out", "#fca5a5", 11.5)]
    return _svg(900, 440, "SINONASAL REGION ON CORONAL CT (DMR p410-411)", p)


def _jaw(x, top, canal=True):
    """Mandibular cross section, base at y=330, buccal on the left."""
    out = _path(f"M{x - 34} 316 Q{x - 44} {top + 60} {x - 26} {top + 8} Q{x} {top - 12} {x + 26} {top + 8} Q{x + 42} {top + 60} {x + 32} 316 Q{x} 344 {x - 34} 316 Z", "#ffffff", 5, "#334155")
    return out + (_circ(x + 6, 272, 10, _RED, "#050a18", 2) if canal else "")


def _svg_r20_dentascan():
    p = [_panel(24, 50, 272, 330, "1. CORTICAL NICHE"), _path("M126 316 Q116 200 134 148 Q160 128 186 148 Q200 200 198 250 Q186 264 198 280 L192 316 Q160 344 126 316 Z", "#ffffff", 5, "#334155"), _circ(182, 265, 11, _RED, "#050a18", 2), _arr(256, 265, 210, 265), _t(248, 246, "Niche", "#fde68a", 11.5), _t(236, 180, "Lingual", _G, 10.5), _t(86, 180, "Buccal", _G, 10.5), _t(160, 366, "Indents the inner lingual cortex", _W, 11.5)]
    p += [_panel(314, 50, 272, 330, "2. TRIANGULATION"), _path("M336 120 Q450 210 564 120 L564 150 Q450 246 336 150 Z", _W, 1.6, "#334155"), _path("M346 146 Q450 226 554 146", _RED, 3), _line(336, 226, 564, 226, _Y)]
    p += [_line(344 + i * 20, 220, 344 + i * 20, 232, _Y) for i in range(12)]
    p += [_line(424, 232, 424, 190, _GREEN, True, 2), _arr(424, 236, 424, 262, _GREEN), _t(500, 252, "Tick marks", "#fde68a", 11), _path("M404 340 Q396 300 408 278 Q424 268 440 278 Q452 300 444 340 Q424 352 404 340 Z", "#ffffff", 3, "#334155"), _circ(427, 326, 6, _RED, "#050a18", 2)]
    p += [_line(480, 274 + i * 12, 490, 274 + i * 12, _Y) for i in range(7)]
    p += [_line(434, 326, 480, 326, _GREEN, True), _t(450, 370, "Seen on one image, not on another", _W, 11.5)]
    p += [_panel(604, 50, 272, 330, "3. INTERPOLATION"), _jaw(676, 140), _jaw(806, 200, False), _circ(812, 272, 10, _RED, "none", 2)]
    p += [_line(626, 284, 860, 284, _GREEN, True), _line(626, 332, 860, 332, _GREEN, True), _arr(741, 322, 741, 286, _GREEN), _arr(741, 294, 741, 330, _GREEN), _t(741, 349, "Same distance", "#6ee7b7", 11), _t(806, 178, "Resorbed on top", "#fca5a5", 10.5), _t(740, 366, "Constant in the same patient", _W, 11.5)]
    p += [_t(450, 408, "Red circle = mandibular canal. Resorption is always on the superior surface.", _Y, 12.5, "middle", 700)]
    return _svg(900, 430, "FINDING THE MANDIBULAR CANAL ON DENTASCAN (DMR p412)", p)


def _svg_r20_levels():
    p = [_panel(24, 50, 330, 370, "AXIAL LEVELS")]
    p += [_path("M150 92 Q246 78 294 128 Q312 170 292 212 L296 300 L330 396 L170 396 L176 330 Q186 296 172 280 L118 276 Q98 262 106 238 L98 222 L104 204 L76 188 L98 150 Q104 108 150 92 Z", _BONE, 1.8, "#1b2540")]
    lv = [("Pharynx", 166), ("Mandible", 214), ("Tongue base", 238), ("Floor of the mouth", 260), ("Submandibular", 284), ("Larynx", 318), ("Trachea", 364)]
    tx = ["Clivus, torus tubarius, fossa of Rosenmuller, condyle", "Symphysis, uvula, palatine tonsil, parotid, facial nerve", "Hyoglossus, geniohyoid, medial pterygoid, retromandibular vein", "Anterior digastric, geniohyoid, lingual tonsil", "Hyoid, vallecula, epiglottis, piriform sinus", "Thyroid, cricoid and arytenoid cartilages, true cord", "Thyroid gland, common carotid, internal jugular vein"]
    cs = [_Y, _GREEN, "#60a5fa", _V, _RED, _Y, _GREEN]
    p += [_panel(366, 50, 510, 370, "WHAT TO NAME AT EACH LEVEL")]
    for i, ((n, y), s) in enumerate(zip(lv, tx)):
        yy = 104 + i * 44
        p += [_line(66, y, 330, y, cs[i], True, 1.8), _tag(50, y, i + 1, cs[i])]
        p += [_tag(390, yy, i + 1, cs[i]), _t(410, yy - 1, n, cs[i], 12, "start", 700), _t(410, yy + 15, s, _W, 11, "start")]
    p += [_t(189, 412, "Levels are approximate", _G, 10)]
    return _svg(900, 440, "READING AXIAL CT BY LEVEL (DMR p403-408)", p)


REGISTRY.update({
    "rad_r20_ct_hounsfield_windowing": _svg_r20_hu,
    "rad_r20_ct_displays": _svg_r20_mpr,
    "rad_r20_mri_contrast_weighting": _svg_r20_relax,
    "rad_r20_neck_anatomy": _svg_r20_neck,
    "rad_r20_nasopharynx_parapharyngeal": _svg_r20_naso,
    "rad_r20_tongue_floor_mouth": _svg_r20_floor,
    "rad_r20_salivary_gland_anatomy": _svg_r20_salivary,
    "rad_r20_sinonasal_anatomy": _svg_r20_sinus,
    "rad_r20_dentascan_canal": _svg_r20_dentascan,
    "rad_r20_sectional_atlas": _svg_r20_levels,
})

LAYMAN_ANALOGIES.update({
    "rad_r20_ct_hounsfield_windowing": {"title": "A Piano With Too Many Keys", "analogy": "CT can play thousands of notes but your ear hears about eighty. Windowing slides those eighty over the part of the keyboard you want to listen to."},
    "rad_r20_ct_displays": {"title": "A Sliced Loaf of Bread", "analogy": "Push the slices back together and you can cut the loaf again in any direction. That is multiplanar reformation."},
    "rad_r20_mri_contrast_weighting": {"title": "Two Runners and a Camera", "analogy": "Take the photograph early and the fast runner is ahead: that is T1, with a short TR. Wait longer and see who still has energy: that is T2, with a long TE."},
    "rad_r20_neck_anatomy": {"title": "Pipes and Beads", "analogy": "Slice a bundle again and again. A pipe is the same circle on every slice, a bead appears, grows and vanishes. Vessels are pipes, nodes are beads."},
    "rad_r20_nasopharynx_parapharyngeal": {"title": "A Cushion Between Neighbours", "analogy": "The dark fat is a cushion between rooms. The side on which it is dented tells you which neighbour is pushing."},
    "rad_r20_tongue_floor_mouth": {"title": "The Line Down the Middle of the Road", "analogy": "The lingual septum is the center line. If it is bent or rubbed out, something has crossed to the other side."},
    "rad_r20_salivary_gland_anatomy": {"title": "A Wire Taped to a Water Pipe", "analogy": "You cannot see the thin wire, but it runs along the outside of the pipe. Find the retromandibular vein and you know where the facial nerve is."},
    "rad_r20_sinonasal_anatomy": {"title": "Packing Foam Behind a Box", "analogy": "If the foam behind the box is soaked, the box has leaked. Lost retroantral fat means that disease has come through the sinus wall."},
    "rad_r20_dentascan_canal": {"title": "A Pipe Above the Basement Floor", "analogy": "The roof may be lowered, but the pipe stays the same height above the basement floor. Measure from the floor of the mandible, not from the crest."},
    "rad_r20_sectional_atlas": {"title": "Floors of a Building", "analogy": "Know which floor you are on and you can guess the rooms. The bone in the slice is the floor number."},
})

FLASHCARDS.update({
    "rad_r20_ct_hounsfield_windowing": [
        {"q": "CT number of water?", "a": "0 HU (p397)."},
        {"q": "Window width controls?", "a": "Contrast (p399)."},
        {"q": "Grays seen by the eye?", "a": "About 80 (p398)."},
        {"q": "Scout image method?", "a": "Beam fixed, couch moves (p397)."},
    ],
    "rad_r20_ct_displays": [
        {"q": "MPR?", "a": "Multi Planar Reformation (p399)."},
        {"q": "ROI?", "a": "Region Of Interest (p399)."},
        {"q": "STS is best for?", "a": "Vessels across several slices (p399)."},
        {"q": "3D suits?", "a": "Skeleton, contrast-filled vessels (p399)."},
    ],
    "rad_r20_mri_contrast_weighting": [
        {"q": "Bright fat, dark water?", "a": "T1 weighted (p400)."},
        {"q": "TE for T2?", "a": "60 ms or more (p401)."},
        {"q": "Proton density?", "a": "Long TR, short TE (p401)."},
        {"q": "180 degree pulse gives?", "a": "Spin echo (p401)."},
    ],
    "rad_r20_neck_anatomy": [
        {"q": "Abnormal node size?", "a": "Over 10 mm; jugulodigastric up to 15 mm is normal (p404)."},
        {"q": "Level I?", "a": "Submental and submandibular (p404)."},
        {"q": "Delphian nodes?", "a": "Pretracheal (p404)."},
        {"q": "Muscle CT number?", "a": "30-70 HU (p403)."},
    ],
    "rad_r20_nasopharynx_parapharyngeal": [
        {"q": "Below the foramen lacerum?", "a": "Fossa of Rosenmuller (p405)."},
        {"q": "Divides the parapharyngeal space?", "a": "Styloid process (p406)."},
        {"q": "Capping deformity?", "a": "Carotid space tumor (p406)."},
        {"q": "Midline blind sac?", "a": "Pharyngeal bursa (p405)."},
    ],
    "rad_r20_tongue_floor_mouth": [
        {"q": "Septum altered?", "a": "Suspect contralateral spread (p408)."},
        {"q": "Floor of the oral cavity?", "a": "Mylohyoid (p408)."},
        {"q": "Most of the tongue bulk?", "a": "Genioglossus (p408)."},
        {"q": "Ranine vein accompanies?", "a": "Hypoglossal nerve (p408)."},
    ],
    "rad_r20_salivary_gland_anatomy": [
        {"q": "Parotid CT number?", "a": "-10 to 10 HU (p408)."},
        {"q": "Submandibular CT number?", "a": "35-60 HU (p410)."},
        {"q": "Facial nerve and vein?", "a": "Just lateral to the retromandibular vein (p409)."},
        {"q": "Lucent line between mass and parotid?", "a": "Parapharyngeal origin (p410)."},
    ],
    "rad_r20_sinonasal_anatomy": [
        {"q": "Lamina papyracea?", "a": "Ethmoid part of the medial orbital wall (p410-411)."},
        {"q": "Complete septum forms?", "a": "A blind compartment (p410)."},
        {"q": "Retroantral fat lost?", "a": "Transmural extension (p411)."},
        {"q": "Largest sinus?", "a": "Maxillary (p410)."},
    ],
    "rad_r20_dentascan_canal": [
        {"q": "Niche is on?", "a": "Inner aspect of the lingual cortex (p412)."},
        {"q": "Triangulation uses?", "a": "Tick marks (p412)."},
        {"q": "Interpolation measures from?", "a": "Inferior cortex (p412)."},
        {"q": "Resorption occurs on?", "a": "Superior surface (p412)."},
    ],
    "rad_r20_sectional_atlas": [
        {"q": "Hyoid and vallecula?", "a": "Submandibular level (p407)."},
        {"q": "Clivus and torus?", "a": "Pharynx level (p405)."},
        {"q": "Foramen spinosum on?", "a": "Axial section of the maxillary sinus (p411)."},
        {"q": "Uvula and palatine tonsil?", "a": "Mandible level (p407)."},
    ],
})


# ---------------------------------------------------------------- DMR Chapter 36

def _lines(x, y, rows, gap=20, size=11.5, col=None, anchor="start"):
    return "".join(_t(x, y + i * gap, s, col or _W, size, anchor) for i, s in enumerate(rows))


def _fixture(x, y, h=90, w=22, col="#93c5fd"):
    """Threaded implant, top center at x, y."""
    out = _rect(x - w / 2, y, w, 10, col, "#1e3a6e")
    pts = [f"M{x - w / 2} {y + 10}"]
    n = int((h - 10) / 10)
    for i in range(n):
        yy = y + 10 + i * 10
        pts.append(f"L{x - w / 2 - 4} {yy + 5} L{x - w / 2} {yy + 10}")
    pts.append(f"Q{x} {y + h + 10} {x + w / 2} {y + 10 + n * 10}")
    for i in range(n - 1, -1, -1):
        yy = y + 10 + i * 10
        pts.append(f"L{x + w / 2 + 4} {yy + 5} L{x + w / 2} {yy}")
    return out + _path(" ".join(pts) + " Z", col, 1.5, "#1e3a6e")


def _svg_r36_phases():
    p = []
    data = [("1. PREPROSTHETIC", _Y, ["Bone quantity and quality", "Bone angulation", "Critical structures", "Disease at the site"]), ("2. SURGICAL, INTERVENTIONAL", _GREEN, ["Evaluate surgical sites", "Position and orientation", "Healing and integration", "Abutment and prosthesis fit"]), ("3. POST PROSTHETIC", _V, ["Rigid fixation, function", "Crestal bone levels", "Implant complex", "As long as implants remain"])]
    for i, (h, c, rows) in enumerate(data):
        x = 24 + i * 292
        p += [_panel(x, 50, 268, 180, h), _lines(x + 134, 100, rows, 28, 12.5, _W, "middle"), f'<rect x="{x}" y="50" width="268" height="180" rx="8" fill="none" stroke="{c}" stroke-width="2"/>']
        if i:
            p.append(_arr(x - 23, 140, x - 2, 140))
    p += [_panel(24, 246, 852, 174, "MODALITIES BY SECTION OBTAINED")]
    for i, (h, c, rows) in enumerate([("TWO DIMENSIONAL", "#60a5fa", ["Periapical, occlusal", "Cephalometric, panoramic", "Pixel (when digital)"]), ("QUASI THREE-DIMENSIONAL", _Y, ["Tomography", "Cross sectional", "panoramic images"]), ("THREE DIMENSIONAL", _GREEN, ["CT, MRI", "Interactive CT", "Voxel, has depth"])]):
        x = 44 + i * 276
        p += [_rect(x, 284, 260, 122, c, "#0b1329"), _t(x + 130, 308, h, c, 12.5, "middle", 700), _lines(x + 130, 334, rows, 24, 12, _W, "middle")]
    return _svg(900, 440, "PHASES AND MODALITIES OF IMPLANT IMAGING (DMR p898-899)", p)


def _svg_r36_schedule():
    p = [_panel(24, 50, 852, 250, "RADIOGRAPHIC SCHEDULE IN MONTHS (TABLE 36.1)"), _line(60, 150, 846, 150, _W, False, 3)]
    for i, (n, m, c, f) in enumerate([("Planning", "-1", _Y, ["PA, pan, tomo,", "CT, ceph"]), ("Surgery", "0", _GREEN, ["PA, pan, tomo,", "CT, ceph for", "problems"]), ("Healing", "0 to 3", _GREEN, ["PA, pan, tomo,", "CT, ceph for", "problems"]), ("Remodeling", "4 to 12", "#60a5fa", ["PA, pan"]), ("Maintenance", "13+", _V, ["PA, pan about", "every 3 years"])]):
        x = 120 + i * 165
        p += [_circ(x, 150, 11, c, "#0b1329", 3), _t(x, 106, n, c, 13, "middle", 700), _t(x, 128, m, _W, 12.5), _lines(x, 190, f, 20, 12, _W, "middle")]
    p += [_t(450, 280, "Complications at any time: PA, pan, CT as indicated", "#fca5a5", 13, "middle", 700)]
    p += [_panel(24, 314, 852, 106, "WHICH CASE SUITS WHICH FILM (TABLE 36.2)")]
    for i, (a, b) in enumerate([("Periapical", "S M E A"), ("Occlusal", "S M A"), ("Panoramic", "S M E A"), ("Tomography", "S M E A"), ("Reformatted CT", "M E A")]):
        x = 110 + i * 170
        p += [_t(x, 360, a, _W, 12), _t(x, 380, b, _Y, 13, "middle", 700)]
    p += [_t(450, 408, "S single, M multiple (2 to 5), E edentulous (6+), A augmentation", _G, 11.5)]
    return _svg(900, 440, "WHEN AND WHAT TO IMAGE (DMR p899, p938)", p)


def _svg_r36_periapical():
    p = [_panel(24, 50, 416, 370, "PARALLELING: USE"), _panel(460, 50, 416, 370, "BISECTING ANGLE: AVOID")]
    for i in range(2):
        x = 24 + i * 436
        p += [_path(f"M{x + 170} 356 Q{x + 160} 230 {x + 188} 176 Q{x + 208} 156 {x + 228} 176 Q{x + 252} 230 {x + 244} 356 Z", _W, 3, "#334155"), _circ(x + 208, 312, 9, _RED, "#050a18", 2), _circ(x + 208, 146, 9, _W, "#e2e8f0")]
        if i == 0:
            p += [_line(x + 300, 130, x + 300, 360, "#60a5fa", False, 6), _t(x + 340, 250, "Film", "#93c5fd", 12), _arr(x + 40, 240, x + 290, 240), _t(x + 90, 226, "Central ray", "#fde68a", 12), _t(x + 208, 390, "Ray at 90 degrees to alveolus and film", "#6ee7b7", 12.5)]
        else:
            p += [_line(x + 256, 150, x + 330, 350, "#60a5fa", False, 6), _t(x + 350, 270, "Film", "#93c5fd", 12), _arr(x + 40, 150, x + 288, 246), _t(x + 90, 146, "Oblique ray", "#fde68a", 12), _t(x + 208, 390, "Vertical dimension distorted", "#fca5a5", 12.5)]
    p += [_t(120, 150, "Metallic ball", _W, 11.5), _line(158, 146, 220, 146, _G), _t(120, 316, "Canal", "#fca5a5", 11.5), _line(140, 312, 222, 312, _G)]
    return _svg(900, 440, "PERIAPICAL FILM AT AN IMPLANT SITE (DMR p901-902)", p)


def _svg_r36_occlusal_ceph():
    p = [_panel(24, 50, 416, 370, "MANDIBULAR OCCLUSAL")]
    p += [_path("M170 300 Q150 220 206 160 Q222 146 240 160 Q300 220 280 300 Q226 336 170 300 Z", _W, 3, "#334155"), _line(130, 128, 330, 128, "#60a5fa", False, 6), _t(384, 132, "Film", "#93c5fd", 12)]
    p += [_arr(166, 386, 166, 140), _arr(286, 386, 286, 140), _line(204, 176, 244, 176, _GREEN, False, 3), _line(166, 250, 286, 250, _RED, False, 3), _line(248, 176, 304, 176, _G, True), _t(342, 180, "Crest width", "#6ee7b7", 11.5), _t(362, 254, "Widest width", "#fca5a5", 11.5), _t(232, 408, "Film records the widest width, not the crest", _Y, 12)]
    p += [_panel(460, 50, 416, 370, "LATERAL CEPHALOGRAM")]
    p += [_circ(496, 210, 9, _Y, "#3a2f10"), _t(500, 186, "Source", "#fde68a", 11.5), _ell(730, 210, 50, 66, _BONE, "#1b2540"), _t(730, 214, "Skull", _W, 12), _line(816, 130, 816, 290, "#60a5fa", False, 6), _t(816, 118, "Film", "#93c5fd", 12), _arr(508, 210, 676, 210)]
    p += [_line(496, 312, 730, 312, _GREEN, False, 2), _line(730, 312, 816, 312, _V, False, 2), _t(612, 332, "60 inches", "#6ee7b7", 12.5), _t(776, 332, "6 inches", "#ddd6fe", 12.5), _t(668, 366, "10% magnification", _Y, 13, "middle", 700), _t(668, 392, "Cross section of the ridge at the midsagittal plane", _W, 12)]
    return _svg(900, 440, "OCCLUSAL AND CEPHALOMETRIC VIEWS (DMR p903-904)", p)


def _svg_r36_panoramic():
    p = [_panel(24, 50, 500, 370, "FOCAL TROUGH FROM ABOVE")]
    p += [_path("M92 372 Q112 122 274 112 Q436 122 456 372 L386 372 Q372 160 274 142 Q176 160 162 372 Z", _ACCENT, 1.5, "#14284f"), _path("M127 372 Q144 142 274 127 Q404 142 421 372", _W, 3, "none", True)]
    for x, y in ((138, 292), (166, 202), (394, 226)):
        p.append(_circ(x, y, 8, _W, "#e2e8f0"))
    p += [_t(274, 98, "6 mm in front", "#6ee7b7", 13, "middle", 700), _t(274, 330, "20 mm behind", "#6ee7b7", 13, "middle", 700), _arr(130, 338, 97, 338, _GREEN), _arr(130, 338, 162, 338, _GREEN), _arr(418, 338, 386, 338, _GREEN), _arr(418, 338, 451, 338, _GREEN), _t(274, 232, "5 mm ball bearings", _W, 12), _t(274, 250, "at the proposed sites", _W, 12), _t(274, 402, "Posterior maxilla is the least distorted region", _Y, 12)]
    p += [_panel(540, 50, 336, 176, "NEGATIVE BEAM ANGLE"), _path("M690 200 Q684 140 700 112 Q716 100 728 112 Q742 140 738 200 Z", _W, 2.5, "#334155"), _circ(680, 150, 9, _RED, "#4c1d2b", 2), _t(626, 202, "Lingual torus", "#fca5a5", 11.5), _line(832, 86, 832, 206, "#60a5fa", False, 5), _arr(572, 184, 826, 98), _t(778, 214, "Projected higher", "#fde68a", 11.5)]
    p += [_panel(540, 240, 336, 180, "NUMBERS"), _lines(560, 288, ["Vertical magnification about 10%", "Horizontal about 20%, variable", "True height in only 17% of cases", "No bone quality, no third dimension", "Hardest area: anterior maxilla"], 27, 12.5)]
    return _svg(900, 440, "PANORAMIC FILM IN IMPLANT PLANNING (DMR p904-906)", p)


def _svg_r36_tomography():
    p = [_panel(24, 50, 416, 370, "TUBE AND FILM ABOUT THE FULCRUM")]
    p += [_line(110, 110, 350, 346, _Y, False, 2), _line(350, 110, 110, 346, _V, False, 2), _rect(84, 92, 52, 24, _Y, "#3a2f10"), _rect(324, 92, 52, 24, _V, "#241f45"), _arr(146, 104, 314, 104, _Y), _t(230, 94, "Tube", "#fde68a", 12), _line(320, 350, 384, 350, _Y, False, 6), _line(80, 350, 144, 350, _V, False, 6), _arr(312, 350, 152, 350, _V), _t(230, 372, "Film", "#ddd6fe", 12)]
    p += [_rect(90, 216, 280, 24, _GREEN, "#0f3b33"), _circ(230, 228, 7, _RED, _RED), _t(346, 208, "Sharp layer at the fulcrum", "#6ee7b7", 11.5), _t(232, 402, "Longer travel = thinner section", _Y, 12.5)]
    p += [_panel(460, 50, 416, 230, "SECTION PERPENDICULAR TO THE ARCH"), _path("M520 262 Q530 104 668 100 Q806 104 816 262", _W, 16, "none"), _line(668, 82, 668, 130, _GREEN, False, 4), _line(520, 172, 572, 190, _GREEN, False, 4), _line(764, 190, 816, 172, _GREEN, False, 4), _line(734, 96, 760, 162, _RED, True, 3), _t(668, 170, "Green: correct", "#6ee7b7", 12.5), _t(668, 192, "Red: oblique, width false", "#fca5a5", 12.5), _t(668, 226, "Best for one implant site", _W, 12.5)]
    p += [_panel(460, 294, 416, 126, "SLICE THICKNESS"), _t(564, 340, "Linear", _Y, 13, "middle", 700), _t(564, 362, "3 to 5 mm, streaks", _W, 12), _t(772, 340, "Hypocycloidal", _GREEN, 13, "middle", 700), _t(772, 362, "Approaching 1 mm", _W, 12), _t(668, 398, "Magnification 10 to 30%", "#93c5fd", 12.5)]
    return _svg(900, 440, "CONVENTIONAL TOMOGRAPHY OF IMPLANT SITES (DMR p906-907)", p)


def _svg_r36_ct():
    p = [_panel(24, 50, 272, 330, "1. SCOUT AND SCAN PLANE")]
    p += [_path("M70 262 L214 236 Q240 234 238 262 Q200 300 96 316 L74 306 Z", _W, 2, "#334155"), _path("M212 238 L226 150 L254 154 L238 262 Z", _W, 2, "#334155")]
    for i in range(5):
        p.append(_rect(78 + i * 26, 238 - i * 4.7, 18, 24, _W, "#cbd5e1"))
    for i in range(5):
        p.append(_line(50, 262 + i * 14, 266, 222 + i * 14, _GREEN, True, 1.5))
    p += [_t(160, 340, "Parallel to the occlusal surface", "#6ee7b7", 12), _t(160, 360, "(or to the edentulous ridge)", _W, 11.5)]
    p += [_arr(298, 215, 314, 215), _panel(316, 50, 268, 330, "2. AXIAL STACK")]
    for i in range(6):
        y = 270 - i * 24
        p.append(_path(f"M362 {y} Q382 {y - 62} 450 {y - 62} Q518 {y - 62} 538 {y} L510 {y} Q500 {y - 42} 450 {y - 42} Q400 {y - 42} 390 {y} Z", "#60a5fa", 1.4, "#1e3a6e"))
    p += [_lines(450, 306, ["Mandible: 20 to 40 slices,", "1 to 1.5 mm apart", "Maxilla: 1.5 mm every 1.5 mm"], 22, 12, _W, "middle")]
    p += [_arr(586, 215, 602, 215), _panel(604, 50, 272, 330, "3. REFORMATTED SECTIONS"), _jaw(676, 150), _jaw(804, 180), _t(740, 366, "All cross sections from one scan", _W, 12)]
    p += [_t(450, 410, "Swallowing or movement spoils the measurement. Average error about 0.8 mm.", _Y, 13, "middle", 700)]
    return _svg(900, 430, "REFORMATTED CT EXAMINATION (DMR p911-912)", p)


def _svg_r36_dentascan():
    p = [_panel(24, 50, 470, 370, "AXIAL IMAGE AT THE ROOT LEVEL"), _path("M96 380 Q104 112 259 104 Q414 112 422 380 L366 380 Q352 166 259 158 Q166 166 152 380 Z", _W, 2.5, "#334155"), _path("M124 380 Q134 140 259 131 Q384 140 394 380", _RED, 3)]
    for x, y in ((126, 340), (150, 216), (216, 140), (302, 140), (368, 216), (392, 340)):
        p.append(_circ(x, y, 6, _Y, _Y))
    for a, b, c, d in ((94, 296, 164, 304), (102, 250, 174, 264), (120, 196, 186, 222), (158, 142, 206, 190), (214, 106, 230, 166), (288, 166, 304, 106), (312, 190, 360, 142), (332, 222, 398, 196), (344, 264, 416, 250), (354, 304, 424, 296)):
        p.append(_line(a, b, c, d, _GREEN, False, 2))
    p += [_lines(259, 250, ["Yellow: about 6 points", "Red: curved line", "Green: numbered lines", "at 90 degrees, 2 mm apart"], 24, 12.5, _W, "middle")]
    p += [_panel(510, 50, 366, 116, "RED CURVE: PANORAMIC IMAGES"), _path("M540 104 Q693 126 846 104 L838 146 Q693 160 548 146 Z", _W, 1.8, "#334155"), _path("M556 130 Q693 146 830 130", _RED, 2, "none", True)]
    p += [_panel(510, 178, 366, 128, "GREEN LINES: CROSS SECTIONS")]
    for i in range(5):
        x = 556 + i * 68
        p += [_path(f"M{x - 16} 288 Q{x - 22} 240 {x - 10} 218 Q{x} 208 {x + 10} 218 Q{x + 22} 240 {x + 16} 288 Q{x} 300 {x - 16} 288 Z", _W, 2, "#334155"), _circ(x + 2, 274, 4, _RED, "#050a18")]
    p += [_panel(510, 318, 366, 102, "OUTPUT AND FACTORS"), _lines(693, 362, ["30-50 axial, 40-100 cross sectional, 5 panoramic", "1 mm slices, 140 kV, 70 mA, 512 x 512, 15 cm"], 24, 12, _W, "middle")]
    return _svg(900, 440, "RUNNING THE DENTASCAN PROGRAM (DMR p913)", p)


def _svg_r36_mandible():
    p = [_panel(24, 50, 200, 370, "ANTERIOR"), _panel(236, 50, 200, 370, "POSTERIOR")]
    p += [_jaw(124, 140, False), _line(88, 326, 160, 326, _GREEN, True, 2), _arr(124, 230, 124, 144, _GREEN), _arr(124, 230, 124, 324, _GREEN), _t(124, 366, "Crest to internal edge", _W, 12), _t(124, 384, "of the inferior cortex", _W, 12), _t(124, 406, "Implants can be long", "#6ee7b7", 11.5)]
    p += [_jaw(336, 140), _line(300, 260, 376, 260, _RED, True, 2), _arr(336, 200, 336, 144, _GREEN), _arr(336, 200, 336, 257, _GREEN), _t(336, 366, "Crest to the roof", _W, 12), _t(336, 384, "of the canal", _W, 12), _t(336, 406, "Error: paresthesia", "#fca5a5", 11.5)]
    p += [_panel(448, 50, 428, 216, "FORWARD GENU"), _path("M476 124 Q640 110 846 116 L850 220 Q660 242 484 218 Z", _W, 2, "#334155"), _path("M846 176 Q720 206 610 200 Q556 196 552 176 Q558 156 604 158", _RED, 4), _circ(606, 158, 9, _Y, "#0b1329", 2.5), _t(646, 144, "Mental foramen", "#fde68a", 11.5), _line(552, 184, 552, 246, _G), _t(610, 256, "Nerve lies in front of the foramen", "#fca5a5", 12), _t(500, 142, "Front", _G, 11), _t(824, 138, "Back", _G, 11)]
    p += [_panel(448, 278, 428, 142, "CANAL NOT SEEN"), _lines(468, 322, ["1. Line along the superior margin: canal lies below it", "2. Cortical niche: continuous notch on the lingual cortex", "3. Triangulation with the scale marks", "Niche on one image only is not a niche"], 24, 12)]
    return _svg(900, 440, "CT OF THE MANDIBLE FOR IMPLANTS (DMR p917-918)", p)


def _svg_r36_maxilla():
    p = [_panel(24, 50, 500, 370, "WHERE THE BONE IS")]
    p += [_path("M70 330 L70 120 L478 120 L478 330 Q430 356 274 350 Q118 356 70 330 Z", _W, 2, "#334155"), _path("M96 134 L236 134 Q250 210 206 262 Q150 306 96 280 Z", _W, 2, "#050a18"), _path("M300 134 L460 134 L460 268 L330 268 Q306 210 300 134 Z", _W, 2, "#050a18"), _t(160, 196, "Maxillary sinus", _W, 12.5), _t(388, 196, "Nasal cavity", _W, 12.5)]
    p += [_path("M256 344 L228 276 L268 212 L304 276 Z", _GREEN, 2, "#0f3b33"), _t(266, 270, "Dense", "#6ee7b7", 11, "middle", 700), _t(266, 284, "pyramid", "#6ee7b7", 11, "middle", 700)]
    p += [_arr(130, 320, 130, 294, _Y), _arr(130, 320, 130, 344, _Y), _arr(400, 310, 400, 271, _Y), _arr(400, 310, 400, 346, _Y), _t(150, 376, "Ridge to sinus floor", "#fde68a", 12), _t(400, 376, "Ridge to nasal floor", "#fde68a", 12), _t(274, 406, "Measure parallel to the residual teeth", _W, 12)]
    p += [_panel(540, 50, 336, 370, "DOME IN THE SINUS: LOOK AT THE FLOOR")]
    for i, (h, c, a) in enumerate([("Retention cyst", _GREEN, "Floor intact: implants possible"), ("Dental abscess", _RED, "Floor destroyed: treat first")]):
        y = 96 + i * 158
        p += [_rect(570, y, 276, 86, _G, "#050a18"), _path(f"M640 {y + 86} Q708 {y + 8} 776 {y + 86} Z", c, 2, "#475569")]
        p += [_line(570, y + 86, 846, y + 86, _W, False, 6)] if i == 0 else [_line(570, y + 86, 672, y + 86, _W, False, 6), _line(744, y + 86, 846, y + 86, _W, False, 6), _circ(708, y + 94, 14, _RED, "#4c1d2b")]
        p += [_t(708, y + 22, h, c, 12.5, "middle", 700), _t(708, y + 124, a, _W, 12.5)]
    p += [_t(708, 408, "Mucocele: fills the sinus, no air at the margin", "#ddd6fe", 12)]
    return _svg(900, 440, "CT OF THE MAXILLA FOR IMPLANTS (DMR p919-920)", p)


def _svg_r36_ict():
    p = [_panel(24, 50, 560, 370, "ONE SCREEN, LINKED WINDOWS")]
    for i, (n, x, y) in enumerate([("Axial", 44, 86), ("Panoramic", 308, 86), ("Cross sections", 44, 248), ("3D model", 308, 248)]):
        p += [_rect(x, y, 256, 154, _G, "#050a18"), _t(x + 128, y + 18, n, "#93c5fd", 12, "middle", 700)]
    p += [_path("M96 230 Q104 122 172 118 Q240 122 248 230 L222 230 Q214 146 172 144 Q130 146 122 230 Z", _W, 2, "#334155"), _circ(118, 180, 7, "#93c5fd", "#1e3a6e", 2), _path("M326 150 Q436 172 546 150 L540 218 Q436 232 332 218 Z", _W, 2, "#334155"), _path("M340 198 Q436 214 532 198", _RED, 4), _rect(376, 158, 11, 34, "#93c5fd", "#1e3a6e")]
    for i in range(3):
        x = 92 + i * 78
        p += [_path(f"M{x - 22} 380 Q{x - 28} 318 {x - 13} 292 Q{x} 282 {x + 13} 292 Q{x + 28} 318 {x + 22} 380 Q{x} 396 {x - 22} 380 Z", _W, 2, "#334155"), _circ(x + 3, 368, 5, _RED, _RED)]
    p += [_rect(163, 290, 14, 54, "#93c5fd", "#1e3a6e"), _path("M157 290 L157 352 L183 352 L183 290", _Y, 2, "none", True)]
    p += [_path("M342 300 Q436 262 530 300 L524 362 Q436 400 348 362 Z", _W, 2, "#64748b"), _path("M372 312 Q436 288 500 312 L494 340 Q436 362 378 340 Z", _W, 1.5, "#0b1329"), _rect(398, 280, 10, 30, "#93c5fd", "#1e3a6e")]
    p += [_panel(600, 50, 276, 220, "TOOLS"), _legend(622, 92, [("Graphic implant, any size", "#60a5fa"), ("Cup: mean CT number", _Y), ("3D pencil marks the canal", _RED), ("Tape measure and angle tool", _W), ("Sinus fill: graft volume", _GREEN), ("Abutment and force values", _V)], 29, 12)]
    p += [_panel(600, 282, 276, 138, "CBCT"), _lines(738, 326, ["Scan as low as 18 sec, low mA", "Dose near dental imaging", "Slight underestimate; significant", "only at the skull base"], 24, 12, _W, "middle")]
    return _svg(900, 440, "INTERACTIVE CT AND CBCT (DMR p920-923)", p)


def _svg_r36_mri():
    p = []
    for i, (h, cort, mar, note, c) in enumerate([("CT", "#ffffff", "#475569", "Cortex white, metal gives streaks", _Y), ("MRI", "#000000", "#cbd5e1", "Cortex black, marrow fat bright", "#60a5fa")]):
        x = 24 + i * 292
        p += [_panel(x, 50, 276, 290, h), _rect(x + 20, 84, 236, 210, _G, "#1f2937" if i == 0 else "#64748b")]
        cx = x + 138
        p += [_path(f"M{cx - 44} 268 Q{cx - 56} 190 {cx - 32} 128 Q{cx} 104 {cx + 32} 128 Q{cx + 54} 190 {cx + 42} 268 Q{cx} 292 {cx - 44} 268 Z", cort, 9, mar), _circ(cx + 6, 236, 11, _RED, "#1f2937", 2.5)]
        if i == 0:
            p += [_line(x + 24, 100 + k * 26, x + 252, 90 + k * 34, "#e5e7eb", False, 1) for k in range(4)]
        p += [_t(cx, 320, note, _W, 12)]
    p += [_panel(608, 50, 268, 290, "WITH IMPLANTS IN PLACE"), _lines(742, 100, ["Pure titanium: no torque or", "migration at 1.5 T", "Remove fixation magnets", "and magnet keepers", "Use turbo SE", "Avoid fast field-echo", "Doubt? Change the encoding", "direction: artifacts move"], 28, 12.5, _W, "middle")]
    p += [_panel(24, 352, 852, 70, "DO NOT USE MRI WITH"), _t(450, 402, "Certain surgical clips, cardiac pacemakers, cochlear implants, first trimester of pregnancy", "#fca5a5", 12.5)]
    return _svg(900, 440, "MRI IN IMPLANTOLOGY (DMR p924-925, p940)", p)


def _svg_r36_guides():
    p = []
    for i, (n, c, r, note, spread) in enumerate([("LEAD STRIP ROUND CROWN", _RED, "Imaging only", "Least specific", 34), ("VERTICAL LEAD STRIP", _Y, "Imaging + surgical", "Buccolingual latitude", 22), ("GUTTA PERCHA", "#60a5fa", "Imaging + surgical", "Access hole guides drill", 11), ("METAL SLEEVE", _GREEN, "Imaging + surgical", "Rigid, high precision", 0)]):
        x = 24 + i * 216
        cx = x + 102
        p += [_panel(x, 50, 204, 300, n), _path(f"M{cx - 40} 296 Q{cx - 44} 224 {cx - 26} 206 Q{cx} 192 {cx + 26} 206 Q{cx + 44} 224 {cx + 40} 296 Z", _W, 2, "#334155"), _path(f"M{cx - 26} 188 Q{cx - 36} 146 {cx - 20} 122 Q{cx} 134 {cx + 20} 122 Q{cx + 36} 146 {cx + 26} 188 Z", _W, 1.5, "#64748b")]
        if i == 0:
            p.append(_path(f"M{cx - 26} 188 Q{cx - 36} 146 {cx - 20} 122 Q{cx} 134 {cx + 20} 122 Q{cx + 36} 146 {cx + 26} 188", c, 5))
        elif i == 1:
            p.append(_line(cx - 28, 126, cx - 28, 188, c, False, 5))
        elif i == 2:
            p.append(_rect(cx - 6, 128, 12, 60, c, "#93c5fd"))
        else:
            p += [_rect(cx - 10, 118, 5, 70, c, "#a7f3d0"), _rect(cx + 5, 118, 5, 70, c, "#a7f3d0")]
        p += [_line(cx, 192, cx - spread, 280, "#fde68a", True, 2), _line(cx, 192, cx + spread, 280, "#fde68a", True, 2)]
        p += [_t(cx, 318, r, c, 12.5, "middle", 700), _t(cx, 338, note, _W, 11.5)]
    p += [_arr(60, 374, 840, 374, _GREEN, 3), _t(450, 396, "Freedom of the drill (yellow) becomes less, control becomes greater", _W, 13), _t(450, 420, "Markers: gutta percha is thermoplastic, spheres show magnification, barium shows the outline", "#93c5fd", 12)]
    return _svg(900, 440, "IMAGING AND SURGICAL GUIDES (DMR p926-927)", p)


def _svg_r36_cas():
    p = [_panel(24, 50, 500, 370, "OPERATING ROOM"), _rect(218, 88, 110, 26, _RED, "#4c1d2b"), _t(273, 106, "Infrared camera", "#fca5a5", 11.5)]
    p += [_line(240, 116, 146, 196, _RED, True), _line(273, 116, 290, 268, _RED, True), _line(306, 116, 420, 208, _RED, True)]
    p += [_ell(146, 296, 52, 62, _BONE, "#1b2540"), _t(146, 312, "Patient", _W, 12), _path("M98 268 Q146 214 194 268", _Y, 6), _circ(146, 202, 6, _W, "#fff"), _circ(126, 218, 6, _W, "#fff"), _circ(166, 218, 6, _W, "#fff"), _line(146, 202, 146, 238, _G), _t(92, 186, "Referencing star: 3", "#fde68a", 11.5)]
    p += [_line(214, 322, 312, 268, "#60a5fa", False, 4), _circ(284, 284, 6, _W, "#fff"), _circ(306, 271, 6, _W, "#fff"), _t(374, 316, "Probe: 2 spheres", "#93c5fd", 11.5), _rect(386, 216, 84, 20, _GREEN, "#0f3b33"), _line(392, 236, 392, 268, _GREEN, False, 4), _circ(430, 208, 6, _W, "#fff"), _circ(452, 208, 6, _W, "#fff"), _t(428, 288, "Hand piece with spheres", "#6ee7b7", 11.5), _t(274, 382, "Headgear with radiopaque markers, at least 4 registered", _W, 12), _t(274, 404, "Check at the anterior nasal spine", _W, 12)]
    p += [_arr(526, 200, 540, 200), _panel(542, 50, 334, 236, "MONITOR: FOUR QUADRANTS")]
    for i, n in enumerate(["Axial", "Coronal", "Sagittal", "3D model"]):
        x, y = 562 + (i % 2) * 150, 84 + (i // 2) * 98
        p += [_rect(x, y, 144, 92, "#60a5fa", "#050a18"), _t(x + 72, y + 80, n, "#93c5fd", 12), _ell(x + 72, y + 38, 30, 24, _BONE, "#334155"), _line(x + 72, y + 10, x + 72, y + 40, _GREEN, False, 3)]
    p += [_panel(542, 298, 334, 122, "REMEMBER"), _lines(709, 342, ["Error margin under 1 mm", "Methylene blue marks conventional sites", "Mandible: still unsatisfactory"], 26, 12.5, _W, "middle")]
    return _svg(900, 440, "COMPUTER ASSISTED IMPLANT SURGERY (DMR p927-928)", p)


def _svg_r36_cpi():
    p = [_panel(24, 50, 500, 370, "CROSS SECTION WITH THE PROFILE IMAGE")]
    p += [_path("M292 392 L234 292 Q216 252 246 238 Q286 224 314 262 L396 380 Q346 400 292 392 Z", _W, 3, "#334155")]
    p += [_path("M166 214 Q156 150 190 104 Q206 92 226 106 Q262 150 264 214 Z", _Y, 2.5, "#3a2f10", True), _line(158, 90, 158, 262, _RED, False, 3), _t(98, 100, "Labial contour", "#fca5a5", 11.5)]
    p += [_line(196, 104, 221, 258, _Y, False, 2.5), _line(192, 146, 346, 381, "#60a5fa", False, 2.5), _line(218, 106, 340, 372, _GREEN, False, 2.5), _line(158, 214, 300, 214, _RED, False, 2)]
    p += ['<polygon points="272,251 292,241 338,341 318,351" fill="none" stroke="#a7f3d0" stroke-width="2" stroke-dasharray="4,3"/>']
    for x, y, n, c, tc, dx, dy in ((196, 104, "A", _Y, "#fde68a", -14, 0), (218, 106, "E", _GREEN, "#6ee7b7", 16, 2), (214, 214, "B", _Y, "#fde68a", -14, 17), (268, 214, "H", _GREEN, "#6ee7b7", 16, -8), (272, 268, "C", "#60a5fa", "#93c5fd", -16, 6), (340, 372, "D", "#60a5fa", "#93c5fd", 18, 2), (206, 168, "G", _W, _W, -16, 5)):
        p += [_circ(x, y, 5, c, c), _t(x + dx, y + dy, n, tc, 13.5, "middle", 700)]
    p += [_line(158, 250, 268, 250, _V, False, 2), _line(158, 244, 158, 256, _V), _line(268, 244, 268, 256, _V), _t(140, 280, "Cantilever to H", "#ddd6fe", 11.5), _t(462, 300, "Ridge", _W, 12), _line(442, 296, 346, 304, _G), _t(450, 250, "Implant along ED", "#a7f3d0", 11.5), _line(400, 252, 306, 280, _G), _t(126, 402, "Schematic, not to scale", _G, 10)]
    p += [_panel(540, 50, 336, 200, "LINES"), _lines(560, 94, ["AB: long axis of the tooth profile"], 1, 12.5, "#fde68a"), _lines(560, 122, ["CD: center of the ridge"], 1, 12.5, "#93c5fd"), _lines(560, 150, ["ED: implant compatible line"], 1, 12.5, "#6ee7b7"), _lines(560, 178, ["G: where AB meets CD, ridge angle", "H: ED at the level of the cervix"], 28, 12.5), _t(708, 238, "A larger angle at G = a longer cantilever", _Y, 12)]
    p += [_panel(540, 262, 336, 158, "LIMITS"), _lines(560, 306, ["Ridge width: at least 5 mm", "Vertical loss: up to 25% of crown length", "Beyond 25%: hybrid or overdenture", "Cantilever over 5-7 mm: augment"], 27, 12.5)]
    return _svg(900, 440, "COMPUTER PROFILE IMAGE ANALYSIS (DMR p929-931)", p)


def _svg_r36_density():
    p = [_panel(24, 50, 852, 230, "BONE QUALITY INDEX, LEKHOLM AND ZARB")]
    for i, (n, cw, dots, a, b) in enumerate([("TYPE 1", 26, 0, "Homogeneous", "compact bone"), ("TYPE 2", 13, 40, "Thick cortex,", "dense core"), ("TYPE 3", 5, 40, "Thin cortex,", "dense, good strength"), ("TYPE 4", 2, 11, "Very thin cortex,", "sparse, poor strength")]):
        cx = 110 + i * 208
        p += [_path(f"M{cx - 34} 210 Q{cx - 46} 140 {cx - 24} 100 Q{cx} 84 {cx + 24} 100 Q{cx + 46} 140 {cx + 34} 210 Q{cx} 230 {cx - 34} 210 Z", "#f8fafc", cw, "#f8fafc" if i == 0 else "#0b1329").replace("<path ", '<path data-keep="" ')]
        cols = 5
        for k in range(dots):
            step = 1 if dots > 20 else 3.4
            j = int(k * step)
            xx, yy = cx - 18 + (j % cols) * 9 + (j // cols % 2) * 3, 116 + (j // cols) * 11
            if yy < 208:
                p.append(_circ(xx, yy, 2.6, "#cbd5e1", "#cbd5e1", 0.5))
        p += [_t(cx + 80, 128, n, _Y, 12.5, "middle", 700), _t(cx, 250, a, _W, 11.5), _t(cx, 266, b, _W, 11.5)]
    p += [_panel(24, 292, 852, 128, "MANDIBULAR CORTICAL INDEX, KLEMETTI ET AL")]
    for i, (n, d, s) in enumerate([("C1", "Even, sharp margin", ""), ("C2", "Semilunar defects, 1-3 layers", "lac"), ("C3", "Heavy residues, porous cortex", "por")]):
        x = 60 + i * 276
        p += [_rect(x, 336, 230, 34, "#f8fafc", "#e2e8f0"), _t(x + 115, 400, f"{n}: {d}", _W, 12)]
        if s == "lac":
            p += [_ell(x + 30 + k * 44, 336, 10, 9, "#0b1329", "#101a33") for k in range(5)]
        elif s == "por":
            p += [_ell(x + 16 + k * 23, 342 + (k % 3) * 9, 8, 4.5, "#0b1329", "#101a33") for k in range(10)] + [_line(x + 6, 328, x + 224, 328, "#e2e8f0", True, 3)]
    return _svg(900, 440, "JAW BONE QUALITY FOR IMPLANTS (DMR p933)", p)


def _svg_r36_followup():
    p = [_panel(24, 50, 416, 370, "VIEWED FROM ABOVE")]
    p += [_circ(232, 228, 44, "#93c5fd", "#1e3a6e", 3)] + [_arr(188 - 0 + k * 44, 392, 188 + k * 44, 118, _Y) for k in (0, 1, 2)]
    p += [_line(140, 108, 324, 108, "#60a5fa", False, 6), _t(368, 112, "Film", "#93c5fd", 12), _circ(188, 228, 7, _GREEN, _GREEN), _circ(276, 228, 7, _GREEN, _GREEN), _t(112, 222, "Mesial:", "#6ee7b7", 12.5), _t(112, 240, "visible", "#6ee7b7", 12.5), _t(350, 222, "Distal:", "#6ee7b7", 12.5), _t(350, 240, "visible", "#6ee7b7", 12.5), _t(330, 160, "Lingual: hidden", "#fca5a5", 12.5), _t(330, 306, "Buccal: hidden", "#fca5a5", 12.5), _t(232, 410, "Interface shows only where the ray is tangent", _W, 12)]
    p += [_panel(460, 50, 416, 240, "VIEWED ON THE FILM"), _path("M540 128 L650 128 L650 272 L540 272 Z", "#94a3b8", 1.5, "#334155"), _fixture(595, 118, 120, 26), _rect(530, 112, 130, 44, _Y, "none", 2), _t(770, 124, "Superior one third:", "#fde68a", 12.5), _t(770, 142, "region of interest", "#fde68a", 12.5), _t(770, 180, "Smooth collar", _W, 12), _t(770, 198, "0.8 to 2 mm", _W, 12), _t(770, 236, "Vertical bitewing", "#6ee7b7", 12.5), _t(770, 254, "often ideal", "#6ee7b7", 12.5)]
    p += [_panel(460, 302, 416, 118, "BEYOND THE PLAIN FILM"), _lines(668, 344, ["Subtraction: also buccal and lingual changes", "CT: pain, perforation, new sites, sinus graft", "Titanium behaves like calcium: no streaks"], 25, 12.5, _W, "middle")]
    return _svg(900, 440, "FOLLOW UP OF A PLACED IMPLANT (DMR p935-937)", p)


def _svg_r36_failure():
    p = []
    data = [("SUCCESS", _GREEN, ["Intimate contact"]), ("ALL ROUND", _RED, ["Failure to", "integrate"]), ("CRESTAL", _Y, ["Plaque, adverse", "loading or both"]), ("ONE SIDE", _Y, ["Wrong angulation,", "nonaxial load"]), ("NEXT TOOTH", _V, ["Wide ligament: poor", "stress distribution"]), ("FRACTURE", _RED, ["Unfavorable stress", "in function"])]
    for i, (h, c, rows) in enumerate(data):
        x = 24 + i * 144
        cx = x + 66
        p += [_panel(x, 50, 132, 300, h), _rect(x + 8, 130, 116, 160, "#94a3b8", "#475569")]
        if i == 1:
            p.append(_path(f"M{cx - 21} 128 L{cx - 21} 232 Q{cx} 262 {cx + 21} 232 L{cx + 21} 128 Z", "#0b1329", 1, "#0b1329"))
        if i == 2:
            p.append(_keep(_path(f"M{cx - 44} 129 Q{cx - 26} 176 {cx} 178 Q{cx + 26} 176 {cx + 44} 129 Z", "#101a33", 1.5, "#101a33")))
        if i == 3:
            p.append(_keep(_path(f"M{cx + 8} 129 L{cx + 10} 214 Q{cx + 30} 200 {cx + 44} 129 Z", "#101a33", 1.5, "#101a33")))
        ix = cx - 26 if i == 4 else cx
        p.append(_fixture(ix, 122, 104, 20))
        if i == 4:
            p += [_path(f"M{cx + 14} 122 Q{cx + 14} 210 {cx + 30} 240 Q{cx + 46} 210 {cx + 46} 122 Z", "#0b1329", 8, "#e2e8f0")]
        if i == 5:
            p.append(_path(f"M{cx - 18} 176 L{cx - 6} 168 L{cx + 4} 182 L{cx + 18} 172", _RED, 4))
        p += [_lines(cx, 312, rows, 18, 11, _W, "middle"), f'<rect x="{x}" y="50" width="132" height="300" rx="8" fill="none" stroke="{c}" stroke-width="2"/>']
    p += [_t(450, 380, "CT: a faint halo only near the mucosal border can be normal; a halo along the entire length is failure", _Y, 13), _t(450, 408, "Failure is commoner in the maxilla; below 5% in the mandible", _W, 13)]
    return _svg(900, 440, "SUCCESSFUL AND FAILING IMPLANTS (TABLE 36.3, DMR p938-939)", p)


def _svg_r36_dose():
    p = [_panel(24, 50, 416, 250, "DOSE AND NUMBER OF SITES"), _line(80, 90, 80, 256, _W), _line(80, 256, 416, 256, _W), _t(248, 280, "Number of implant sites", _W, 12), _t(54, 100, "Dose", _W, 11.5), _line(80, 244, 400, 160, _Y, False, 3), _path("M80 146 L250 146 L250 106 L410 106", _RED, 3), _t(318, 232, "Tomography: each site adds", "#fde68a", 12), _t(164, 136, "CT, one arch", "#fca5a5", 12), _t(334, 96, "CT, both arches", "#fca5a5", 12)]
    p += [_panel(24, 312, 416, 108, "FATAL CANCER RISK PER MILLION"), _t(140, 362, "0.5", _Y, 20, "middle", 700), _t(140, 388, "Full mouth, E speed,", _W, 11.5), _t(140, 404, "rectangular collimation", _W, 11.5), _t(324, 362, "0.21", _GREEN, 20, "middle", 700), _t(324, 388, "Panoramic, 6.7 microsievert,", _W, 11.5), _t(324, 404, "rare earth screens", _W, 11.5)]
    p += [_panel(460, 50, 416, 370, "AAOMR: SIX STEPS OF TOMOGRAPHY"), _flow(484, 88, 368, 38, ["1. Scout film: planes and angles", "2. Stent with radiopaque indicators", "3. Beam lights and cephalostat", "4. Cross sections at 90 degrees to the jaw", "5. Longitudinal or panoramic images too", "6. Report with tracings, measurements"], 16)]
    p += [_t(248, 434, "Graph is schematic", _G, 10)]
    return _svg(900, 440, "DOSE AND STEPS OF IMPLANT IMAGING (DMR p940-941)", p)


REGISTRY.update({
    "rad_r36_objectives_phases": _svg_r36_phases,
    "rad_r36_preprosthetic_selection": _svg_r36_schedule,
    "rad_r36_periapical_digital": _svg_r36_periapical,
    "rad_r36_occlusal_cephalometric": _svg_r36_occlusal_ceph,
    "rad_r36_panoramic": _svg_r36_panoramic,
    "rad_r36_conventional_tomography_tact": _svg_r36_tomography,
    "rad_r36_ct_reformatted": _svg_r36_ct,
    "rad_r36_dentascan": _svg_r36_dentascan,
    "rad_r36_ct_mandible": _svg_r36_mandible,
    "rad_r36_ct_maxilla": _svg_r36_maxilla,
    "rad_r36_cbct_interactive_ct": _svg_r36_ict,
    "rad_r36_mri": _svg_r36_mri,
    "rad_r36_templates_guides": _svg_r36_guides,
    "rad_r36_computer_assisted_surgery": _svg_r36_cas,
    "rad_r36_computer_profile_image": _svg_r36_cpi,
    "rad_r36_bone_density": _svg_r36_density,
    "rad_r36_surgical_postprosthetic": _svg_r36_followup,
    "rad_r36_evaluation_failed_implants": _svg_r36_failure,
    "rad_r36_dosimetry_aaomr": _svg_r36_dose,
})

LAYMAN_ANALOGIES.update({
    "rad_r36_objectives_phases": {"title": "Building a House", "analogy": "Survey the ground, watch the foundation being laid, then inspect the house every few years. Those are the three phases of implant imaging."},
    "rad_r36_preprosthetic_selection": {"title": "Survey Before Digging", "analogy": "A quick look tells you which plots are easy, which need filling and which have a problem underground. The detailed survey comes only where it is needed."},
    "rad_r36_periapical_digital": {"title": "A Coin in the Photograph", "analogy": "Put a coin of known size beside an object and any photograph becomes a measurement. The metal ball does the same on the film."},
    "rad_r36_occlusal_cephalometric": {"title": "The Shadow of a Vase", "analogy": "Light from below throws a shadow as wide as the belly of the vase, not its narrow neck. The occlusal film shows the belly, but the implant goes in at the neck."},
    "rad_r36_panoramic": {"title": "A World Map", "analogy": "Everything is on one sheet, but sizes are stretched. Use it to find the place, not to measure it."},
    "rad_r36_conventional_tomography_tact": {"title": "Reading Through a Moving Fence", "analogy": "Drive past a fence and the pickets blur while the house behind stays clear. Tomography blurs every layer except the one at the fulcrum."},
    "rad_r36_ct_reformatted": {"title": "One Loaf, Any Slice", "analogy": "Bake the loaf once and cut it in any direction later. One scan gives every cross section of the ridge."},
    "rad_r36_dentascan": {"title": "Slicing a Curved Cucumber", "analogy": "Draw a line along the curve, then cut straight across it at every step. Each round slice is a cross section of the jaw."},
    "rad_r36_ct_mandible": {"title": "Digging Above a Water Pipe", "analogy": "Where there is no pipe you can dig to the bedrock. Where there is one, stop above it, and remember that it may bend forward past the marker."},
    "rad_r36_ct_maxilla": {"title": "A Stain on the Ceiling", "analogy": "Check whether the ceiling itself is broken. Intact bone under a dome is a harmless cyst; a hole in the floor means infection from below."},
    "rad_r36_cbct_interactive_ct": {"title": "A Flight Simulator", "analogy": "You can fly the whole route on the screen and correct mistakes. The hard part is flying the same route in the real aircraft."},
    "rad_r36_mri": {"title": "A Photographic Negative", "analogy": "What is white on CT is black on MRI. Hard bone gives no signal, while the fat inside it shines."},
    "rad_r36_templates_guides": {"title": "From a Fence to a Tunnel", "analogy": "A fence only shows where the plot is. A tunnel lets you travel in one direction only. The metal sleeve is the tunnel."},
    "rad_r36_computer_assisted_surgery": {"title": "Satellite Navigation", "analogy": "The camera is the satellite, the spheres are the receiver and the scan is the map. If the map is laid over the wrong place, every turn is wrong."},
    "rad_r36_computer_profile_image": {"title": "Hang the Lamp, Then Find the Beam", "analogy": "Decide where the lamp must hang and look for a beam above it. If there is none, add support or change the lamp."},
    "rad_r36_bone_density": {"title": "Wood for a Screw", "analogy": "Very soft wood does not hold a screw. Very hard wood burns under the drill. Know the wood before you start."},
    "rad_r36_surgical_postprosthetic": {"title": "The Edges of a Pillar", "analogy": "Shine a torch at a pillar and its shadow shows only the two side edges. Cracks on the front and back stay hidden."},
    "rad_r36_evaluation_failed_implants": {"title": "A Post in the Ground", "analogy": "A little loose soil at the top is expected. A gap all the way down means the post is not held at all."},
    "rad_r36_dosimetry_aaomr": {"title": "Taxi or Day Pass", "analogy": "Tomography is a taxi: every trip costs more. CT is a day pass: costly at once, but extra stops in the same arch are free."},
})

FLASHCARDS.update({
    "rad_r36_objectives_phases": [
        {"q": "Three phases of implant imaging?", "a": "Preprosthetic, surgical and interventional, post prosthetic (p898)."},
        {"q": "Three basic implant types?", "a": "Root form, blade form, subperiosteal (p897)."},
        {"q": "Voxel?", "a": "Volume element of a 3D digital image (p899)."},
        {"q": "Interactive CT introduced?", "a": "1993 (p898)."},
    ],
    "rad_r36_preprosthetic_selection": [
        {"q": "Maintenance films?", "a": "PA and pan, about every 3 years from month 13 (p899)."},
        {"q": "Letter M in Table 36.2?", "a": "Multiple implants, 2 to 5 (p938)."},
        {"q": "MRI in planning?", "a": "Secondary technique (p900)."},
        {"q": "First image?", "a": "Screening radiograph (p899-900)."},
    ],
    "rad_r36_periapical_digital": [
        {"q": "Field of a No. 2 film?", "a": "25 x 40 mm (p901)."},
        {"q": "Canal not seen on IOPA?", "a": "25 percent (p902)."},
        {"q": "Magnification, long cone paralleling?", "a": "Less than 10 percent (p902)."},
        {"q": "Digital sensor saves?", "a": "75-90 percent exposure (p903)."},
    ],
    "rad_r36_occlusal_cephalometric": [
        {"q": "Maxillary occlusal for implants?", "a": "No quantitative use (p903)."},
        {"q": "Width on the mandibular occlusal?", "a": "Widest, not crestal (p904)."},
        {"q": "Cephalogram magnification?", "a": "10 percent (p904)."},
        {"q": "Cephalogram distances?", "a": "60 inches and 6 inches (p904)."},
    ],
    "rad_r36_panoramic": [
        {"q": "Marker size?", "a": "5 mm ball bearings (p905)."},
        {"q": "Trough thickness?", "a": "20 mm posterior, 6 mm anterior (p906)."},
        {"q": "True osseous height?", "a": "Only 17 percent of cases (p906)."},
        {"q": "Horizontal magnification?", "a": "About 20 percent (p905)."},
    ],
    "rad_r36_conventional_tomography_tact": [
        {"q": "Linear slice?", "a": "3 to 5 mm (p907)."},
        {"q": "Hypocycloidal slice?", "a": "Approaching 1 mm (p907)."},
        {"q": "Best indication?", "a": "Single implant site (p907-908)."},
        {"q": "Schropp's factor?", "a": "2.5 (p908)."},
    ],
    "rad_r36_ct_reformatted": [
        {"q": "Patients who need CT?", "a": "14 percent mandible, 72 percent maxilla (p909)."},
        {"q": "Scan plane?", "a": "Parallel to the occlusal surface or the ridge (p911)."},
        {"q": "MPR introduced by?", "a": "William Glenn, 1975 (p912)."},
        {"q": "Average error?", "a": "About 0.8 mm (p912)."},
    ],
    "rad_r36_dentascan": [
        {"q": "Points on the curve?", "a": "About six (p913)."},
        {"q": "kV and mA?", "a": "140 kV, 70 mA (p913)."},
        {"q": "Cross section spacing?", "a": "Generally 2 mm (p913)."},
        {"q": "Window and level?", "a": "3000-4000 and 300-500 (p914)."},
    ],
    "rad_r36_ct_mandible": [
        {"q": "Anterior height measured to?", "a": "Internal edge of the inferior cortex (p917)."},
        {"q": "Posterior height measured to?", "a": "Superior edge of the canal (p917)."},
        {"q": "Commonest mandible on CT?", "a": "Heterogeneous (p917)."},
        {"q": "Danger in front of the mental foramen?", "a": "Forward projecting genu (p918)."},
    ],
    "rad_r36_ct_maxilla": [
        {"q": "Dense bony pyramid?", "a": "Base of the lateral nasal wall at the anterior sinus wall (p919)."},
        {"q": "Retention cyst floor?", "a": "Intact (p920)."},
        {"q": "Abscess floor?", "a": "Locally destroyed; treat first (p920)."},
        {"q": "Normal sinus mucosa on CT?", "a": "Invisible (p919)."},
    ],
    "rad_r36_cbct_interactive_ct": [
        {"q": "CBCT scan time?", "a": "As low as 18 seconds (p920)."},
        {"q": "SIM/Plant released?", "a": "July 1993 (p923)."},
        {"q": "Cup around the implant?", "a": "Average CT number (p923)."},
        {"q": "Main limitation of ICT?", "a": "Transfer of the plan to surgery (p924)."},
    ],
    "rad_r36_mri": [
        {"q": "Cortical bone on MRI?", "a": "Low signal, no artifact (p925)."},
        {"q": "Remove before MRI?", "a": "Fixation magnets and keepers (p940)."},
        {"q": "Preferred sequence?", "a": "Turbo SE (p940)."},
        {"q": "Contraindications?", "a": "Certain clips, pacemaker, cochlear implant, first trimester (p925)."},
    ],
    "rad_r36_templates_guides": [
        {"q": "Imaging only guide?", "a": "Circumferential lead strip (p926)."},
        {"q": "Most precise guide?", "a": "Metal sleeve (p927)."},
        {"q": "Gutta percha advantage?", "a": "Thermoplasticity (p926)."},
        {"q": "Set-up disks?", "a": "Space implants evenly (p927)."},
    ],
    "rad_r36_computer_assisted_surgery": [
        {"q": "Error margin?", "a": "Less than 1 mm (p928)."},
        {"q": "Tracking?", "a": "Infrared optical with reflective spheres (p928)."},
        {"q": "Markers registered?", "a": "At least four (p928)."},
        {"q": "Weak area?", "a": "Mandible (p928)."},
    ],
    "rad_r36_computer_profile_image": [
        {"q": "Line ED?", "a": "Implant compatible line (p930)."},
        {"q": "Minimum ridge width?", "a": "5 mm (p930)."},
        {"q": "Vertical loss limit?", "a": "25 percent of the average crown length (p931)."},
        {"q": "Cantilever limit?", "a": "5-7 mm (p931)."},
    ],
    "rad_r36_bone_density": [
        {"q": "Type 1 bone?", "a": "Homogeneous compact (p933)."},
        {"q": "Type 4 bone?", "a": "Very thin cortex, low density trabeculae (p933)."},
        {"q": "MCI devised by?", "a": "Klemetti et al (p933)."},
        {"q": "Gold standard for BMD?", "a": "DXA (p934)."},
    ],
    "rad_r36_surgical_postprosthetic": [
        {"q": "Best view for crestal bone?", "a": "Vertical bitewing (p937)."},
        {"q": "Smooth crestal region?", "a": "0.8-2 mm (p936)."},
        {"q": "Subtraction adds?", "a": "Buccal and lingual changes (p937)."},
        {"q": "Titanium on CT?", "a": "Behaves like calcium, virtually no artifact (p937)."},
    ],
    "rad_r36_evaluation_failed_implants": [
        {"q": "Failure on CT?", "a": "Halo along the entire length (p939)."},
        {"q": "One sided bone migration?", "a": "Improper angulation, nonaxial loading (p939)."},
        {"q": "Black space between implants?", "a": "Beam hardening (p938)."},
        {"q": "Mandibular failure rate?", "a": "Less than 5 percent (p939)."},
    ],
    "rad_r36_dosimetry_aaomr": [
        {"q": "Panoramic effective dose?", "a": "6.7 microsievert (p940)."},
        {"q": "Full mouth survey risk?", "a": "0.5 per million (p940)."},
        {"q": "CT dose rises when?", "a": "Both arches are imaged (p940)."},
        {"q": "First AAOMR step?", "a": "Scout film (p941)."},
    ],
})
