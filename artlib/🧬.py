"""🧬 The very small: a DNA helix, a living cell, a virus and a molecule (phase 0..1 loops: the helix turns one full twist per loop).

`helix(kind, phase, variant, style)`  an SVG text.
  kind   "dna" (a double helix turning, rungs of four colours; viewBox 0 0 60 120, data-size 3 x 6), "cell" (a cell with a nucleus, organelles drifting, the membrane pulsing; 0 0 80 80, 4 x 4),
         "virus" (a spiked ball with a rotating pattern; 0 0 80 80, 4 x 4), "molecule" (balls and sticks orbiting; 0 0 100 80, 5 x 4)
  variant 0..5: the main colour (green, pink, cyan, yellow, violet, orange)
  style  "grime" (dull colours, a near black outline) or "acid" (candy colours, a thick purple outline)
As a symbol, 🧬 draws the helix, with `seed` as the variant.
"""
import math

from kaomojilang.artlib import ArtSvg

TAU = 2 * math.pi
COL = {"grime": ["#7ab06a", "#c88aa8", "#6aa8c0", "#c8b84a", "#9a7ac0", "#c8884a"], "acid": ["#7dff6a", "#ff4f87", "#3cdcff", "#ffe45a", "#b78aff", "#ff9a4a"]}
ACC = {"grime": ["#c85a3a", "#d8c030", "#4ab8d8", "#e0e0d0"], "acid": ["#ff4f87", "#ffe45a", "#3cdcff", "#ffffff"]}
OUT = {"grime": "#14151a", "acid": "#2a1a3a"}


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def helix(kind="dna", phase=0.0, variant=0, style="grime"):
    out = OUT[style]
    c = COL[style][variant % 6]
    acc = ACC[style]
    o = []
    if kind == "dna":
        n = 13
        pts = []
        for i in range(n):
            y = 8 + i * 8.7
            a = TAU * (i / 6.5 - phase)
            pts.append((30 + math.sin(a) * 19, 30 + math.sin(a + math.pi) * 0 + 0, y, math.cos(a), 30 - math.sin(a) * 19))
        order = sorted(range(n), key=lambda i: pts[i][3])
        for i in order:
            x1, _, y, depth, x2 = pts[i]
            o.append(f'<line x1="{f(x1)}" y1="{f(y)}" x2="{f(x2)}" y2="{f(y)}" stroke="{out}" stroke-width="5"/><line x1="{f(x1)}" y1="{f(y)}" x2="{f(x2)}" y2="{f(y)}" stroke="{acc[i % 4]}" stroke-width="2.4"/>')
            for xx, d in ((x1, depth), (x2, -depth)):
                r = 4.4 + d * 1.2
                o.append(f'<circle cx="{f(xx)}" cy="{f(y)}" r="{f(r)}" fill="{c if d > 0 else acc[(i + 2) % 4]}" stroke="{out}" stroke-width="1.8"/>')
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 120" data-size="3,6">{"".join(o)}</svg>'
    if kind == "cell":
        p = 1 + math.sin(TAU * phase * 2) * 0.03
        o.append(f'<ellipse cx="40" cy="40" rx="{f(34 * p)}" ry="{f(31 * p)}" fill="{c}" fill-opacity="0.85" stroke="{out}" stroke-width="3"/>')
        o.append(f'<circle cx="{f(38 + math.sin(TAU * phase) * 2)}" cy="{f(40 + math.cos(TAU * phase) * 2)}" r="12" fill="{acc[2]}" stroke="{out}" stroke-width="2.4"/><circle cx="{f(38 + math.sin(TAU * phase) * 2)}" cy="{f(40 + math.cos(TAU * phase) * 2)}" r="4.4" fill="{out}"/>')
        for k in range(6):
            a = TAU * (phase + k / 6)
            r = 20 + (k % 2) * 4
            x, y = 40 + math.cos(a) * r * 0.9, 40 + math.sin(a) * r * 0.75
            o.append(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(3.6 + k % 3)}" ry="{f(2.4 + k % 2)}" fill="{acc[(k + 1) % 4]}" stroke="{out}" stroke-width="1.5" transform="rotate({f(a * 57.3)} {f(x)} {f(y)})"/>')
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 80" data-size="4,4">{"".join(o)}</svg>'
    if kind == "virus":
        spikes = 14
        for k in range(spikes):
            a = TAU * (k / spikes + phase / spikes)
            x0, y0 = 40 + math.cos(a) * 20, 40 + math.sin(a) * 20
            x1, y1 = 40 + math.cos(a) * 33, 40 + math.sin(a) * 33
            o.append(f'<line x1="{f(x0)}" y1="{f(y0)}" x2="{f(x1)}" y2="{f(y1)}" stroke="{out}" stroke-width="3.6" stroke-linecap="round"/><circle cx="{f(x1)}" cy="{f(y1)}" r="3.6" fill="{acc[k % 4]}" stroke="{out}" stroke-width="1.6"/>')
        o.append(f'<circle cx="40" cy="40" r="22" fill="{c}" stroke="{out}" stroke-width="3"/>')
        for k in range(6):
            a = TAU * (k / 6 + phase / 6)
            o.append(f'<circle cx="{f(40 + math.cos(a) * 10)}" cy="{f(40 + math.sin(a) * 10)}" r="3" fill="{acc[(k + 1) % 4]}" stroke="{out}" stroke-width="1.2"/>')
        o.append(f'<circle cx="40" cy="40" r="4" fill="{out}"/>')
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 80" data-size="4,4">{"".join(o)}</svg>'
    atoms = [(0, 0, 11, 0), (22, 4, 8, 1), (-20, 8, 8, 2), (0, -22, 7, 3), (6, 24, 7, 1)]
    a0 = TAU * phase
    P = []
    for dx, dy, r, ci in atoms:
        x = 50 + dx * math.cos(a0) - dy * 0.3 * math.sin(a0)
        z = dx * math.sin(a0)
        P.append((z, 40 + dy + math.sin(a0) * dx * 0.15, x, r, ci))
    for i in range(1, 5):
        _, y, x, _, _ = P[i]
        o.append(f'<line x1="{f(P[0][2])}" y1="{f(P[0][1])}" x2="{f(x)}" y2="{f(y)}" stroke="{out}" stroke-width="5"/><line x1="{f(P[0][2])}" y1="{f(P[0][1])}" x2="{f(x)}" y2="{f(y)}" stroke="#d8d8e0" stroke-width="2"/>')
    for z, y, x, r, ci in sorted(P):
        o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" fill="{c if ci == 0 else acc[ci]}" stroke="{out}" stroke-width="2.2"/><circle cx="{f(x - r * 0.3)}" cy="{f(y - r * 0.3)}" r="{f(r * 0.28)}" fill="#fff" opacity="0.7"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 80" data-size="5,4">{"".join(o)}</svg>'


def generate(seed):
    return ArtSvg(helix("dna", 0.0, seed or 0), "🧬")
