"""🍔 What happens to the cows: six scenes inside the mothership (phase 0..1 loops, every motion repeats a whole number of times).

`fate(kind, phase, variant, style)`  an SVG text, viewBox 0 0 320 180, data-size 32 x 18 (a close-up room, like 👄 and 👁).
  kind   "probe" (the cow on its back on a steel table, legs paddling, a grey alien prodding it with a glowing probe under a sweeping scanner lamp, a monitor showing its skeleton),
         "tank" (the cow floating in a glass tank of glowing fluid, bubbles rising, electrodes sparking at it, pipes and cables),
         "mill" (the cow walks along a conveyor into a machine with turning gears and a smoking chimney, burgers roll out of the other side),
         "clone" (a row of five pods with a cow in each, lamps chasing along the top, a scanner bar sweeping down),
         "party" (the cow in shades and headphones DJing on two spinning records over a flashing dance floor, little greys dancing, lasers),
         "orbit" (the cow in a space helmet tumbling above a planet, legs bicycling, another cow drifting past, a tiny saucer)
  variant 0..5: the colour of the glow and the lights (green, cyan, pink, yellow, white, violet) and of the cow's patches
  style  "grime" (dark metal, a near black outline) or "acid" (candy colours, a thick purple outline)
As a symbol, 🍔 draws the scene `seed` picks, with `seed` as the variant.
"""
import math

from kaomojilang.artlib import ArtSvg

TAU = 2 * math.pi
GLOW = {"grime": ["#6aff7a", "#4ae0ff", "#ff5aa0", "#ffd84a", "#e8f0e0", "#a07aff"], "acid": ["#7dff6a", "#3cdcff", "#ff4f87", "#ffe45a", "#ffffff", "#b78aff"]}
PATCH = {"grime": ["#2a2a30", "#6a4a2a", "#a86a7a", "#4a5a7a", "#5a7a3a", "#a86a2a"], "acid": ["#2b2b33", "#ff9a4a", "#ff4f87", "#3cdcff", "#7dff6a", "#ffe45a"]}
ST = {
    "grime": dict(out="#14151a", wall="#18262a", panel="#22363a", metal="#7a828a", dark="#3a4248", hide="#e8e4d8", skin="#8aa08a", suit="#4a5a6a", glass="#9fe8d0", space="#05040f", sea="#2a5aa0", land="#4a8a3a"),
    "acid": dict(out="#2a1a3a", wall="#3a2a7a", panel="#4e3a9a", metal="#d9c7ff", dark="#8a6ad8", hide="#ffffff", skin="#8dffb0", suit="#ff7ac8", glass="#b8ffe0", space="#1a0f3a", sea="#3c8cff", land="#7dff6a"),
}
KINDS = ("probe", "tank", "mill", "clone", "party", "orbit")
W, H = 320, 180


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def _cow(S, x, y, s=1.0, rot=0.0, legs=0.0, pc="#2a2a30", gear=None, lite=False):
    """A cow facing left, body centre at (x, y), legs hanging to y+27 (before scaling); `gear` adds "shades" + headphones, or a space "helmet"."""
    out, hide = S["out"], S["hide"]
    o = [f'<g transform="translate({f(x)} {f(y)}) rotate({f(rot)}) scale({f(s)})">']
    o.append(f'<path d="M28 -6 q10 {f(-4 + math.sin(legs) * 4)} 8 -16" fill="none" stroke="{out}" stroke-width="3" stroke-linecap="round"/>')
    for k, lx in enumerate((-18, -8, 10, 20)):
        ex, ey = lx + math.sin(legs + k * 1.7) * 6, 26 - max(0.0, math.cos(legs + k * 1.7)) * 4
        o.append(f'<line x1="{lx}" y1="8" x2="{f(ex)}" y2="{f(ey)}" stroke="{out}" stroke-width="{5.4 if lite else 7}" stroke-linecap="round"/>')
        if not lite:
            o.append(f'<line x1="{lx}" y1="8" x2="{f(ex)}" y2="{f(ey - 1)}" stroke="{hide}" stroke-width="3.4" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="0" cy="0" rx="31" ry="17" fill="{hide}" stroke="{out}" stroke-width="3"/><ellipse cx="-6" cy="-5" rx="9" ry="6" fill="{pc}"/>')
    if not lite:
        o.append(f'<ellipse cx="14" cy="4" rx="7" ry="5" fill="{pc}"/>')
    o.append(f'<ellipse cx="-34" cy="-4" rx="11" ry="10" fill="{hide}" stroke="{out}" stroke-width="2.8"/><ellipse cx="-40" cy="2" rx="8" ry="6" fill="#ff9ec0" stroke="{out}" stroke-width="2"/>')
    o.append(f'<circle cx="-35" cy="-8" r="3.6" fill="#fff" stroke="{out}" stroke-width="1.6"/><circle cx="-36" cy="-8" r="1.8" fill="{out}"/>')
    if not lite:
        o.append(f'<path d="M-38 -12 l-3 -7 M-28 -12 l2 -7" stroke="{out}" stroke-width="2.4" stroke-linecap="round"/>')
    if gear == "shades":
        o.append(f'<rect x="-44" y="-12" width="19" height="6" rx="2" fill="{out}"/><path d="M-46 -8 q12 -26 24 0" fill="none" stroke="{out}" stroke-width="3.6"/><ellipse cx="-44" cy="-6" rx="3.4" ry="5" fill="{out}"/><ellipse cx="-24" cy="-6" rx="3.4" ry="5" fill="{out}"/>')
    elif gear == "helmet":
        o.append(f'<circle cx="-34" cy="-4" r="19" fill="#bfe8ff" fill-opacity="0.28" stroke="#ffffff" stroke-width="3"/><path d="M-44 -14 q4 -4 9 -4" fill="none" stroke="#ffffff" stroke-width="2.4" stroke-linecap="round"/>')
    o.append("</g>")
    return "".join(o)


