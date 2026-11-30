"""🧪 Lab glassware: bubbling flasks, beakers, a rack of test tubes and a specimen tank (phase 0..1 loops; bubbles rise once per loop).

`glass(kind, phase, variant, style)`  an SVG text.
  kind   "flask" (an Erlenmeyer flask with vapour; viewBox 0 0 80 100, data-size 4 x 5), "beaker" (a graduated beaker; 0 0 80 100, 4 x 5),
         "tubes" (a rack of five test tubes; 0 0 120 90, 6 x 4.5), "tank" (a specimen tank with a tentacled thing floating in it; 0 0 100 120, 5 x 6)
  variant 0..5: the colour of the liquid (green, yellow, cyan, red, violet, milky)
  style  "grime" (stained glass, a near black outline, murky liquids) or "acid" (candy liquids, a thick purple outline)
As a symbol, 🧪 draws a flask, with `seed` as the variant.
"""
import math

from kaomojilang.artlib import ArtSvg

TAU = 2 * math.pi
LIQ = {"grime": ["#6adf5a", "#d8c030", "#4ab8d8", "#c85a3a", "#a05ad8", "#d8d8c0"], "acid": ["#7dff6a", "#ffe45a", "#3cdcff", "#ff4f87", "#b78aff", "#ffffff"]}
ST = {"grime": dict(out="#14151a", metal="#6a7078", dark="#3a3f46", glass="#d8ece8"), "acid": dict(out="#2a1a3a", metal="#d9c7ff", dark="#b39ae8", glass="#f0fbff")}


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def _bubbles(x0, x1, y0, y1, phase, n, liq, out, sw=1.2):
    o = []
    for k in range(n):
        u = (phase + k / n) % 1.0
        x = x0 + (x1 - x0) * ((k * 0.618) % 1) + math.sin(TAU * (phase * 2 + k / n)) * 1.6
        y = y0 - (y0 - y1) * u
        r = 1.6 + (k % 3) * 0.9
        o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="#ffffff" fill-opacity="0.55" stroke="{out}" stroke-width="{sw}"/>')
    return "".join(o)


