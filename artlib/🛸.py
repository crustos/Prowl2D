"""🛸 Flying saucers and the tractor beam (phase 0..1 loops; the lights chase, the saucer tilts and bobs, the beam's rings rise once a loop).

`ufo(kind, phase, variant, style, who)`  an SVG text.
  kind   "saucer" (a glass dome with an alien inside, a ring of chasing lights, a glowing belly; viewBox 0 0 120 60, data-size 6 x 3),
         "mother" (a huge mothership: hull, rows of windows flickering, ring lights, engine pods, an antenna; viewBox 0 0 240 100, 12 x 5),
         "beam" (the tractor beam, a cone of light with rings and sparkles rising; viewBox 0 0 120 200, 6 x 10; the apex is at the top centre),
         "abduct" (the beam with somebody being lifted up it, flailing and turning, shrinking away and fading at the top, the next one starting at the bottom; viewBox 0 0 120 200, 6 x 10;
         `who` is "cow", "person" or "bale")
  variant 0..5: the colour of the beam and the lights (green, cyan, pink, yellow, white, violet)
  style  "grime" (scuffed grey metal, a near black outline) or "acid" (candy metal, a thick purple outline)
As a symbol, 🛸 draws a saucer, with `seed` as the variant.
"""
import math

from kaomojilang.artlib import ArtSvg

TAU = 2 * math.pi
BEAM = {"grime": ["#6aff7a", "#4ae0ff", "#ff5aa0", "#ffd84a", "#e8f0e0", "#a07aff"], "acid": ["#7dff6a", "#3cdcff", "#ff4f87", "#ffe45a", "#ffffff", "#b78aff"]}
ST = {"grime": dict(out="#14151a", metal="#7a828a", dark="#4a5058", glass="#9fe8d0"), "acid": dict(out="#2a1a3a", metal="#d9c7ff", dark="#b39ae8", glass="#b8ffe0")}


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def _beam(phase, g, out, top_w=14, bot_w=108, h=200):
    o = []
    for k, (a, op) in enumerate(((1.0, 0.13), (0.78, 0.13), (0.55, 0.14))):
        tw, bw = top_w * a, bot_w * a
        o.append(f'<polygon points="{f(60 - tw / 2)},0 {f(60 + tw / 2)},0 {f(60 + bw / 2)},{h} {f(60 - bw / 2)},{h}" fill="{g}" fill-opacity="{op}"/>')
    for k in range(6):
        u = (phase + k / 6) % 1.0
        y = h - u * h
        w = top_w + (bot_w - top_w) * y / h
        o.append(f'<ellipse cx="60" cy="{f(y)}" rx="{f(w / 2 * 0.92)}" ry="{f(2 + 4 * y / h)}" fill="none" stroke="{g}" stroke-width="2.4" opacity="{f(0.75 * (1 - abs(u - 0.5) * 1.2))}"/>')
    for k in range(9):
        u = (phase + k * 0.113) % 1.0
        y = h - u * h
        x = 60 + math.sin(TAU * (phase * 2 + k / 9)) * (top_w + (bot_w - top_w) * y / h) * 0.32
        o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(1.2 + (k % 3) * 0.7)}" fill="#ffffff" opacity="0.85"/>')
    return "".join(o)


