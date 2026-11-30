"""😁 THE grin, on anybody: a big grinning face with options, and dancing grinning people in several outfits (the Window Licker idea: everyone gets the face).

`person(kind, variant, phase, mud, cycles, style)`  an SVG text, viewBox 0 0 70 92, data-size 7 x 9.2 cells, feet at y 88; phase 0..1 loops (`cycles` bounces and nods per loop).
  kind   "suit" (a white leisure suit and a tie), "leather" (a studded jacket and a mohawk), "hoodie" (the hood up, the grin inside it), "dress" (a little dress, pigtails)
  variant 0..5: the skin (green, pink, yellow, blue, lilac, orange) and the colours of the clothes
  mud    0..1: splats, drips, handprints and boots of mud (the grime: 0 for the clean candy look)
  style  "acid" (thick purple outline) or "grime" (a near black outline, duller colours)
`face(skin, open_, shades, tongue, gold, mud, w, h)`  the face itself, viewBox 0 0 220 160: `open_` 0..1 how wide the mouth gapes, `shades` or bulging eyes, `tongue` 0..1 licking out,
`gold` for gold teeth, `mud` 0..1 a cap of mud with drips.
As a symbol, 😁 draws a suit person, with `seed` as the variant.
"""
import math
import random

from kaomojilang.artlib import ArtSvg

TAU = 2 * math.pi
SKIN = ["#8fe388", "#ff8fc7", "#ffd84a", "#6ec6ff", "#c7a3ff", "#ffb070"]
CLOTH = [("#ffffff", "#ffd84a"), ("#2b2b33", "#ff4f87"), ("#ff4f87", "#ffffff"), ("#3cdcff", "#2a1a3a"), ("#9cff7a", "#ff4f87"), ("#ffe45a", "#8a4fff")]
LOOK = {"acid": dict(out="#2a1a3a", mud="#5a3c1e", mud2="#3a2412", wet="#8a6a3e"), "grime": dict(out="#14151a", mud="#4a3018", mud2="#2a180c", wet="#7a5a32")}


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def _path(pts):
    n = len(pts)
    d = f"M{f(pts[0][0])} {f(pts[0][1])}"
    for i in range(n):
        p0, p1, p2, p3 = pts[(i - 1) % n], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        d += f" C{f(p1[0] + (p2[0] - p0[0]) / 6)} {f(p1[1] + (p2[1] - p0[1]) / 6)} {f(p2[0] - (p3[0] - p1[0]) / 6)} {f(p2[1] - (p3[1] - p1[1]) / 6)} {f(p2[0])} {f(p2[1])}"
    return d + " Z"


def _blob(cx, cy, rx, ry, fill, out, sw=2.2, seed=1, n=10, wob=0.04):
    r = random.Random(seed)
    pts = [(cx + math.cos(TAU * i / n) * rx * (1 + (r.random() - 0.5) * 2 * wob), cy + math.sin(TAU * i / n) * ry * (1 + (r.random() - 0.5) * 2 * wob)) for i in range(n)]
    return f'<path d="{_path(pts)}" fill="{fill}" stroke="{out}" stroke-width="{sw}" stroke-linejoin="round"/>'


def _limb(p0, p1, bend, color, out, sw=4.2):
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dy) or 1
    d = f"M{f(p0[0])} {f(p0[1])} Q{f(mx - dy / L * bend)} {f(my + dx / L * bend)} {f(p1[0])} {f(p1[1])}"
    return f'<path d="{d}" fill="none" stroke="{out}" stroke-width="{f(sw + 4)}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{color}" stroke-width="{f(sw)}" stroke-linecap="round"/>'


