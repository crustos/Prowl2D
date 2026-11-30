"""⚙ Machinery for factories, sewers and rooms that never stop: it all turns, slides and drips (phase 0..1 loops; 12 to 16 frames; every motion is a whole number of turns).

`machine(kind, phase, variant, style)`  an SVG text, viewBox 0 0 120 120, data-size 6 x 6 cells.
  kind   "gears" (three meshing gears, each turning the other way), "piston" (a flywheel driving two pistons, steam puffing), "conveyor" (a belt carrying crates, rollers turning),
         "fan" (a big exhaust fan behind a grill, blades ghosting)
  style  "grime" (rust and soot, drips, a lamp) or "acid" (candy-coloured plastic, thick purple outline)
As a symbol, ⚙ draws gears, with `seed` as the variant.
"""
import math
import random

from kaomojilang.artlib import ArtSvg

TAU = 2 * math.pi
ST = {"grime": dict(out="#14151a", a=["#8a5a38", "#6e6a5c", "#7a4a34"], steel="#9096a0", dark="#3a3d45", dirt="#4a3018", steam="#c9d0cc", crate="#9a7a4a"),
      "acid": dict(out="#2a1a3a", a=["#ff8fc7", "#ffd84a", "#6ec6ff"], steel="#e8e0ff", dark="#8a4fff", dirt="#8a4fff", steam="#ffffff", crate="#ff9a4a")}


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def gear(cx, cy, r, teeth, rot, fill, S, spokes=4):
    pts = []
    for i in range(teeth * 4):
        a = rot / 180 * math.pi + TAU * i / (teeth * 4)
        rr = r + (0 if (i % 4) in (1, 2) else -r * 0.2) + (r * 0.0)
        rr = r if (i % 4) in (0, 1) else r * 0.8
        pts.append(f"{f(cx + math.cos(a) * rr)},{f(cy + math.sin(a) * rr)}")
    o = [f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="{S["out"]}" stroke-width="2.4" stroke-linejoin="round"/>',
         f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r * 0.5)}" fill="none" stroke="{S["out"]}" stroke-width="1.6" opacity="0.6"/>']
    for k in range(spokes):
        a = math.radians(rot + 360 / spokes * k)
        o.append(f'<line x1="{f(cx)}" y1="{f(cy)}" x2="{f(cx + math.cos(a) * r * 0.5)}" y2="{f(cy + math.sin(a) * r * 0.5)}" stroke="{S["out"]}" stroke-width="3" stroke-linecap="round"/>')
    o.append(f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r * 0.16)}" fill="{S["steel"]}" stroke="{S["out"]}" stroke-width="1.8"/>')
    return "".join(o)


