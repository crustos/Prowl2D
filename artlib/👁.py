"""👁 Close-ups of the eye, and a scene built like an eye (phase 0..1 loops; the pupil beats `cycles` times a loop, the eye blinks once; draw 16 frames).

`eye(kind, phase, variant, style, cycles)`  an SVG text, viewBox 0 0 320 180 (the size of a close-up room), data-size 32 x 18 cells.
  kind   "close" (an extreme close-up: lashes, a bloodshot white, the iris turning, the pupil pulsing to the beat, a blink, the eyeball looking around),
         "machine" (the same eye as a scene: a riveted metal face, the iris a wheel of gears turning against each other, the pupil a tunnel of rings rushing in, a window reflected in it,
         metal lids that blink),
         "flip" (it flips back and forth between "machine" and "close" four times a loop: a room for the camera to sit in)
  variant 0..5: the colour of the iris (green, blue, amber, violet, red, cyan)
  style  "acid" (candy colours, a thick purple outline) or "grime" (dull, bloodshot, a near black outline)
Lay mud over it with artlib/👯.py `mud_over(320, 180, seed, amount, True)`.
As a symbol, 👁 draws a close-up, with `seed` as the variant.
"""
import math
import random

from kaomojilang.artlib import ArtSvg

TAU = 2 * math.pi
IRIS = {"acid": ["#7dff6a", "#3cdcff", "#ffb030", "#b78aff", "#ff4f87", "#3cffd8"], "grime": ["#6a9a4a", "#4a7aa8", "#a8803a", "#7a5a9a", "#a83a3a", "#3a9a8a"]}
SKIN = {"acid": ("#ffd0a0", "#ff9ec0"), "grime": ("#b8906a", "#8a5a4a")}
OUT = {"acid": "#2a1a3a", "grime": "#14151a"}


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def _bez(p0, p1, p2, t):
    a = (1 - t) ** 2
    b = 2 * (1 - t) * t
    c = t * t
    return (a * p0[0] + b * p1[0] + c * p2[0], a * p0[1] + b * p1[1] + c * p2[1])


def _blink(phase):
    return math.exp(-(((phase - 0.88) / 0.035) ** 2))


