"""🐀 Vermin: a rat running, a cockroach scuttling, a swarm of flies (phase 0..1 loops; 8 to 12 frames).

`vermin(kind, phase, variant, style)`  an SVG text.
  kind   "rat"   in profile, facing right, running (the legs, the tail and the whiskers all move; viewBox 0 0 60 30, data-size 3 x 1.5)
         "roach" from above, six legs scuttling, feelers waving (40 x 40, 2 x 2)
         "flies" seven flies looping round each other in a cloud, wings a blur (60 x 60, 3 x 3)
  style  "grime" (wet grey-brown, pink tail, red eyes, mud) or "acid" (candy colours and the thick purple outline, a grin full of teeth on the rat)
  variant 0..5 picks the colour and the markings
As a symbol, 🐀 draws a rat, with `seed` as the variant.
"""
import math
import random

from kaomojilang.artlib import ArtSvg

TAU = 2 * math.pi
FUR = {"grime": ["#6a5a4a", "#524a42", "#7a6a58", "#463e38", "#5e5448", "#6e6052"], "acid": ["#ff8fc7", "#ffd84a", "#6ec6ff", "#c7a3ff", "#7ee8b5", "#ffb070"]}
OUT = {"grime": "#14151a", "acid": "#2a1a3a"}


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def vermin(kind="rat", phase=0.0, variant=0, style="grime"):
    out = OUT[style]
    fur = FUR[style][variant % 6]
    tail = "#d8a0a0" if style == "grime" else "#ffffff"
    o = []
    if kind == "rat":
        run = TAU * phase
        bob = abs(math.sin(run * 2)) * 1.4
        # tail, flicking
        tp = f"M8 {f(17 - bob)} Q0 {f(10 + 6 * math.sin(run))} 3 {f(4 + 4 * math.sin(run + 1))}"
        o.append(f'<path d="{tp}" fill="none" stroke="{out}" stroke-width="3.4" stroke-linecap="round"/><path d="{tp}" fill="none" stroke="{tail}" stroke-width="1.6" stroke-linecap="round"/>')
        for k, (lx, ph) in enumerate(((14, 0), (20, math.pi), (36, math.pi * 0.5), (42, math.pi * 1.5))):     # legs: a swing and a lift
            sw = math.sin(run * 2 + ph) * 5
            lift = max(0, math.cos(run * 2 + ph)) * 2.2
            o.append(f'<path d="M{lx} {f(19 - bob)} L{f(lx + sw)} {f(27 - lift)}" stroke="{out}" stroke-width="4.2" stroke-linecap="round"/><path d="M{lx} {f(19 - bob)} L{f(lx + sw)} {f(27 - lift)}" stroke="{fur}" stroke-width="2.2" stroke-linecap="round"/>')
        o.append(f'<path d="M6 {f(18 - bob)} Q10 {f(7 - bob)} 26 {f(7 - bob)} Q42 {f(6 - bob)} 48 {f(14 - bob)} L56 {f(17 - bob)} L47 {f(21 - bob)} Q30 {f(23 - bob)} 6 {f(18 - bob)} Z" fill="{fur}" stroke="{out}" stroke-width="2.2" stroke-linejoin="round"/>')
        o.append(f'<path d="M40 {f(8 - bob)} l4 -5 l3 6 z" fill="{tail}" stroke="{out}" stroke-width="1.4" stroke-linejoin="round"/>')
        o.append(f'<circle cx="46" cy="{f(12 - bob)}" r="1.9" fill="{"#ff3030" if style == "grime" else "#ffffff"}" stroke="{out}" stroke-width="1"/><circle cx="46.4" cy="{f(12 - bob)}" r="0.8" fill="{out}"/><circle cx="56" cy="{f(17 - bob)}" r="1.6" fill="{out}"/>')
        if style == "acid":
            o.append(f'<path d="M47 {f(19 - bob)} l8 -1" stroke="#fffbe8" stroke-width="2.4" stroke-dasharray="1.4 0.6"/>')
        for w in (-1, 1):
            o.append(f'<path d="M56 {f(17 - bob)} L{f(62)} {f(17 - bob + w * 3 + math.sin(run * 3 + w) * 1.2)}" stroke="{out}" stroke-width="0.8" stroke-linecap="round"/>')
        if style == "grime":
            o.append(f'<ellipse cx="22" cy="{f(10 - bob)}" rx="5" ry="2" fill="#4a3018" opacity="0.7"/>')
        vb, ds = "-2 -2 66 32", "3,1.5"
    elif kind == "roach":
        run = TAU * phase * 2
        c = "#6a3a1a" if style == "grime" else fur
        for k in range(3):
            for s in (-1, 1):
                sw = math.sin(run + k * 2.1 + (0 if s > 0 else math.pi)) * 3
                y0 = 17 + k * 5
                o.append(f'<path d="M{20 + s * 5} {y0} L{f(20 + s * 14 + sw * s)} {f(y0 + (k - 1) * 4 + sw)}" stroke="{out}" stroke-width="2.4" stroke-linecap="round" fill="none"/>')
        for s in (-1, 1):
            w = math.sin(run * 1.5 + s) * 4
            o.append(f'<path d="M{20 + s * 3} 10 Q{f(20 + s * 10 + w)} 4 {f(20 + s * 14 + w * 1.5)} {f(-1 + w)}" stroke="{out}" stroke-width="1.4" stroke-linecap="round" fill="none"/>')
        o.append(f'<ellipse cx="20" cy="26" rx="9.5" ry="14" fill="{c}" stroke="{out}" stroke-width="2.2"/><ellipse cx="20" cy="13" rx="5.5" ry="4.4" fill="{c}" stroke="{out}" stroke-width="2"/>')
        o.append(f'<line x1="20" y1="16" x2="20" y2="38" stroke="{out}" stroke-width="1.4"/><ellipse cx="17" cy="22" rx="2.6" ry="6" fill="#ffffff" opacity="0.18"/>')
        o.append(f'<circle cx="17.5" cy="12" r="1" fill="{out}"/><circle cx="22.5" cy="12" r="1" fill="{out}"/>')
        vb, ds = "0 -4 40 44", "2,2.2"
    else:
        for k in range(7):
            n = 1 + k % 3
            a = TAU * (phase * n + k / 7)
            rx, ry = 10 + (k * 7) % 17, 8 + (k * 5) % 15
            x, y = 30 + math.cos(a) * rx * (1 if k % 2 else -1), 30 + math.sin(a * (1 if k % 3 else -1)) * ry
            up = int(phase * 24 + k) % 2
            o.append(f'<ellipse cx="{f(x - 2)}" cy="{f(y - 2.2 - up)}" rx="2.6" ry="{f(1.2 + up)}" fill="#ffffff" opacity="0.55" stroke="{out}" stroke-width="0.5"/><ellipse cx="{f(x + 2)}" cy="{f(y - 2.2 - up)}" rx="2.6" ry="{f(1.2 + up)}" fill="#ffffff" opacity="0.55" stroke="{out}" stroke-width="0.5"/>')
            o.append(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="2.4" ry="1.8" fill="{"#1a1a1a" if style == "grime" else fur}" stroke="{out}" stroke-width="1"/>')
        vb, ds = "0 0 60 60", "3,3"
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" data-size="{ds}">{"".join(o)}</svg>'


def generate(seed):
    return ArtSvg(vermin("rat", 0.0, seed or 0), "🐀")
