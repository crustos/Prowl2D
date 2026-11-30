"""🤖 Lab robots: a robot arm, a hovering drone, a walker and a big head that watches (phase 0..1 loops).

`robot(kind, phase, variant, style)`  an SVG text.
  kind   "arm" (a two segment arm swinging with a claw that opens; viewBox 0 0 100 110, data-size 5 x 5.5), "drone" (a drone with spinning rotors, hovering; 0 0 80 60, 4 x 3),
         "walker" (a small bipedal robot, stomping; 0 0 60 90, 3 x 4.5), "head" (a big robot head, its eyes scanning side to side; 0 0 80 80, 4 x 4)
  variant 0..5: the colour of the eyes and lights (red, amber, green, cyan, pink, violet)
  style  "grime" (scuffed, rusty metal, a near black outline) or "acid" (candy colours, a thick purple outline)
As a symbol, 🤖 draws the head, with `seed` as the variant.
"""
import math

from kaomojilang.artlib import ArtSvg

TAU = 2 * math.pi
LIT = {"grime": ["#ff3a2a", "#ffb030", "#6aff7a", "#4ae0ff", "#ff5aa0", "#a07aff"], "acid": ["#ff2a6a", "#ffe45a", "#7dff6a", "#3cdcff", "#ff4f87", "#b78aff"]}
ST = {"grime": dict(out="#14151a", metal="#8a929a", dark="#4a5058", rust="#a0603a"), "acid": dict(out="#2a1a3a", metal="#d9c7ff", dark="#b39ae8", rust="#ffb070")}


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def _seg(p0, p1, w, S):
    return f'<line x1="{f(p0[0])}" y1="{f(p0[1])}" x2="{f(p1[0])}" y2="{f(p1[1])}" stroke="{S["out"]}" stroke-width="{f(w + 4)}" stroke-linecap="round"/><line x1="{f(p0[0])}" y1="{f(p0[1])}" x2="{f(p1[0])}" y2="{f(p1[1])}" stroke="{S["metal"]}" stroke-width="{f(w)}" stroke-linecap="round"/>'