def _room(S, g, phase):
    """The inside of the mothership: panels, rivets, a row of chasing lights along the top, a dark floor."""
    out = S["out"]
    o = [f'<rect width="{W}" height="{H}" fill="{S["wall"]}"/>']
    for k in range(5):
        o.append(f'<rect x="{k * 64 + 3}" y="14" width="58" height="140" rx="4" fill="{S["panel"]}" stroke="{out}" stroke-width="2"/>')
    o.append(f'<rect y="152" width="{W}" height="28" fill="{S["dark"]}" stroke="{out}" stroke-width="3"/>')
    for k in range(9):
        lit = (k - int(phase * 9)) % 3 == 0
        o.append(f'<circle cx="{k * 40 + 20}" cy="7" r="4" fill="{g if lit else S["dark"]}" stroke="{out}" stroke-width="1.4"/>')
    return "".join(o)


def _burger(S, x, y, s=1.0):
    out = S["out"]
    return (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})"><ellipse cx="0" cy="3" rx="13" ry="4.4" fill="#e8a24a" stroke="{out}" stroke-width="1.8"/><ellipse cx="0" cy="-1" rx="13" ry="4" fill="#7a3a1a" stroke="{out}" stroke-width="1.6"/>'
            f'<ellipse cx="0" cy="-4" rx="14" ry="3" fill="#6ad04a" stroke="{out}" stroke-width="1.4"/><path d="M-13 -5 q13 -16 26 0 z" fill="#e8a24a" stroke="{out}" stroke-width="1.8"/></g>')


def _grey(S, x, y, s, arms, eyes="#0a0814"):
    out = S["out"]
    return (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})"><path d="M-9 8 L9 8 L7 40 L-7 40 Z" fill="{S["suit"]}" stroke="{out}" stroke-width="2.4" stroke-linejoin="round"/>'
            f'<path d="M-9 12 L{f(-18)} {f(arms)} M9 12 L{f(18)} {f(arms)}" stroke="{out}" stroke-width="3.4" stroke-linecap="round" fill="none"/>'
            f'<ellipse cx="0" cy="-6" rx="12" ry="15" fill="{S["skin"]}" stroke="{out}" stroke-width="2.4"/><path d="M-8 -7 q4 6 8 3 M8 -7 q-4 6 -8 3" stroke="{eyes}" stroke-width="5" fill="none" stroke-linecap="round"/></g>')