def glass(kind="flask", phase=0.0, variant=0, style="grime"):
    S = ST[style]
    out = S["out"]
    liq = LIQ[style][variant % 6]
    w = math.sin(TAU * phase * 2)
    o = []
    if kind == "flask":
        ly = 64 + w * 1.2
        o.append(f'<path d="M19.2 {f(ly)} Q30 {f(ly - 3 * w)} 40 {f(ly)} Q50 {f(ly + 3 * w)} 60.8 {f(ly)} L70 86 Q72 94 62 94 L18 94 Q8 94 10 86 Z" fill="{liq}" stroke="none"/>')
        o.append(_bubbles(18, 62, 90, 66, phase, 7, liq, out))
        o.append(f'<path d="M30 10 L30 38 L10 86 Q8 94 18 94 L62 94 Q72 94 70 86 L50 38 L50 10 Z" fill="{S["glass"]}" fill-opacity="0.28" stroke="{out}" stroke-width="2.6" stroke-linejoin="round"/><rect x="27" y="6" width="26" height="6" rx="2" fill="{S["glass"]}" fill-opacity="0.4" stroke="{out}" stroke-width="2.4"/>')
        o.append(f'<path d="M36 44 L24 78" stroke="#fff" stroke-width="2" stroke-linecap="round" opacity="0.6"/>')
        for k in range(4):                                                                # vapour
            u = (phase + k / 4) % 1.0
            o.append(f'<circle cx="{f(40 + math.sin(TAU * (phase * 2 + k / 4)) * 5)}" cy="{f(8 - u * 8)}" r="{f(2 + u * 3)}" fill="{liq}" fill-opacity="{f(0.6 * (1 - u))}"/>')
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 100" data-size="4,5">{"".join(o)}</svg>'
    if kind == "beaker":
        ly = 40 + w * 1.0
        o.append(f'<path d="M20 {f(ly)} Q30 {f(ly - 2 * w)} 40 {f(ly)} Q50 {f(ly + 2 * w)} 60 {f(ly)} L60 90 L20 90 Z" fill="{liq}"/>')
        o.append(_bubbles(22, 58, 86, 44, phase, 8, liq, out))
        o.append(f'<path d="M16 16 L20 90 Q20 94 24 94 L56 94 Q60 94 60 90 L64 16" fill="{S["glass"]}" fill-opacity="0.28" stroke="{out}" stroke-width="2.6" stroke-linejoin="round"/><path d="M12 16 L68 16" stroke="{out}" stroke-width="3" stroke-linecap="round"/>')
        for k in range(5):
            o.append(f'<line x1="20" y1="{30 + k * 11}" x2="{26 + (k % 2) * 4}" y2="{30 + k * 11}" stroke="{out}" stroke-width="1.6"/>')
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 100" data-size="4,5">{"".join(o)}</svg>'
    if kind == "tubes":
        o.append(f'<rect x="6" y="60" width="108" height="8" rx="2" fill="{S["metal"]}" stroke="{out}" stroke-width="2.4"/><rect x="10" y="68" width="6" height="18" fill="{S["dark"]}" stroke="{out}" stroke-width="2"/><rect x="104" y="68" width="6" height="18" fill="{S["dark"]}" stroke="{out}" stroke-width="2"/>')
        cols = [LIQ[style][(variant + k) % 6] for k in range(5)]
        for k in range(5):
            x = 20 + k * 20
            lv = 28 + (k * 7 + variant * 3) % 18 + (w * 1.0 if k % 2 else 0)
            o.append(f'<path d="M{x - 6} {f(lv)} L{x - 6} 58 Q{x} 66 {x + 6} 58 L{x + 6} {f(lv)} Z" fill="{cols[k]}"/>')
            if k % 2 == 0:
                o.append(_bubbles(x - 3, x + 3, 58, lv + 2, phase + k * 0.13, 3, cols[k], out, 1))
            o.append(f'<path d="M{x - 7} 14 L{x - 7} 58 Q{x} 68 {x + 7} 58 L{x + 7} 14" fill="{S["glass"]}" fill-opacity="0.25" stroke="{out}" stroke-width="2.2" stroke-linejoin="round"/><line x1="{x - 8}" y1="14" x2="{x + 8}" y2="14" stroke="{out}" stroke-width="2.6" stroke-linecap="round"/>')
        o.append(f'<rect x="6" y="52" width="108" height="6" rx="2" fill="{S["metal"]}" stroke="{out}" stroke-width="2.4" opacity="0.95"/>')
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 90" data-size="6,4.5">{"".join(o)}</svg>'
    o.append(f'<rect x="8" y="104" width="84" height="10" fill="{S["dark"]}" stroke="{out}" stroke-width="2.4"/>')
    o.append(f'<rect x="14" y="14" width="72" height="92" fill="{liq}" fill-opacity="0.55" stroke="none"/>')
    cx, cy = 50, 60 + math.sin(TAU * phase) * 5
    for k in range(5):
        a = TAU * k / 5
        wv = math.sin(TAU * phase * 2 + k)
        x1, y1 = cx + math.cos(a + 0.4) * 22 + wv * 5, cy + 12 + abs(math.sin(a)) * 20 + wv * 2
        o.append(f'<path d="M{f(cx + math.cos(a) * 8)} {f(cy + 6)} Q{f((cx + x1) / 2 + wv * 6)} {f(cy + 28)} {f(x1)} {f(y1 + 6)}" fill="none" stroke="{out}" stroke-width="5.4" stroke-linecap="round"/><path d="M{f(cx + math.cos(a) * 8)} {f(cy + 6)} Q{f((cx + x1) / 2 + wv * 6)} {f(cy + 28)} {f(x1)} {f(y1 + 6)}" fill="none" stroke="#ff8fc7" stroke-width="2.8" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="{cx}" cy="{f(cy)}" rx="17" ry="14" fill="#ff8fc7" stroke="{out}" stroke-width="2.4"/><circle cx="43" cy="{f(cy - 3)}" r="4" fill="#fff" stroke="{out}" stroke-width="1.4"/><circle cx="57" cy="{f(cy - 3)}" r="4" fill="#fff" stroke="{out}" stroke-width="1.4"/><circle cx="{f(43 + w)}" cy="{f(cy - 3)}" r="1.6" fill="{out}"/><circle cx="{f(57 + w)}" cy="{f(cy - 3)}" r="1.6" fill="{out}"/>')
    o.append(_bubbles(18, 82, 100, 20, phase, 9, liq, out))
    o.append(f'<rect x="14" y="14" width="72" height="92" fill="none" stroke="{out}" stroke-width="3"/><path d="M20 22 L20 60" stroke="#fff" stroke-width="2.4" stroke-linecap="round" opacity="0.6"/><rect x="10" y="8" width="80" height="8" fill="{S["metal"]}" stroke="{out}" stroke-width="2.4"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 120" data-size="5,6">{"".join(o)}</svg>'


def generate(seed):
    return ArtSvg(glass("flask", 0.0, seed or 0), "🧪")