def _grin(cx, cy, s, open_, out, shades=True, tongue=0.0, gold=False, fast=True, crazy=0.5):
    o = []
    w, h = 15 * s, (5 + 6 * open_) * s
    my = cy + 5 * s
    o.append(f'<path d="M{f(cx - w)} {f(my - 1.5 * s)} Q{f(cx)} {f(my + h * 1.75)} {f(cx + w)} {f(my - 1.5 * s)} Q{f(cx)} {f(my - 1.5 * s + h * 0.55)} {f(cx - w)} {f(my - 1.5 * s)} Z" fill="#7a1230" stroke="{out}" stroke-width="{f(2 * s)}" stroke-linejoin="round"/>')
    if tongue > 0:
        o.append(f'<ellipse cx="{f(cx + 2 * s)}" cy="{f(my + h * (0.55 + 0.7 * tongue))}" rx="{f(5 * s)}" ry="{f((2 + 5 * tongue) * s)}" fill="#ff6a8a" stroke="{out}" stroke-width="{f(1.2 * s)}"/>')
    for yoff, hh, k in ((0.0, 0.30, 3.1), (1.25 * s, 1.12, 2.9)):
        if fast:
            y0 = my - 1.5 * s + yoff
            q = f"M{f(cx - w + 1.5 * s)} {f(y0)} Q{f(cx)} {f(y0 + 2 * h * hh)} {f(cx + w - 1.5 * s)} {f(y0)}"
            o.append(f'<path d="{q}" fill="none" stroke="{out}" stroke-width="{f((k + 0.9) * s)}"/><path d="{q}" fill="none" stroke="#fffbe8" stroke-width="{f(k * s)}" stroke-dasharray="{f(3.1 * s)} {f(0.9 * s)}"/>')
            if gold:
                o.append(f'<path d="{q}" fill="none" stroke="#ffd030" stroke-width="{f(k * s)}" stroke-dasharray="{f(3.1 * s)} {f(8 * s)}" stroke-dashoffset="{f(-3.1 * s * 2)}"/>')
        else:
            for i in range(9):
                t = (i + 0.5) / 9
                x = cx - w + 2 * w * t
                yy = my - 1.5 * s + (1 - (2 * t - 1) ** 2) * h * hh + (-0.2 * s if hh < 0.5 else -2.4 * s)
                o.append(f'<rect x="{f(x - 1.55 * s)}" y="{f(yy)}" width="{f(3.1 * s)}" height="{f(3.0 * s)}" rx="{f(0.5 * s)}" fill="{"#ffd030" if gold and i in (3, 5) else "#fffbe8"}" stroke="{out}" stroke-width="{f(0.9 * s)}"/>')
    ey = cy - 6 * s
    if shades:
        for sx in (-1, 1):
            pts = [(cx + sx * 3 * s, ey - 3.6 * s), (cx + sx * 12.5 * s, ey - 3.6 * s), (cx + sx * 11.5 * s, ey + 4.4 * s), (cx + sx * 4.5 * s, ey + 4.4 * s)]
            o.append(f'<path d="M{" L".join(f"{f(x)} {f(y)}" for x, y in pts)} Z" fill="#15101c" stroke="{out}" stroke-width="{f(1.6 * s)}" stroke-linejoin="round"/>')
        o.append(f'<line x1="{f(cx - 3 * s)}" y1="{f(ey - 3 * s)}" x2="{f(cx + 3 * s)}" y2="{f(ey - 3 * s)}" stroke="{out}" stroke-width="{f(1.8 * s)}"/>')
    else:
        r = random.Random(3)
        for sx in (-1, 1):
            o.append(f'<circle cx="{f(cx + sx * 7.5 * s)}" cy="{f(ey)}" r="{f((4.4 + 2.2 * crazy) * s)}" fill="#fff" stroke="{out}" stroke-width="{f(1.6 * s)}"/><circle cx="{f(cx + sx * 7.5 * s + (r.random() - 0.5) * crazy * 3 * s)}" cy="{f(ey + (r.random() - 0.5) * crazy * 3 * s)}" r="{f((1.5 + 0.8 * crazy) * s)}" fill="#15101c"/>')
    return "".join(o)


def _mud(cx, cy, r, seed, L):
    rr = random.Random(seed)
    pts = [(cx + math.cos(TAU * i / 8) * r * rr.uniform(0.6, 1.25), cy + math.sin(TAU * i / 8) * r * rr.uniform(0.6, 1.1)) for i in range(8)]
    return f'<path d="{_path(pts)}" fill="{L["mud"]}" stroke="{L["mud2"]}" stroke-width="0.9"/>'


