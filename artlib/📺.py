"""📺 Televisions: a CRT set with something on the screen, animated (phase 0..1 loops; 8 to 12 frames).

`tv(kind, phase, variant, style)`  an SVG text, viewBox 0 0 120 100, data-size 6 x 5 cells.
  kind   "static" (snow: bars of noise, a roll bar crawls up), "bars" (colour bars with a roll), "face" (THE grin, tearing sideways in glitches),
         "scope" (a green waveform on a graticule), "text" (code scrolling by), "off" (a dead tube with a dot of afterglow)
  style  "grime" (dirty beige plastic, rust, mud, a cracked corner) or "acid" (bright, thick purple outline, like Window Licker)
  variant 0..5: the colour of the case (acid), the antenna, the crack and the stains (grime)
As a symbol, 📺 draws a set of static, with `seed` as the variant.
"""
import math
import random

from kaomojilang.artlib import ArtSvg

TAU = 2 * math.pi
STYLES = {"grime": dict(out="#14151a", case=["#8a826c", "#6e7468", "#7a6a58", "#5e6470", "#85796a", "#6a6258"], glass="#0b1210", glow="#9bffc8", dirt="#4a3018"),
          "acid": dict(out="#2a1a3a", case=["#ff8fc7", "#ffd84a", "#6ec6ff", "#c7a3ff", "#7ee8b5", "#ffb070"], glass="#1b1230", glow="#ffffff", dirt="#8a4fff")}
