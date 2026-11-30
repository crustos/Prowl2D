"""🌳 Cemetery scenery: a dead tree, an iron fence, a gate and a lantern, with ground mist drifting (phase 0..1 loops).

`dead(kind, phase, variant, style)`  an SVG text.
  kind   "tree" (a twisted bare tree swaying, a crow on a branch; viewBox 0 0 120 150, data-size 6 x 7.5),
         "fence" (spiked iron fence, tiles sideways; viewBox 0 0 120 60, 6 x 3),
         "gate" (cemetery gate, the doors swinging; viewBox 0 0 120 110, 6 x 5.5),
         "lantern" (a post lantern with a flickering flame and glow; viewBox 0 0 50 110, 2.5 x 5.5)
  variant 0..5: the lean and the number of branches, the colour of the flame
  style  "grime" (rusty black iron, grey bark) or "acid" (purple iron, candy bark and flame, a thick purple outline)
As a symbol, 🌳 draws the dead tree, with `seed` as the variant.
"""
import math
import random

from kaomojilang.artlib import ArtSvg

TAU = 2 * math.pi
ST = {"grime": dict(out="#14151a", iron="#2a2a32", rust="#7a4a2a", bark="#4a3a30", mist="#c8d0d4", flame="#ffb030", crow="#14151a"),
      "acid": dict(out="#2a1a3a", iron="#8a5aff", rust="#ffb070", bark="#c78aff", mist="#ffffff", flame="#7dff6a", crow="#2a1a3a")}


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def _mist(S, phase, W, y, n=3, op=0.35):
    o = []
    for k in range(n):
        for off in (0, -W * 1.4):
            x = (phase * W * 1.4 + k * W * 0.5) % (W * 1.4) + off
            o.append(f'<ellipse cx="{f(x)}" cy="{f(y + (k % 2) * 4)}" rx="{f(W * 0.3)}" ry="{f(5 + k)}" fill="{S["mist"]}" fill-opacity="{op}"/>')
    return "".join(o)


def _branch(x0, y0, x1, y1, w, S, bend=4):
    mx, my = (x0 + x1) / 2 + bend, (y0 + y1) / 2
    d = f"M{f(x0)} {f(y0)} Q{f(mx)} {f(my)} {f(x1)} {f(y1)}"
    return f'<path d="{d}" fill="none" stroke="{S["out"]}" stroke-width="{f(w + 3)}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{S["bark"]}" stroke-width="{f(w)}" stroke-linecap="round"/>'