def person(kind="suit", variant=0, phase=0.0, mud=0.0, cycles=3, style="acid"):
    L = LOOK[style]
    out = L["out"]
    skin = SKIN[variant % 6]
    c1, c2 = CLOTH[(variant + {"suit": 0, "leather": 1, "hoodie": 3, "dress": 2}[kind]) % 6]
    r = random.Random(variant * 41 + len(kind))
    sp = TAU * phase * cycles
    ph = r.random() * 6
    bounce = abs(math.sin(sp)) * 4
    bob = -bounce
    sway = math.sin(sp + ph) * 3.5
    nod = math.sin(2 * sp + ph)
    cx = 35 + sway * 0.4
    o = []
    for side, ph2 in ((-1, 0), (1, math.pi)):                                     # legs
        lift = max(0.0, math.sin(sp + ph2)) * 4.5
        foot = (35 + side * 6 + side * 2 * math.sin(sp + ph2), 88 - lift)
        leg_col = {"suit": c1, "leather": "#2b2b33", "hoodie": skin, "dress": skin}[kind]
        o.append(_limb((35 + side * 5, 64 + bob), foot, 2 * side, leg_col, out, 4.8))
        o.append(f'<ellipse cx="{f(foot[0] + side * 2)}" cy="{f(foot[1])}" rx="5.4" ry="3" fill="{L["mud2"] if mud > 0.4 else "#201428"}" stroke="{out}" stroke-width="1.5"/>')
    sleeve = {"suit": c1, "leather": "#2b2b33", "hoodie": c1, "dress": skin}[kind]
    arms = []
    for side in (-1, 1):                                                          # arms: up and swinging
        a = 0.55 + 0.4 * math.sin(sp + (side > 0) * math.pi + ph)
        sh = (35 + side * 12 + sway * 0.4, 50 + bob)
        hand = (sh[0] + side * (6 + 9 * abs(a)), sh[1] - a * 22)
        arms.append(_limb(sh, hand, 2 * side, sleeve, out, 4.6))
        arms.append(f'<circle cx="{f(hand[0])}" cy="{f(hand[1])}" r="3.2" fill="{L["mud"] if mud > 0.5 else skin}" stroke="{out}" stroke-width="1.5"/>')
    o.append("".join(arms))
    body = []
    if kind == "suit":
        body.append(f'<path d="M{f(cx - 15)} {f(48 + bob)} Q{f(cx)} {f(42 + bob)} {f(cx + 15)} {f(48 + bob)} L{f(cx + 17)} {f(72 + bob)} L{f(cx - 17)} {f(72 + bob)} Z" fill="{c1}" stroke="{out}" stroke-width="2.4" stroke-linejoin="round"/>')
        body.append(f'<path d="M{f(cx - 2)} {f(46 + bob)} L{f(cx)} {f(66 + bob)} L{f(cx + 2)} {f(46 + bob)} Z" fill="{c2}" stroke="{out}" stroke-width="1.4"/><path d="M{f(cx - 13)} {f(48 + bob)} L{f(cx)} {f(62 + bob)} L{f(cx - 4)} {f(48 + bob)}" fill="none" stroke="{out}" stroke-width="1.4"/>')
    elif kind == "leather":
        body.append(f'<path d="M{f(cx - 16)} {f(48 + bob)} Q{f(cx)} {f(42 + bob)} {f(cx + 16)} {f(48 + bob)} L{f(cx + 15)} {f(72 + bob)} L{f(cx - 15)} {f(72 + bob)} Z" fill="#2b2b33" stroke="{out}" stroke-width="2.4" stroke-linejoin="round"/>')
        body.append(f'<path d="M{f(cx - 4)} {f(46 + bob)} L{f(cx - 7)} {f(72 + bob)} L{f(cx + 7)} {f(72 + bob)} L{f(cx + 4)} {f(46 + bob)} Z" fill="{c2}" stroke="{out}" stroke-width="1.4"/>')
        for k in range(5):
            body.append(f'<circle cx="{f(cx - 14 + k * 7)}" cy="{f(49 + bob + abs(k - 2) * 0.6)}" r="1.5" fill="#d8d8e0"/>')
    elif kind == "hoodie":
        body.append(f'<path d="M{f(cx - 17)} {f(48 + bob)} Q{f(cx)} {f(42 + bob)} {f(cx + 17)} {f(48 + bob)} L{f(cx + 18)} {f(74 + bob)} L{f(cx - 18)} {f(74 + bob)} Z" fill="{c1}" stroke="{out}" stroke-width="2.4" stroke-linejoin="round"/>')
        body.append(f'<rect x="{f(cx - 9)}" y="{f(62 + bob)}" width="18" height="8" rx="3" fill="{c1}" stroke="{out}" stroke-width="1.6" opacity="0.9"/><path d="M{f(cx - 3)} {f(48 + bob)} l0 8 M{f(cx + 3)} {f(48 + bob)} l0 8" stroke="{c2}" stroke-width="1.4" stroke-linecap="round"/>')
    else:
        body.append(f'<path d="M{f(cx - 11)} {f(48 + bob)} L{f(cx + 11)} {f(48 + bob)} L{f(cx + 20)} {f(72 + bob)} L{f(cx - 20)} {f(72 + bob)} Z" fill="{c1}" stroke="{out}" stroke-width="2.4" stroke-linejoin="round"/>')
        for k in range(4):
            body.append(f'<circle cx="{f(cx - 12 + k * 8)}" cy="{f(66 + bob)}" r="1.8" fill="{c2}"/>')
    if mud > 0:
        for k in range(int(2 + 4 * mud)):
            body.append(_mud(cx + r.uniform(-12, 12), 52 + bob + r.uniform(0, 20), r.uniform(2.4, 4.6), variant + k, L))
        body.append("".join(f'<path d="M{f(cx + dx)} {f(72 + bob)} l0 {f(r.uniform(3, 7) * (0.5 + mud))}" stroke="{L["mud"]}" stroke-width="2" stroke-linecap="round"/>' for dx in (-9, -2, 6, 11)))
    # head: a big round one with the grin; the grin wide
    hy = 32 + bob + abs(nod) * 1.2
    hx = cx + nod * 0.8
    head = [_blob(hx, hy, 17, 15, skin, out, 2.4, variant + 3)]
    if kind == "hoodie":
        head.insert(0, _blob(hx, hy - 1, 21, 19, c1, out, 2.4, variant + 9))
        head.append(f'<path d="M{f(hx - 17)} {f(hy - 2)} Q{f(hx)} {f(hy - 13)} {f(hx + 17)} {f(hy - 2)}" fill="none" stroke="{out}" stroke-width="1.6" opacity="0.5"/>')
    head.append(_grin(hx, hy + 1, 0.9, 0.5 + 0.5 * abs(math.sin(sp)), out, True, 0.0, variant % 3 == 0))
    if kind == "leather":                                                          # a mohawk of spikes
        for k in range(5):
            head.append(f'<path d="M{f(hx - 8 + k * 4)} {f(hy - 12)} l{f(2 + nod)} {f(-9 - (k % 2) * 4)} l2.4 9 Z" fill="{c2}" stroke="{out}" stroke-width="1.4" stroke-linejoin="round"/>')
    if kind == "dress":
        for side in (-1, 1):
            w = math.sin(sp * 2 + ph - 0.9)
            tx, ty = hx + side * (22 + 6 * w), hy + 8 + 5 * abs(w)
            head.append(f'<path d="M{f(hx + side * 15)} {f(hy - 2)} Q{f(hx + side * 22)} {f(hy)} {f(tx)} {f(ty)}" fill="none" stroke="{out}" stroke-width="6.4" stroke-linecap="round"/><path d="M{f(hx + side * 15)} {f(hy - 2)} Q{f(hx + side * 22)} {f(hy)} {f(tx)} {f(ty)}" fill="none" stroke="{c2}" stroke-width="3.6" stroke-linecap="round"/>')
        head.append(f'<path d="M{f(hx + 2)} {f(hy - 15)} l-9 -5 l0 10 Z M{f(hx + 2)} {f(hy - 15)} l9 -5 l0 10 Z" fill="{c2}" stroke="{out}" stroke-width="1.5" stroke-linejoin="round"/>')
    if mud > 0:
        head.append(_mud(hx + 10, hy + 2, 3.2, variant + 50, L) + _mud(hx - 8, hy - 9, 2.4, variant + 51, L))
    o.append(f'<g transform="translate({f(35 + sway * 0.3)} 88) rotate({f(sway * 0.8)}) translate(-35 -88)">' + "".join(body) + "".join(head) + "</g>")
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 70 92" data-size="7,9.2">{"".join(o)}</svg>'


