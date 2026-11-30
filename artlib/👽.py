"""👽 Aliens: dancing ones and big faces for close-ups (phase 0..1 loops).

`alien(kind, variant, phase, style, cycles)`  an SVG text, viewBox 0 0 70 92, data-size 7 x 9.2 cells, feet at y 88; `cycles` bounces a loop.
  kind   "grey" (a huge head with huge black eyes and a tiny grin, dancing), "tall" (a long limbed one in a glittering suit, swaying), "blob" (a jelly with three eyes on stalks and waving
         arms, wobbling), "cyclops" (one huge eye, horns, a toothy grin, stomping)
  variant 0..5: the skin (pale mint, lime, lilac, yellow, cyan, pink)
  style  "grime" (dull skin, a near black outline) or "acid" (candy skin, a thick purple outline)
`portrait(kind, phase, variant, style, cycles)`  the same, as a huge face filling a close-up room: viewBox 0 0 320 180, data-size 32 x 18; "grey" (the big black eyes with
  glints, blinking, a tiny mouth chewing), "cyclops" (one eye, pulsing, a wide grin of teeth), "blob" (many eyes following something, a wobbling mouth).
As a symbol, 👽 draws a grey, with `seed` as the variant.
"""
import math
import random

from kaomojilang.artlib import ArtSvg

TAU = 2 * math.pi
SKIN = {"grime": ["#a8c0a8", "#9ab07a", "#a89ab8", "#c0b878", "#8ab0b8", "#b89a9a"], "acid": ["#b8ffe0", "#7dff6a", "#e0ccff", "#ffe45a", "#3cdcff", "#ff9ec0"]}
SUIT = {"grime": ["#4a4a68", "#5a4a58", "#3a5a5a", "#58584a", "#4a3a68", "#5a3a3a"], "acid": ["#8a5aff", "#ff4f87", "#3cdcff", "#ffd84a", "#2b2b33", "#ff9a4a"]}
OUT = {"grime": "#14151a", "acid": "#2a1a3a"}


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def _limb(p0, p1, bend, color, out, sw=4.0):
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dy) or 1
    d = f"M{f(p0[0])} {f(p0[1])} Q{f(mx - dy / L * bend)} {f(my + dx / L * bend)} {f(p1[0])} {f(p1[1])}"
    return f'<path d="{d}" fill="none" stroke="{out}" stroke-width="{f(sw + 3.6)}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{color}" stroke-width="{f(sw)}" stroke-linecap="round"/>'


def _eye(x, y, rw, rh, rot, out, glint=True):
    s = f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rw)}" ry="{f(rh)}" fill="#0a0814" stroke="{out}" stroke-width="1.4" transform="rotate({rot} {f(x)} {f(y)})"/>'
    if glint:
        s += f'<ellipse cx="{f(x - rw * 0.3)}" cy="{f(y - rh * 0.35)}" rx="{f(rw * 0.22)}" ry="{f(rh * 0.18)}" fill="#fff" opacity="0.85"/>'
    return s