def robot(kind="head", phase=0.0, variant=0, style="grime"):
    S = ST[style]
    out = S["out"]
    g = LIT[style][variant % 6]
    o = []
    if kind == "arm":
        o.append(f'<path d="M20 106 L26 92 L66 92 L72 106 Z" fill="{S["dark"]}" stroke="{out}" stroke-width="2.6" stroke-linejoin="round"/>')
        a1 = -1.9 + math.sin(TAU * phase) * 0.45
        a2 = -0.5 + math.sin(TAU * phase + 1.3) * 0.8
        p0 = (46, 90)
        p1 = (p0[0] + math.cos(a1) * 38, p0[1] + math.sin(a1) * 38)
        p2 = (p1[0] + math.cos(a1 + a2) * 32, p1[1] + math.sin(a1 + a2) * 32)
        o.append(_seg(p0, p1, 9, S) + _seg(p1, p2, 7, S))
        for p, r in ((p0, 7), (p1, 6)):
            o.append(f'<circle cx="{f(p[0])}" cy="{f(p[1])}" r="{r}" fill="{S["dark"]}" stroke="{out}" stroke-width="2.4"/><circle cx="{f(p[0])}" cy="{f(p[1])}" r="2" fill="{g}"/>')
        op = 0.5 + 0.5 * math.sin(TAU * phase * 2)
        ang = a1 + a2
        for side in (-1, 1):
            tip = (p2[0] + math.cos(ang + side * (0.25 + 0.5 * op)) * 14, p2[1] + math.sin(ang + side * (0.25 + 0.5 * op)) * 14)
            o.append(_seg(p2, tip, 3.4, S))
        o.append(f'<circle cx="{f(p2[0])}" cy="{f(p2[1])}" r="4.4" fill="{S["dark"]}" stroke="{out}" stroke-width="2"/>')
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 110" data-size="5,5.5">{"".join(o)}</svg>'
    if kind == "drone":
        hy = 28 + math.sin(TAU * phase) * 3
        for side in (-1, 1):
            cx = 40 + side * 26
            o.append(f'<line x1="40" y1="{f(hy)}" x2="{cx}" y2="{f(hy - 10)}" stroke="{out}" stroke-width="5"/><line x1="40" y1="{f(hy)}" x2="{cx}" y2="{f(hy - 10)}" stroke="{S["metal"]}" stroke-width="2.4"/>')
            sp = math.cos(TAU * phase * 6) * 0.9
            o.append(f'<ellipse cx="{cx}" cy="{f(hy - 12)}" rx="{f(max(2, 14 * abs(sp)))}" ry="2.6" fill="{S["dark"]}" fill-opacity="0.8" stroke="{out}" stroke-width="1.6"/><circle cx="{cx}" cy="{f(hy - 12)}" r="2.2" fill="{out}"/>')
        o.append(f'<ellipse cx="40" cy="{f(hy + 4)}" rx="16" ry="12" fill="{S["metal"]}" stroke="{out}" stroke-width="2.6"/><circle cx="40" cy="{f(hy + 5)}" r="6.6" fill="#15101c" stroke="{out}" stroke-width="2"/><circle cx="{f(40 + math.sin(TAU * phase * 2) * 2.4)}" cy="{f(hy + 5)}" r="3" fill="{g}"/>')
        o.append(f'<path d="M30 {f(hy + 14)} l-3 6 M50 {f(hy + 14)} l3 6" stroke="{out}" stroke-width="2.4" stroke-linecap="round"/>')
        o.append(f'<ellipse cx="40" cy="{f(54 + math.sin(TAU * phase) * 1)}" rx="12" ry="2.4" fill="{out}" opacity="0.25"/>')
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 60" data-size="4,3">{"".join(o)}</svg>'
    if kind == "walker":
        s = math.sin(TAU * phase * 2)
        for side, p2 in ((-1, 0), (1, math.pi)):
            lift = max(0.0, math.sin(TAU * phase * 2 + p2)) * 6
            foot = (30 + side * 11, 84 - lift)
            knee = (30 + side * (14 + lift * 0.4), 66 - lift * 0.3)
            o.append(_seg((30 + side * 8, 56), knee, 5, S) + _seg(knee, foot, 5, S))
            o.append(f'<rect x="{f(foot[0] - 7)}" y="{f(foot[1] - 2)}" width="14" height="6" rx="2" fill="{S["dark"]}" stroke="{out}" stroke-width="2"/>')
        bob = abs(s) * -2
        o.append(f'<rect x="12" y="{f(30 + bob)}" width="36" height="30" rx="5" fill="{S["metal"]}" stroke="{out}" stroke-width="2.6"/><rect x="18" y="{f(36 + bob)}" width="24" height="12" fill="#15101c" stroke="{out}" stroke-width="1.6"/>')
        for k in range(3):
            o.append(f'<rect x="{20 + k * 7}" y="{f(40 + bob)}" width="5" height="4" fill="{g if (int(phase * 6) + k) % 3 == 0 else S["dark"]}"/>')
        o.append(f'<rect x="20" y="{f(14 + bob)}" width="20" height="16" rx="4" fill="{S["metal"]}" stroke="{out}" stroke-width="2.4"/><circle cx="26" cy="{f(22 + bob)}" r="3.2" fill="{g}" stroke="{out}" stroke-width="1.4"/><circle cx="34" cy="{f(22 + bob)}" r="3.2" fill="{g}" stroke="{out}" stroke-width="1.4"/><line x1="30" y1="{f(14 + bob)}" x2="30" y2="{f(7 + bob)}" stroke="{out}" stroke-width="2"/><circle cx="30" cy="{f(6 + bob)}" r="2.2" fill="{g}" stroke="{out}" stroke-width="1"/>')
        for side in (-1, 1):
            sw = math.sin(TAU * phase * 2 + (side > 0) * math.pi) * 5
            o.append(_seg((30 + side * 19, 38 + bob), (30 + side * 24, 54 + bob + sw), 4, S))
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 90" data-size="3,4.5">{"".join(o)}</svg>'
    scan = math.sin(TAU * phase * 2)
    o.append(f'<rect x="14" y="62" width="52" height="12" rx="3" fill="{S["dark"]}" stroke="{out}" stroke-width="2.4"/><rect x="30" y="54" width="20" height="10" fill="{S["dark"]}" stroke="{out}" stroke-width="2"/>')
    o.append(f'<rect x="10" y="12" width="60" height="46" rx="8" fill="{S["metal"]}" stroke="{out}" stroke-width="3"/><line x1="40" y1="12" x2="40" y2="4" stroke="{out}" stroke-width="2.6"/><circle cx="40" cy="3" r="3" fill="{g}" stroke="{out}" stroke-width="1.4"/>')
    o.append(f'<rect x="16" y="22" width="48" height="18" rx="5" fill="#15101c" stroke="{out}" stroke-width="2"/>')
    for ex in (28, 52):
        o.append(f'<circle cx="{f(ex + scan * 5)}" cy="31" r="6" fill="{g}"/><circle cx="{f(ex + scan * 5)}" cy="31" r="2.6" fill="#fff" opacity="0.8"/>')
    for k in range(7):
        o.append(f'<line x1="{26 + k * 5}" y1="48" x2="{26 + k * 5}" y2="54" stroke="{out}" stroke-width="2"/>')
    for k in range(2):
        o.append(f'<circle cx="{16 + k * 48}" cy="52" r="2" fill="{S["rust"]}" stroke="{out}" stroke-width="1"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 80" data-size="4,4">{"".join(o)}</svg>'


def generate(seed):
    return ArtSvg(robot("head", 0.0, seed or 0), "🤖")
