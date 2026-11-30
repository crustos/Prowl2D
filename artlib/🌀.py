"""🌀 Hypnotic backgrounds: full-screen loops for rooms, close-ups and behind the dancing (phase 0..1 loops seamlessly; 12 frames).

`hypno(kind, phase, variant, w, h)`  an SVG text, viewBox 0 0 w h (default 320 x 180), data-size w/10 x h/10 cells (32 x 18).
  kind   "tunnel" (rings rushing at you), "spiral" (twelve arms turning and twisting), "sunburst" (rays turning, bubbles drifting up), "glitch" (bands of datamoshed colour
         that jump every step), "grid" (a perspective floor of lines rushing under a striped sun), "checker" (a warped checkerboard sliding)
  variant 0..5 picks the pair of colours (hot pink and yellow, cyan and orange, lime and magenta, violet and mint, red and white, teal and gold)
As a symbol, 🌀 draws a tunnel, with `seed` as the variant.
"""
import math
import random

from kaomojilang.artlib import ArtSvg

TAU = 2 * math.pi
PAL = [("#ff3cac", "#ffe45a"), ("#3cdcff", "#ff9a4a"), ("#9cff7a", "#ff3cac"), ("#8a5aff", "#7ee8b5"), ("#ff2040", "#ffffff"), ("#1fb8a8", "#ffd030")]


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def hypno(kind="tunnel", phase=0.0, variant=0, w=320, h=180):
    a, b = PAL[variant % 6]
    cx, cy = w / 2, h / 2
    R = math.hypot(cx, cy) * 1.05
    o = [f'<rect width="{w}" height="{h}" fill="{b}"/>']
    if kind == "tunnel":
        n = 14
        for i in range(n, -1, -1):                                                    # each ring grows with the phase; the colours alternate
            u = ((i + phase) / n)
            r = R * u ** 2.2
            o.append(f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(r)}" ry="{f(r * h / w * 1.0)}" fill="{a if (i % 2 == 0) else b}"/>')
        o.append(f'<circle cx="{f(cx)}" cy="{f(cy)}" r="3" fill="#15101c"/>')
    elif kind == "spiral":
        arms = 12
        for k in range(0, arms, 2):
            pts = []
            for side in (0, 1):
                seq = range(0, 21) if side == 0 else range(20, -1, -1)
                for j in seq:
                    r = R * j / 20
                    ang = TAU * (k + side) / arms + phase * TAU / arms * 2 + j / 20 * 1.6
                    pts.append(f"{f(cx + math.cos(ang) * r)},{f(cy + math.sin(ang) * r * 0.8)}")
            o.append(f'<polygon points="{" ".join(pts)}" fill="{a}"/>')
        o.append(f'<circle cx="{f(cx)}" cy="{f(cy)}" r="10" fill="#15101c"/>')
    elif kind == "sunburst":
        n = 20
        for k in range(n):
            t0 = TAU * k / n + phase * TAU / n * 2
            t1 = t0 + TAU / n / 2
            o.append(f'<polygon points="{f(cx)},{f(cy)} {f(cx + math.cos(t0) * R)},{f(cy + math.sin(t0) * R)} {f(cx + math.cos(t1) * R)},{f(cy + math.sin(t1) * R)}" fill="{a}"/>')
        rr = random.Random(variant * 3 + 1)
        for k in range(8):
            u = (phase + rr.random()) % 1.0
            o.append(f'<circle cx="{f(rr.uniform(0, w))}" cy="{f(h * (1.05 - 1.1 * u))}" r="{f(rr.uniform(3, 9))}" fill="#ffffff" opacity="0.7"/>')
    elif kind == "glitch":
        rr = random.Random(int(phase * 12) * 7919 + variant)
        o[0] = f'<rect width="{w}" height="{h}" fill="#1c1f26"/>'
        y = 0
        while y < h:
            bh = rr.uniform(3, 14)
            x = 0
            while x < w:
                bw = rr.uniform(8, w * 0.5)
                col = rr.choice([a, b, "#ffffff", "#15101c", "#3cdcff", a])
                if rr.random() < 0.65:
                    o.append(f'<rect x="{f(x)}" y="{f(y)}" width="{f(bw)}" height="{f(bh)}" fill="{col}" opacity="{f(rr.uniform(0.5, 1))}"/>')
                x += bw
            y += bh
    elif kind == "grid":
        o[0] = f'<rect width="{w}" height="{h}" fill="#1a0f3a"/>'
        hz = h * 0.52
        o.append(f'<circle cx="{f(cx)}" cy="{f(hz - h * 0.06)}" r="{f(h * 0.26)}" fill="{a}"/>')
        for k in range(5):
            o.append(f'<rect x="{f(cx - h * 0.26)}" y="{f(hz - h * 0.2 + k * h * 0.045)}" width="{f(h * 0.52)}" height="{f(h * 0.012 * (k + 1))}" fill="#1a0f3a"/>')
        o.append(f'<rect x="0" y="{f(hz)}" width="{w}" height="{f(h - hz)}" fill="#1a0f3a"/>')
        for i in range(-12, 13):
            o.append(f'<line x1="{f(cx + i * 4)}" y1="{f(hz)}" x2="{f(cx + i * w * 0.2)}" y2="{h}" stroke="{b}" stroke-width="1.6"/>')
        for k in range(8):
            u = ((k + phase) / 8) ** 2.4
            yy = hz + (h - hz) * u
            o.append(f'<line x1="0" y1="{f(yy)}" x2="{w}" y2="{f(yy)}" stroke="{b}" stroke-width="{f(0.8 + 1.6 * u)}"/>')
    else:                                                                              # checker
        n = 10
        for j in range(-1, n + 1):
            for i in range(-1, n + 2):
                warp = math.sin((j + phase * 2) * 0.9) * 10
                xx = (i + phase * 2 % 2 * 0.5) * (w / n) + warp
                if (i + j) % 2 == 0:
                    o.append(f'<rect x="{f(xx)}" y="{f(j * h / n)}" width="{f(w / n + 0.4)}" height="{f(h / n + 0.4)}" fill="{a}"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" data-size="{f(w / 10)},{f(h / 10)}">{"".join(o)}</svg>'


def generate(seed):
    return ArtSvg(hypno("tunnel", 0.0, seed or 0), "🌀")