def alien(kind="grey", variant=0, phase=0.0, style="grime", cycles=3):
    out = OUT[style]
    skin = SKIN[style][variant % 6]
    suit = SUIT[style][variant % 6]
    sp = TAU * phase * cycles
    bob = -abs(math.sin(sp)) * 3
    nod = math.sin(2 * sp)
    o = []
    acid = style == "acid"

    def grin(cx, cy, w, h):
        q = f"M{f(cx - w)} {f(cy)} Q{f(cx)} {f(cy + h)} {f(cx + w)} {f(cy)}"
        if acid:
            return f'<path d="{q}" fill="none" stroke="{out}" stroke-width="3.2" stroke-linecap="round"/><path d="{q}" fill="none" stroke="#fffbe8" stroke-width="1.6" stroke-dasharray="1.6 0.6"/>'
        return f'<path d="{q}" fill="none" stroke="{out}" stroke-width="1.8" stroke-linecap="round"/>'

    if kind == "blob":
        wob = math.sin(sp)
        pts = []
        for i in range(12):
            a = TAU * i / 12
            r = 1 + 0.07 * math.sin(a * 3 + sp * 2) + 0.05 * wob * math.cos(a)
            pts.append((35 + math.cos(a) * 24 * r, 62 + bob * 0.5 + math.sin(a) * 24 * r * (1 + 0.06 * wob)))
        n = len(pts)
        d = f"M{f(pts[0][0])} {f(pts[0][1])}"
        for i in range(n):
            p0, p1, p2, p3 = pts[(i - 1) % n], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
            d += f" C{f(p1[0] + (p2[0] - p0[0]) / 6)} {f(p1[1] + (p2[1] - p0[1]) / 6)} {f(p2[0] - (p3[0] - p1[0]) / 6)} {f(p2[1] - (p3[1] - p1[1]) / 6)} {f(p2[0])} {f(p2[1])}"
        for s in (-1, 1):
            hand = (35 + s * 30, 48 - 12 * math.sin(sp + (s > 0) * math.pi) + bob)
            o.append(_limb((35 + s * 18, 62 + bob), hand, 4 * s, skin, out, 4.4))
        o.append(f'<path d="{d} Z" fill="{skin}" stroke="{out}" stroke-width="2.6"/>')
        for k, ex in enumerate((18, 35, 52)):
            ey = 30 + bob - (8 if k == 1 else 0) + math.sin(sp + k) * 2
            o.append(f'<line x1="{ex}" y1="{f(52 + bob)}" x2="{f(ex + (k - 1) * 3)}" y2="{f(ey + 5)}" stroke="{out}" stroke-width="3.4" stroke-linecap="round"/><circle cx="{f(ex + (k - 1) * 3)}" cy="{f(ey)}" r="6.6" fill="#fff" stroke="{out}" stroke-width="2"/><circle cx="{f(ex + (k - 1) * 3 + math.sin(sp * 2 + k) * 2)}" cy="{f(ey)}" r="2.6" fill="{out}"/>')
        o.append(grin(35, 66 + bob, 11, 7))
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 70 92" data-size="7,9.2">{"".join(o)}</svg>'
    long_ = kind == "tall"
    step = 1.0
    for side, p2 in ((-1, 0), (1, math.pi)):
        lift = max(0.0, math.sin(sp + p2)) * 4
        foot = (35 + side * (5 if long_ else 7) + side * math.sin(sp + p2) * 3, 88 - lift)
        top = 60 if not long_ else 52
        o.append(_limb((35 + side * 4, top + bob), foot, 2 * side, suit, out, 3.4 if long_ else 4.4))
        o.append(f'<ellipse cx="{f(foot[0] + side * 2)}" cy="{f(foot[1])}" rx="{4.4 if long_ else 5.4}" ry="2.6" fill="#201428" stroke="{out}" stroke-width="1.4"/>')
    tt = 36 if not long_ else 30
    for side in (-1, 1):
        a = 0.5 + 0.5 * math.sin(sp + (side > 0) * math.pi)
        sh = (35 + side * (9 if not long_ else 7), tt + 4 + bob)
        hand = (sh[0] + side * (8 + 7 * a), sh[1] + (10 if long_ else 8) - a * (26 if long_ else 18))
        o.append(_limb(sh, hand, -2 * side, skin if kind != "cyclops" else suit, out, 3.0 if long_ else 4.0))
        o.append(f'<circle cx="{f(hand[0])}" cy="{f(hand[1])}" r="2.8" fill="{skin}" stroke="{out}" stroke-width="1.4"/>')
    if kind == "grey":
        o.append(f'<path d="M24 {f(50 + bob)} Q35 {f(45 + bob)} 46 {f(50 + bob)} L48 {f(66 + bob)} L22 {f(66 + bob)} Z" fill="{suit}" stroke="{out}" stroke-width="2.2" stroke-linejoin="round"/><path d="M35 {f(48 + bob)} v18" stroke="{out}" stroke-width="1.2"/>')
        hx, hy = 35 + nod * 1.2, 26 + bob + abs(nod)
        o.append(f'<ellipse cx="{f(hx)}" cy="{f(hy)}" rx="19" ry="22" fill="{skin}" stroke="{out}" stroke-width="2.4" transform="rotate({f(nod * 3)} {f(hx)} {f(hy + 18)})"/>')
        o.append(_eye(hx - 9, hy + 2, 7.6, 11, -28, out) + _eye(hx + 9, hy + 2, 7.6, 11, 28, out))
        o.append(f'<circle cx="{f(hx - 1.6)}" cy="{f(hy + 13)}" r="0.9" fill="{out}"/><circle cx="{f(hx + 1.6)}" cy="{f(hy + 13)}" r="0.9" fill="{out}"/>')
        o.append(grin(hx, hy + 16, 5 + (2 if acid else 0), 2.4 + 2 * abs(math.sin(sp))))
    elif kind == "tall":
        o.append(f'<path d="M26 {f(40 + bob)} Q35 {f(36 + bob)} 44 {f(40 + bob)} L45 {f(60 + bob)} L25 {f(60 + bob)} Z" fill="{suit}" stroke="{out}" stroke-width="2.2" stroke-linejoin="round"/>')
        r = random.Random(variant + 3)
        for k in range(7):
            o.append(f'<circle cx="{f(28 + r.random() * 14)}" cy="{f(42 + bob + r.random() * 16)}" r="1.2" fill="#fff" opacity="{f(0.5 + 0.5 * abs(math.sin(sp + k)))}"/>')
        hx, hy = 35 + nod, 17 + bob + abs(nod) * 0.6
        o.append(f'<line x1="{f(hx)}" y1="{f(hy + 14)}" x2="35" y2="{f(38 + bob)}" stroke="{out}" stroke-width="8"/><line x1="{f(hx)}" y1="{f(hy + 14)}" x2="35" y2="{f(38 + bob)}" stroke="{skin}" stroke-width="4.4"/>')
        o.append(f'<ellipse cx="{f(hx)}" cy="{f(hy)}" rx="11" ry="17" fill="{skin}" stroke="{out}" stroke-width="2.4"/>')
        for s in (-1, 1):
            o.append(f'<line x1="{f(hx + s * 5)}" y1="{f(hy - 14)}" x2="{f(hx + s * 10 + math.sin(sp + s) * 2)}" y2="{f(hy - 26)}" stroke="{out}" stroke-width="2"/><circle cx="{f(hx + s * 10 + math.sin(sp + s) * 2)}" cy="{f(hy - 27)}" r="2.6" fill="{suit}" stroke="{out}" stroke-width="1.2"/>')
        o.append(_eye(hx - 5, hy - 1, 3.8, 6.6, -22, out) + _eye(hx + 5, hy - 1, 3.8, 6.6, 22, out))
        o.append(grin(hx, hy + 9, 5, 3))
    else:
        o.append(f'<path d="M22 {f(48 + bob)} Q35 {f(42 + bob)} 48 {f(48 + bob)} L50 {f(68 + bob)} L20 {f(68 + bob)} Z" fill="{suit}" stroke="{out}" stroke-width="2.2" stroke-linejoin="round"/>')
        hx, hy = 35 + nod, 28 + bob + abs(nod)
        for s in (-1, 1):
            o.append(f'<path d="M{f(hx + s * 10)} {f(hy - 12)} Q{f(hx + s * 18)} {f(hy - 20)} {f(hx + s * 14)} {f(hy - 28)} Q{f(hx + s * 8)} {f(hy - 20)} {f(hx + s * 6)} {f(hy - 14)} Z" fill="#e8e0b0" stroke="{out}" stroke-width="1.8" stroke-linejoin="round"/>')
        o.append(f'<ellipse cx="{f(hx)}" cy="{f(hy)}" rx="18" ry="17" fill="{skin}" stroke="{out}" stroke-width="2.4"/>')
        o.append(f'<circle cx="{f(hx)}" cy="{f(hy - 3)}" r="10" fill="#fff" stroke="{out}" stroke-width="2"/><circle cx="{f(hx + math.sin(sp) * 3)}" cy="{f(hy - 3)}" r="{f(4.6 + 1.2 * abs(math.sin(sp * 2)))}" fill="{suit}"/><circle cx="{f(hx + math.sin(sp) * 3)}" cy="{f(hy - 3)}" r="2.2" fill="{out}"/>')
        q = f"M{f(hx - 11)} {f(hy + 8)} Q{f(hx)} {f(hy + 20)} {f(hx + 11)} {f(hy + 8)}"
        o.append(f'<path d="{q} Q{f(hx)} {f(hy + 11)} {f(hx - 11)} {f(hy + 8)} Z" fill="#7a1230" stroke="{out}" stroke-width="1.6" stroke-linejoin="round"/><path d="{q}" fill="none" stroke="#fffbe8" stroke-width="2.4" stroke-dasharray="2.2 0.8"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 70 92" data-size="7,9.2">{"".join(o)}</svg>'


def portrait(kind="grey", phase=0.0, variant=0, style="grime", cycles=4):
    out = OUT[style]
    skin = SKIN[style][variant % 6]
    suit = SUIT[style][variant % 6]
    sp = TAU * phase * cycles
    sw = math.sin(TAU * phase)
    acid = style == "acid"
    o = []
    hx, hy = 160 + sw * 6, 92
    if kind == "grey":
        bl = math.exp(-(((phase - 0.9) / 0.03) ** 2))
        o.append(f'<ellipse cx="{f(hx)}" cy="{f(hy)}" rx="112" ry="100" fill="{skin}" stroke="{out}" stroke-width="5" transform="rotate({f(sw * 2)} 160 170)"/>')
        for s in (-1, 1):
            ex, ey = hx + s * 52, hy + 4
            o.append(f'<ellipse cx="{f(ex)}" cy="{f(ey)}" rx="42" ry="{f(max(3.0, 56 * (1 - 0.95 * bl)))}" fill="#0a0814" stroke="{out}" stroke-width="3" transform="rotate({s * 28} {f(ex)} {f(ey)})"/>')
            if bl < 0.5:
                o.append(f'<ellipse cx="{f(ex - s * 12)}" cy="{f(ey - 18)}" rx="10" ry="6" fill="#fff" opacity="0.85" transform="rotate({s * 28} {f(ex)} {f(ey)})"/><circle cx="{f(ex + s * 14)}" cy="{f(ey + 14)}" r="3.6" fill="#fff" opacity="0.6"/>')
        o.append(f'<circle cx="{f(hx - 5)}" cy="{f(hy + 56)}" r="2.4" fill="{out}"/><circle cx="{f(hx + 5)}" cy="{f(hy + 56)}" r="2.4" fill="{out}"/>')
        g = 4 + 7 * (0.5 - 0.5 * math.cos(sp))
        o.append(f'<ellipse cx="{f(hx)}" cy="{f(hy + 70)}" rx="16" ry="{f(g)}" fill="#7a1230" stroke="{out}" stroke-width="3"/>' + (f'<path d="M{f(hx - 14)} {f(hy + 70)} h28" stroke="#fffbe8" stroke-width="3" stroke-dasharray="3 1"/>' if acid else ''))
    elif kind == "cyclops":
        o.append(f'<path d="M70 50 Q40 20 56 -2 Q70 28 100 36 Z M250 50 Q280 20 264 -2 Q250 28 220 36 Z" fill="#e8e0b0" stroke="{out}" stroke-width="4" stroke-linejoin="round"/>')
        o.append(f'<ellipse cx="{f(hx)}" cy="{f(hy)}" rx="116" ry="92" fill="{skin}" stroke="{out}" stroke-width="5"/>')
        pul = 0.5 - 0.5 * math.cos(sp)
        o.append(f'<ellipse cx="{f(hx)}" cy="{f(hy - 22)}" rx="64" ry="46" fill="#ffffff" stroke="{out}" stroke-width="4"/><circle cx="{f(hx + sw * 20)}" cy="{f(hy - 22)}" r="{f(26 + 6 * pul)}" fill="{suit}" stroke="{out}" stroke-width="3"/><circle cx="{f(hx + sw * 20)}" cy="{f(hy - 22)}" r="{f(10 + 6 * pul)}" fill="#0a0814"/><ellipse cx="{f(hx + sw * 20 - 10)}" cy="{f(hy - 34)}" rx="8" ry="5" fill="#fff" opacity="0.9"/>')
        o.append(f'<path d="M96 134 Q160 {f(176 + 4 * pul)} 224 134 Q160 {f(142 + 2 * pul)} 96 134 Z" fill="#7a1230" stroke="{out}" stroke-width="4" stroke-linejoin="round"/>')
        for k in range(9):
            x = 104 + k * 14.4
            yy = 136 + 11 * (1 - ((x - 160) / 64) ** 2)
            o.append(f'<rect x="{f(x - 6)}" y="{f(134 - 2 + (1 - ((x - 160) / 64) ** 2) * 0.0)}" width="12" height="{f(12 + 3 * pul)}" rx="2" fill="#fffbe8" stroke="{out}" stroke-width="1.6"/>')
    else:
        pts = []
        for i in range(14):
            a = TAU * i / 14
            r = 1 + 0.05 * math.sin(a * 3 + sp) + 0.03 * math.cos(a * 2 - sp * 2)
            pts.append((160 + math.cos(a) * 118 * r, 96 + math.sin(a) * 84 * r))
        n = len(pts)
        d = f"M{f(pts[0][0])} {f(pts[0][1])}"
        for i in range(n):
            p0, p1, p2, p3 = pts[(i - 1) % n], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
            d += f" C{f(p1[0] + (p2[0] - p0[0]) / 6)} {f(p1[1] + (p2[1] - p0[1]) / 6)} {f(p2[0] - (p3[0] - p1[0]) / 6)} {f(p2[1] - (p3[1] - p1[1]) / 6)} {f(p2[0])} {f(p2[1])}"
        o.append(f'<path d="{d} Z" fill="{skin}" stroke="{out}" stroke-width="5"/>')
        r = random.Random(variant + 9)
        look = (math.cos(TAU * phase) * 6, math.sin(TAU * phase) * 5)
        for k in range(7):
            ex, ey = 70 + k * 30 + r.uniform(-6, 6), 46 + (k % 3) * 22 + r.uniform(-4, 4)
            rr = 15 + (k % 3) * 3
            o.append(f'<circle cx="{f(ex)}" cy="{f(ey)}" r="{rr}" fill="#fff" stroke="{out}" stroke-width="3"/><circle cx="{f(ex + look[0] * (1 + k % 2))}" cy="{f(ey + look[1])}" r="{f(rr * 0.42)}" fill="{suit}"/><circle cx="{f(ex + look[0] * (1 + k % 2))}" cy="{f(ey + look[1])}" r="{f(rr * 0.2)}" fill="#0a0814"/>')
        g = 10 + 18 * (0.5 - 0.5 * math.cos(sp))
        o.append(f'<path d="M96 140 Q160 {f(140 + g * 2)} 224 140 Q160 {f(140 + g * 0.5)} 96 140 Z" fill="#7a1230" stroke="{out}" stroke-width="4" stroke-linejoin="round"/><path d="M104 141 Q160 {f(141 + g * 0.55)} 216 141" fill="none" stroke="#fffbe8" stroke-width="7" stroke-dasharray="6 2"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 180" data-size="32,18">{"".join(o)}</svg>'


def generate(seed):
    return ArtSvg(alien("grey", seed or 0, 0.0), "👽")
