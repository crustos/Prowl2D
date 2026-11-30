"""🏭 A skyline of factories, chimneys and tanks with smoke rising, windows flickering and red lights blinking: a seamless wide backdrop (phase 0..1 loops; 12 frames).

`skyline(phase, variant, style)`  an SVG text, viewBox 0 0 600 140, data-size 60 x 14 cells. The left edge meets the right edge (the outline is mirrored about the middle),
so the picture repeats sideways. style "grime" (soot-black silhouettes, sodium-orange windows, dirty smoke) or "acid" (violet and teal silhouettes, pink smoke).
As a symbol, 🏭 draws a skyline, with `seed` as the variant.
"""
import math
import random

from kaomojilang.artlib import ArtSvg

TAU = 2 * math.pi
ST = {"grime": dict(back="#1a1f24", front="#10151a", win="#ffb040", smoke="#4a5052", red="#ff3030", out="#0a0d10"),
      "acid": dict(back="#5a3a9a", front="#2a1a5a", win="#ffe45a", smoke="#ff8fc7", red="#ff4f87", out="#1a0f3a")}


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def skyline(phase=0.0, variant=0, style="grime"):
    S = ST[style]
    R = random.Random(variant * 101 + 9)
    half = []
    x = 0
    while x < 300:
        w = R.uniform(18, 46)
        half.append((x, min(w, 300 - x), R.uniform(30, 92), R.random()))
        x += w
    blocks = half + [(600 - b[0] - b[1], b[1], b[2], b[3]) for b in half]                 # mirrored: the edges meet
    o = []
    stacks = []
    for layer, col, dh in ((0, S["back"], 18), (1, S["front"], 0)):
        for bx, bw, bh, r in blocks:
            h = bh - dh * (1 - layer) * 0.3 if layer == 0 else bh * 0.82
            y = 140 - h
            if layer == 0:
                o.append(f'<rect x="{f(bx)}" y="{f(y - 14)}" width="{f(bw)}" height="{f(h + 14)}" fill="{col}"/>')
            else:
                o.append(f'<rect x="{f(bx)}" y="{f(y)}" width="{f(bw)}" height="{f(h)}" fill="{col}"/>')
                if r < 0.45:                                                              # a smokestack
                    sx = bx + bw * 0.5
                    o.append(f'<rect x="{f(sx - 4)}" y="{f(y - 34)}" width="8" height="36" fill="{col}"/><rect x="{f(sx - 5)}" y="{f(y - 36)}" width="10" height="4" fill="{col}"/>')
                    stacks.append((sx, y - 36, r))
                elif r < 0.7:                                                             # a tank
                    o.append(f'<ellipse cx="{f(bx + bw * 0.5)}" cy="{f(y)}" rx="{f(bw * 0.4)}" ry="9" fill="{col}"/>')
                elif r < 0.85:
                    o.append(f'<path d="M{f(bx + bw * 0.2)} {f(y)} l{f(bw * 0.3)} -16 l{f(bw * 0.3)} 16 Z" fill="{col}"/>')
                for k in range(int(bw // 9)):                                             # windows that flicker
                    for j in range(int(h // 14)):
                        z = random.Random(int(bx) * 31 + k * 7 + j).random()
                        if z < 0.32:
                            lit = (z * 13 + phase * (1 + (k + j) % 3)) % 1.0
                            if lit < 0.8:
                                o.append(f'<rect x="{f(bx + 4 + k * 9)}" y="{f(y + 6 + j * 14)}" width="4" height="6" fill="{S["win"]}" opacity="0.9"/>')
    for sx, sy, r in stacks:
        for j in range(4):                                                                # smoke rising (the same loop everywhere)
            u = (phase + j / 4 + r) % 1.0
            o.append(f'<circle cx="{f(sx + math.sin(u * 5 + j) * 5 + u * 18)}" cy="{f(sy - 4 - 52 * u)}" r="{f(4 + 12 * u)}" fill="{S["smoke"]}" opacity="{f(0.55 * (1 - u))}"/>')
        o.append(f'<circle cx="{f(sx)}" cy="{f(sy - 3)}" r="2.4" fill="{S["red"]}" opacity="{1 if int(phase * 4 + r * 8) % 2 == 0 else 0.15}"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 140" data-size="60,14">{"".join(o)}</svg>'


def generate(seed):
    return ArtSvg(skyline(0.0, seed or 0), "🏭")
