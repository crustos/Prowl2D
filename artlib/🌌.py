"""🌌 Night skies: twinkling stars with shooting stars, a ringed planet with moons, a turning galaxy, a drifting nebula (phase 0..1 loops).

`sky(kind, phase, variant, style, w, h, density)`  an SVG text, viewBox 0 0 w h (default 320 x 180), data-size w/10 x h/10 cells (32 x 18). A bigger w x h gets more stars (about
  `density` times the stars per area of the default size): draw a whole night as 960 x 540 with density 0.2 and the stars stay small when it is laid over 200 cells.
  kind   "stars" (a field of twinkling stars and three shooting stars), "planet" (a ringed planet with two moons orbiting, a few stars), "galaxy" (a spiral galaxy turning once a loop),
         "nebula" (clouds of colour drifting, stars)
  variant 0..5: the colours (violet and pink, teal and lime, orange and red, blue and cyan, magenta and gold, green and white)
  style  "grime" (deep, dull) or "acid" (saturated candy colours)
As a symbol, 🌌 draws the stars, with `seed` as the variant.
"""
import math
import random

from kaomojilang.artlib import ArtSvg

TAU = 2 * math.pi
PAL = {"grime": [("#1a1633", "#6a4a9a", "#a85a8a"), ("#10221f", "#3a8a7a", "#8aa83a"), ("#26150f", "#a8602a", "#a83a2a"), ("#10182a", "#3a5aa8", "#3a9aa8"), ("#220f26", "#a83a9a", "#c8a83a"), ("#0f2216", "#3aa86a", "#d0d8c8")],
       "acid": [("#2a1f5a", "#b78aff", "#ff4f87"), ("#0f3a3a", "#3cffd8", "#9cff7a"), ("#4a1f1a", "#ff9a4a", "#ff2a4a"), ("#16285a", "#3c8cff", "#3cdcff"), ("#4a1a4a", "#ff3cdc", "#ffd84a"), ("#0f4a2a", "#7dff6a", "#ffffff")]}


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def _stars(r, n, phase, w, h, color="#ffffff", density=1.0):
    o = []
    for k in range(max(4, int(n * density * w * h / 57600))):
        x, y = r.uniform(0, w), r.uniform(0, h)
        tw = 0.5 + 0.5 * math.sin(TAU * (phase * (1 + k % 3) + r.random()))
        o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(0.8 + (k % 3) * 0.5 + tw * 0.9)}" fill="{color}" opacity="{f(0.45 + 0.55 * tw)}"/>')
    return "".join(o)


def sky(kind="stars", phase=0.0, variant=0, style="grime", w=320, h=180, density=1.0):
    bg, c1, c2 = PAL[style][variant % 6]
    r = random.Random(variant * 17 + 5)
    cx, cy = w / 2, h / 2
    o = [f'<rect width="{w}" height="{h}" fill="{bg}"/>']
    if kind == "stars":
        o.append(_stars(r, 56, phase, w, h, density=density))
        for k in range(3):
            u = (phase + k / 3) % 1.0
            x0, y0 = r.uniform(0, w * 0.6), r.uniform(0, h * 0.5)
            x, y = x0 + u * w * 0.5, y0 + u * h * 0.5
            o.append(f'<line x1="{f(x - 34)}" y1="{f(y - 17)}" x2="{f(x)}" y2="{f(y)}" stroke="#fff" stroke-width="2.4" stroke-linecap="round" opacity="{f(max(0.0, 1 - abs(u - 0.5) * 2.2))}"/>')
    elif kind == "planet":
        o.append(_stars(r, 28, phase, w, h, density=density))
        R = h * 0.28
        o.append(f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(R * 2.0)}" ry="{f(R * 0.5)}" fill="none" stroke="{c2}" stroke-width="10" opacity="0.8" transform="rotate(-18 {f(cx)} {f(cy)})"/>')
        o.append(f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(R)}" fill="{c1}"/>')
        for k in range(5):
            yb = cy - R + (k + 0.7) * R * 2 / 5.4
            half = math.sqrt(max(0.0, R * R - (yb - cy) ** 2))
            o.append(f'<line x1="{f(cx - half)}" y1="{f(yb)}" x2="{f(cx + half)}" y2="{f(yb)}" stroke="{c2 if k % 2 else bg}" stroke-width="{f(6 + k % 2 * 3)}" opacity="0.5"/>')
        o.append(f'<path d="M{f(cx - R * 2.0 * math.cos(0.31) + 0)} {f(cy + 0)} A{f(R * 2.0)} {f(R * 0.5)} -18 0 0 {f(cx + R * 2.0 * math.cos(0.31))} {f(cy)}" fill="none" stroke="{c2}" stroke-width="10" opacity="0"/>')
        for k, (rr, sz) in enumerate(((R * 2.6, 9), (R * 3.4, 6))):
            a = TAU * (phase * (1 if k == 0 else 1) + k * 0.4)
            o.append(f'<circle cx="{f(cx + math.cos(a) * rr)}" cy="{f(cy + math.sin(a) * rr * 0.28)}" r="{sz}" fill="{"#e8e0d0" if k == 0 else c2}" stroke="{bg}" stroke-width="2"/>')
    elif kind == "galaxy":
        o.append(_stars(r, 24, phase, w, h, density=density))
        o.append(f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(h * 0.55)}" ry="{f(h * 0.22)}" fill="{c1}" fill-opacity="0.18" transform="rotate(-20 {f(cx)} {f(cy)})"/><ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(h * 0.2)}" ry="{f(h * 0.1)}" fill="{c2}" fill-opacity="0.55" transform="rotate(-20 {f(cx)} {f(cy)})"/>')
        for arm in range(2):
            for j in range(26):
                t = j / 25
                a = TAU * phase + arm * math.pi + t * 3.6
                rad = 10 + t * h * 0.5
                x, y = math.cos(a) * rad, math.sin(a) * rad * 0.42
                ang = math.radians(-20)
                px, py = cx + x * math.cos(ang) - y * math.sin(ang), cy + x * math.sin(ang) + y * math.cos(ang)
                o.append(f'<circle cx="{f(px)}" cy="{f(py)}" r="{f(1.2 + (1 - t) * 3 + (j % 3) * 0.5)}" fill="{c2 if j % 2 else "#ffffff"}" opacity="{f(0.95 - t * 0.5)}"/>')
    else:
        for k in range(8):
            a = TAU * (phase + k / 8)
            x = cx + math.cos(a) * w * 0.22 + (k - 3.5) * w * 0.06
            y = cy + math.sin(a * 1 + k) * h * 0.2
            o.append(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(w * 0.2)}" ry="{f(h * 0.17)}" fill="{c1 if k % 2 else c2}" fill-opacity="0.28" transform="rotate({f(k * 24)} {f(x)} {f(y)})"/>')
        o.append(_stars(r, 40, phase, w, h, density=density))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" data-size="{f(w / 10)},{f(h / 10)}">{"".join(o)}</svg>'


def generate(seed):
    return ArtSvg(sky("stars", 0.0, seed or 0), "🌌")