def _probe(S, g, p, v):
    out, sp = S["out"], TAU * p * 4
    o = [_room(S, g, p)]
    o.append(f'<rect x="14" y="30" width="78" height="52" rx="4" fill="#0a0e12" stroke="{out}" stroke-width="3"/>')
    if int(p * 8) % 2 == 0:
        o.append(f'<ellipse cx="53" cy="56" rx="22" ry="9" fill="none" stroke="{g}" stroke-width="2"/><circle cx="26" cy="52" r="6" fill="none" stroke="{g}" stroke-width="2"/><path d="M38 62 v12 M48 62 v12 M60 62 v12 M70 62 v12" stroke="{g}" stroke-width="2"/>')
    o.append(f'<rect x="16" y="{f(32 + (p * 4 % 1) * 46)}" width="74" height="3" fill="{g}" fill-opacity="0.7"/>')
    sw = math.sin(TAU * p) * 34
    o.append(f'<line x1="160" y1="14" x2="160" y2="46" stroke="{out}" stroke-width="4"/><ellipse cx="160" cy="50" rx="30" ry="7" fill="{S["metal"]}" stroke="{out}" stroke-width="3"/>')
    for a, op in ((1.0, 0.16), (0.6, 0.2)):
        o.append(f'<polygon points="{f(160 - 24 * a)},54 {f(160 + 24 * a)},54 {f(150 + sw + 62 * a)},124 {f(150 + sw - 62 * a)},124" fill="{g}" fill-opacity="{op}"/>')
    o.append(f'<rect x="50" y="122" width="224" height="12" rx="3" fill="{S["metal"]}" stroke="{out}" stroke-width="3"/><rect x="72" y="134" width="9" height="26" fill="{S["dark"]}" stroke="{out}" stroke-width="2"/><rect x="243" y="134" width="9" height="26" fill="{S["dark"]}" stroke="{out}" stroke-width="2"/>')
    o.append(_cow(S, 162, 104, 1.0, 180, sp, PATCH_OF(S, v)))
    o.append(_grey(S, 262, 86, 1.1, 20 + math.sin(sp) * 6))
    tx, ty = 214 + math.sin(sp) * 7, 98 + math.cos(sp * 2) * 5
    o.append(f'<line x1="248" y1="104" x2="{f(tx)}" y2="{f(ty)}" stroke="{out}" stroke-width="4.4" stroke-linecap="round"/><circle cx="{f(tx)}" cy="{f(ty)}" r="9" fill="{g}" fill-opacity="0.35"/><circle cx="{f(tx)}" cy="{f(ty)}" r="4.6" fill="{g}" stroke="{out}" stroke-width="1.6"/>')
    o.append(_grey(S, 48, 108, 0.9, 22 + math.sin(sp + 2) * 3))
    o.append(f'<rect x="64" y="116" width="26" height="30" rx="2" fill="#f4f0e0" stroke="{out}" stroke-width="2" transform="rotate(-8 77 130)"/><path d="M68 124 h18 M68 131 h18 M68 138 h12" stroke="{out}" stroke-width="1.6" transform="rotate(-8 77 130)"/>')
    return "".join(o)


def PATCH_OF(S, v):
    return PATCH["acid" if S["out"] == ST["acid"]["out"] else "grime"][v % 6]


