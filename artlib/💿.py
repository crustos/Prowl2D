"""💿 DJ decks: two turntables and a mixer, spinning, scratching (phase 0..1 loops; 12 to 16 frames).

`deck(phase, variant, style, hands)`  an SVG text, viewBox 0 0 280 120, data-size 14 x 6 cells.
  The platters turn (33 rpm on the left, a faster one on the right), the tonearms sit in the grooves, the mixer has two channel faders, an EQ of knobs, a crossfader that
  slides from side to side, a row of level LEDs. `hands=True`: two hands, the left one scratching the record back and forth, the right one on the crossfader.
  style "grime" (black steel, scratched, rust) or "acid" (candy colours, thick purple outline); variant 0..5: the record labels.
As a symbol, 💿 draws the decks, with `seed` as the variant.
"""
import math
import random

from kaomojilang.artlib import ArtSvg

TAU = 2 * math.pi
ST = {"grime": dict(out="#14151a", body="#2d3036", plate="#3d414a", vinyl="#0c0c10", groove="#25252c", metal="#a0a6b0", dirt="#4a3018", hand="#4a3018"),
      "acid": dict(out="#2a1a3a", body="#ff8fc7", plate="#ffd0e8", vinyl="#2a1a3a", groove="#4d3566", metal="#e8e0ff", dirt="#8a4fff", hand="#7ee8b5")}
LABELS = ["#ff4f87", "#ffd84a", "#3cdcff", "#9cff7a", "#c7a3ff", "#ff9a4a"]


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def _platter(cx, cy, r, rot, S, label, variant):
    o = [f'<rect x="{f(cx - r - 8)}" y="{f(cy - r - 8)}" width="{f(2 * r + 16)}" height="{f(2 * r + 16)}" rx="6" fill="{S["plate"]}" stroke="{S["out"]}" stroke-width="2.4"/>',
         f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="{S["vinyl"]}" stroke="{S["out"]}" stroke-width="2"/>']
    for k in (0.9, 0.78, 0.66, 0.54):
        o.append(f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r * k)}" fill="none" stroke="{S["groove"]}" stroke-width="1.2"/>')
    o.append(f'<g transform="rotate({f(rot)} {f(cx)} {f(cy)})"><circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r * 0.36)}" fill="{label}" stroke="{S["out"]}" stroke-width="1.6"/>'
             f'<path d="M{f(cx)} {f(cy - r * 0.33)} L{f(cx + r * 0.1)} {f(cy)} L{f(cx - r * 0.1)} {f(cy)} Z" fill="{S["out"]}" opacity="0.6"/><line x1="{f(cx - r * 0.8)}" y1="{f(cy)}" x2="{f(cx - r * 0.45)}" y2="{f(cy)}" stroke="{S["metal"]}" stroke-width="1.6" opacity="0.7"/>'
             f'<circle cx="{f(cx)}" cy="{f(cy)}" r="2.2" fill="{S["metal"]}"/></g>')
    o.append(f'<circle cx="{f(cx + r * 0.2)}" cy="{f(cy - r * 0.5)}" r="{f(r * 0.45)}" fill="#ffffff" opacity="0.06"/>')
    return "".join(o)


def _arm(cx, cy, r, S):
    px, py = cx + r + 4, cy - r + 4
    return (f'<circle cx="{f(px)}" cy="{f(py)}" r="6" fill="{S["metal"]}" stroke="{S["out"]}" stroke-width="2"/>'
            f'<path d="M{f(px)} {f(py)} L{f(cx + r * 0.2)} {f(cy + r * 0.62)}" stroke="{S["out"]}" stroke-width="5" stroke-linecap="round"/><path d="M{f(px)} {f(py)} L{f(cx + r * 0.2)} {f(cy + r * 0.62)}" stroke="{S["metal"]}" stroke-width="2.6" stroke-linecap="round"/>'
            f'<rect x="{f(cx + r * 0.2 - 4)}" y="{f(cy + r * 0.62 - 3)}" width="8" height="6" rx="1.5" fill="{S["out"]}"/>')


