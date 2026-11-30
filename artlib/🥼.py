"""🥼 Lab people: scientists in coats, hazmat suits, mad ones and androids, all moving (phase 0..1 loops; `cycles` bounces per loop).

`scientist(kind, variant, phase, style, cycles)`  an SVG text, viewBox 0 0 70 92, data-size 7 x 9.2 cells, feet at y 88.
  kind   "coat" (a white lab coat, goggles pushed up, a clipboard and a pen), "hazmat" (a yellow suit and a round visor, breathing hard), "mad" (wild hair, a huge grin, both arms up, laughing),
         "android" (a metal body, a visor of scanning lights, stiff marching steps)
  variant 0..5: the skin (or the paint of the android) and the colour of the details
  style  "grime" (stained, a near black outline) or "acid" (candy colours, a thick purple outline, the grin on everybody)
As a symbol, 🥼 draws a lab coat scientist, with `seed` as the variant.
"""
import math
import random

from kaomojilang.artlib import ArtSvg

TAU = 2 * math.pi
SKIN = {"grime": ["#d8b08a", "#b88a6a", "#8a6a50", "#e0c8a0", "#c8a07a", "#a07a5a"], "acid": ["#ffd0a0", "#ff8fc7", "#9cff7a", "#6ec6ff", "#c7a3ff", "#ffe45a"]}
DET = {"grime": ["#c85a3a", "#4ab8d8", "#d8c030", "#6adf5a", "#a05ad8", "#d8d8c0"], "acid": ["#ff4f87", "#3cdcff", "#ffe45a", "#7dff6a", "#b78aff", "#ff9a4a"]}
OUT = {"grime": "#14151a", "acid": "#2a1a3a"}


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def _limb(p0, p1, bend, color, out, sw=4.4):
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dy) or 1
    d = f"M{f(p0[0])} {f(p0[1])} Q{f(mx - dy / L * bend)} {f(my + dx / L * bend)} {f(p1[0])} {f(p1[1])}"
    return f'<path d="{d}" fill="none" stroke="{out}" stroke-width="{f(sw + 3.6)}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{color}" stroke-width="{f(sw)}" stroke-linecap="round"/>'


def _grin(cx, cy, w, h, out):
    q = f"M{f(cx - w)} {f(cy)} Q{f(cx)} {f(cy + h)} {f(cx + w)} {f(cy)}"
    return f'<path d="{q} Q{f(cx)} {f(cy + h * 0.3)} {f(cx - w)} {f(cy)} Z" fill="#7a1230" stroke="{out}" stroke-width="1.6" stroke-linejoin="round"/><path d="{q}" fill="none" stroke="#fffbe8" stroke-width="2.6" stroke-dasharray="2.4 0.8"/>'