def _tank(S, g, p, v):
    out, sp = S["out"], TAU * p
    o = [_room(S, g, p)]
    for k in range(3):
        x = 118 + k * 38
        o.append(f'<rect x="{x}" y="14" width="9" height="20" fill="{S["metal"]}" stroke="{out}" stroke-width="2"/>')
    o.append(f'<path d="M127 20 q-80 20 -92 90 M165 20 q60 0 100 40 q20 20 22 60" fill="none" stroke="{out}" stroke-width="4"/>')
    o.append(f'<rect x="90" y="32" width="140" height="120" rx="16" fill="{g}" fill-opacity="0.24" stroke="{out}" stroke-width="4"/><path d="M92 {f(46 + math.sin(sp * 3) * 2)} q16 -8 34 0 t34 0 t34 0 t34 0" fill="none" stroke="{g}" stroke-width="3"/>')
    o.append(_cow(S, 160, 92 + math.sin(sp) * 6, 0.92, math.sin(sp) * 24, sp * 4, PATCH_OF(S, v)))
    for k in range(12):
        u = (p + k / 12) % 1.0
        x = 100 + (k * 37) % 120 + math.sin(TAU * (p * 2 + k / 12)) * 5
        o.append(f'<circle cx="{f(x)}" cy="{f(148 - u * 108)}" r="{2 + k % 3}" fill="#ffffff" fill-opacity="0.55" stroke="{g}" stroke-width="1.2"/>')
    o.append(f'<rect x="80" y="152" width="160" height="14" rx="3" fill="{S["metal"]}" stroke="{out}" stroke-width="3"/>')
    for s, ex in ((-1, 50), (1, 270)):
        o.append(f'<rect x="{ex - 6}" y="64" width="12" height="82" rx="3" fill="{S["metal"]}" stroke="{out}" stroke-width="3"/><circle cx="{ex}" cy="60" r="7" fill="{g}" stroke="{out}" stroke-width="2"/>')
        if int(p * 16) % 2 == 0:
            pts = " ".join(f"{f(ex + (160 - ex) * k / 6)},{f(60 + 32 * k / 6 + (6 if k % 2 else -6))}" for k in range(1, 7))
            o.append(f'<polyline points="{ex},60 {pts}" fill="none" stroke="{g}" stroke-width="6" stroke-opacity="0.45"/><polyline points="{ex},60 {pts}" fill="none" stroke="#ffffff" stroke-width="2"/>')
    for k in range(6):
        lit = (k + int(p * 6)) % 2 == 0
        o.append(f'<circle cx="{104 + k * 22}" cy="159" r="3" fill="{g if lit else S["dark"]}" stroke="{out}" stroke-width="1.2"/>')
    return "".join(o)


def _mill(S, g, p, v):
    out = S["out"]
    o = [_room(S, g, p)]
    o.append(_burger(S, 56, 56, 3.2))
    o.append(f'<rect y="132" width="{W}" height="14" fill="{S["dark"]}" stroke="{out}" stroke-width="3"/>')
    d = 170 / 8
    for k in range(17):
        o.append(f'<rect x="{f(-d + k * d + (p * 170) % d)}" y="136" width="9" height="4" fill="{S["metal"]}"/>')
    for k in range(3):
        u = (p + k / 3) % 1.0
        o.append(_cow(S, -30 + u * 170, 106, 0.78, 0, TAU * u * 8, PATCH_OF(S, v + k), lite=True))
    o.append(f'<rect x="120" y="40" width="82" height="100" rx="6" fill="{S["metal"]}" stroke="{out}" stroke-width="4"/><polygon points="116,40 206,40 190,22 132,22" fill="{S["dark"]}" stroke="{out}" stroke-width="3"/>')
    o.append(f'<rect x="120" y="96" width="14" height="36" fill="#0a0e12" stroke="{out}" stroke-width="2"/><rect x="190" y="96" width="14" height="36" fill="#0a0e12" stroke="{out}" stroke-width="2"/>')
    for cx, cy, r, dirn in ((146, 68, 15, 1), (178, 84, 12, -1)):
        a = p * 360 * 2 * dirn
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{S["dark"]}" stroke="{out}" stroke-width="3"/><path d="M{cx - r} {cy} h{2 * r} M{cx} {cy - r} v{2 * r}" stroke="{out}" stroke-width="3" transform="rotate({f(a)} {cx} {cy})"/><circle cx="{cx}" cy="{cy}" r="3" fill="{g}"/>')
    o.append(f'<circle cx="180" cy="50" r="5" fill="{g if int(p * 8) % 2 == 0 else S["dark"]}" stroke="{out}" stroke-width="1.6"/>')
    o.append(f'<rect x="168" y="2" width="12" height="22" fill="{S["metal"]}" stroke="{out}" stroke-width="2.4"/>')
    for k in range(3):
        u = (p + k / 3) % 1.0
        o.append(f'<circle cx="{f(176 + math.sin(TAU * u * 2) * 5)}" cy="{f(10 - u * 8)}" r="{f(4 + u * 6)}" fill="#c8c8c8" fill-opacity="{f(0.7 * (1 - u))}"/>')
    o.append(f'<polygon points="204,112 226,134 204,134" fill="{S["dark"]}" stroke="{out}" stroke-width="2.4"/>')
    for k in range(3):
        u = (p + k / 3 + 0.17) % 1.0
        o.append(_burger(S, 212 + u * 150, 128 - 14 * max(0.0, 1 - u * 6) - 3, 0.95))
    return "".join(o)


