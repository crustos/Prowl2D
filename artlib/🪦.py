"""🪦 Graveyard stones and graves, with grass swaying (phase 0..1 loops).

`grave(kind, phase, variant, style)`  an SVG text, viewBox 0 0 80 100, data-size 4 x 5 cells, the ground at y 90.
  kind   "round" (a rounded headstone, a cracked cross engraved), "cross" (a stone cross), "obelisk", "angel" (a weeping angel on a plinth),
         "mound" (a fresh grave under a wooden cross, a hand clawing up out of it)
  variant 0..5: moss, cracks, flowers and the lean of the stone
  style  "grime" (grey stone, moss, a near black outline) or "acid" (lilac stone, lime grass, a thick purple outline)
As a symbol, 🪦 draws a round headstone, with `seed` as the variant.
"""
import math
import random

from kaomojilang.artlib import ArtSvg

TAU = 2 * math.pi
ST = {"grime": dict(out="#14151a", stone="#8b9088", dark="#5d625c", moss="#4d6b3a", dirt="#3a2a1c", grass="#3f5a2a", flower="#9a6a8a", skin="#8aa07a", wood="#5a3c1e"),
      "acid": dict(out="#2a1a3a", stone="#d9c7ff", dark="#b39ae8", moss="#9cff7a", dirt="#8a5a3a", grass="#7ee84a", flower="#ff4f87", skin="#9cff7a", wood="#ffb070")}


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def _grass(S, phase, xs, seed):
    o = []
    for i, x in enumerate(xs):
        sw = math.sin(TAU * phase + i * 1.7 + seed) * 3
        o.append(f'<path d="M{f(x - 2)} 91 Q{f(x + sw * 0.4)} 84 {f(x + sw)} {f(79 - (i % 3) * 3)} Q{f(x + sw * 0.6 + 2)} 86 {f(x + 2)} 91 Z" fill="{S["grass"]}" stroke="{S["out"]}" stroke-width="1.2" stroke-linejoin="round"/>')
    return "".join(o)


def _flower(S, x, y, phase, i):
    sw = math.sin(TAU * phase + i) * 1.5
    return f'<line x1="{f(x)}" y1="91" x2="{f(x + sw)}" y2="{f(y)}" stroke="{S["out"]}" stroke-width="1.4"/><circle cx="{f(x + sw)}" cy="{f(y)}" r="2.6" fill="{S["flower"]}" stroke="{S["out"]}" stroke-width="1.2"/>'


