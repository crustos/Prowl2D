"""⚛ Reactors and the physics of it: an atom, a containment core, a tesla coil and a portal (phase 0..1 loops; the electrons make whole orbits).

`reactor(kind, phase, variant, style)`  an SVG text.
  kind   "atom" (a nucleus and three orbits of electrons; viewBox 0 0 100 100, data-size 5 x 5), "core" (a glass containment cylinder with a pulsing core and rings of light; 0 0 80 120, 4 x 6),
         "tesla" (a tesla coil with arcs that jump every frame; 0 0 100 120, 5 x 6), "portal" (rings of light turning into a hole; 0 0 100 100, 5 x 5)
  variant 0..5: the colour of the glow (green, cyan, pink, yellow, violet, orange)
  style  "grime" (dull metal, a near black outline) or "acid" (candy colours, a thick purple outline)
As a symbol, ⚛ draws an atom, with `seed` as the variant.
"""
import math
import random

from kaomojilang.artlib import ArtSvg

TAU = 2 * math.pi
GLOW = {"grime": ["#6aff7a", "#4ae0ff", "#ff5aa0", "#ffd84a", "#a07aff", "#ff9a3a"], "acid": ["#7dff6a", "#3cdcff", "#ff4f87", "#ffe45a", "#b78aff", "#ff9a4a"]}
ST = {"grime": dict(out="#14151a", metal="#6a7078", dark="#3a3f46", bg="#1a1d24"), "acid": dict(out="#2a1a3a", metal="#d9c7ff", dark="#b39ae8", bg="#3a2a5a")}


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def reactor(kind="atom", phase=0.0, variant=0, style="grime"):
    S = ST[style]
    out = S["out"]
    g = GLOW[style][variant % 6]
    o = []
    if kind == "atom":
        for k in range(3):
            ang = k * 60
            o.append(f'<ellipse cx="50" cy="50" rx="42" ry="15" fill="none" stroke="{out}" stroke-width="2.4" transform="rotate({ang} 50 50)"/>')
        for k in range(3):
            a = TAU * (phase + k / 3)
            ex, ey = math.cos(a) * 42, math.sin(a) * 15
            ang = math.radians(k * 60)
            x, y = 50 + ex * math.cos(ang) - ey * math.sin(ang), 50 + ex * math.sin(ang) + ey * math.cos(ang)
            o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="5.4" fill="{g}" stroke="{out}" stroke-width="2"/><circle cx="{f(x - 1.4)}" cy="{f(y - 1.4)}" r="1.4" fill="#fff" opacity="0.8"/>')
        pul = 1 + math.sin(TAU * phase * 2) * 0.08
        for i, c in enumerate((g, "#ffffff", g, "#ffffff")):
            ox, oy = (math.cos(i * 1.6) * 4, math.sin(i * 1.6) * 4)
            o.append(f'<circle cx="{f(50 + ox)}" cy="{f(50 + oy)}" r="{f(7 * pul)}" fill="{c if i % 2 == 0 else out}" stroke="{out}" stroke-width="1.8"/>' if i < 3 else '')
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" data-size="5,5">{"".join(o)}</svg>'
    if kind == "core":
        pul = 0.5 + 0.5 * math.sin(TAU * phase * 2)
        o.append(f'<rect x="8" y="104" width="64" height="12" fill="{S["dark"]}" stroke="{out}" stroke-width="2.6"/><rect x="8" y="4" width="64" height="10" fill="{S["dark"]}" stroke="{out}" stroke-width="2.6"/>')
        o.append(f'<rect x="16" y="14" width="48" height="90" fill="{S["bg"]}" stroke="{out}" stroke-width="3"/>')
        for k in range(4):
            o.append(f'<circle cx="40" cy="60" r="{f(10 + k * 6 + pul * 3)}" fill="{g}" fill-opacity="{f(0.12 + 0.06 * pul)}"/>')
        o.append(f'<ellipse cx="40" cy="60" rx="{f(10 + 3 * pul)}" ry="{f(14 + 4 * pul)}" fill="{g}" stroke="{out}" stroke-width="2"/><ellipse cx="38" cy="54" rx="3" ry="5" fill="#fff" opacity="0.7"/>')
        for k in range(4):
            u = (phase + k / 4) % 1.0
            y = 100 - u * 84
            o.append(f'<ellipse cx="40" cy="{f(y)}" rx="22" ry="4" fill="none" stroke="{g}" stroke-width="2.4" opacity="{f(1 - abs(u - 0.5))}"/>')
        o.append(f'<path d="M22 20 L22 96" stroke="#fff" stroke-width="2.4" opacity="0.4" stroke-linecap="round"/>')
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 120" data-size="4,6">{"".join(o)}</svg>'
    if kind == "tesla":
        o.append(f'<rect x="20" y="108" width="60" height="10" fill="{S["dark"]}" stroke="{out}" stroke-width="2.4"/><path d="M36 108 L40 56 L60 56 L64 108 Z" fill="{S["metal"]}" stroke="{out}" stroke-width="2.6" stroke-linejoin="round"/>')
        for k in range(5):
            o.append(f'<line x1="{f(39 + k * 0.6)}" y1="{f(62 + k * 9)}" x2="{f(61 - k * 0.6)}" y2="{f(62 + k * 9)}" stroke="{out}" stroke-width="2"/>')
        o.append(f'<circle cx="50" cy="38" r="20" fill="{S["metal"]}" stroke="{out}" stroke-width="2.8"/><circle cx="44" cy="32" r="5" fill="#fff" opacity="0.5"/>')
        r = random.Random(int(phase * 12) * 31 + variant)
        for k in range(5):
            a = r.uniform(-3.0, -0.14) if k else -1.57
            x, y = 50, 38 - 20 * (0.2 if k == 0 else 0.9)
            x, y = 50 + math.cos(a) * 20, 38 + math.sin(a) * 20
            pts = [(x, y)]
            L = r.uniform(22, 42)
            for j in range(1, 7):
                pts.append((x + math.cos(a) * L * j / 6 + r.uniform(-6, 6), y + math.sin(a) * L * j / 6 + r.uniform(-6, 6)))
            pts = [(min(98, max(2, px)), max(2, py)) for px, py in pts]
            d = " ".join(f"{f(px)},{f(py)}" for px, py in pts)
            o.append(f'<polyline points="{d}" fill="none" stroke="{g}" stroke-width="4.2" stroke-linejoin="round" opacity="0.5"/><polyline points="{d}" fill="none" stroke="#ffffff" stroke-width="1.6" stroke-linejoin="round"/>')
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 120" data-size="5,6">{"".join(o)}</svg>'
    o.append(f'<circle cx="50" cy="50" r="46" fill="{S["bg"]}" stroke="{out}" stroke-width="4"/>')
    for k in range(8, 0, -1):
        u = (k + phase) / 8
        rr = 44 * u ** 1.4
        o.append(f'<circle cx="50" cy="50" r="{f(rr)}" fill="{g if k % 2 else S["bg"]}" fill-opacity="{f(0.85 * (1 - u) + 0.15)}" stroke="{out}" stroke-width="1.6"/>')
    for k in range(6):
        a = TAU * (phase + k / 6)
        o.append(f'<circle cx="{f(50 + math.cos(a) * 30)}" cy="{f(50 + math.sin(a) * 30)}" r="2.4" fill="#fff"/>')
    o.append(f'<circle cx="50" cy="50" r="5" fill="{out}"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" data-size="5,5">{"".join(o)}</svg>'


def generate(seed):
    return ArtSvg(reactor("atom", 0.0, seed or 0), "⚛")
