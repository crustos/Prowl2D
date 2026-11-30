"""📼 A reel-to-reel tape machine: two reels turning, tape running past the heads, VU needles twitching, a blinking light (phase 0..1 loops; 12 frames).

`reel(phase, variant, style)`  an SVG text, viewBox 0 0 160 130, data-size 8 x 6.5 cells. The left reel empties as the right one fills (a slow breathing of the tape radius),
loose tape hangs in a loop that swings. style "grime" (olive steel, rust, drips) or "acid" (pastel with the thick purple outline).
As a symbol, 📼 draws one, with `seed` as the variant.
"""
import math
import random

from kaomojilang.artlib import ArtSvg

TAU = 2 * math.pi
ST = {"grime": dict(out="#14151a", body="#5b6358", panel="#3a4038", metal="#b8bcc4", tape="#6a4a2a", dirt="#4a3018", paper="#e8dcb0"),
      "acid": dict(out="#2a1a3a", body="#c7a3ff", panel="#e6d6ff", metal="#ffffff", tape="#ff8a2a", dirt="#8a4fff", paper="#fffbe8")}


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def _reel(cx, cy, r_tape, S, rot):
    o = [f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r_tape)}" fill="{S["tape"]}" stroke="{S["out"]}" stroke-width="2"/>', f'<circle cx="{f(cx)}" cy="{f(cy)}" r="26" fill="none" stroke="{S["metal"]}" stroke-width="3.2"/>']
    for k in range(3):                                                    # spokes: three windows
        a = math.radians(rot + k * 120)
        o.append(f'<path d="M{f(cx + math.cos(a) * 8)} {f(cy + math.sin(a) * 8)} L{f(cx + math.cos(a) * 25)} {f(cy + math.sin(a) * 25)}" stroke="{S["metal"]}" stroke-width="7" stroke-linecap="round"/>'
                 f'<path d="M{f(cx + math.cos(a) * 8)} {f(cy + math.sin(a) * 8)} L{f(cx + math.cos(a) * 25)} {f(cy + math.sin(a) * 25)}" stroke="{S["out"]}" stroke-width="1.6" stroke-linecap="round"/>')
    o.append(f'<circle cx="{f(cx)}" cy="{f(cy)}" r="6" fill="{S["metal"]}" stroke="{S["out"]}" stroke-width="2"/><circle cx="{f(cx)}" cy="{f(cy)}" r="2" fill="{S["out"]}"/>')
    return "".join(o)


def reel(phase=0.0, variant=0, style="grime"):
    S = ST[style]
    breathe = math.sin(TAU * phase) * 2.4
    o = [f'<rect x="4" y="6" width="152" height="118" rx="8" fill="{S["body"]}" stroke="{S["out"]}" stroke-width="3"/>',
         f'<rect x="10" y="12" width="140" height="72" rx="5" fill="{S["panel"]}" stroke="{S["out"]}" stroke-width="2"/>']
    L, Rr = (40, 48), (120, 48)
    tape_in = 30 - breathe
    tape_out = 25 + breathe
    # tape path: left reel -> guide -> heads -> capstan -> guide -> right reel
    path = f"M{f(L[0] + tape_in)} {f(L[1])} L{L[0] + tape_in + 2} 80 L62 80 L62 70 L98 70 L98 80 L{Rr[0] - tape_out - 2} 80 L{f(Rr[0] - tape_out)} {f(Rr[1])}"
    o.append(f'<path d="{path}" fill="none" stroke="{S["out"]}" stroke-width="3.6" stroke-linejoin="round"/><path d="{path}" fill="none" stroke="{S["tape"]}" stroke-width="1.8" stroke-linejoin="round"/>')
    o.append(_reel(L[0], L[1], tape_in, S, phase * 360 * -3) + _reel(Rr[0], Rr[1], tape_out, S, phase * 360 * -3))
    for hx in (72, 80, 88):                                               # heads and capstan
        o.append(f'<rect x="{hx - 3}" y="63" width="6" height="9" rx="1" fill="{S["metal"]}" stroke="{S["out"]}" stroke-width="1.4"/>')
    o.append(f'<circle cx="98" cy="62" r="3.4" fill="{S["metal"]}" stroke="{S["out"]}" stroke-width="1.4"/>')
    # a loop of loose tape swinging below the machine
    sw = math.sin(TAU * phase * 2) * 8
    o.append(f'<path d="M64 80 C{f(54 + sw)} 110 {f(78 + sw)} 128 {f(80 + sw)} 118 S{f(100 + sw)} 100 96 80" fill="none" stroke="{S["out"]}" stroke-width="3.6" stroke-linecap="round"/>'
             f'<path d="M64 80 C{f(54 + sw)} 110 {f(78 + sw)} 128 {f(80 + sw)} 118 S{f(100 + sw)} 100 96 80" fill="none" stroke="{S["tape"]}" stroke-width="1.8" stroke-linecap="round"/>')
    for k, vx in enumerate((22, 138)):                                    # two VU meters
        lvl = 0.5 + 0.45 * math.sin(TAU * (phase * (2 + k) + k * 0.4))
        a = math.radians(-50 + 100 * lvl)
        cx, cy = vx, 108
        o.append(f'<rect x="{cx - 14}" y="{cy - 14}" width="28" height="22" rx="2" fill="{S["paper"]}" stroke="{S["out"]}" stroke-width="1.6"/>'
                 f'<line x1="{cx}" y1="{cy + 5}" x2="{f(cx + math.sin(a) * 15)}" y2="{f(cy + 5 - math.cos(a) * 15)}" stroke="{S["out"]}" stroke-width="1.4" stroke-linecap="round"/>'
                 f'<path d="M{cx + 5} {cy - 11} l8 0 l0 6" fill="none" stroke="#c03020" stroke-width="1.6"/>')
    for k in range(4):                                                    # buttons and lights
        bx = 52 + k * 17
        o.append(f'<rect x="{bx}" y="100" width="12" height="9" rx="2" fill="{S["metal"]}" stroke="{S["out"]}" stroke-width="1.6"/>')
    o.append(f'<circle cx="80" cy="94" r="2.6" fill="{"#ff3030" if int(phase * 4) % 2 == 0 else "#5a1a1a"}"/><circle cx="90" cy="94" r="2.6" fill="{"#46ff6a" if int(phase * 3) % 2 == 0 else "#1a4a22"}"/>')
    if style == "grime":
        R = random.Random(variant * 7 + 1)
        for k in range(4):
            x0 = R.uniform(14, 146)
            o.append(f'<path d="M{f(x0)} 122 l0 {f(R.uniform(3, 8))}" stroke="{S["dirt"]}" stroke-width="2.4" stroke-linecap="round"/>')
        o.append(f'<path d="M4 90 q10 4 6 14 q8 6 -2 16 l-4 4 z" fill="{S["dirt"]}" opacity="0.8"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 134" data-size="8,6.7">{"".join(o)}</svg>'


def generate(seed):
    return ArtSvg(reel(0.0, seed or 0), "📼")