def _clone(S, g, p, v):
    out = S["out"]
    o = [_room(S, g, p)]
    for k in range(5):
        cx = 36 + k * 62
        o.append(f'<rect x="{cx - 28}" y="136" width="56" height="12" rx="3" fill="{S["metal"]}" stroke="{out}" stroke-width="3"/>')
        o.append(_cow(S, cx, 90 + math.sin(TAU * (p + k / 5)) * 4, 0.62, 0, TAU * p * 4 + k, PATCH_OF(S, v + k), lite=True))
        o.append(f'<rect x="{cx - 24}" y="34" width="48" height="104" rx="16" fill="{g}" fill-opacity="0.2" stroke="{out}" stroke-width="3"/>')
        lit = (k - int(p * 5)) % 5 == 0
        o.append(f'<circle cx="{cx}" cy="26" r="5" fill="{g if lit else S["dark"]}" stroke="{out}" stroke-width="1.6"/>')
    y = 38 + ((p * 2) % 1) * 94
    o.append(f'<rect x="0" y="{f(y - 7)}" width="{W}" height="14" fill="{g}" fill-opacity="0.16"/><rect x="0" y="{f(y - 2)}" width="{W}" height="4" fill="{g}" fill-opacity="0.75"/>')
    for k in range(8):
        o.append(f'<circle cx="{k * 40 + 20}" cy="166" r="3" fill="{g if (k + int(p * 8)) % 2 == 0 else S["dark"]}" stroke="{out}" stroke-width="1.2"/>')
    return "".join(o)


def _party(S, g, p, v):
    out, sp = S["out"], TAU * p * 4
    cols = [g, "#ff4f87", "#ffe45a", "#3cdcff"]
    o = [f'<rect width="{W}" height="{H}" fill="{S["wall"]}"/>']
    for k in range(4):
        a = math.sin(TAU * p * 2 + k * 1.6)
        o.append(f'<polygon points="{40 + k * 80},0 {60 + k * 80},0 {f(60 + k * 80 + a * 120)},150 {f(a * 120 + k * 80 - 20)},150" fill="{cols[k]}" fill-opacity="0.2"/>')
    for r in range(2):
        for k in range(10):
            o.append(f'<rect x="{k * 32}" y="{136 + r * 22}" width="32" height="22" fill="{cols[(k + r * 3 + int(p * 8)) % 4]}" fill-opacity="0.85" stroke="{out}" stroke-width="2"/>')
    for k, gx in enumerate((26, 62, 258, 296)):
        o.append(_grey(S, gx, 96 + abs(math.sin(sp + k)) * -8, 0.8, 8 - abs(math.sin(sp + k)) * 30))
    o.append(_cow(S, 160, 70 + math.sin(sp) * 4, 1.1, 28 + math.sin(sp) * 7, sp * 2, PATCH_OF(S, v), gear="shades"))
    o.append(f'<rect x="92" y="98" width="136" height="30" rx="5" fill="{S["dark"]}" stroke="{out}" stroke-width="3"/>')
    for cx in (126, 194):
        a = p * 360 * 2
        o.append(f'<circle cx="{cx}" cy="113" r="13" fill="#111118" stroke="{out}" stroke-width="2"/><path d="M{cx - 11} 113 h22" stroke="{g}" stroke-width="2" transform="rotate({f(a)} {cx} 113)"/><circle cx="{cx}" cy="113" r="3.4" fill="{g}"/>')
    for k in range(4):
        o.append(f'<line x1="160" y1="12" x2="{f(160 + math.sin(TAU * p * 2 + k * 1.7) * 150)}" y2="150" stroke="{cols[(k + 1) % 4]}" stroke-width="2" stroke-opacity="0.7"/>')
    return "".join(o)


