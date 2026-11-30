"""🔬 Microscopy: a microscope, a petri dish, a specimen jar and the view down the eyepiece (phase 0..1 loops).

`scope(kind, phase, variant, style)`  an SVG text.
  kind   "microscope" (the focus knob turns, the lamp flickers; viewBox 0 0 100 110, data-size 5 x 5.5), "petri" (a dish whose colonies swell and shrink; 0 0 80 80, 4 x 4),
         "jar" (a specimen jar with a floating eyeball and drifting bubbles; 0 0 70 100, 3.5 x 5), "view" (the round field of view, microbes squirming; 0 0 100 100, 5 x 5)
  variant 0..5: the colour of the culture and the microbes
  style  "grime" (rusty metal, murky cultures, a near black outline) or "acid" (candy colours, a thick purple outline)
As a symbol, 🔬 draws a microscope, with `seed` as the variant.
"""
import math
import random

from kaomojilang.artlib import ArtSvg

TAU = 2 * math.pi
COL = {"grime": ["#7ab06a", "#c88aa8", "#6aa8c0", "#c8b84a", "#9a7ac0", "#c8884a"], "acid": ["#7dff6a", "#ff4f87", "#3cdcff", "#ffe45a", "#b78aff", "#ff9a4a"]}
ST = {"grime": dict(out="#14151a", metal="#6a7078", dark="#3a3f46", lamp="#ffd870"), "acid": dict(out="#2a1a3a", metal="#d9c7ff", dark="#b39ae8", lamp="#fff04a")}


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def scope(kind="microscope", phase=0.0, variant=0, style="grime"):
    S = ST[style]
    out = S["out"]
    c = COL[style][variant % 6]
    r = random.Random(variant * 7 + 1)
    o = []
    if kind == "microscope":
        fl = 0.5 + 0.5 * math.sin(TAU * phase * 3)
        o.append(f'<path d="M18 104 Q18 92 36 92 L74 92 Q92 92 92 104 Z" fill="{S["dark"]}" stroke="{out}" stroke-width="2.6" stroke-linejoin="round"/>')
        o.append(f'<path d="M64 92 Q94 90 84 56 Q78 30 52 16" fill="none" stroke="{out}" stroke-width="12" stroke-linecap="round"/><path d="M64 92 Q94 90 84 56 Q78 30 52 16" fill="none" stroke="{S["metal"]}" stroke-width="8" stroke-linecap="round"/>')
        o.append(f'<rect x="30" y="76" width="42" height="6" fill="{S["metal"]}" stroke="{out}" stroke-width="2.2"/><ellipse cx="46" cy="88" rx="8" ry="3" fill="{S["lamp"]}" fill-opacity="{f(0.5 + 0.5 * fl)}" stroke="{out}" stroke-width="1.6"/>')
        o.append(f'<polygon points="36,70 56,70 52,76 40,76" fill="{c}" fill-opacity="0.6" stroke="{out}" stroke-width="1.6"/>')
        o.append(f'<g transform="rotate(-18 46 40)"><rect x="40" y="14" width="14" height="46" rx="2" fill="{S["metal"]}" stroke="{out}" stroke-width="2.6"/><rect x="38" y="8" width="18" height="8" rx="2" fill="{S["dark"]}" stroke="{out}" stroke-width="2.2"/><rect x="42" y="58" width="10" height="10" fill="{S["dark"]}" stroke="{out}" stroke-width="2"/></g>')
        a = TAU * phase * 2
        o.append(f'<circle cx="80" cy="60" r="8" fill="{S["dark"]}" stroke="{out}" stroke-width="2.2"/>')
        for k in range(4):
            o.append(f'<line x1="80" y1="60" x2="{f(80 + math.cos(a + k * 1.5708) * 7)}" y2="{f(60 + math.sin(a + k * 1.5708) * 7)}" stroke="{out}" stroke-width="2.2" stroke-linecap="round"/>')
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 110" data-size="5,5.5">{"".join(o)}</svg>'
    if kind == "petri":
        o.append(f'<ellipse cx="40" cy="42" rx="34" ry="30" fill="#f0fbff" fill-opacity="0.35" stroke="{out}" stroke-width="3"/><ellipse cx="40" cy="44" rx="28" ry="24" fill="{S["lamp"]}" fill-opacity="0.35" stroke="{out}" stroke-width="1.6"/>')
        for k in range(9):
            a = TAU * k / 9 + r.random()
            d = r.uniform(4, 22)
            x, y = 40 + math.cos(a) * d, 44 + math.sin(a) * d * 0.8
            sz = (2.6 + r.random() * 4) * (1 + 0.25 * math.sin(TAU * (phase * 2 + k / 9)))
            o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(sz)}" fill="{c}" stroke="{out}" stroke-width="1.4"/><circle cx="{f(x - sz * 0.3)}" cy="{f(y - sz * 0.3)}" r="{f(sz * 0.28)}" fill="#fff" opacity="0.6"/>')
        o.append(f'<path d="M14 36 Q16 22 28 16" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" opacity="0.7"/>')
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 80" data-size="4,4">{"".join(o)}</svg>'
    if kind == "jar":
        liq = "#bfe8c0" if style == "grime" else "#b8ffe0"
        o.append(f'<path d="M12 22 L12 88 Q12 96 22 96 L48 96 Q58 96 58 88 L58 22 Z" fill="{liq}" fill-opacity="0.55" stroke="{out}" stroke-width="3" stroke-linejoin="round"/>')
        ey = 56 + math.sin(TAU * phase) * 5
        o.append(f'<circle cx="35" cy="{f(ey)}" r="13" fill="#fff" stroke="{out}" stroke-width="2.4"/><circle cx="{f(35 + math.sin(TAU * phase) * 4)}" cy="{f(ey)}" r="6" fill="{c}" stroke="{out}" stroke-width="1.6"/><circle cx="{f(35 + math.sin(TAU * phase) * 4)}" cy="{f(ey)}" r="2.6" fill="{out}"/>')
        o.append(f'<path d="M35 {f(ey + 13)} q-3 8 2 14 q4 5 -2 10" fill="none" stroke="#c85a6a" stroke-width="2.4" stroke-linecap="round"/>')
        for k in range(5):
            u = (phase + k / 5) % 1.0
            o.append(f'<circle cx="{f(20 + (k * 9) % 32 + math.sin(TAU * (phase * 2 + k / 5)) * 2)}" cy="{f(90 - u * 62)}" r="{f(1.6 + k % 3)}" fill="#fff" fill-opacity="0.6" stroke="{out}" stroke-width="1"/>')
        o.append(f'<rect x="8" y="12" width="54" height="12" rx="3" fill="{S["metal"]}" stroke="{out}" stroke-width="2.6"/><rect x="18" y="62" width="34" height="14" fill="#f0e8d0" stroke="{out}" stroke-width="1.2" opacity="0.0"/>')
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 70 100" data-size="3.5,5">{"".join(o)}</svg>'
    o.append(f'<circle cx="50" cy="50" r="46" fill="{"#d8e8d0" if style == "grime" else "#f0fbff"}" stroke="{out}" stroke-width="5"/>')
    for k in range(7):
        a0 = r.random() * TAU
        d = r.uniform(8, 32)
        bx, by = 50 + math.cos(a0) * d, 50 + math.sin(a0) * d
        a = TAU * phase * 2 + k
        pts = []
        for j in range(6):
            t = j / 5
            pts.append((bx + math.cos(a0 + k) * t * 12 + math.sin(a + t * 4) * 3, by + math.sin(a0 + k) * t * 12 + math.cos(a + t * 4) * 3))
        o.append(f'<polyline points="{" ".join(f"{f(x)},{f(y)}" for x, y in pts)}" fill="none" stroke="{out}" stroke-width="6.6" stroke-linecap="round" stroke-linejoin="round"/><polyline points="{" ".join(f"{f(x)},{f(y)}" for x, y in pts)}" fill="none" stroke="{COL[style][(variant + k) % 6]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    o.append(f'<line x1="50" y1="6" x2="50" y2="94" stroke="{out}" stroke-width="1" opacity="0.4"/><line x1="6" y1="50" x2="94" y2="50" stroke="{out}" stroke-width="1" opacity="0.4"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" data-size="5,5">{"".join(o)}</svg>'


def generate(seed):
    return ArtSvg(scope("microscope", 0.0, seed or 0), "🔬")
