"""🚨 Alarms and control: a siren, a hazard sign, a control console and a wall screen (phase 0..1 loops).

`alarm(kind, phase, variant, style)`  an SVG text.
  kind   "siren" (a rotating beacon with a sweeping cone of light; viewBox 0 0 100 100, data-size 5 x 5), "hazard" (a triangle sign whose lights flash; 0 0 100 90, 5 x 4.5),
         "console" (a control desk with blinking buttons, sliders and meters; 0 0 140 70, 7 x 3.5),
         "screen" (a wall monitor that cycles a scope, a bar graph and a radar sweep; 0 0 120 80, 6 x 4)
  variant 0..5: the colour of the lights and the graph (red, amber, green, cyan, pink, violet)
  style  "grime" (scuffed metal, a near black outline) or "acid" (candy colours, a thick purple outline)
As a symbol, 🚨 draws a siren, with `seed` as the variant.
"""
import math

from kaomojilang.artlib import ArtSvg

TAU = 2 * math.pi
LIT = {"grime": ["#ff3a2a", "#ffb030", "#6aff7a", "#4ae0ff", "#ff5aa0", "#a07aff"], "acid": ["#ff2a6a", "#ffe45a", "#7dff6a", "#3cdcff", "#ff4f87", "#b78aff"]}
ST = {"grime": dict(out="#14151a", metal="#6a7078", dark="#3a3f46", bg="#101418"), "acid": dict(out="#2a1a3a", metal="#d9c7ff", dark="#b39ae8", bg="#2a1f4a")}


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def alarm(kind="siren", phase=0.0, variant=0, style="grime"):
    S = ST[style]
    out = S["out"]
    g = LIT[style][variant % 6]
    o = []
    if kind == "siren":
        a = TAU * phase
        for k in range(5):                                                     # the cone, as stacked translucent wedges
            w = 0.5 - k * 0.08
            pts = [(50, 56)]
            for t in (-w, w):
                pts.append((50 + math.cos(a + t) * 96, 56 + math.sin(a + t) * 40))
            o.append(f'<polygon points="{" ".join(f"{f(x)},{f(y)}" for x, y in pts)}" fill="{g}" fill-opacity="0.13"/>')
        o.append(f'<rect x="28" y="78" width="44" height="14" rx="3" fill="{S["dark"]}" stroke="{out}" stroke-width="2.4"/><rect x="34" y="68" width="32" height="12" fill="{S["metal"]}" stroke="{out}" stroke-width="2.4"/>')
        o.append(f'<path d="M34 68 Q34 40 50 40 Q66 40 66 68 Z" fill="{g}" fill-opacity="0.8" stroke="{out}" stroke-width="2.6" stroke-linejoin="round"/>')
        bx = 50 + math.cos(a) * 8
        o.append(f'<ellipse cx="{f(bx)}" cy="58" rx="{f(4 + 2 * abs(math.sin(a)))}" ry="9" fill="#fff" fill-opacity="0.9"/><path d="M40 48 Q42 44 46 43" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round" opacity="0.7"/>')
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" data-size="5,5">{"".join(o)}</svg>'
    if kind == "hazard":
        on = (int(phase * 4) % 2) == 0
        o.append(f'<rect x="46" y="60" width="8" height="28" fill="{S["dark"]}" stroke="{out}" stroke-width="2.2"/>')
        o.append(f'<path d="M50 6 L94 70 L6 70 Z" fill="#ffd830" stroke="{out}" stroke-width="3.4" stroke-linejoin="round"/><path d="M50 18 L82 64 L18 64 Z" fill="none" stroke="{out}" stroke-width="2"/>')
        o.append(f'<circle cx="50" cy="48" r="5" fill="{out}"/>')
        for k in range(3):
            a = TAU * k / 3 - 1.5708
            x, y = 50 + math.cos(a) * 14, 48 + math.sin(a) * 14
            o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="7.6" fill="none" stroke="{out}" stroke-width="3.2"/>')
        for k, (lx, ly) in enumerate(((8, 70), (92, 70))):
            lit = on if k == 0 else not on
            o.append(f'<circle cx="{lx}" cy="{ly}" r="6" fill="{g if lit else S["dark"]}" stroke="{out}" stroke-width="2.2"/>' + (f'<circle cx="{lx}" cy="{ly}" r="12" fill="{g}" fill-opacity="0.25"/>' if lit else ''))
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 90" data-size="5,4.5">{"".join(o)}</svg>'
    if kind == "console":
        o.append(f'<path d="M4 66 L14 20 L126 20 L136 66 Z" fill="{S["metal"]}" stroke="{out}" stroke-width="3" stroke-linejoin="round"/><rect x="20" y="26" width="40" height="18" fill="{S["bg"]}" stroke="{out}" stroke-width="2"/>')
        wave = " ".join(f"{20 + i * 40 / 12:.1f},{35 + math.sin(TAU * (phase * 2 + i / 6)) * 6:.1f}" for i in range(13))
        o.append(f'<polyline points="{wave}" fill="none" stroke="{g}" stroke-width="1.8"/>')
        for k in range(8):
            lit = (int(phase * 8) + k) % 3 == 0
            o.append(f'<circle cx="{68 + k * 7}" cy="30" r="2.6" fill="{LIT[style][(k + variant) % 6] if lit else S["dark"]}" stroke="{out}" stroke-width="1.2"/>')
        for k in range(6):
            sy = 40 + math.sin(TAU * (phase + k / 6)) * 3 + 4
            o.append(f'<rect x="{26 + k * 8}" y="{f(sy)}" width="3" height="14" fill="{S["dark"]}" stroke="{out}" stroke-width="1"/><rect x="{f(24.4 + k * 8)}" y="{f(sy + 4 + math.sin(TAU * (phase * 2 + k)) * 3)}" width="6.4" height="4" fill="#e0e0e0" stroke="{out}" stroke-width="1"/>')
        for k in range(5):
            o.append(f'<rect x="{78 + k * 9}" y="{44 + (k % 2) * 4}" width="7" height="7" rx="1.4" fill="{LIT[style][k % 6] if (int(phase * 6) + k) % 2 == 0 else S["dark"]}" stroke="{out}" stroke-width="1.4"/>')
        o.append(f'<circle cx="112" cy="36" r="8" fill="{S["bg"]}" stroke="{out}" stroke-width="2"/><line x1="112" y1="36" x2="{f(112 + math.cos(TAU * phase * 2 - 2) * 6)}" y2="{f(36 + math.sin(TAU * phase * 2 - 2) * 6)}" stroke="{g}" stroke-width="1.8" stroke-linecap="round"/>')
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 140 70" data-size="7,3.5">{"".join(o)}</svg>'
    o.append(f'<rect x="4" y="4" width="112" height="72" rx="4" fill="{S["dark"]}" stroke="{out}" stroke-width="3"/><rect x="10" y="10" width="100" height="60" fill="{S["bg"]}" stroke="{out}" stroke-width="2"/>')
    page = int(phase * 3) % 3
    if page == 0:
        pts = " ".join(f"{10 + i * 100 / 20:.1f},{40 + math.sin(TAU * (phase * 3 + i / 5)) * 14 + math.sin(i * 1.7) * 6:.1f}" for i in range(21))
        o.append(f'<polyline points="{pts}" fill="none" stroke="{g}" stroke-width="2.4" stroke-linejoin="round"/>')
    elif page == 1:
        for k in range(8):
            h = 8 + (math.sin(TAU * (phase * 3 + k / 8)) * 0.5 + 0.5) * 36
            o.append(f'<rect x="{16 + k * 11}" y="{f(66 - h)}" width="8" height="{f(h)}" fill="{LIT[style][(k + variant) % 6]}" stroke="{out}" stroke-width="1"/>')
    else:
        o.append(f'<circle cx="60" cy="40" r="26" fill="none" stroke="{g}" stroke-width="1.6"/><circle cx="60" cy="40" r="13" fill="none" stroke="{g}" stroke-width="1" opacity="0.6"/>')
        a = TAU * phase * 3
        for k in range(4):
            aa = a - k * 0.18
            o.append(f'<line x1="60" y1="40" x2="{f(60 + math.cos(aa) * 26)}" y2="{f(40 + math.sin(aa) * 26)}" stroke="{g}" stroke-width="{f(2.4 - k * 0.5)}" opacity="{f(1 - k * 0.22)}"/>')
        o.append(f'<circle cx="{f(60 + math.cos(1.2) * 18)}" cy="{f(40 + math.sin(1.2) * 18)}" r="2.4" fill="#fff"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 80" data-size="6,4">{"".join(o)}</svg>'


def generate(seed):
    return ArtSvg(alarm("siren", 0.0, seed or 0), "🚨")