def _creature(who, u, S, g):
    out = S["out"]
    y = 176 - u * 160
    sc = 1.0 - 0.62 * u ** 1.5
    op = min(1.0, u * 8, (1 - u) * 6 + 0.02)
    a = TAU * 2 * u
    fl = math.sin(TAU * u * 9)
    o = [f'<g opacity="{f(max(0.0, op))}" transform="translate(60 {f(y)}) rotate({f(math.degrees(a))}) scale({f(sc)})">']
    if who == "cow":
        o.append(f'<ellipse cx="0" cy="0" rx="22" ry="12" fill="#ffffff" stroke="{out}" stroke-width="2.6"/><ellipse cx="-6" cy="-3" rx="7" ry="5" fill="#2a2a38"/><ellipse cx="8" cy="3" rx="5" ry="4" fill="#2a2a38"/>')
        o.append(f'<ellipse cx="-24" cy="-4" rx="8" ry="7" fill="#ffffff" stroke="{out}" stroke-width="2.4"/><ellipse cx="-29" cy="-1" rx="4" ry="3" fill="#ff9ec0" stroke="{out}" stroke-width="1.4"/><path d="M-28 -10 l-2 -5 M-21 -10 l2 -5" stroke="{out}" stroke-width="2" stroke-linecap="round"/>')
        for k in range(4):
            x = -12 + k * 9
            o.append(f'<line x1="{x}" y1="8" x2="{f(x + fl * 5 * (1 if k % 2 else -1))}" y2="22" stroke="{out}" stroke-width="3.6" stroke-linecap="round"/>')
        o.append(f'<path d="M22 -2 q8 {f(-6 + fl * 3)} 6 -12" fill="none" stroke="{out}" stroke-width="2" stroke-linecap="round"/>')
    elif who == "bale":
        o.append(f'<rect x="-16" y="-12" width="32" height="24" rx="5" fill="#e8c850" stroke="{out}" stroke-width="2.6"/><path d="M-16 -4 h32 M-16 4 h32 M-6 -12 v24 M6 -12 v24" stroke="{out}" stroke-width="1.6" opacity="0.7"/>')
        o.append(f'<path d="M-14 -12 l-4 -6 M0 -12 l1 -8 M12 -12 l5 -6" stroke="#e8c850" stroke-width="2.4" stroke-linecap="round"/>')
    else:
        o.append(f'<circle cx="0" cy="-16" r="8" fill="#ffd0a0" stroke="{out}" stroke-width="2.4"/><path d="M-12 -20 h24 M-8 -20 q8 -10 16 0" fill="#e8d070" stroke="{out}" stroke-width="2"/><circle cx="-3" cy="-17" r="1.2" fill="{out}"/><circle cx="3" cy="-17" r="1.2" fill="{out}"/><ellipse cx="0" cy="-12" rx="2.4" ry="3.2" fill="{out}"/>')
        o.append(f'<path d="M-8 -8 L8 -8 L10 12 L-10 12 Z" fill="#4a7ad8" stroke="{out}" stroke-width="2.4" stroke-linejoin="round"/>')
        for s in (-1, 1):
            o.append(f'<line x1="{s * 8}" y1="-6" x2="{f(s * 18 + fl * 3)}" y2="{f(-20 + fl * 5 * s)}" stroke="{out}" stroke-width="3.2" stroke-linecap="round"/><line x1="{s * 5}" y1="12" x2="{f(s * 9 + fl * 4 * s)}" y2="26" stroke="{out}" stroke-width="3.6" stroke-linecap="round"/>')
    o.append("</g>")
    return "".join(o)


