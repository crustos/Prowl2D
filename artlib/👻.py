"""👻 Ghosts: floating, with a rippling hem (phase 0..1 loops: one bob and two ripples per loop).

`ghost(kind, phase, variant, style)`  an SVG text, viewBox 0 0 80 100, data-size 4 x 5 cells.
  kind   "sheet" (the classic sheet, two black eyes, an oh mouth), "wisp" (a head and a tail of drifting puffs), "skull" (a floating skull with burning green eyes and flames),
         "grin" (a sheet with the Window Licker grin: a huge dashed-teeth smile)
  variant 0..5: the tint (white, pink, mint, sky, lilac, yellow)
  style  "grime" (pale and murky, a near black outline) or "acid" (candy tints, a thick purple outline)
They are drawn translucent (a see through sheet).
As a symbol, 👻 draws a sheet ghost, with `seed` as the variant.
"""
import math

from kaomojilang.artlib import ArtSvg

TAU = 2 * math.pi
TINT = {"grime": ["#d8dedb", "#d6c8cf", "#c6d8cc", "#c4d2dc", "#cfc8dc", "#dcd6b8"], "acid": ["#ffffff", "#ffc8e6", "#b8ffe0", "#b8e8ff", "#e0ccff", "#fff0a0"]}
OUT = {"grime": "#14151a", "acid": "#2a1a3a"}


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def _body(top, base, left, right, phase, amp, fill, out, op):
    n = 10
    pts = "".join(f" L{f(right - (right - left) * i / n)} {f(base + amp * math.sin(TAU * phase * 2 + i * 1.3) + (amp if i % 2 else 0))}" for i in range(n + 1))
    mid = (left + right) / 2
    d = f"M{f(left)} {f(base)} L{f(left)} {f(top + 30)} Q{f(left)} {f(top)} {f(mid)} {f(top)} Q{f(right)} {f(top)} {f(right)} {f(top + 30)} L{f(right)} {f(base)}{pts} Z"
    return f'<path d="{d}" fill="{fill}" fill-opacity="{op}" stroke="{out}" stroke-width="2.6" stroke-linejoin="round"/>'


def ghost(kind="sheet", phase=0.0, variant=0, style="grime"):
    out = OUT[style]
    fill = TINT[style][variant % 6]
    acid = style == "acid"
    dy = math.sin(TAU * phase) * 4
    o = []
    if kind in ("sheet", "grin"):
        o.append(f'<g transform="translate(0 {f(dy)})">')
        o.append(_body(10, 82, 14, 66, phase, 2.2, fill, out, 0.82 if acid else 0.72))
        sway = math.sin(TAU * phase) * 3
        for side in (-1, 1):
            ax = 40 + side * 26
            o.append(f'<path d="M{f(40 + side * 20)} 54 Q{f(ax + side * 8)} {f(58 + sway * side)} {f(ax + side * 12)} {f(70 - sway * side)}" fill="none" stroke="{out}" stroke-width="7.6" stroke-linecap="round"/><path d="M{f(40 + side * 20)} 54 Q{f(ax + side * 8)} {f(58 + sway * side)} {f(ax + side * 12)} {f(70 - sway * side)}" fill="none" stroke="{fill}" stroke-width="4.4" stroke-linecap="round" opacity="0.9"/>')
        o.append(f'<ellipse cx="30" cy="36" rx="5" ry="{f(7 + math.sin(TAU * phase * 2) * 0.8)}" fill="{out}"/><ellipse cx="50" cy="36" rx="5" ry="{f(7 + math.sin(TAU * phase * 2) * 0.8)}" fill="{out}"/>')
        if kind == "sheet":
            o.append(f'<ellipse cx="40" cy="54" rx="{f(5 + 1.5 * math.sin(TAU * phase * 2))}" ry="{f(7 + 2 * math.sin(TAU * phase * 2))}" fill="{out}"/>')
        else:
            w = 18
            q = f"M{40 - w} 52 Q40 {f(70 + 2 * math.sin(TAU * phase * 2))} {40 + w} 52"
            o.append(f'<path d="{q}" fill="none" stroke="{out}" stroke-width="7" stroke-linecap="round"/><path d="{q}" fill="none" stroke="#fffbe8" stroke-width="4.2" stroke-dasharray="3 1"/>')
        o.append("</g>")
    elif kind == "wisp":
        for i in range(7, 0, -1):
            u = i / 7
            x = 40 + math.sin(TAU * phase * 2 - i * 0.9) * 10 * u + (i * 3)
            y = 34 + i * 8 + dy * u
            o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(13 - i * 1.5)}" fill="{fill}" fill-opacity="{f(0.78 - i * 0.07)}" stroke="{out}" stroke-width="{f(2.4 - i * 0.2)}"/>')
        hx, hy = 40, 30 + dy
        o.append(f'<circle cx="{hx}" cy="{f(hy)}" r="17" fill="{fill}" fill-opacity="0.85" stroke="{out}" stroke-width="2.6"/>')
        o.append(f'<ellipse cx="33" cy="{f(hy - 2)}" rx="3.6" ry="5.4" fill="{out}"/><ellipse cx="47" cy="{f(hy - 2)}" rx="3.6" ry="5.4" fill="{out}"/><path d="M33 {f(hy + 8)} Q40 {f(hy + 14)} 47 {f(hy + 8)}" fill="none" stroke="{out}" stroke-width="2.4" stroke-linecap="round"/>')
    else:                                                                              # skull
        sy = 40 + dy
        for k in range(3):
            fl = math.sin(TAU * phase * 3 + k * 2.1)
            x = 28 + k * 12
            o.append(f'<path d="M{x - 5} {f(sy - 14)} Q{x - 6 + fl * 2} {f(sy - 26 - 6 * (1 + fl) * (1 if k == 1 else 0.6))} {f(x + fl * 3)} {f(sy - 36 - 4 * fl)} Q{x + 6} {f(sy - 24)} {x + 5} {f(sy - 14)} Z" fill="{"#7dff6a" if acid else "#6adf5a"}" fill-opacity="0.8" stroke="{out}" stroke-width="1.6" stroke-linejoin="round"/>')
        o.append(f'<path d="M20 {f(sy)} Q20 {f(sy - 22)} 40 {f(sy - 22)} Q60 {f(sy - 22)} 60 {f(sy)} Q60 {f(sy + 10)} 52 {f(sy + 14)} L52 {f(sy + 26)} L28 {f(sy + 26)} L28 {f(sy + 14)} Q20 {f(sy + 10)} 20 {f(sy)} Z" fill="{fill}" stroke="{out}" stroke-width="2.6" stroke-linejoin="round"/>')
        glow = 0.6 + 0.4 * math.sin(TAU * phase * 3)
        for ex in (31, 49):
            o.append(f'<circle cx="{ex}" cy="{f(sy)}" r="7.4" fill="{out}"/><circle cx="{ex}" cy="{f(sy)}" r="{f(2.6 + 2.6 * glow)}" fill="#7dff6a"/>')
        o.append(f'<path d="M38 {f(sy + 8)} l-2.4 5 l4.8 0 Z" fill="{out}"/><path d="M30 {f(sy + 20)} l20 0" stroke="{out}" stroke-width="1.6" stroke-dasharray="3 3"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 100" data-size="4,5">{"".join(o)}</svg>'


def generate(seed):
    return ArtSvg(ghost("sheet", 0.0, seed or 0), "👻")
