"""🧟 Zombies: shambling, lurching, clawing out of the ground, crawling (phase 0..1 loops; `cycles` steps per loop).

`zombie(kind, phase, variant, style, cycles)`  an SVG text.
  kind   "walk" (a torn suit, arms out, a slow shuffle), "lurch" (a hospital gown, leaning, one arm dragging), "rise" (climbing out of a mound: it rises and sinks once per loop),
         "crawl" (a torso dragging itself on its arms; viewBox 0 0 90 50, data-size 9 x 5)
         walk, lurch and rise: viewBox 0 0 70 92, data-size 7 x 9.2, feet at y 88
  variant 0..5: the skin (grey green, sick green, bruise, pale, lime, ash) and the cloth
  style  "grime" (rotting, a near black outline) or "acid" (candy skin, a thick purple outline, the Window Licker grin)
As a symbol, 🧟 draws a walking zombie, with `seed` as the variant.
"""
import math
import random

from kaomojilang.artlib import ArtSvg

TAU = 2 * math.pi
SKIN = {"grime": ["#8aa07a", "#9ab08a", "#8a8aa0", "#b0b8a8", "#8ab07a", "#8e9088"], "acid": ["#9cff7a", "#7ee8b5", "#c7a3ff", "#ffe45a", "#6ec6ff", "#ff8fc7"]}
CLOTH = {"grime": ["#4a4a58", "#5a4a3a", "#3a4a4a", "#6a5a5a", "#44503a", "#50404a"], "acid": ["#ffffff", "#ff4f87", "#3cdcff", "#ffd84a", "#9a6aff", "#2b2b33"]}
OUT = {"grime": "#14151a", "acid": "#2a1a3a"}
BLOOD = {"grime": "#6a1818", "acid": "#ff2a6a"}


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def _limb(p0, p1, bend, color, out, sw=4.4):
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dy) or 1
    d = f"M{f(p0[0])} {f(p0[1])} Q{f(mx - dy / L * bend)} {f(my + dx / L * bend)} {f(p1[0])} {f(p1[1])}"
    return f'<path d="{d}" fill="none" stroke="{out}" stroke-width="{f(sw + 3.6)}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{color}" stroke-width="{f(sw)}" stroke-linecap="round"/>'


def _head(hx, hy, skin, out, style, phase, sp, tilt, jaw):
    o = [f'<g transform="rotate({f(tilt)} {f(hx)} {f(hy + 12)})">']
    o.append(f'<ellipse cx="{f(hx)}" cy="{f(hy)}" rx="16" ry="15" fill="{skin}" stroke="{out}" stroke-width="2.4"/>')
    for k in range(3):                                                                   # patchy hair
        o.append(f'<path d="M{f(hx - 8 + k * 7)} {f(hy - 13)} l{f(-1 + k)} -5" stroke="{out}" stroke-width="1.6" stroke-linecap="round"/>')
    o.append(f'<circle cx="{f(hx - 6)}" cy="{f(hy - 3)}" r="5.2" fill="#fff" stroke="{out}" stroke-width="1.6"/><circle cx="{f(hx - 6 + math.sin(sp) * 1.4)}" cy="{f(hy - 3)}" r="1.9" fill="{out}"/>')
    o.append(f'<circle cx="{f(hx + 7)}" cy="{f(hy - 3)}" r="3.8" fill="{out}"/><path d="M{f(hx + 4)} {f(hy - 6)} l6 6 M{f(hx + 10)} {f(hy - 6)} l-6 6" stroke="#fffbe8" stroke-width="1.2"/>')
    jy = hy + 7 + jaw * 3
    o.append(f'<path d="M{f(hx - 8)} {f(hy + 6)} Q{f(hx)} {f(jy + 6)} {f(hx + 8)} {f(hy + 6)} Z" fill="#4a0e1e" stroke="{out}" stroke-width="1.8" stroke-linejoin="round"/>')
    if style == "acid":
        o.append(f'<path d="M{f(hx - 8)} {f(hy + 6)} Q{f(hx)} {f(jy + 6)} {f(hx + 8)} {f(hy + 6)}" fill="none" stroke="#fffbe8" stroke-width="2.6" stroke-dasharray="2.4 0.8"/>')
    else:
        for k in range(3):
            o.append(f'<rect x="{f(hx - 6 + k * 4.4)}" y="{f(hy + 6.5)}" width="2.6" height="{f(2.4 + jaw)}" fill="#e0d8b0" stroke="{out}" stroke-width="0.7"/>')
    o.append(f'<path d="M{f(hx - 14)} {f(hy - 6)} l5 3 l-4 3 l5 3" fill="none" stroke="{BLOOD[style]}" stroke-width="1.8" stroke-linejoin="round"/>')
    o.append("</g>")
    return "".join(o)