def _hand(x, y, rot, S):
    fingers = "".join(f'<line x1="{f((i - 1.5) * 3.4)}" y1="3" x2="{f((i - 1.5) * 4.2)}" y2="{f(12 - (2 if i in (0, 3) else 0))}" stroke="{S["out"]}" stroke-width="5.2" stroke-linecap="round"/><line x1="{f((i - 1.5) * 3.4)}" y1="3" x2="{f((i - 1.5) * 4.2)}" y2="{f(12 - (2 if i in (0, 3) else 0))}" stroke="{S["hand"]}" stroke-width="3.2" stroke-linecap="round"/>' for i in range(4))
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(rot)})">{fingers}<ellipse cx="0" cy="2" rx="8" ry="6.4" fill="{S["hand"]}" stroke="{S["out"]}" stroke-width="1.8"/></g>'


def deck(phase=0.0, variant=0, style="grime", hands=False):
    S = ST[style]
    o = [f'<rect x="2" y="6" width="276" height="108" rx="8" fill="{S["body"]}" stroke="{S["out"]}" stroke-width="3"/>']
    scratch = math.sin(TAU * phase * 2) * 28
    o.append(_platter(62, 60, 44, phase * 360 * 1 + (scratch if hands else 0), S, LABELS[variant % 6], variant))
    o.append(_platter(218, 60, 44, phase * 360 * 2, S, LABELS[(variant + 2) % 6], variant))
    o.append(_arm(62, 60, 44, S) + _arm(218, 60, 44, S))
    # the mixer
    o.append(f'<rect x="112" y="14" width="56" height="92" rx="4" fill="{S["plate"]}" stroke="{S["out"]}" stroke-width="2.2"/>')
    for k in range(6):
        kx, ky = 124 + (k % 2) * 32, 28 + (k // 2) * 16
        a = math.radians(-135 + 270 * (0.5 + 0.45 * math.sin(TAU * (phase * (1 + k % 3) + k * 0.17))))
        o.append(f'<circle cx="{kx}" cy="{ky}" r="6" fill="{S["out"]}"/><circle cx="{kx}" cy="{ky}" r="4.6" fill="{S["metal"]}"/><line x1="{kx}" y1="{ky}" x2="{f(kx + 4.2 * math.cos(a))}" y2="{f(ky + 4.2 * math.sin(a))}" stroke="{S["out"]}" stroke-width="1.6" stroke-linecap="round"/>')
    for sx, lvl in ((122, 0.5 + 0.4 * math.sin(TAU * phase * 2)), (158, 0.5 + 0.4 * math.sin(TAU * phase * 2 + 2))):     # channel faders
        o.append(f'<rect x="{sx - 1.2}" y="76" width="2.4" height="22" rx="1" fill="{S["out"]}"/><rect x="{sx - 4}" y="{f(76 + (1 - lvl) * 18)}" width="8" height="5" rx="1" fill="{S["metal"]}" stroke="{S["out"]}" stroke-width="1"/>')
    for i in range(8):                                                       # level LEDs
        on = i < 2 + 5 * (0.5 + 0.5 * math.sin(TAU * phase * 3))
        o.append(f'<rect x="{f(135 + (i % 2) * 7)}" y="{f(96 - i * 3.4)}" width="5" height="2.4" fill="{["#46ff6a", "#46ff6a", "#46ff6a", "#46ff6a", "#ffe030", "#ffe030", "#ff3030", "#ff3030"][i] if on else "#3a2a2e"}"/>')
    cross = 140 + math.sin(TAU * phase * 2 + 1) * 14                         # the crossfader
    o.append(f'<rect x="124" y="102" width="32" height="2.6" rx="1" fill="{S["out"]}"/><rect x="{f(cross - 4)}" y="98" width="8" height="10" rx="1.5" fill="{S["metal"]}" stroke="{S["out"]}" stroke-width="1.2"/>')
    if style == "grime":
        for k in range(5):
            x0 = 20 + k * 52 + variant * 3 % 20
            o.append(f'<path d="M{x0} 112 l0 {4 + (k * 3 + variant) % 6}" stroke="{S["dirt"]}" stroke-width="2.4" stroke-linecap="round"/>')
    if hands:
        o.append(_hand(62 - 30 + scratch * 0.6, 60 + 4 + abs(scratch) * 0.05, 90 + scratch, S) + _hand(cross, 92, 180, S))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 280 124" data-size="14,6.2">{"".join(o)}</svg>'


def generate(seed):
    return ArtSvg(deck(0.0, seed or 0), "💿")
