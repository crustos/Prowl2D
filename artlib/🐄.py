"""🐄 Cows: standing and chewing, dancing, floating in the air, and a big face for close-ups (phase 0..1 loops).

`cow(kind, phase, variant, style, cycles)`  an SVG text, viewBox 0 0 100 70, data-size 5 x 3.5 cells, hooves at y 66, the head on the left (flip it in the scene to face the other way).
  kind   "stand" (chewing, the tail swishing, an ear flicking), "dance" (bouncing and head banging to the beat, `cycles` beats a loop), "float" (turning slowly in the air, the legs
         bicycling, the tail floating, the eyes wide)
  variant 0..5: the colour of the patches (black, brown, pink, blue, lime, orange)
  style  "grime" (dirty white, a near black outline) or "acid" (candy patches, a thick purple outline)
`portrait(phase, variant, style, cycles)`  a huge cow face for a close-up room: viewBox 0 0 320 180, data-size 32 x 18; the jaw chewing sideways, the nostrils steaming, a fly buzzing.
As a symbol, 🐄 draws a standing cow, with `seed` as the variant.
"""
import math

from kaomojilang.artlib import ArtSvg

TAU = 2 * math.pi
PATCH = {"grime": ["#2a2a30", "#6a4a2a", "#a86a7a", "#4a5a7a", "#5a7a3a", "#a86a2a"], "acid": ["#2b2b33", "#ff9a4a", "#ff4f87", "#3cdcff", "#7dff6a", "#ffe45a"]}
OUT = {"grime": "#14151a", "acid": "#2a1a3a"}
HIDE = {"grime": "#e8e4d8", "acid": "#ffffff"}


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def cow(kind="stand", phase=0.0, variant=0, style="grime", cycles=4):
    out = OUT[style]
    hide = HIDE[style]
    pc = PATCH[style][variant % 6]
    sp = TAU * phase * cycles
    o = []
    bob = 0.0
    tilt = 0.0
    if kind == "dance":
        bob = -abs(math.sin(sp)) * 6
    elif kind == "float":
        bob = math.sin(TAU * phase) * 4 - 6
        tilt = math.sin(TAU * phase) * 10
    head = math.sin(sp * 2) * 8 if kind == "dance" else math.sin(sp) * 2
    o.append(f'<g transform="translate(0 {f(bob)}) rotate({f(tilt)} 50 34)">')
    sw = math.sin(sp) * 10 if kind != "float" else math.sin(TAU * phase) * 14
    o.append(f'<path d="M78 26 q{f(8 + sw * 0.3)} {f(-4 + sw * 0.6)} {f(5 + sw * 0.4)} {f(-14 + sw * 0.3)}" fill="none" stroke="{out}" stroke-width="2.6" stroke-linecap="round"/><circle cx="{f(83 + sw * 0.4)}" cy="{f(12 + sw * 0.3)}" r="3" fill="{pc}" stroke="{out}" stroke-width="1.6"/>')
    for k in range(4):
        x = 30 + k * 13 + (k // 2) * 4
        if kind == "float":
            a = TAU * phase * 2 + k * 1.6
            ex, ey = x + math.sin(a) * 5, 58 + math.cos(a) * 6 - 6
        elif kind == "dance":
            ex, ey = x + math.sin(sp + k) * 4, 62 - max(0.0, math.sin(sp + k * 1.6)) * 5
        else:
            ex, ey = x, 62
        o.append(f'<line x1="{x}" y1="44" x2="{f(ex)}" y2="{f(ey)}" stroke="{out}" stroke-width="7.4" stroke-linecap="round"/><line x1="{x}" y1="44" x2="{f(ex)}" y2="{f(ey)}" stroke="{hide}" stroke-width="4.2" stroke-linecap="round"/><ellipse cx="{f(ex)}" cy="{f(ey + 3)}" rx="3.6" ry="2.2" fill="{out}"/>')
    o.append(f'<ellipse cx="50" cy="34" rx="32" ry="18" fill="{hide}" stroke="{out}" stroke-width="2.8"/>')
    o.append(f'<ellipse cx="40" cy="30" rx="9" ry="6" fill="{pc}"/><ellipse cx="62" cy="38" rx="8" ry="6" fill="{pc}"/><ellipse cx="54" cy="24" rx="5" ry="3" fill="{pc}"/>')
    o.append(f'<ellipse cx="62" cy="50" rx="6" ry="4" fill="#ff9ec0" stroke="{out}" stroke-width="1.8"/>')
    hx, hy = 20, 30 + head * 0.3
    o.append(f'<g transform="rotate({f(head)} 28 34)">')
    o.append(f'<path d="M12 18 l-4 -8 M26 17 l4 -8" stroke="{out}" stroke-width="2.6" stroke-linecap="round"/><ellipse cx="9" cy="24" rx="7" ry="3.4" fill="{hide}" stroke="{out}" stroke-width="2" transform="rotate({f(-20 + math.sin(sp * 3) * 8)} 9 24)"/>')
    o.append(f'<ellipse cx="{hx}" cy="{f(hy)}" rx="13" ry="12" fill="{hide}" stroke="{out}" stroke-width="2.6"/><ellipse cx="{f(hx - 4)}" cy="{f(hy + 8)}" rx="9" ry="6" fill="#ff9ec0" stroke="{out}" stroke-width="2"/><circle cx="{f(hx - 7)}" cy="{f(hy + 8)}" r="1.2" fill="{out}"/><circle cx="{f(hx - 2)}" cy="{f(hy + 8)}" r="1.2" fill="{out}"/>')
    ew = 4.2 if kind == "float" else 3
    o.append(f'<circle cx="{f(hx - 2)}" cy="{f(hy - 3)}" r="{ew + 1.6}" fill="#fff" stroke="{out}" stroke-width="1.6"/><circle cx="{f(hx - 2 + math.sin(sp) * 0.8)}" cy="{f(hy - 3)}" r="{ew * 0.55}" fill="{out}"/><circle cx="{f(hx + 9)}" cy="{f(hy - 3)}" r="{ew + 0.6}" fill="#fff" stroke="{out}" stroke-width="1.4"/><circle cx="{f(hx + 9 + math.sin(sp) * 0.8)}" cy="{f(hy - 3)}" r="{ew * 0.5}" fill="{out}"/>')
    ch = abs(math.sin(sp)) * 2
    o.append(f'<path d="M{f(hx - 9)} {f(hy + 13 + ch)} q6 {f(2 + ch)} 12 0" fill="none" stroke="{out}" stroke-width="1.8" stroke-linecap="round"/>')
    o.append("</g></g>")
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 70" data-size="5,3.5">{"".join(o)}</svg>'


def portrait(phase=0.0, variant=0, style="grime", cycles=4):
    out = OUT[style]
    hide = HIDE[style]
    pc = PATCH[style][variant % 6]
    sp = TAU * phase * cycles
    jaw = math.sin(sp / 2) * 14
    o = []
    for s in (-1, 1):
        o.append(f'<ellipse cx="{160 + s * 138}" cy="56" rx="38" ry="18" fill="{hide}" stroke="{out}" stroke-width="5" transform="rotate({s * 24 + math.sin(sp * 1.5 + s) * 6} {160 + s * 120} 60)"/><path d="M{160 + s * 70} 28 q{s * 14} -26 {s * 28} -30" stroke="{out}" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M{160 + s * 70} 28 q{s * 14} -26 {s * 28} -30" stroke="#e8e0b0" stroke-width="5" fill="none" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="160" cy="76" rx="96" ry="84" fill="{hide}" stroke="{out}" stroke-width="5"/><ellipse cx="120" cy="40" rx="34" ry="22" fill="{pc}"/>')
    for s in (-1, 1):
        ex, ey = 160 + s * 52, 70
        o.append(f'<ellipse cx="{ex}" cy="{ey}" rx="24" ry="22" fill="#fff" stroke="{out}" stroke-width="4"/><circle cx="{f(ex + math.sin(TAU * phase) * 6)}" cy="{f(ey + 2)}" r="12" fill="{out}"/><circle cx="{f(ex + math.sin(TAU * phase) * 6 - 4)}" cy="{f(ey - 3)}" r="4" fill="#fff"/><path d="M{ex - 26} {ey - 22} l{s * -6} -10 M{ex} {ey - 25} l0 -11 M{ex + 22} {ey - 21} l{s * 6} -10" stroke="{out}" stroke-width="3.4" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="160" cy="{f(138 + jaw * 0.2)}" rx="68" ry="38" fill="#ff9ec0" stroke="{out}" stroke-width="5" transform="translate({f(jaw * 0.5)} 0)"/>')
    for s in (-1, 1):
        o.append(f'<ellipse cx="{160 + s * 26 + jaw * 0.5}" cy="{f(132 + jaw * 0.2)}" rx="9" ry="12" fill="{out}"/>')
        puff = (phase * cycles / 2 + (0.5 if s > 0 else 0)) % 1.0
        o.append(f'<circle cx="{f(160 + s * 40 + jaw * 0.5 + s * 14 * puff)}" cy="{f(150 - 14 * puff)}" r="{f(3 + 7 * puff)}" fill="#fff" fill-opacity="{f(0.7 * (1 - puff))}"/>')
    o.append(f'<path d="M108 {f(166 + jaw * 0.3)} Q160 {f(180 + jaw)} 212 {f(166 + jaw * 0.3)}" fill="none" stroke="{out}" stroke-width="5" stroke-linecap="round" transform="translate({f(jaw * 0.5)} 0)"/>')
    fx, fy = 160 + math.cos(TAU * phase * 3) * 100, 30 + math.sin(TAU * phase * 5) * 12
    o.append(f'<circle cx="{f(fx)}" cy="{f(fy)}" r="4" fill="{out}"/><ellipse cx="{f(fx)}" cy="{f(fy - 4)}" rx="6" ry="2.4" fill="#fff" opacity="0.6"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 180" data-size="32,18">{"".join(o)}</svg>'


def generate(seed):
    return ArtSvg(cow("stand", 0.0, seed or 0), "🐄")