def _gear(cx, cy, r, teeth, rot, fill, out):
    pts = []
    for i in range(teeth * 4):
        a = rot + TAU * i / (teeth * 4)
        rr = r if i % 4 in (0, 1) else r * 0.84
        pts.append(f"{f(cx + math.cos(a) * rr)},{f(cy + math.sin(a) * rr)}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="{out}" stroke-width="2.4" stroke-linejoin="round"/>'


def eye(kind="close", phase=0.0, variant=0, style="acid", cycles=4):
    if kind == "flip":
        return eye("machine" if int(phase * 4) % 2 == 0 else "close", phase, variant, style, cycles)
    out = OUT[style]
    ic = IRIS[style][variant % 6]
    beat = 0.5 - 0.5 * math.cos(TAU * cycles * phase)
    bl = _blink(phase)
    lx, ly = math.sin(TAU * phase) * 16, math.cos(TAU * phase * 2) * 6
    o = []
    if kind == "machine":
        metal, plate = ("#8a929a", "#6a727a") if style == "grime" else ("#d9c7ff", "#b39ae8")
        o.append(f'<rect width="320" height="180" fill="{metal}"/>')
        r = random.Random(variant + 4)
        for k in range(14):
            o.append(f'<circle cx="{f(12 + (k % 7) * 49 + r.random() * 4)}" cy="{12 if k < 7 else 168}" r="4" fill="{plate}" stroke="{out}" stroke-width="1.6"/>')
        cu = -40 + bl * 300
        o.append(f'<path d="M24 90 Q160 {f(cu)} 296 90 Q160 220 24 90 Z" fill="{"#e8ece8" if style == "grime" else "#ffffff"}" stroke="{out}" stroke-width="4"/>')
        for k in range(5):
            ang = TAU * k / 5 + 0.3
            o.append(f'<polyline points="{f(40 + k * 4)},{f(90 + math.sin(ang) * 18)} {f(100)},{f(90 + math.sin(ang) * 40)} {f(160 + lx - 70)},{f(92 + ly + math.sin(ang) * 30)}" fill="none" stroke="{"#4ae0ff" if style == "grime" else "#3cdcff"}" stroke-width="2.4" stroke-linecap="round" opacity="0.8"/>')
        icx, icy = 160 + lx, 92 + ly
        a0 = TAU * phase
        o.append(f'<circle cx="{f(icx)}" cy="{f(icy)}" r="84" fill="{out}"/>')
        o.append(_gear(icx, icy, 80, 14, a0, ic, out))
        o.append(_gear(icx, icy, 60, 11, -a0 * 14 / 11 + 0.2, "#ffe45a" if style == "acid" else "#c8b84a", out))
        o.append(_gear(icx, icy, 42, 8, a0 * 14 / 8, "#ff4f87" if style == "acid" else "#a85a5a", out))
        o.append(f'<circle cx="{f(icx)}" cy="{f(icy)}" r="{f(26 + 6 * beat)}" fill="#0a0814" stroke="{out}" stroke-width="2.4"/>')
        for k in range(4):
            u = (phase * cycles + k / 4) % 1.0
            o.append(f'<circle cx="{f(icx)}" cy="{f(icy)}" r="{f((26 + 6 * beat) * (1 - u))}" fill="none" stroke="{ic}" stroke-width="2" opacity="{f(0.9 - 0.5 * u)}"/>')
        o.append(f'<rect x="{f(icx - 26)}" y="{f(icy - 30)}" width="22" height="16" fill="#fff" opacity="0.65" stroke="{out}" stroke-width="1.4"/><path d="M{f(icx - 15)} {f(icy - 30)} l0 16 M{f(icx - 26)} {f(icy - 22)} l22 0" stroke="{out}" stroke-width="1.2"/>')
        top = f"M0 0 H320 V90 H296 Q160 {f(cu)} 24 90 H0 Z"
        bot = "M0 180 H320 V90 H296 Q160 220 24 90 H0 Z"
        o.append(f'<path d="{top}" fill="{metal}" stroke="{out}" stroke-width="4" stroke-linejoin="round"/><path d="{bot}" fill="{metal}" stroke="{out}" stroke-width="4" stroke-linejoin="round"/>')
        for k in range(14):
            o.append(f'<circle cx="{f(12 + (k % 7) * 49)}" cy="{12 if k < 7 else 168}" r="4" fill="{plate}" stroke="{out}" stroke-width="1.6"/>')
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 180" data-size="32,18">{"".join(o)}</svg>'
    skin, skind = SKIN[style]
    cu = -80 + bl * 340
    o.append(f'<rect width="320" height="180" fill="{skin}"/>')
    o.append(f'<path d="M10 90 Q160 {f(cu)} 310 90 Q160 260 10 90 Z" fill="{"#f4f0e4" if style == "grime" else "#ffffff"}" stroke="none"/>')
    r = random.Random(variant * 7 + 2)
    vein = 1.0 if style == "grime" else 0.45
    for k in range(int(9 * vein) + 3):
        sx = 20 if k % 2 == 0 else 300
        sy = 90 + r.uniform(-30, 30)
        ex = 160 + (-1 if k % 2 == 0 else 1) * r.uniform(70, 100)
        ey = 92 + r.uniform(-40, 40)
        mx, my = (sx + ex) / 2, (sy + ey) / 2 + r.uniform(-12, 12)
        o.append(f'<polyline points="{f(sx)},{f(sy)} {f(mx)},{f(my)} {f(ex)},{f(ey)}" fill="none" stroke="{"#c8302a" if style == "grime" else "#ff6a8a"}" stroke-width="{f(1.6 + r.random() * 1.4)}" stroke-linecap="round" stroke-linejoin="round"/>')
    icx, icy = 160 + lx, 92 + ly
    R = 74
    o.append(f'<circle cx="{f(icx)}" cy="{f(icy)}" r="{R}" fill="{out}"/><circle cx="{f(icx)}" cy="{f(icy)}" r="{R - 5}" fill="{ic}"/><circle cx="{f(icx)}" cy="{f(icy)}" r="{R * 0.62}" fill="#ffffff" fill-opacity="0.22"/>')
    a0 = TAU * phase
    for k in range(16):
        a = a0 + TAU * k / 16
        o.append(f'<line x1="{f(icx + math.cos(a) * R * 0.3)}" y1="{f(icy + math.sin(a) * R * 0.3)}" x2="{f(icx + math.cos(a) * R * 0.9)}" y2="{f(icy + math.sin(a) * R * 0.9)}" stroke="{out}" stroke-width="2" opacity="0.4"/>')
    pr = R * (0.26 + 0.14 * beat)
    o.append(f'<circle cx="{f(icx)}" cy="{f(icy)}" r="{f(pr)}" fill="#0a0814"/><ellipse cx="{f(icx - R * 0.3)}" cy="{f(icy - R * 0.32)}" rx="13" ry="9" fill="#fff" opacity="0.9"/><circle cx="{f(icx + R * 0.28)}" cy="{f(icy + R * 0.3)}" r="5" fill="#fff" opacity="0.7"/>')
    upper = f"M0 0 H320 V90 H310 Q160 {f(cu)} 10 90 H0 Z"
    lower = "M0 180 H320 V90 H310 Q160 260 10 90 H0 Z"
    o.append(f'<path d="{upper}" fill="{skin}"/><path d="{lower}" fill="{skin}"/>')
    pts = [_bez((10, 90), (160, cu), (310, 90), j / 20) for j in range(21)]
    o.append(f'<polyline points="{" ".join(f"{f(x)},{f(y)}" for x, y in pts)}" fill="none" stroke="{out}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>')
    lows = [_bez((10, 90), (160, 260), (310, 90), j / 20) for j in range(21)]
    o.append(f'<polyline points="{" ".join(f"{f(x)},{f(y)}" for x, y in lows)}" fill="none" stroke="{out}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>')
    creases = [(x, y - 16 - 10 * math.sin(math.pi * j / 20)) for j, (x, y) in enumerate(pts)]
    o.append(f'<polyline points="{" ".join(f"{f(x)},{f(y)}" for x, y in creases)}" fill="none" stroke="{skind}" stroke-width="4" stroke-linecap="round" opacity="0.8"/>')
    lash = ""
    for j in range(1, 20):
        x, y = pts[j]
        dx = (x - 160) / 150
        lash += f"M{f(x)} {f(y)} l{f(dx * 16)} {f(-16 - 10 * (1 - abs(dx)))}"
    o.append(f'<path d="{lash}" fill="none" stroke="{out}" stroke-width="3.6" stroke-linecap="round"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 180" data-size="32,18">{"".join(o)}</svg>'


def generate(seed):
    return ArtSvg(eye("close", 0.0, seed or 0), "👁")
