"""🔥 Fire: an oil-drum fire, a wall torch, a candle, a heap of burning junk, with embers and smoke (phase 0..1 loops; 8 to 12 frames).

`fire(kind, phase, variant, style)`  an SVG text, viewBox 0 0 80 120, data-size 4 x 6 cells. Tongues of flame lick up and sway (each is a whole number of turns per loop),
embers rise and fade, smoke curls above.
  kind   "barrel", "torch", "candle", "pile"
  style  "grime" (red-orange-yellow flame, soot) or "acid" (thick purple outline, pink / yellow / white flame)
As a symbol, 🔥 draws a barrel fire, with `seed` as the variant.
"""
import math
import random

from kaomojilang.artlib import ArtSvg

TAU = 2 * math.pi
ST = {"grime": dict(out="#14151a", flame=["#d8301c", "#ff8a1c", "#ffe36a"], ember="#ffb040", smoke="#3a3a40", drum="#6a3a28", band="#4a2a1e", wood="#4a3018"),
      "acid": dict(out="#2a1a3a", flame=["#ff4f87", "#ffb020", "#fffbe8"], ember="#ffffff", smoke="#c7a3ff", drum="#6ec6ff", band="#2e7bff", wood="#ff9a4a")}


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def _flames(cx, base, width, height, phase, S, variant, n=5):
    o = []
    R = random.Random(variant * 5 + 2)
    tongues = [(cx + (i - (n - 1) / 2) * width / n * 1.15, 0.55 + 0.45 * (1 - abs(i - (n - 1) / 2) / (n / 2)), 1 + i % 3, R.random()) for i in range(n)]
    for layer, (col, scale) in enumerate(zip(S["flame"], (1.0, 0.7, 0.4))):
        for x, hh, k, off in tongues:
            a = TAU * (phase * k + off)
            h = height * hh * scale * (0.78 + 0.22 * math.sin(a))
            sw = math.sin(a + 1) * width * 0.08
            w = width / n * (1.1 if layer == 0 else 0.8) * scale + 3
            o.append(f'<path d="M{f(x - w)} {f(base)} Q{f(x - w * 0.9 + sw)} {f(base - h * 0.55)} {f(x + sw * 1.6)} {f(base - h)} Q{f(x + w * 0.9 + sw)} {f(base - h * 0.55)} {f(x + w)} {f(base)} Z" fill="{col}"'
                     + (f' stroke="{S["out"]}" stroke-width="2.2" stroke-linejoin="round"' if layer == 0 else "") + "/>")
    return "".join(o)


def _embers_smoke(cx, top, phase, S, variant, spread=16):
    o = []
    for j in range(3):
        u = (phase * 1 + j / 3) % 1.0
        o.append(f'<circle cx="{f(cx + math.sin(u * 6 + j * 2) * spread * 0.6)}" cy="{f(top - 4 - 22 * u)}" r="{f(3 + 6 * u)}" fill="{S["smoke"]}" opacity="{f(0.5 * (1 - u))}"/>')
    for j in range(6):
        u = (phase * (1 + j % 2) + j / 6) % 1.0
        o.append(f'<circle cx="{f(cx + math.sin(u * 9 + j * 3.1) * spread)}" cy="{f(top + 6 - 40 * u)}" r="1.4" fill="{S["ember"]}" opacity="{f(1 - u)}"/>')
    return "".join(o)


def fire(kind="barrel", phase=0.0, variant=0, style="grime"):
    S = ST[style]
    o = []
    if kind == "barrel":
        o.append(f'<ellipse cx="40" cy="116" rx="26" ry="3" fill="#000" opacity="0.25"/>')
        o.append(_flames(40, 70, 36, 52, phase, S, variant))
        o.append(f'<path d="M16 66 L16 112 Q40 119 64 112 L64 66 Q40 74 16 66 Z" fill="{S["drum"]}" stroke="{S["out"]}" stroke-width="2.6" stroke-linejoin="round"/>')
        o.append(f'<ellipse cx="40" cy="67" rx="24" ry="6" fill="{S["band"]}" stroke="{S["out"]}" stroke-width="2.4"/>')
        for y in (80, 98):
            o.append(f'<path d="M16 {y} Q40 {y + 6} 64 {y}" fill="none" stroke="{S["band"]}" stroke-width="3.4"/>')
        o.append(f'<ellipse cx="40" cy="67" rx="20" ry="4" fill="{S["flame"][1]}" opacity="0.8"/>')
        o.append(_embers_smoke(40, 20, phase, S, variant))
    elif kind == "torch":
        o.append(f'<path d="M34 100 L38 54 L46 54 L50 100 Z" fill="{S["wood"]}" stroke="{S["out"]}" stroke-width="2.6" stroke-linejoin="round"/><path d="M33 56 Q42 48 51 56 L50 64 L34 64 Z" fill="{S["drum"]}" stroke="{S["out"]}" stroke-width="2.4"/>')
        o.insert(0, _flames(42, 56, 22, 44, phase, S, variant, 3))
        o.append(_embers_smoke(42, 6, phase, S, variant, 10))
        o.append(f'<rect x="28" y="96" width="28" height="6" rx="2" fill="{S["band"]}" stroke="{S["out"]}" stroke-width="2"/>')
    elif kind == "candle":
        for k, (cx, h) in enumerate(((22, 40), (42, 56), (62, 34))):
            o.append(f'<path d="M{cx - 8} 116 L{cx - 8} {116 - h} Q{cx} {112 - h} {cx + 8} {116 - h} L{cx + 8} 116 Z" fill="{"#e8dcb0" if style == "grime" else "#fffbe8"}" stroke="{S["out"]}" stroke-width="2.2" stroke-linejoin="round"/>')
            o.append(f'<path d="M{cx - 5} {116 - h + 6} q-2 8 1 14" fill="none" stroke="#fffbe8" stroke-width="2.4" opacity="0.8"/><path d="M{cx + 4} {116 - h + 4} q2 6 -1 10" fill="none" stroke="#c8bc90" stroke-width="1.4"/>')
            o.insert(0, _flames(cx, 112 - h, 12, 20, phase + k * 0.13, S, variant + k, 1))
        o.append(f'<path d="M6 116 L74 116" stroke="{S["out"]}" stroke-width="3" stroke-linecap="round"/>')
    else:
        o.append(_flames(40, 80, 54, 70, phase, S, variant, 6))
        for k, (x0, y0, x1, y1) in enumerate(((10, 100, 62, 82), (18, 84, 70, 100), (6, 110, 74, 108), (28, 92, 56, 76))):
            o.append(f'<path d="M{x0} {y0} L{x1} {y1}" stroke="{S["out"]}" stroke-width="11" stroke-linecap="round"/><path d="M{x0} {y0} L{x1} {y1}" stroke="{S["wood"]}" stroke-width="7.4" stroke-linecap="round"/>'
                     f'<circle cx="{x0}" cy="{y0}" r="3.4" fill="{S["flame"][2]}" opacity="0.9"/>')
        o.append(_embers_smoke(40, 14, phase, S, variant, 22))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 120" data-size="4,6">{"".join(o)}</svg>'


def generate(seed):
    return ArtSvg(fire("barrel", 0.0, seed or 0), "🔥")
