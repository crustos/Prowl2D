"""💡 Lights: a swinging caged bulb, a strobe, a moving head sweeping its beam, a flickering neon sign (phase 0..1 loops; 12 to 16 frames).

`lamp(kind, phase, variant, style)`  an SVG text.
  kind   "bulb"   a caged bulb on a cord, swinging, flickering, with a cone of light (viewBox 0 0 80 160, data-size 4 x 8)
         "strobe" a box that flashes white with a burst of rays on every other step (80 x 80, 4 x 4)
         "mover"  a moving head: the yoke turns, the beam sweeps and changes colour with `variant` (100 x 160, 5 x 8)
         "neon"   a neon tube sign that buzzes and drops out: variant 0 the acid smiley, 1 a lightning bolt, 2 an arrow, 3 a skull, 4 a star, 5 a heart (100 x 100, 5 x 5)
  style  "grime" (dirty cage, cobwebs, a hum of brown light) or "acid" (thick purple outline, candy colours)
The beams are stacked, translucent shapes: lay them over the scene (their colours are in the drawing).
As a symbol, 💡 draws a bulb, with `seed` as the variant.
"""
import math
import random

from kaomojilang.artlib import ArtSvg

TAU = 2 * math.pi
ST = {"grime": dict(out="#14151a", metal="#7a7f88", light="#ffe9a0", dirt="#4a3018"), "acid": dict(out="#2a1a3a", metal="#e8e0ff", light="#fffbe8", dirt="#8a4fff")}
BEAM = ["#ff2040", "#3070ff", "#ffe030", "#ff40b0", "#30f0ff", "#90ff40"]
NEON = ["#ff3cac", "#3cdcff", "#9cff7a", "#ffe45a", "#b388ff", "#ff6a30"]


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def _flick(phase, variant, rate=12, drop=0.25):
    """1.0 most of the time, a dip now and then: a bulb that is not quite right."""
    k = int(phase * rate)
    r = random.Random(k * 977 + variant * 31).random()
    return 0.25 + 0.2 * r if r < drop else 1.0