def dead(kind="tree", phase=0.0, variant=0, style="grime"):
    S = ST[style]
    out = S["out"]
    r = random.Random(variant * 13 + 7)
    o = []
    if kind == "tree":
        sw = math.sin(TAU * phase) * 1.6
        sh = ['<path d="M52 140 Q56 110 54 90 Q48 70 58 56 L70 56 Q70 74 66 90 Q70 112 76 140 Z" fill="%s" stroke="%s" stroke-width="2.6" stroke-linejoin="round"/>' % (S["bark"], out)]
        sh.append(_branch(62, 62, 62 + sw * 1.5, 20, 5, S, 3))
        n = 4 + variant % 3
        for k in range(n):
            side = -1 if k % 2 == 0 else 1
            y0 = 90 - k * 8
            x1 = 64 + side * (24 + k * 6) + sw * (1 + k * 0.3)
            y1 = 56 - k * 6
            sh.append(_branch(62, y0, x1, y1, 5 - k * 0.5, S, side * 5))
            sh.append(_branch(x1, y1, x1 + side * 12 + sw, y1 - 12, 2.4, S, side * 3))
            sh.append(_branch(x1, y1, x1 + side * 8 + sw, y1 + 6, 2, S, 0))
        sh.append(f'<ellipse cx="{f(84 + sw)}" cy="40" rx="7" ry="4.6" fill="{S["crow"]}" stroke="{out}" stroke-width="1.4"/><circle cx="{f(89 + sw)}" cy="37" r="3" fill="{S["crow"]}" stroke="{out}" stroke-width="1.2"/><path d="M92 37 l5 1 l-5 1.6 Z" fill="{S["rust"]}"/><circle cx="{f(90 + sw)}" cy="36" r="0.9" fill="#fff"/>')
        o.append(f'<g transform="rotate({f(sw * 0.5)} 64 140)">' + "".join(sh) + "</g>")
        o.append(f'<ellipse cx="62" cy="142" rx="36" ry="6" fill="{S["out"]}" opacity="0.5"/>' + _mist(S, phase, 120, 142))
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 150" data-size="6,7.5">{"".join(o)}</svg>'
    if kind == "fence":
        o.append(f'<rect x="0" y="22" width="120" height="4" fill="{S["iron"]}" stroke="{out}" stroke-width="1.6"/><rect x="0" y="42" width="120" height="4" fill="{S["iron"]}" stroke="{out}" stroke-width="1.6"/>')
        for i in range(10):
            x = 6 + i * 12
            tall = 4 if i % 3 == 0 else 0
            o.append(f'<path d="M{x - 2.4} 58 L{x - 2.4} {12 - tall} L{x} {4 - tall} L{x + 2.4} {12 - tall} L{x + 2.4} 58 Z" fill="{S["iron"]}" stroke="{out}" stroke-width="1.6" stroke-linejoin="round"/>')
            if variant % 2 == 0 and i % 4 == 1:
                o.append(f'<path d="M{x + 2.4} 30 l4 0 l0 10 l-4 0 Z" fill="{S["rust"]}" opacity="0.8"/>')
        o.append(_mist(S, phase, 120, 56, 3, 0.4))
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 60" data-size="6,3">{"".join(o)}</svg>'
    if kind == "gate":
        for px in (6, 106):
            o.append(f'<rect x="{px - 6}" y="20" width="14" height="86" fill="#8b9088" stroke="{out}" stroke-width="2.4"/><polygon points="{px - 8},20 {px + 10},20 {px + 1},6" fill="#8b9088" stroke="{out}" stroke-width="2.4" stroke-linejoin="round"/>')
        o.append(f'<path d="M14 26 Q60 -2 106 26" fill="none" stroke="{out}" stroke-width="7"/><path d="M14 26 Q60 -2 106 26" fill="none" stroke="{S["iron"]}" stroke-width="4"/>')
        for k in range(5):
            a = TAU * (k - 2) / 40
            o.append(f'<path d="M{f(60 + (k - 2) * 12)} {f(14 + abs(k - 2) * 3)} l0 -7 l2 -4 l2 4 Z" fill="{S["iron"]}" stroke="{out}" stroke-width="1.2"/>')
        sw = math.sin(TAU * phase) * 4
        for side in (-1, 1):
            hx = 60 + side * 44
            door = [f'<rect x="{hx - (side > 0) * 40 - (side < 0) * 0:.0f}" y="30" width="40" height="72" fill="none"/>']
            x0 = 60 if side < 0 else 60
            for i in range(6):
                px = 60 + side * (6 + i * 8 + (sw * (i + 1) / 6) * side)
                o.append(f'<path d="M{f(px - 1.6)} 104 L{f(px - 1.6)} 40 L{f(px)} 33 L{f(px + 1.6)} 40 L{f(px + 1.6)} 104 Z" fill="{S["iron"]}" stroke="{out}" stroke-width="1.3" stroke-linejoin="round"/>')
            o.append(f'<line x1="60" y1="54" x2="{f(60 + side * (46 + sw))}" y2="54" stroke="{out}" stroke-width="3"/><line x1="60" y1="86" x2="{f(60 + side * (46 + sw))}" y2="86" stroke="{out}" stroke-width="3"/>')
        o.append(_mist(S, phase, 120, 106, 3, 0.4))
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 110" data-size="6,5.5">{"".join(o)}</svg>'
    fl = math.sin(TAU * phase * 3)
    fl2 = math.sin(TAU * phase * 2 + 1)
    o.append(f'<rect x="22" y="40" width="6" height="64" fill="{S["iron"]}" stroke="{out}" stroke-width="2"/><rect x="14" y="100" width="22" height="8" fill="{S["iron"]}" stroke="{out}" stroke-width="2"/>')
    for k in range(4):
        o.append(f'<circle cx="25" cy="52" r="{f(24 + k * 6)}" fill="{S["flame"]}" opacity="{f(0.07 + 0.015 * fl)}"/>')
    o.append(f'<polygon points="12,40 38,40 34,18 16,18" fill="{S["flame"]}" fill-opacity="0.35" stroke="{out}" stroke-width="2.4" stroke-linejoin="round"/>')
    o.append(f'<path d="M25 38 Q{f(18 + fl2)} 30 {f(25 + fl)} {f(20 - fl2)} Q{f(32 + fl2)} 30 25 38 Z" fill="{S["flame"]}" stroke="{out}" stroke-width="1.4" stroke-linejoin="round"/>')
    o.append(f'<polygon points="10,18 40,18 25,6" fill="{S["iron"]}" stroke="{out}" stroke-width="2.4" stroke-linejoin="round"/><circle cx="25" cy="4" r="2.4" fill="{S["iron"]}" stroke="{out}" stroke-width="1.4"/>')
    o.append(_mist(S, phase, 50, 104, 2, 0.4))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 50 110" data-size="2.5,5.5">{"".join(o)}</svg>'


def generate(seed):
    return ArtSvg(dead("tree", 0.0, seed or 0), "🌳")