def machine(kind="gears", phase=0.0, variant=0, style="grime"):
    S = ST[style]
    R = random.Random(variant * 11 + 3)
    col = S["a"]
    o = []
    if kind == "gears":
        a = phase * 360
        o.append(gear(38, 44, 30, 10, a, col[0], S))
        o.append(gear(86, 56, 24, 8, -a * 10 / 8 + 360 / 32, col[1], S))               # meshing: the teeth interleave
        o.append(gear(66, 94, 18, 6, a * 10 / 6 + 360 / 24, col[2], S, 3))
    elif kind == "piston":
        fx, fy, fr = 60, 88, 22
        o.append(f'<rect x="8" y="108" width="104" height="8" fill="{S["dark"]}" stroke="{S["out"]}" stroke-width="2"/>')
        for k, px in enumerate((26, 94)):
            ph = TAU * (phase + k * 0.5)
            top = 30 + 14 * (0.5 + 0.5 * math.sin(ph))
            o.append(f'<rect x="{px - 11}" y="14" width="22" height="40" rx="3" fill="{col[1]}" stroke="{S["out"]}" stroke-width="2.4"/><rect x="{px - 8}" y="{f(top)}" width="16" height="12" rx="2" fill="{S["steel"]}" stroke="{S["out"]}" stroke-width="2"/>')
            cpx, cpy = fx + math.cos(ph) * fr * 0.7, fy + math.sin(ph) * fr * 0.7
            o.append(f'<line x1="{px}" y1="{f(top + 10)}" x2="{f(cpx)}" y2="{f(cpy)}" stroke="{S["out"]}" stroke-width="5" stroke-linecap="round"/><line x1="{px}" y1="{f(top + 10)}" x2="{f(cpx)}" y2="{f(cpy)}" stroke="{S["steel"]}" stroke-width="2.6" stroke-linecap="round"/>')
        o.append(f'<circle cx="{fx}" cy="{fy}" r="{fr}" fill="{col[0]}" stroke="{S["out"]}" stroke-width="2.6"/>')
        for k in range(6):
            a = math.radians(phase * 360 + k * 60)
            o.append(f'<circle cx="{f(fx + math.cos(a) * fr * 0.7)}" cy="{f(fy + math.sin(a) * fr * 0.7)}" r="3" fill="{S["dark"]}" stroke="{S["out"]}" stroke-width="1.2"/>')
        o.append(f'<circle cx="{fx}" cy="{fy}" r="5" fill="{S["steel"]}" stroke="{S["out"]}" stroke-width="2"/>')
        for k, px in enumerate((26, 94)):                                              # steam puffs
            for j in range(3):
                u = (phase * 2 + j / 3 + k * 0.25) % 1.0
                o.append(f'<circle cx="{f(px + 6 * math.sin(u * 5 + j))}" cy="{f(12 - 26 * u)}" r="{f(3 + 7 * u)}" fill="{S["steam"]}" opacity="{f(0.7 * (1 - u))}"/>')
    elif kind == "conveyor":
        o.append(f'<rect x="6" y="70" width="108" height="26" rx="13" fill="{S["dark"]}" stroke="{S["out"]}" stroke-width="2.6"/>')
        for i in range(14):                                                            # the belt's cleats slide
            x = 14 + ((i * 8 + phase * 16) % 112) - 4
            if 14 < x < 106:
                o.append(f'<line x1="{f(x)}" y1="70" x2="{f(x)}" y2="64" stroke="{S["out"]}" stroke-width="2.2"/>')
        for rx in (19, 101):
            o.append(f'<circle cx="{rx}" cy="83" r="10" fill="{col[0]}" stroke="{S["out"]}" stroke-width="2.4"/>')
            for k in range(3):
                a = math.radians(phase * 360 * 2 + k * 120)
                o.append(f'<line x1="{rx}" y1="83" x2="{f(rx + math.cos(a) * 8)}" y2="{f(83 + math.sin(a) * 8)}" stroke="{S["out"]}" stroke-width="2"/>')
        for k in range(3):                                                             # crates riding
            x = (phase + k / 3) % 1.0 * 130 - 16
            w = 18 + (k + variant) % 3 * 3
            if x > -10:
                o.append(f'<rect x="{f(x)}" y="{f(66 - w * 0.9)}" width="{w}" height="{f(w * 0.9)}" fill="{S["crate"]}" stroke="{S["out"]}" stroke-width="2.2"/><line x1="{f(x)}" y1="{f(66 - w * 0.9)}" x2="{f(x + w)}" y2="66" stroke="{S["out"]}" stroke-width="1.4" opacity="0.6"/>')
        o.append(f'<rect x="30" y="98" width="6" height="18" fill="{S["out"]}"/><rect x="84" y="98" width="6" height="18" fill="{S["out"]}"/>')
    else:                                                                              # fan
        o.append(f'<circle cx="60" cy="60" r="52" fill="{col[1]}" stroke="{S["out"]}" stroke-width="3"/><circle cx="60" cy="60" r="44" fill="{S["dark"]}" stroke="{S["out"]}" stroke-width="2.4"/>')
        for k in range(4):
            for g, op in ((0, 1.0), (-14, 0.25), (-28, 0.12)):                         # the blades and their ghosts
                a = phase * 360 * 2 + 90 * k + g
                o.append(f'<path d="M60 60 L{f(60 + math.cos(math.radians(a - 18)) * 40)} {f(60 + math.sin(math.radians(a - 18)) * 40)} A40 40 0 0 1 {f(60 + math.cos(math.radians(a + 18)) * 40)} {f(60 + math.sin(math.radians(a + 18)) * 40)} Z" fill="{col[0]}" stroke="{S["out"]}" stroke-width="{2 if g == 0 else 0}" opacity="{op}" stroke-linejoin="round"/>')
        o.append(f'<circle cx="60" cy="60" r="8" fill="{S["steel"]}" stroke="{S["out"]}" stroke-width="2.4"/>')
        for k in range(1, 5):                                                          # the grill
            o.append(f'<circle cx="60" cy="60" r="{k * 10}" fill="none" stroke="{S["out"]}" stroke-width="1.6" opacity="0.7"/>')
        for k in range(6):
            a = math.radians(k * 30)
            o.append(f'<line x1="{f(60 + math.cos(a) * 46)}" y1="{f(60 + math.sin(a) * 46)}" x2="{f(60 - math.cos(a) * 46)}" y2="{f(60 - math.sin(a) * 46)}" stroke="{S["out"]}" stroke-width="1.6" opacity="0.7"/>')
    if style == "grime":
        for k in range(4):
            x0 = R.uniform(10, 110)
            o.append(f'<path d="M{f(x0)} {f(R.uniform(100, 112))} l0 {f(R.uniform(4, 9))}" stroke="{S["dirt"]}" stroke-width="2.4" stroke-linecap="round"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" data-size="6,6">{"".join(o)}</svg>'


def generate(seed):
    return ArtSvg(machine("gears", 0.0, seed or 0), "⚙")