def _orbit(S, g, p, v):
    out, sp = S["out"], TAU * p
    o = [f'<rect width="{W}" height="{H}" fill="{S["space"]}"/>']
    for k in range(22):
        tw = 0.45 + 0.4 * math.sin(TAU * (p * 2 + k / 7))
        o.append(f'<circle cx="{(k * 97) % 320}" cy="{(k * 53) % 150}" r="{1 + k % 3 * 0.6}" fill="#ffffff" fill-opacity="{f(tw)}"/>')
    o.append(f'<circle cx="262" cy="214" r="124" fill="{g}" fill-opacity="0.2"/><circle cx="262" cy="214" r="118" fill="{S["sea"]}" stroke="{out}" stroke-width="4"/>')
    o.append(f'<ellipse cx="236" cy="130" rx="30" ry="14" fill="{S["land"]}" transform="rotate(-20 236 130)"/><ellipse cx="292" cy="150" rx="18" ry="10" fill="{S["land"]}"/><ellipse cx="200" cy="164" rx="22" ry="9" fill="{S["land"]}" transform="rotate(14 200 164)"/>')
    o.append(f'<ellipse cx="60" cy="26" rx="22" ry="6" fill="{S["metal"]}" stroke="{out}" stroke-width="2.4"/><path d="M50 22 q10 -12 20 0" fill="#bfe8ff" stroke="{out}" stroke-width="2"/>')
    for k in range(3):
        o.append(f'<circle cx="{44 + k * 16}" cy="27" r="2" fill="{g if (k + int(p * 6)) % 2 == 0 else S["dark"]}"/>')
    u = p
    o.append(_cow(S, 350 - u * 400, 130 - math.sin(sp) * 8, 0.42, u * 720, sp * 6, PATCH_OF(S, v + 2), lite=True))
    o.append(_cow(S, 130, 76 + math.sin(sp) * 8, 1.1, p * 360, sp * 4, PATCH_OF(S, v), gear="helmet"))
    for k in range(6):
        t = (p + k / 6) % 1.0
        o.append(f'<circle cx="{f(130 - 36 * t + math.sin(TAU * t * 2) * 6)}" cy="{f(76 + 46 * t)}" r="{f(3.2 * (1 - t) + 0.6)}" fill="#ffffff" fill-opacity="{f(0.5 * (1 - t))}"/>')
    return "".join(o)


_SCENES = {"probe": _probe, "tank": _tank, "mill": _mill, "clone": _clone, "party": _party, "orbit": _orbit}


def fate(kind="probe", phase=0.0, variant=0, style="grime"):
    S = ST[style]
    g = GLOW[style][variant % 6]
    body = _SCENES[kind](S, g, phase % 1.0, variant)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" data-size="32,18">{body}</svg>'


def generate(seed):
    s = seed or 0
    return ArtSvg(fate(KINDS[s % len(KINDS)], 0.0, s // len(KINDS)), "🍔")