def zombie(kind="walk", phase=0.0, variant=0, style="grime", cycles=2):
    out = OUT[style]
    skin = SKIN[style][variant % 6]
    cloth = CLOTH[style][variant % 6]
    blood = BLOOD[style]
    r = random.Random(variant * 17 + 3)
    sp = TAU * phase * cycles
    o = []
    if kind == "crawl":
        pull = math.sin(sp)
        o.append(f'<path d="M8 38 Q8 24 24 22 L54 22 Q62 26 56 38 L50 40 L40 36 L30 42 L20 36 L12 42 Z" fill="{cloth}" stroke="{out}" stroke-width="2.4" stroke-linejoin="round"/>')
        o.append(f'<path d="M20 28 l22 0 M22 33 l20 0" stroke="{out}" stroke-width="1.4" opacity="0.6"/><circle cx="34" cy="30" r="3.4" fill="{blood}"/>')
        for k in range(4):
            o.append(f'<path d="M{6 - k * 3} {f(40 + k)} l-5 {f(2 + math.sin(sp + k) * 2)}" stroke="{blood}" stroke-width="2.4" stroke-linecap="round"/>')
        for side in (0, 1):
            s = math.sin(sp + side * math.pi)
            sx = 52
            hand = (66 + s * 8, 40 - max(0.0, math.cos(sp + side * math.pi)) * 5)
            o.append(_limb((sx, 30), hand, -3, skin, out, 4.4))
            o.append(f'<circle cx="{f(hand[0])}" cy="{f(hand[1])}" r="3" fill="{skin}" stroke="{out}" stroke-width="1.4"/>')
        o.append(_head(62, 24 + pull * 0.8, skin, out, style, phase, sp, 14 + pull * 3, abs(pull)))
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 90 50" data-size="9,5">{"".join(o)}</svg>'
    lean = {"walk": 0, "lurch": 9, "rise": 0}[kind]
    rise = 0.5 - 0.5 * math.cos(TAU * phase) if kind == "rise" else 1.0
    drop = (1 - rise) * 66
    bob = math.sin(2 * sp) * 1.2
    if kind != "rise":
        for side, ph2 in ((-1, 0), (1, math.pi)):
            lift = max(0.0, math.sin(sp + ph2)) * 4
            foot = (35 + side * 7 + side * math.sin(sp + ph2) * 3, 88 - lift)
            o.append(_limb((35 + side * 5, 64), foot, 2 * side, cloth if style == "grime" else skin, out, 4.8))
            o.append(f'<ellipse cx="{f(foot[0] + side * 2)}" cy="{f(foot[1])}" rx="5.4" ry="3" fill="#201428" stroke="{out}" stroke-width="1.5"/>')
    body = []
    for side in (-1, 1):
        wob = math.sin(sp + (side > 0) * 1.4) * 3
        if kind == "lurch" and side == 1:
            hand = (35 + 18 + wob * 0.3, 80)
        else:
            hand = (35 + side * (24 + abs(wob)) , 38 + math.sin(sp * 2 + side) * 3)
        sh = (35 + side * 11 + lean * 0.3, 52 + bob)
        body.append(_limb(sh, hand, -2 * side, skin, out, 4.4))
        body.append(f'<circle cx="{f(hand[0])}" cy="{f(hand[1])}" r="3.2" fill="{skin}" stroke="{out}" stroke-width="1.5"/>')
    gown = kind == "lurch"
    hem = "".join(f" L{f(51 - i * 6.4)} {f(74 + bob + (3 if i % 2 else 0))}" for i in range(6))
    body.append(f'<path d="M19 {f(50 + bob)} Q35 {f(43 + bob)} 51 {f(50 + bob)} L52 {f(72 + bob)}{hem} Z" fill="{cloth}" stroke="{out}" stroke-width="2.4" stroke-linejoin="round"/>')
    if not gown:
        body.append(f'<path d="M35 {f(46 + bob)} l-2.4 4 l2.4 12 l2.4 -12 Z" fill="{blood}" stroke="{out}" stroke-width="1"/>')
    body.append(f'<path d="M25 {f(58 + bob)} l7 2 M26 {f(63 + bob)} l7 2" stroke="{out}" stroke-width="1.6"/><circle cx="43" cy="{f(60 + bob)}" r="3.6" fill="{blood}"/>')
    body.append(_head(35 + lean, 32 + bob + abs(math.sin(sp)) * 1.2, skin, out, style, phase, sp, lean * 1.4 + math.sin(sp) * 6, 0.5 + 0.5 * abs(math.sin(2 * sp))))
    o.append(f'<g transform="translate(0 {f(drop)}) rotate({lean} 35 88)">' + "".join(body) + "</g>")
    if kind == "rise":
        dirt = "#3a2a1c" if style == "grime" else "#8a5a3a"
        o.append(f'<path d="M0 92 Q8 74 35 72 Q62 74 70 92 Z" fill="{dirt}" stroke="{out}" stroke-width="2.4" stroke-linejoin="round"/>')
        for k in range(4):
            o.append(f'<circle cx="{f(20 + k * 10 + r.random() * 3)}" cy="{f(74 + r.random() * 4)}" r="{f(1.4 + r.random())}" fill="{dirt}" stroke="{out}" stroke-width="1"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 70 92" data-size="7,9.2">{"".join(o)}</svg>'


def generate(seed):
    return ArtSvg(zombie("walk", 0.0, seed or 0), "🧟")