BARS = ["#e8e8e8", "#e8e03a", "#3ae8e0", "#3ae85a", "#e83ae0", "#e83a3a", "#3a3ae8"]


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def _screen(kind, phase, variant, x, y, w, h, S):
    """The picture inside the screen rectangle (x, y, w, h)."""
    o = []
    frame = int(phase * 12)
    R = random.Random(frame * 7919 + variant)
    if kind == "static":
        for i in range(12):
            yy = y + h * i / 12
            for k in range(3):
                xx = x + R.random() * w * 0.7
                g = R.randint(60, 255)
                o.append(f'<rect x="{f(xx)}" y="{f(yy)}" width="{f(R.uniform(w * 0.15, w * 0.6))}" height="{f(h / 12 + 0.4)}" fill="rgb({g},{g},{g})" opacity="0.85"/>')
        o.append(f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="#999" opacity="0.35"/>')
    elif kind == "bars":
        bw = w / 7
        for i, c in enumerate(BARS):
            o.append(f'<rect x="{f(x + i * bw)}" y="{f(y)}" width="{f(bw + 0.3)}" height="{f(h)}" fill="{c}"/>')
        o.append(f'<rect x="{f(x)}" y="{f(y + h * 0.78)}" width="{f(w)}" height="{f(h * 0.22)}" fill="#202028"/>')
    elif kind == "face":
        sx = (R.uniform(-5, 5) if R.random() < 0.3 else 0)
        o.append(f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{["#8fe388", "#ff8fc7", "#ffd84a"][variant % 3]}"/>')
        cx, cy = x + w / 2 + sx, y + h / 2
        for sgn in (-1, 1):
            o.append(f'<path d="M{f(cx + sgn * 4)} {f(cy - h * 0.2)} L{f(cx + sgn * w * 0.34)} {f(cy - h * 0.2)} L{f(cx + sgn * w * 0.3)} {f(cy)} L{f(cx + sgn * 6)} {f(cy)} Z" fill="#15101c"/>')
        o.append(f'<path d="M{f(cx - w * 0.36)} {f(cy + h * 0.12)} Q{f(cx)} {f(cy + h * (0.28 + 0.2 * abs(math.sin(TAU * phase))))} {f(cx + w * 0.36)} {f(cy + h * 0.12)}" fill="none" stroke="#fffbe8" stroke-width="{f(h * 0.12)}" stroke-dasharray="{f(w * 0.045)} {f(w * 0.014)}"/>')
        for k in range(2 if R.random() < 0.6 else 0):                     # a tear: a strip shoved sideways
            ty = y + R.random() * h * 0.8
            o.append(f'<rect x="{f(x)}" y="{f(ty)}" width="{f(w)}" height="{f(h * 0.1)}" fill="#ff2d9a" opacity="0.55"/>')
    elif kind == "scope":
        o.append(f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="#06140c"/>')
        for i in range(1, 4):
            o.append(f'<line x1="{f(x + w * i / 4)}" y1="{f(y)}" x2="{f(x + w * i / 4)}" y2="{f(y + h)}" stroke="#1d4a2a" stroke-width="0.6"/><line x1="{f(x)}" y1="{f(y + h * i / 4)}" x2="{f(x + w)}" y2="{f(y + h * i / 4)}" stroke="#1d4a2a" stroke-width="0.6"/>')
        pts = " ".join(f"{f(x + w * i / 36)},{f(y + h / 2 + math.sin(TAU * (i / 36 * 2 + phase)) * h * 0.3 + math.sin(TAU * (i / 36 * 7 - phase * 2)) * h * 0.1)}" for i in range(37))
        o.append(f'<polyline points="{pts}" fill="none" stroke="#6cff8a" stroke-width="1.8" stroke-linejoin="round"/>')
    elif kind == "text":
        o.append(f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="#06100c"/>')
        off = (phase * 12) % 1 * (h / 7)
        for i in range(-1, 8):
            yy = y + i * h / 7 + off
            if y - 1 < yy < y + h - 2:
                Ri = random.Random(int(i + frame // 1) * 31 + variant)
                o.append(f'<rect x="{f(x + 3)}" y="{f(yy)}" width="{f(Ri.uniform(w * 0.25, w * 0.9))}" height="{f(h / 14)}" fill="#7dff9c" opacity="0.9"/>')
    else:
        o.append(f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{S["glass"]}"/><circle cx="{f(x + w / 2)}" cy="{f(y + h / 2)}" r="{f(1.5 + 2.5 * (1 - phase))}" fill="#e8f6ff" opacity="{f(1 - phase)}"/>')
    if kind != "off":                                                     # a roll bar, scanlines, a little glow
        ry = y + ((1 - phase * 1.0) % 1.0) * h
        o.append(f'<rect x="{f(x)}" y="{f(ry - h * 0.06)}" width="{f(w)}" height="{f(h * 0.12)}" fill="#ffffff" opacity="0.18"/>')
        for i in range(1, 8):
            o.append(f'<line x1="{f(x)}" y1="{f(y + h * i / 8)}" x2="{f(x + w)}" y2="{f(y + h * i / 8)}" stroke="#000" stroke-width="0.7" opacity="0.28"/>')
    return "".join(o)


def tv(kind="static", phase=0.0, variant=0, style="grime"):
    S = STYLES[style]
    out = S["out"]
    R = random.Random(variant * 13 + 5)
    case = S["case"][variant % 6]
    o = []
    for sgn in (-1, 1):                                                    # the antenna (rabbit ears)
        o.append(f'<line x1="60" y1="14" x2="{f(60 + sgn * (18 + R.uniform(-4, 6)))}" y2="{f(-2 + R.uniform(0, 6))}" stroke="{out}" stroke-width="4.4" stroke-linecap="round"/><line x1="60" y1="14" x2="{f(60 + sgn * 20)}" y2="2" stroke="#c8ccd2" stroke-width="2" stroke-linecap="round"/>')
    o.append(f'<rect x="12" y="92" width="10" height="6" fill="{out}"/><rect x="98" y="92" width="10" height="6" fill="{out}"/>')
    o.append(f'<rect x="3" y="12" width="114" height="82" rx="10" fill="{case}" stroke="{out}" stroke-width="3"/>')
    o.append(f'<rect x="11" y="19" width="76" height="66" rx="9" fill="{S["glass"]}" stroke="{out}" stroke-width="3"/>')
    o.append(_screen(kind, phase, variant, 15, 23, 68, 58, S))
    o.append(f'<rect x="11" y="19" width="76" height="66" rx="9" fill="none" stroke="{out}" stroke-width="6" opacity="0.9"/>')
    o.append(f'<ellipse cx="30" cy="30" rx="12" ry="5" fill="#ffffff" opacity="0.16" transform="rotate(-18 30 30)"/>')
    for k, cy in enumerate((34, 52)):                                      # knobs, a speaker grille
        o.append(f'<circle cx="102" cy="{cy}" r="7" fill="{out}"/><circle cx="102" cy="{cy}" r="5.2" fill="#d8d4c8"/><line x1="102" y1="{cy}" x2="{f(102 + 4 * math.cos(1 + k * 2 + variant))}" y2="{f(cy + 4 * math.sin(1 + k * 2 + variant))}" stroke="{out}" stroke-width="1.6" stroke-linecap="round"/>')
    for i in range(5):
        o.append(f'<line x1="94" y1="{64 + i * 4}" x2="110" y2="{64 + i * 4}" stroke="{out}" stroke-width="1.6" stroke-linecap="round"/>')
    o.append(f'<circle cx="106" cy="86" r="2.2" fill="{"#ff3030" if int(phase * 4) % 2 == 0 else "#5a1a1a"}"/>')
    if style == "grime":                                                   # a cracked corner, mud, rust
        o.append(f'<path d="M{f(70 + R.uniform(0, 8))} 19 l-5 9 l6 5 l-4 8" fill="none" stroke="#e8f0ec" stroke-width="1" opacity="0.7"/>')
        o.append(f'<path d="M3 {f(40 + R.uniform(0, 20))} q8 4 4 14 q6 6 -3 14 z" fill="{S["dirt"]}" opacity="0.8"/>')
        for k in range(4):
            x0 = R.uniform(8, 110)
            o.append(f'<path d="M{f(x0)} 90 l0 {f(R.uniform(3, 8))}" stroke="{S["dirt"]}" stroke-width="2.2" stroke-linecap="round"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-2 -4 124 104" data-size="6,5">{"".join(o)}</svg>'


def generate(seed):
    return ArtSvg(tv("static", 0.0, seed or 0), "📺")
