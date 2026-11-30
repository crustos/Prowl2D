"""🌽 The farm: corn, a barn, a windmill, a silo, a scarecrow and a crop circle, all moving (phase 0..1 loops).

`farm(kind, phase, variant, style)`  an SVG text.
  kind   "corn" (a clump of five stalks swaying, cobs and tassels; viewBox 0 0 80 100, data-size 4 x 5), "barn" (a red barn, the loft window flickering, the weathervane spinning,
         the door creaking; 0 0 140 110, 7 x 5.5), "windmill" (turning blades; 0 0 80 130, 4 x 6.5), "silo" (a silo with a ring of light climbing it; 0 0 50 120, 2.5 x 6),
         "scarecrow" (arms flapping, a crow on the shoulder; 0 0 60 100, 3 x 5), "circle" (a crop circle seen from a low angle, glowing, spokes turning, stalks bent flat;
         0 0 160 60, 8 x 3)
  variant 0..5: the colour of the glow (green, cyan, pink, yellow, white, violet) and the paint of the barn
  style  "grime" (weathered, a near black outline) or "acid" (candy colours, a thick purple outline)
As a symbol, 🌽 draws the corn, with `seed` as the variant.
"""
import math
import random

from kaomojilang.artlib import ArtSvg

TAU = 2 * math.pi
GLOW = {"grime": ["#6aff7a", "#4ae0ff", "#ff5aa0", "#ffd84a", "#e8f0e0", "#a07aff"], "acid": ["#7dff6a", "#3cdcff", "#ff4f87", "#ffe45a", "#ffffff", "#b78aff"]}
ST = {"grime": dict(out="#14151a", leaf="#5a7a3a", leaf2="#4a6a2a", cob="#c8a838", barn=["#8a3a2a", "#6a4a2a", "#4a5a7a", "#7a5a3a", "#5a3a4a", "#3a5a4a"], trim="#d8d0b8", wood="#5a4028", sky="#2a2f3a", dirt="#3a2a1c"),
      "acid": dict(out="#2a1a3a", leaf="#7dff6a", leaf2="#3cdcff", cob="#ffe45a", barn=["#ff4f87", "#ff9a4a", "#8a5aff", "#3cdcff", "#ffd84a", "#7dff6a"], trim="#ffffff", wood="#c78a5a", sky="#3a2a5a", dirt="#8a5a3a")}


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def farm(kind="corn", phase=0.0, variant=0, style="grime"):
    S = ST[style]
    out = S["out"]
    g = GLOW[style][variant % 6]
    r = random.Random(variant * 11 + 2)
    o = []
    if kind == "corn":
        for k in range(5):
            bx = 12 + k * 14
            top_y = 14 + (k % 3) * 6
            sw = math.sin(TAU * phase + k * 1.3) * 5
            o.append(f'<path d="M{bx} 98 Q{f(bx + sw * 0.4)} 60 {f(bx + sw)} {top_y}" fill="none" stroke="{out}" stroke-width="6.4" stroke-linecap="round"/><path d="M{bx} 98 Q{f(bx + sw * 0.4)} 60 {f(bx + sw)} {top_y}" fill="none" stroke="{S["leaf"]}" stroke-width="3.2" stroke-linecap="round"/>')
            for j, s in enumerate((-1, 1, -1)):
                y = 80 - j * 16
                o.append(f'<path d="M{f(bx + sw * 0.4 * (98 - y) / 98 * 0.6)} {y} q{s * 12} {f(-6 + sw * 0.4)} {s * 20} {f(14 + sw)}" fill="none" stroke="{S["leaf2"]}" stroke-width="3.6" stroke-linecap="round"/>')
            o.append(f'<ellipse cx="{f(bx + sw * 0.5 + 3)}" cy="{f(44 + (k % 2) * 6)}" rx="3.6" ry="8" fill="{S["cob"]}" stroke="{out}" stroke-width="1.8" transform="rotate(14 {f(bx + sw * 0.5 + 3)} 46)"/>')
            o.append(f'<path d="M{f(bx + sw)} {top_y} l-3 -8 M{f(bx + sw)} {top_y} l0 -10 M{f(bx + sw)} {top_y} l3 -8" stroke="{S["cob"]}" stroke-width="1.8" stroke-linecap="round"/>')
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 100" data-size="4,5">{"".join(o)}</svg>'
    if kind == "barn":
        paint = S["barn"][variant % 6]
        o.append(f'<rect x="14" y="40" width="112" height="66" fill="{paint}" stroke="{out}" stroke-width="3.4"/><polygon points="6,42 70,6 134,42" fill="{S["wood"]}" stroke="{out}" stroke-width="3.4" stroke-linejoin="round"/>')
        o.append(f'<path d="M14 40 L126 106 M126 40 L14 106" stroke="{out}" stroke-width="1.2" opacity="0.25"/>')
        op = 0.5 + 0.5 * math.sin(TAU * phase * 3)
        o.append(f'<rect x="56" y="22" width="28" height="22" fill="{g}" fill-opacity="{f(0.45 + 0.4 * op)}" stroke="{S["trim"]}" stroke-width="3"/><path d="M70 22 v22 M56 33 h28" stroke="{S["trim"]}" stroke-width="2"/>')
        sw = math.sin(TAU * phase) * 6
        o.append(f'<g transform="translate({f(42 - sw * 0)} 106)"><path d="M0 0 L0 -44 L{f(26 - sw)} -44 L{f(26 - sw)} 0 Z" fill="{paint}" stroke="{S["trim"]}" stroke-width="3.4"/><path d="M0 -44 L{f(26 - sw)} 0 M{f(26 - sw)} -44 L0 0" stroke="{S["trim"]}" stroke-width="2.4"/></g>')
        o.append(f'<line x1="70" y1="6" x2="70" y2="-2" stroke="{out}" stroke-width="2.6"/>')
        a = TAU * phase * 2
        o.append(f'<path d="M{f(70 - math.cos(a) * 10)} -2 L{f(70 + math.cos(a) * 10)} -2" stroke="{out}" stroke-width="3" stroke-linecap="round"/><circle cx="{f(70 + math.cos(a) * 10)}" cy="-2" r="3" fill="{g}" stroke="{out}" stroke-width="1.4"/>')
        for k in range(3):
            o.append(f'<path d="M{20 + k * 7} 106 q0 -8 {f(3 + k)} -14" stroke="#e8c850" stroke-width="2.4" stroke-linecap="round"/>')
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-2 -6 144 116" data-size="7,5.5">{"".join(o)}</svg>'.replace('viewBox="-2 -6 144 116"', 'viewBox="0 -6 140 116"')
    if kind == "windmill":
        o.append(f'<polygon points="28,126 52,126 46,42 34,42" fill="{S["trim"]}" stroke="{out}" stroke-width="3" stroke-linejoin="round"/><path d="M33 100 h14 M35 78 h10 M36 58 h8" stroke="{out}" stroke-width="1.4"/><rect x="34" y="108" width="12" height="18" fill="{S["wood"]}" stroke="{out}" stroke-width="2"/>')
        a = TAU * phase
        for k in range(4):
            b = a + k * TAU / 4
            ex, ey = 40 + math.cos(b) * 36, 40 + math.sin(b) * 36
            o.append(f'<line x1="40" y1="40" x2="{f(ex)}" y2="{f(ey)}" stroke="{out}" stroke-width="5"/><polygon points="{f(40 + math.cos(b) * 10)},{f(40 + math.sin(b) * 10)} {f(ex)},{f(ey)} {f(ex + math.cos(b + 1.57) * 9)},{f(ey + math.sin(b + 1.57) * 9)} {f(40 + math.cos(b) * 10 + math.cos(b + 1.57) * 9)},{f(40 + math.sin(b) * 10 + math.sin(b + 1.57) * 9)}" fill="{S["leaf"] if k % 2 == 0 else g}" fill-opacity="0.9" stroke="{out}" stroke-width="2"/>')
        o.append(f'<circle cx="40" cy="40" r="5" fill="{S["wood"]}" stroke="{out}" stroke-width="2.4"/>')
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 130" data-size="4,6.5">{"".join(o)}</svg>'
    if kind == "silo":
        o.append(f'<rect x="8" y="26" width="34" height="92" fill="{S["trim"]}" stroke="{out}" stroke-width="3"/><path d="M8 26 Q25 -4 42 26 Z" fill="{S["wood"]}" stroke="{out}" stroke-width="3" stroke-linejoin="round"/>')
        for k in range(5):
            o.append(f'<line x1="8" y1="{40 + k * 16}" x2="42" y2="{40 + k * 16}" stroke="{out}" stroke-width="1.4" opacity="0.5"/>')
        u = phase
        y = 116 - u * 88
        o.append(f'<ellipse cx="25" cy="{f(y)}" rx="18" ry="3.6" fill="none" stroke="{g}" stroke-width="3.4" opacity="{f(0.9 - 0.5 * u)}"/><ellipse cx="25" cy="{f(y)}" rx="22" ry="5" fill="{g}" fill-opacity="0.15"/>')
        o.append(f'<path d="M30 118 v-80" stroke="{out}" stroke-width="2.4"/>')
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 50 120" data-size="2.5,6">{"".join(o)}</svg>'
    if kind == "scarecrow":
        o.append(f'<line x1="30" y1="34" x2="30" y2="98" stroke="{out}" stroke-width="7"/><line x1="30" y1="34" x2="30" y2="98" stroke="{S["wood"]}" stroke-width="3.6"/>')
        fl = math.sin(TAU * phase * 3)
        for s in (-1, 1):
            o.append(f'<path d="M30 44 L{f(30 + s * 22)} {f(40 + fl * 4 * s)}" stroke="{out}" stroke-width="7" stroke-linecap="round"/><path d="M30 44 L{f(30 + s * 22)} {f(40 + fl * 4 * s)}" stroke="{S["wood"]}" stroke-width="3.6" stroke-linecap="round"/><path d="M{f(30 + s * 22)} {f(40 + fl * 4 * s)} l{s * 4} {f(8 + fl * 3)} M{f(30 + s * 22)} {f(40 + fl * 4 * s)} l{s * 6} {f(3 + fl * 2)}" stroke="#e8c850" stroke-width="2.4" stroke-linecap="round"/>')
        o.append(f'<path d="M18 38 L42 38 L40 64 L20 64 Z" fill="#4a7ad8" stroke="{out}" stroke-width="2.6" stroke-linejoin="round"/>')
        o.append(f'<circle cx="30" cy="24" r="12" fill="#e8c850" stroke="{out}" stroke-width="2.6"/><path d="M14 20 h32 M20 20 q10 -14 20 0" fill="{S["wood"]}" stroke="{out}" stroke-width="2.4"/>')
        eg = 0.5 + 0.5 * math.sin(TAU * phase * 2)
        o.append(f'<circle cx="25" cy="26" r="2.6" fill="{g}"/><circle cx="35" cy="26" r="2.6" fill="{g}"/><path d="M24 32 l12 0" stroke="{out}" stroke-width="1.8" stroke-dasharray="2 1.6"/>')
        cy = 14 + math.sin(TAU * phase * 2) * 1.5
        o.append(f'<ellipse cx="46" cy="{f(cy + 4)}" rx="6" ry="4" fill="#1a1a22" stroke="{out}" stroke-width="1.4"/><circle cx="51" cy="{f(cy)}" r="3" fill="#1a1a22" stroke="{out}" stroke-width="1.2"/><path d="M54 {f(cy)} l5 1 l-5 1.6 Z" fill="#e8a030"/>')
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 100" data-size="3,5">{"".join(o)}</svg>'
    pul = 0.5 + 0.5 * math.sin(TAU * phase * 2)
    o.append(f'<ellipse cx="80" cy="34" rx="76" ry="22" fill="{S["leaf"]}" fill-opacity="0.35" stroke="{out}" stroke-width="2.4"/>')
    for k in range(4):
        rr = 1 - k * 0.22
        o.append(f'<ellipse cx="80" cy="34" rx="{f(66 * rr)}" ry="{f(18 * rr)}" fill="none" stroke="{g}" stroke-width="{f(3 - k * 0.4)}" opacity="{f(0.45 + 0.4 * pul if k % 2 == 0 else 0.9 - 0.4 * pul)}"/>')
    for k in range(8):
        a = TAU * k / 8 + TAU * phase
        o.append(f'<line x1="80" y1="34" x2="{f(80 + math.cos(a) * 62)}" y2="{f(34 + math.sin(a) * 17)}" stroke="{g}" stroke-width="2" opacity="0.7"/>')
    o.append(f'<ellipse cx="80" cy="34" rx="10" ry="3.6" fill="{g}" fill-opacity="{f(0.5 + 0.4 * pul)}" stroke="{out}" stroke-width="1.6"/>')
    for k in range(14):
        a = r.random() * TAU
        d = r.uniform(0.2, 0.95)
        o.append(f'<path d="M{f(80 + math.cos(a) * 70 * d)} {f(34 + math.sin(a) * 19 * d)} l{f(math.cos(a + 1.5) * 5)} {f(math.sin(a + 1.5) * 2)}" stroke="{S["cob"]}" stroke-width="2.4" stroke-linecap="round"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 60" data-size="8,3">{"".join(o)}</svg>'


def generate(seed):
    return ArtSvg(farm("corn", 0.0, seed or 0), "🌽")
