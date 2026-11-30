"""🦇 Bats and the moon: night sky pieces (phase 0..1 loops: wings flap `flaps` times, swarms circle once, clouds drift across once).

`bats(kind, phase, variant, style)`  an SVG text.
  kind   "one" (a single bat flapping; viewBox 0 0 60 40, data-size 3 x 2), "swarm" (nine bats circling; viewBox 0 0 160 100, 8 x 5),
         "moon" (a big moon, craters, clouds drifting past and a bat crossing it; viewBox 0 0 120 120, 6 x 6)
  variant 0..5: the colour of the moon and the bats' eyes
  style  "grime" (dirty bone moon, near black bats) or "acid" (candy moon, purple bats, a thick purple outline)
As a symbol, 🦇 draws one bat, with `seed` as the variant.
"""
import math
import random

from kaomojilang.artlib import ArtSvg

TAU = 2 * math.pi
MOON = {"grime": ["#d8d4b8", "#cfd2c8", "#dcc8b0", "#c8d4dc", "#d8c8d4", "#d4dcb8"], "acid": ["#fff0a0", "#ffc8e6", "#b8ffe0", "#b8e8ff", "#e0ccff", "#ffd8a0"]}
BAT = {"grime": ("#1a1a22", "#14151a", "#ff4a3a"), "acid": ("#8a5aff", "#2a1a3a", "#fff04a")}


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def bat(cx, cy, s, flap, style, eye):
    body, out, _ = BAT[style]
    up = flap * 11 * s
    o = []
    for side in (-1, 1):
        pts = [(cx + side * 2 * s, cy - 1 * s), (cx + side * 10 * s, cy - 5 * s - up * 0.6), (cx + side * 22 * s, cy - 4 * s - up * 1.6),
               (cx + side * 19 * s, cy + 1 * s - up * 1.0), (cx + side * 15 * s, cy + 4 * s - up * 0.5), (cx + side * 11 * s, cy + 1 * s), (cx + side * 7 * s, cy + 5 * s), (cx + side * 2 * s, cy + 4 * s)]
        o.append(f'<polygon points="{" ".join(f"{f(x)},{f(y)}" for x, y in pts)}" fill="{body}" stroke="{out}" stroke-width="{f(1.3 * s)}" stroke-linejoin="round"/>')
    o.append(f'<ellipse cx="{f(cx)}" cy="{f(cy + 1 * s)}" rx="{f(3.6 * s)}" ry="{f(5.4 * s)}" fill="{body}" stroke="{out}" stroke-width="{f(1.3 * s)}"/>')
    o.append(f'<polygon points="{f(cx - 3 * s)},{f(cy - 3 * s)} {f(cx - 3.6 * s)},{f(cy - 8 * s)} {f(cx - 0.6 * s)},{f(cy - 4.5 * s)}" fill="{body}" stroke="{out}" stroke-width="{f(1 * s)}"/><polygon points="{f(cx + 3 * s)},{f(cy - 3 * s)} {f(cx + 3.6 * s)},{f(cy - 8 * s)} {f(cx + 0.6 * s)},{f(cy - 4.5 * s)}" fill="{body}" stroke="{out}" stroke-width="{f(1 * s)}"/>')
    o.append(f'<circle cx="{f(cx - 1.6 * s)}" cy="{f(cy - 1.2 * s)}" r="{f(0.9 * s)}" fill="{eye}"/><circle cx="{f(cx + 1.6 * s)}" cy="{f(cy - 1.2 * s)}" r="{f(0.9 * s)}" fill="{eye}"/>')
    return "".join(o)


def bats(kind="one", phase=0.0, variant=0, style="grime", flaps=3):
    eye = BAT[style][2]
    out = BAT[style][1]
    moon = MOON[style][variant % 6]
    flap = math.sin(TAU * phase * flaps)
    if kind == "one":
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 40" data-size="3,2">{bat(30, 22 + flap * -2, 1.0, flap, style, eye)}</svg>'
    if kind == "swarm":
        o = []
        r = random.Random(variant * 5 + 2)
        for k in range(9):
            a = TAU * (phase + k / 9)
            rx, ry = 40 + (k % 3) * 12, 20 + (k % 4) * 7
            x, y = 80 + math.cos(a) * rx, 50 + math.sin(a) * ry * (1 if k % 2 else -1)
            o.append(bat(x, y, 0.55 + (k % 3) * 0.12, math.sin(TAU * phase * flaps * 2 + k), style, eye))
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 100" data-size="8,5">{"".join(o)}</svg>'
    cloud = "#4a4a5a" if style == "grime" else "#ffffff"
    o = [f'<circle cx="60" cy="60" r="46" fill="{moon}" stroke="{out}" stroke-width="{3 if style == "acid" else 2}"/>']
    for cx, cy, rr in ((44, 46, 9), (74, 70, 12), (68, 38, 6), (46, 78, 6)):
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="{out}" opacity="0.16"/>')
    for k, (y, w) in enumerate(((44, 46), (74, 56))):
        for off in (0, -150):
            x = (phase * 150 * (1 if k == 0 else 1) + k * 60) % 150 + off - 20
            o.append(f'<ellipse cx="{f(x)}" cy="{y}" rx="{w * 0.5:g}" ry="{9 + k * 2}" fill="{cloud}" fill-opacity="0.85" stroke="{out}" stroke-width="2"/><ellipse cx="{f(x - w * 0.22)}" cy="{y - 6}" rx="{w * 0.28:g}" ry="8" fill="{cloud}" fill-opacity="0.85"/>')
    bx = (phase * 150 + 20) % 150 - 15
    o.append(bat(bx, 58 + math.sin(TAU * phase * 2) * 8, 0.9, flap, style, eye))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" data-size="6,6">{"".join(o)}</svg>'


def generate(seed):
    return ArtSvg(bats("one", 0.0, seed or 0), "🦇")