def face(skin=0, open_=0.5, shades=True, tongue=0.0, gold=False, mud=0.0, w=220, h=160, style="acid"):
    L = LOOK[style]
    out = L["out"]
    col = SKIN[skin % 6] if isinstance(skin, int) else skin
    o = [_blob(110, 90, 92, 66, col, out, 4, 7 + (skin if isinstance(skin, int) else 0), 12, 0.03)]
    o.append(f'<g transform="translate(110 92) scale(3.6) translate(-110 -92)">{_grin(110, 92, 1.0, open_, out, shades, tongue, gold, fast=False)}</g>'.replace('scale(3.6)', 'scale(3.6)'))
    if mud > 0:
        o.append(f'<path d="M24 74 Q40 22 110 24 Q182 22 196 74 Q186 56 168 62 Q160 40 140 58 Q122 38 104 56 Q86 38 70 58 Q50 44 24 74 Z" fill="{L["mud"]}" stroke="{L["mud2"]}" stroke-width="3" stroke-linejoin="round"/>')
        r = random.Random(5)
        for i in range(8):
            x = 40 + i * 20 + r.uniform(-4, 4)
            Ld = r.uniform(10, 34) * mud
            o.append(f'<path d="M{f(x)} 56 l0 {f(Ld)}" stroke="{L["mud"]}" stroke-width="5" stroke-linecap="round"/><circle cx="{f(x)}" cy="{f(56 + Ld + 2)}" r="3.8" fill="{L["mud"]}"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 220 160">{"".join(o)}</svg>'


def generate(seed):
    return ArtSvg(person("suit", seed or 0, 0.0), "😁")