def lamp(kind="bulb", phase=0.0, variant=0, style="grime"):
    S = ST[style]
    o = []
    if kind == "bulb":
        sw = math.sin(TAU * phase) * 9
        L = _flick(phase, variant)
        o.append(f'<g transform="rotate({f(sw)} 40 0)">')
        o.append(f'<line x1="40" y1="0" x2="40" y2="50" stroke="{S["out"]}" stroke-width="3"/>')
        for k, (w, op) in enumerate(((60, 0.10), (44, 0.14), (28, 0.2))):                    # the cone of light, wider as it falls
            o.append(f'<path d="M30 74 L{f(40 - w)} 158 L{f(40 + w)} 158 L50 74 Z" fill="{S["light"]}" opacity="{f(op * L)}"/>')
        o.append(f'<rect x="32" y="48" width="16" height="10" rx="2" fill="{S["metal"]}" stroke="{S["out"]}" stroke-width="2"/>')
        o.append(f'<circle cx="40" cy="68" r="12" fill="{S["light"]}" opacity="{f(0.35 * L)}"/><circle cx="40" cy="68" r="8" fill="{S["light"]}" opacity="{f(0.6 + 0.4 * L)}" stroke="{S["out"]}" stroke-width="1.6"/>')
        for k in range(-2, 3):                                                                # the wire cage
            o.append(f'<path d="M{40 + k * 4} 58 Q{40 + k * 7} 68 {40 + k * 4} 80" fill="none" stroke="{S["out"]}" stroke-width="1.6"/>')
        for yy in (62, 74):
            o.append(f'<path d="M28 {yy} Q40 {yy + 4} 52 {yy}" fill="none" stroke="{S["out"]}" stroke-width="1.6"/>')
        o.append("</g>")
    elif kind == "strobe":
        on = int(phase * 8) % 2 == 0
        if on:
            for k in range(12):
                a = TAU * k / 12 + 0.2
                o.append(f'<polygon points="40,40 {f(40 + math.cos(a - 0.1) * 46)},{f(40 + math.sin(a - 0.1) * 46)} {f(40 + math.cos(a + 0.1) * 46)},{f(40 + math.sin(a + 0.1) * 46)}" fill="#ffffff" opacity="0.5"/>')
        o.append(f'<rect x="12" y="22" width="56" height="36" rx="4" fill="{"#e8e8e8" if style == "grime" else "#ffd84a"}" stroke="{S["out"]}" stroke-width="3"/>')
        o.append(f'<rect x="18" y="28" width="44" height="24" rx="2" fill="{"#ffffff" if on else "#6a6a74"}" stroke="{S["out"]}" stroke-width="2"/>')
        for k in range(3):
            o.append(f'<line x1="{26 + k * 14}" y1="30" x2="{26 + k * 14}" y2="50" stroke="{S["out"]}" stroke-width="1.4"/>')
        o.append(f'<rect x="30" y="58" width="20" height="10" fill="{S["metal"]}" stroke="{S["out"]}" stroke-width="2"/>')
    elif kind == "mover":
        pan = math.sin(TAU * phase) * 38
        c = BEAM[variant % 6]
        a = math.radians(90 + pan)
        for w, op in ((0.16, 0.14), (0.1, 0.2), (0.05, 0.3)):
            o.append(f'<polygon points="50,40 {f(50 + math.cos(a - w) * 130)},{f(40 + math.sin(a - w) * 130)} {f(50 + math.cos(a + w) * 130)},{f(40 + math.sin(a + w) * 130)}" fill="{c}" opacity="{f(op)}"/>')
        o.append(f'<rect x="38" y="0" width="24" height="12" fill="{S["metal"]}" stroke="{S["out"]}" stroke-width="2.4"/><path d="M30 18 L30 46 M70 18 L70 46" stroke="{S["out"]}" stroke-width="9" stroke-linecap="round"/><path d="M30 18 L30 46 M70 18 L70 46" stroke="{S["metal"]}" stroke-width="5" stroke-linecap="round"/>')
        o.append(f'<g transform="rotate({f(pan)} 50 40)"><rect x="34" y="22" width="32" height="32" rx="6" fill="#3a3d45" stroke="{S["out"]}" stroke-width="2.6"/><ellipse cx="50" cy="54" rx="13" ry="5" fill="{c}" stroke="{S["out"]}" stroke-width="2"/></g>')
    else:
        col = NEON[variant % 6]
        L = _flick(phase, variant, 10, 0.3)
        o.append(f'<rect x="4" y="4" width="92" height="92" rx="8" fill="{"#15131c" if style == "grime" else "#2a1a3a"}" opacity="0.55"/>')
        shape = variant % 6
        if shape == 0:
            segs = [("circle", (50, 50, 36)), ("circle", (38, 40, 4)), ("circle", (62, 40, 4)), ("path", "M32 58 Q50 78 68 58")]
        elif shape == 1:
            segs = [("path", "M58 8 L30 54 L50 54 L40 92 L72 40 L52 40 Z")]
        elif shape == 2:
            segs = [("path", "M12 50 L84 50 M60 26 L86 50 L60 74")]
        elif shape == 3:
            segs = [("circle", (50, 42, 28)), ("circle", (40, 40, 6)), ("circle", (60, 40, 6)), ("path", "M50 48 L46 58 L54 58 Z"), ("path", "M36 72 L36 88 M44 72 L44 88 M52 72 L52 88 M60 72 L60 88")]
        elif shape == 4:
            segs = [("path", "M50 8 L60 38 L92 38 L66 56 L76 88 L50 68 L24 88 L34 56 L8 38 L40 38 Z")]
        else:
            segs = [("path", "M50 86 C10 56 14 22 36 22 C44 22 50 28 50 34 C50 28 56 22 64 22 C86 22 90 56 50 86 Z")]
        for kd, v in segs:
            if kd == "circle":
                el = f'<circle cx="{v[0]}" cy="{v[1]}" r="{v[2]}"'
            else:
                el = f'<path d="{v}"'
            for w, op in ((11, 0.16), (7, 0.3)):
                o.append(f'{el} fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{f(op * L)}"/>')
            o.append(f'{el} fill="none" stroke="{col if L > 0.5 else "#6a5a64"}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>')
            o.append(f'{el} fill="none" stroke="#ffffff" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" opacity="{f(0.8 * L)}"/>')
    vb, ds = {"bulb": ("0 0 80 160", "4,8"), "strobe": ("-6 -6 92 92", "4,4"), "mover": ("0 0 100 170", "5,8.5"), "neon": ("0 0 100 100", "5,5")}[kind]
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" data-size="{ds}">{"".join(o)}</svg>'


def generate(seed):
    return ArtSvg(lamp("bulb", 0.0, seed or 0), "💡")