def grave(kind="round", phase=0.0, variant=0, style="grime"):
    S = ST[style]
    out = S["out"]
    r = random.Random(variant * 29 + 5)
    lean = (variant % 3 - 1) * 3
    o = [f'<ellipse cx="40" cy="92" rx="36" ry="6" fill="{S["dirt"]}" stroke="{out}" stroke-width="2"/>']
    sh = []
    if kind == "round":
        sh.append(f'<path d="M17 90 L17 42 Q17 14 40 14 Q63 14 63 42 L63 90 Z" fill="{S["stone"]}" stroke="{out}" stroke-width="2.6" stroke-linejoin="round"/>')
        sh.append(f'<path d="M40 26 l0 24 M31 34 l18 0" stroke="{S["dark"]}" stroke-width="3.2" stroke-linecap="round"/>')
        sh.append(f'<polyline points="24,22 28,32 24,40 30,52" fill="none" stroke="{out}" stroke-width="1.6" stroke-linejoin="round"/>')
        sh.append(f'<path d="M17 76 Q26 70 34 76 Q40 72 48 78 L48 90 L17 90 Z" fill="{S["moss"]}" opacity="0.9"/>')
    elif kind == "cross":
        sh.append(f'<path d="M33 90 L33 40 L16 40 L16 28 L33 28 L33 12 L47 12 L47 28 L64 28 L64 40 L47 40 L47 90 Z" fill="{S["stone"]}" stroke="{out}" stroke-width="2.6" stroke-linejoin="round"/>')
        sh.append(f'<polyline points="38,48 42,60 37,70" fill="none" stroke="{out}" stroke-width="1.6"/>')
        sh.append(f'<path d="M33 80 Q40 74 47 80 L47 90 L33 90 Z" fill="{S["moss"]}"/>')
    elif kind == "obelisk":
        sh.append(f'<rect x="20" y="82" width="40" height="9" fill="{S["dark"]}" stroke="{out}" stroke-width="2.4"/>')
        sh.append(f'<path d="M27 82 L32 30 L40 8 L48 30 L53 82 Z" fill="{S["stone"]}" stroke="{out}" stroke-width="2.6" stroke-linejoin="round"/>')
        sh.append(f'<path d="M32 30 L48 30 M30 52 L50 52" stroke="{out}" stroke-width="1.6"/>')
        sh.append(f'<path d="M28 70 Q36 64 40 70 L40 82 L27 82 Z" fill="{S["moss"]}"/>')
    elif kind == "angel":
        sh.append(f'<rect x="18" y="68" width="44" height="23" fill="{S["dark"]}" stroke="{out}" stroke-width="2.4"/><rect x="24" y="62" width="32" height="8" fill="{S["stone"]}" stroke="{out}" stroke-width="2"/>')
        sh.append(f'<polygon points="30,60 14,26 22,30 28,44 32,28" fill="{S["stone"]}" stroke="{out}" stroke-width="2" stroke-linejoin="round"/><polygon points="50,60 66,26 58,30 52,44 48,28" fill="{S["stone"]}" stroke="{out}" stroke-width="2" stroke-linejoin="round"/>')
        sh.append(f'<path d="M30 62 Q30 40 40 36 Q50 40 50 62 Z" fill="{S["stone"]}" stroke="{out}" stroke-width="2.4" stroke-linejoin="round"/>')
        sh.append(f'<circle cx="40" cy="28" r="7" fill="{S["stone"]}" stroke="{out}" stroke-width="2.2"/><path d="M35 30 l0 6 M45 30 l0 6" stroke="{S["moss"]}" stroke-width="1.8" stroke-linecap="round"/>')
        sh.append(f'<path d="M36 44 Q40 52 44 44" fill="none" stroke="{out}" stroke-width="1.6"/>')
    else:                                                                              # mound with a hand
        sh.append(f'<path d="M6 92 Q10 66 40 62 Q70 66 74 92 Z" fill="{S["dirt"]}" stroke="{out}" stroke-width="2.6" stroke-linejoin="round"/>')
        u = 0.5 - 0.5 * math.cos(TAU * phase)
        top = 76 - 36 * u
        wob = math.sin(TAU * phase * 3) * 3
        ax = 52 + wob * 0.4
        sh.append(f'<path d="M52 78 Q{f(ax + 4)} {f((78 + top) / 2)} {f(ax + wob)} {f(top)}" fill="none" stroke="{out}" stroke-width="8.4" stroke-linecap="round"/><path d="M52 78 Q{f(ax + 4)} {f((78 + top) / 2)} {f(ax + wob)} {f(top)}" fill="none" stroke="{S["skin"]}" stroke-width="5.2" stroke-linecap="round"/>')
        for k in range(4):
            a = -1.2 + k * 0.8 + math.sin(TAU * phase * 3 + k) * 0.35
            tx, ty = ax + wob + math.sin(a) * 8, top - math.cos(a) * 8
            sh.append(f'<line x1="{f(ax + wob)}" y1="{f(top)}" x2="{f(tx)}" y2="{f(ty)}" stroke="{out}" stroke-width="4.6" stroke-linecap="round"/><line x1="{f(ax + wob)}" y1="{f(top)}" x2="{f(tx)}" y2="{f(ty)}" stroke="{S["skin"]}" stroke-width="2.2" stroke-linecap="round"/>')
        sh.append(f'<rect x="21" y="48" width="4.4" height="34" fill="{S["wood"]}" stroke="{out}" stroke-width="1.8"/><rect x="14" y="54" width="18" height="4.4" fill="{S["wood"]}" stroke="{out}" stroke-width="1.8"/>')
    o.append(f'<g transform="rotate({lean} 40 90)">' + "".join(sh) + "</g>")
    xs = [8, 14, 66, 72] if kind != "mound" else [6, 76]
    o.append(_grass(S, phase, xs, variant))
    if variant % 2 == 0 and kind != "mound":
        o.append(_flower(S, 70, 72, phase, 1) + _flower(S, 10, 76, phase, 3))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 100" data-size="4,5">{"".join(o)}</svg>'


def generate(seed):
    return ArtSvg(grave("round", 0.0, seed or 0), "🪦")