def ufo(kind="saucer", phase=0.0, variant=0, style="grime", who="cow"):
    S = ST[style]
    out = S["out"]
    g = BEAM[style][variant % 6]
    o = []
    if kind == "beam":
        o.append(_beam(phase, g, out))
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 200" data-size="6,10">{"".join(o)}</svg>'
    if kind == "abduct":
        o.append(_beam(phase, g, out))
        o.append(_creature(who, phase, S, g))
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 200" data-size="6,10">{"".join(o)}</svg>'
    if kind == "mother":
        pul = 0.5 + 0.5 * math.sin(TAU * phase * 2)
        o.append(f'<line x1="120" y1="20" x2="120" y2="4" stroke="{out}" stroke-width="3"/><circle cx="120" cy="4" r="3.4" fill="{g if int(phase * 4) % 2 == 0 else S["dark"]}" stroke="{out}" stroke-width="1.6"/>')
        for px in (30, 210):
            o.append(f'<ellipse cx="{px}" cy="78" rx="16" ry="9" fill="{S["dark"]}" stroke="{out}" stroke-width="2.6"/><ellipse cx="{px}" cy="84" rx="9" ry="3.4" fill="{g}" fill-opacity="{f(0.5 + 0.4 * pul)}"/>')
        o.append(f'<ellipse cx="120" cy="56" rx="112" ry="26" fill="{S["metal"]}" stroke="{out}" stroke-width="3.4"/><ellipse cx="120" cy="40" rx="76" ry="22" fill="{S["metal"]}" stroke="{out}" stroke-width="3"/><path d="M80 36 Q120 -2 160 36 Z" fill="{S["glass"]}" fill-opacity="0.7" stroke="{out}" stroke-width="3" stroke-linejoin="round"/>')
        for r_, ky in ((0, 44), (1, 52)):
            for k in range(11):
                lit = (k * 7 + r_ * 5 + int(phase * 12) * 3) % 5 < 2
                o.append(f'<rect x="{f(60 + k * 12 - r_ * 2)}" y="{ky}" width="6" height="4" rx="1" fill="{"#fff6a0" if lit else S["dark"]}" stroke="{out}" stroke-width="1"/>')
        for k in range(18):
            a = TAU * k / 18
            lit = (k + int(phase * 9) * 2) % 3 == 0
            o.append(f'<circle cx="{f(120 + math.cos(a) * 100)}" cy="{f(60 + math.sin(a) * 22)}" r="3.2" fill="{g if lit else S["dark"]}" stroke="{out}" stroke-width="1.4"/>')
        o.append(f'<ellipse cx="120" cy="80" rx="{f(24 + 4 * pul)}" ry="7" fill="{g}" fill-opacity="{f(0.5 + 0.3 * pul)}" stroke="{out}" stroke-width="2"/>')
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 100" data-size="12,5">{"".join(o)}</svg>'
    tilt = math.sin(TAU * phase) * 3
    bob = math.sin(TAU * phase * 2) * 1.5
    o.append(f'<g transform="translate(0 {f(bob)}) rotate({f(tilt)} 60 30)">')
    pul = 0.5 + 0.5 * math.sin(TAU * phase * 2)
    o.append(f'<ellipse cx="60" cy="46" rx="{f(20 + 4 * pul)}" ry="6" fill="{g}" fill-opacity="{f(0.4 + 0.3 * pul)}"/>')
    o.append(f'<path d="M36 30 Q36 4 60 4 Q84 4 84 30 Z" fill="{S["glass"]}" fill-opacity="0.75" stroke="{out}" stroke-width="2.6" stroke-linejoin="round"/>')
    ay = 18 + math.sin(TAU * phase * 2 + 1) * 1.6
    o.append(f'<ellipse cx="60" cy="{f(ay)}" rx="6" ry="7.4" fill="#8aa08a" stroke="{out}" stroke-width="1.6"/><ellipse cx="57" cy="{f(ay)}" rx="2.2" ry="3" fill="#0a0814" transform="rotate(-20 57 {f(ay)})"/><ellipse cx="63" cy="{f(ay)}" rx="2.2" ry="3" fill="#0a0814" transform="rotate(20 63 {f(ay)})"/>')
    o.append(f'<ellipse cx="60" cy="32" rx="56" ry="14" fill="{S["metal"]}" stroke="{out}" stroke-width="3"/><ellipse cx="60" cy="30" rx="40" ry="9" fill="{S["dark"]}" fill-opacity="0.5"/>')
    for k in range(9):
        a = TAU * k / 9
        lit = (k + int(phase * 9)) % 3 == 0
        o.append(f'<circle cx="{f(60 + math.cos(a) * 46)}" cy="{f(33 + math.sin(a) * 9)}" r="2.8" fill="{g if lit else S["dark"]}" stroke="{out}" stroke-width="1.2"/>')
    o.append("</g>")
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 60" data-size="6,3">{"".join(o)}</svg>'


def generate(seed):
    return ArtSvg(ufo("saucer", 0.0, seed or 0), "🛸")