def scientist(kind="coat", variant=0, phase=0.0, style="grime", cycles=2):
    out = OUT[style]
    skin = SKIN[style][variant % 6]
    det = DET[style][variant % 6]
    sp = TAU * phase * cycles
    r = random.Random(variant * 19 + len(kind))
    ph = r.random() * 3
    bob = -abs(math.sin(sp)) * (3 if kind == "mad" else 1.6)
    o = []
    metal = "#8a929a" if style == "grime" else "#d9c7ff"
    suit = {"coat": "#e8e8e0" if style == "grime" else "#ffffff", "hazmat": "#d8b830" if style == "grime" else "#ffe45a", "mad": "#e8e8e0" if style == "grime" else "#ffffff", "android": metal}[kind]
    legc = {"coat": "#3a3f56", "hazmat": suit, "mad": "#3a3f56", "android": "#5a6068" if style == "grime" else "#b39ae8"}[kind]
    step = 2.4 if kind == "android" else 1.0
    for side, p2 in ((-1, 0), (1, math.pi)):
        lift = max(0.0, math.sin(sp + p2)) * (3.4 if kind != "mad" else 2.0)
        foot = (35 + side * 6 + side * 1.6 * math.sin(sp + p2) * step, 88 - lift)
        o.append(_limb((35 + side * 5, 64 + bob), foot, 1.4 * side, legc, out, 4.8))
        o.append(f'<ellipse cx="{f(foot[0] + side * 2)}" cy="{f(foot[1])}" rx="5.4" ry="3" fill="#201428" stroke="{out}" stroke-width="1.5"/>')
    arms = []
    for side in (-1, 1):
        if kind == "mad":
            a = 0.75 + 0.3 * math.sin(sp + (side > 0) * 2 + ph)
            sh = (35 + side * 12, 50 + bob)
            hand = (sh[0] + side * (6 + 8 * a), sh[1] - a * 24)
        elif kind == "coat" and side == 1:
            sh = (35 + 12, 50 + bob)
            hand = (35 + 17, 62 + bob + math.sin(sp * 2) * 0.6)
        elif kind == "android":
            sh = (35 + side * 12, 50 + bob)
            hand = (sh[0] + side * 5, 66 + math.sin(sp + (side > 0) * math.pi) * 5 * (1 if side else 1))
        else:
            sh = (35 + side * 12, 50 + bob)
            hand = (sh[0] + side * 6, 64 + bob + math.sin(sp + (side > 0) * math.pi) * 3)
        arms.append(_limb(sh, hand, -1.4 * side, suit if kind != "coat" else suit, out, 4.6))
        arms.append(f'<circle cx="{f(hand[0])}" cy="{f(hand[1])}" r="3.2" fill="{metal if kind in ("android", "hazmat") else skin}" stroke="{out}" stroke-width="1.5"/>')
    o.append("".join(arms))
    o.append(f'<path d="M{f(19)} {f(48 + bob)} Q35 {f(42 + bob)} 51 {f(48 + bob)} L{f(54)} {f(74 + bob)} L{f(16)} {f(74 + bob)} Z" fill="{suit}" stroke="{out}" stroke-width="2.4" stroke-linejoin="round"/>')
    if kind in ("coat", "mad"):
        o.append(f'<path d="M35 {f(46 + bob)} L35 {f(74 + bob)}" stroke="{out}" stroke-width="1.6"/><path d="M24 {f(48 + bob)} L35 {f(60 + bob)} L46 {f(48 + bob)}" fill="none" stroke="{out}" stroke-width="1.6"/><rect x="39" y="{f(58 + bob)}" width="7" height="6" fill="none" stroke="{out}" stroke-width="1.2"/><line x1="41" y1="{f(55 + bob)}" x2="41" y2="{f(59 + bob)}" stroke="{det}" stroke-width="1.6"/>')
        if kind == "coat":
            o.append(f'<rect x="{f(48)}" y="{f(56 + bob)}" width="11" height="14" rx="1.4" fill="#d8c8a0" stroke="{out}" stroke-width="1.6"/><line x1="50" y1="{f(61 + bob)}" x2="57" y2="{f(61 + bob)}" stroke="{out}" stroke-width="1"/><line x1="50" y1="{f(64 + bob)}" x2="56" y2="{f(64 + bob)}" stroke="{out}" stroke-width="1"/>')
        else:
            o.append(f'<path d="M18 {f(66 + bob)} l4 4 l4 -4" stroke="{det}" stroke-width="2.6" fill="none" stroke-linecap="round"/><circle cx="46" cy="{f(60 + bob)}" r="3" fill="{det}"/>')
    elif kind == "hazmat":
        o.append(f'<rect x="28" y="{f(54 + bob)}" width="14" height="10" rx="2" fill="{det}" stroke="{out}" stroke-width="1.6"/><path d="M20 {f(70 + bob)} l30 0" stroke="{out}" stroke-width="1.6"/><circle cx="35" cy="{f(59 + bob)}" r="3" fill="#fff"/>')
    else:
        o.append(f'<rect x="26" y="{f(54 + bob)}" width="18" height="14" fill="#2a2f36" stroke="{out}" stroke-width="1.6"/>')
        for k in range(3):
            lit = (int(phase * cycles * 6) + k) % 3 == 0
            o.append(f'<circle cx="{31 + k * 4}" cy="{f(61 + bob)}" r="1.6" fill="{det if lit else "#555"}"/>')
    hy = 30 + bob
    if kind == "hazmat":
        o.append(f'<ellipse cx="35" cy="{f(hy)}" rx="19" ry="18" fill="{suit}" stroke="{out}" stroke-width="2.4"/><ellipse cx="35" cy="{f(hy + 1)}" rx="13" ry="12" fill="#9fe0f0" fill-opacity="0.8" stroke="{out}" stroke-width="2"/><ellipse cx="31" cy="{f(hy - 3)}" rx="3" ry="2" fill="#fff" opacity="0.7"/><circle cx="31" cy="{f(hy + 2)}" r="2" fill="{out}"/><circle cx="39" cy="{f(hy + 2)}" r="2" fill="{out}"/>')
        br = 0.5 + 0.5 * math.sin(sp * 2)
        o.append(f'<circle cx="35" cy="{f(hy + 8)}" r="{f(1.4 + 1.8 * br)}" fill="#fff" opacity="0.5"/>')
    elif kind == "android":
        o.append(f'<rect x="19" y="{f(hy - 14)}" width="32" height="28" rx="6" fill="{metal}" stroke="{out}" stroke-width="2.4"/><rect x="23" y="{f(hy - 7)}" width="24" height="9" rx="3" fill="#15101c" stroke="{out}" stroke-width="1.4"/>')
        sx = 27 + (0.5 + 0.5 * math.sin(sp * 2)) * 16
        o.append(f'<rect x="{f(sx - 3)}" y="{f(hy - 5)}" width="6" height="5" fill="{det}"/><path d="M28 {f(hy + 8)} l14 0" stroke="{out}" stroke-width="1.6" stroke-dasharray="2 2"/><line x1="35" y1="{f(hy - 14)}" x2="35" y2="{f(hy - 20)}" stroke="{out}" stroke-width="2"/><circle cx="35" cy="{f(hy - 21)}" r="2.2" fill="{det}" stroke="{out}" stroke-width="1"/>')
    else:
        o.append(f'<ellipse cx="35" cy="{f(hy)}" rx="16" ry="15" fill="{skin}" stroke="{out}" stroke-width="2.4"/>')
        if kind == "mad":
            for k in range(9):
                a = -2.9 + k * 0.33
                o.append(f'<path d="M{f(35 + math.cos(a) * 14)} {f(hy + math.sin(a) * 13)} l{f(math.cos(a) * 9 + math.sin(sp + k) * 2)} {f(math.sin(a) * 9)}" stroke="{"#e8e8e8" if style == "grime" else det}" stroke-width="3" stroke-linecap="round"/>')
            o.append(f'<circle cx="28" cy="{f(hy - 3)}" r="4.4" fill="#fff" stroke="{out}" stroke-width="1.6"/><circle cx="42" cy="{f(hy - 3)}" r="4.4" fill="#fff" stroke="{out}" stroke-width="1.6"/><circle cx="{f(28 + math.sin(sp * 3))}" cy="{f(hy - 3)}" r="1.5" fill="{out}"/><circle cx="{f(42 + math.sin(sp * 3))}" cy="{f(hy - 3)}" r="1.5" fill="{out}"/>')
            o.append(_grin(35, hy + 4, 11, 6 + 3 * abs(math.sin(sp)), out))
        else:
            o.append(f'<path d="M20 {f(hy - 4)} Q35 {f(hy - 22)} 50 {f(hy - 4)} Q35 {f(hy - 12)} 20 {f(hy - 4)} Z" fill="{"#5a4030" if style == "grime" else det}" stroke="{out}" stroke-width="1.6"/>')
            o.append(f'<circle cx="28" cy="{f(hy - 12)}" r="4.4" fill="#9fe0f0" stroke="{out}" stroke-width="1.8"/><circle cx="42" cy="{f(hy - 12)}" r="4.4" fill="#9fe0f0" stroke="{out}" stroke-width="1.8"/><line x1="32" y1="{f(hy - 12)}" x2="38" y2="{f(hy - 12)}" stroke="{out}" stroke-width="1.6"/>')
            o.append(f'<circle cx="29" cy="{f(hy - 1)}" r="2" fill="{out}"/><circle cx="41" cy="{f(hy - 1)}" r="2" fill="{out}"/>')
            o.append(_grin(35, hy + 5, 8, 4 + 2 * abs(math.sin(sp)), out))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 70 92" data-size="7,9.2">{"".join(o)}</svg>'


def generate(seed):
    return ArtSvg(scientist("coat", seed or 0, 0.0), "🥼")
