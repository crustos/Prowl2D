"""👄 Close-ups of a mouth: lips and teeth working to a fast beat (phase 0..1 loops; the jaw makes `cycles` beats per loop, 4 by default: draw 16 frames).

`mouth(kind, phase, variant, style, cycles)`  an SVG text, viewBox 0 0 320 180 (the size of a close-up room), data-size 32 x 18 cells.
  kind   "grin" (a huge smile, the teeth clacking open and shut), "sing" (the lips round into an O and open wide, a tongue showing), "lick" (a grin held open and a tongue sweeping
         over the lips, side to side: Window Licker), "chew" (the jaw grinding sideways and open)
  variant 0..5: the colour of the lips (pink, orange, violet, cyan, lime, yellow); every third one has gold teeth
  style  "acid" (candy lips, white teeth, a thick purple outline) or "grime" (dull lips, stained teeth, a near black outline)
Lay mud over it with artlib/👯.py `mud_over(320, 180, seed, amount, True)` (a band dripping from the top).
As a symbol, 👄 draws a grin, with `seed` as the variant.
"""
import math

from kaomojilang.artlib import ArtSvg

TAU = 2 * math.pi
LIP = {"acid": [("#ff4f87", "#c81f5a"), ("#ff8a3c", "#c85a1a"), ("#b78aff", "#7a4ad8"), ("#3cdcff", "#1a9ac8"), ("#7dff6a", "#3aa83a"), ("#ffe45a", "#c8a81a")],
       "grime": [("#a8505a", "#7a2f3a"), ("#a8704a", "#7a4a2a"), ("#8a6a9a", "#5a4a7a"), ("#5a8a9a", "#3a5a6a"), ("#6a8a4a", "#4a6a2a"), ("#a89a4a", "#7a6a2a")]}
INK = {"acid": ("#2a1a3a", "#fffbe8", "#5a0e2e"), "grime": ("#14151a", "#d8d0a0", "#3a0a14")}


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def mouth(kind="grin", phase=0.0, variant=0, style="acid", cycles=4):
    out, tooth, cavity = INK[style]
    lip, lipd = LIP[style][variant % 6]
    b = 0.5 - 0.5 * math.cos(TAU * cycles * phase)
    sw = math.sin(TAU * phase * cycles / 2)
    cx, cy = 160, 92
    if kind == "grin":
        W, s, g, th, n, dx = 128, 24, 8 + 56 * b ** 0.7, 32, 11, 0.0
    elif kind == "sing":
        W, s, g, th, n, dx = 100 - 30 * b, 2, 10 + 84 * b ** 0.8, 24, 9, 0.0
    elif kind == "lick":
        W, s, g, th, n, dx = 124, 20, 54 + 5 * b, 30, 11, 0.0
    else:
        W, s, g, th, n, dx = 112, 10, 10 + 44 * b, 30, 10, 18 * sw

    def yc(t):
        return cy - s * t * t

    def yu(t):
        return yc(t) - g / 2 * (1 - t * t)

    def yl(t, off=0.0):
        return yc(t) + g / 2 * (1 - t * t)

    ts = [-1 + 0.1 * j for j in range(21)]
    o = []
    inner = " ".join(f"{f(cx + W * t)},{f(yu(t))}" for t in ts) + " " + " ".join(f"{f(cx + W * t + dx * (1 - t * t))},{f(yl(t))}" for t in reversed(ts))
    o.append(f'<polygon points="{inner}" fill="{cavity}" stroke="{out}" stroke-width="3" stroke-linejoin="round"/>')
    if kind in ("grin", "sing", "chew"):                                                 # the tongue lies in the mouth
        o.append(f'<ellipse cx="{f(cx + dx * 0.5)}" cy="{f(yc(0) + g * 0.2)}" rx="{f(W * 0.42)}" ry="{f(max(2.0, g * 0.3))}" fill="#ff6a8a" stroke="{out}" stroke-width="2"/>')
    tw = W * 1.8 / n
    ti = [(-0.9 + 1.8 * (i + 0.5) / n) for i in range(n)]
    for i, t in enumerate(ti):                                                           # the lower teeth
        h = th * 0.8 * (1 - 0.3 * t * t)
        x = cx + W * t + dx * (1 - t * t)
        o.append(f'<rect x="{f(x - tw / 2 + 0.6)}" y="{f(yl(t) - h)}" width="{f(tw - 1.2)}" height="{f(h + 3)}" rx="4" fill="{tooth}" stroke="{out}" stroke-width="2"/>')
    for i, t in enumerate(ti):                                                           # the upper teeth
        h = th * (1 - 0.35 * t * t)
        x = cx + W * t
        gold = variant % 3 == 0 and i in (n // 2 - 1, n // 2 + 1)
        o.append(f'<rect x="{f(x - tw / 2 + 0.6)}" y="{f(yu(t) - 3)}" width="{f(tw - 1.2)}" height="{f(h + 3)}" rx="4" fill="{"#ffd030" if gold else tooth}" stroke="{out}" stroke-width="2"/>')
    up = " ".join(f"{f(cx + W * t)},{f(yu(t) - 26 * (1 - 0.55 * t * t) + 6 * math.exp(-(t / 0.12) ** 2))}" for t in ts) + " " + " ".join(f"{f(cx + W * t)},{f(yu(t))}" for t in reversed(ts))
    lo = " ".join(f"{f(cx + W * t + dx * (1 - t * t))},{f(yl(t))}" for t in ts) + " " + " ".join(f"{f(cx + W * t + dx * (1 - t * t))},{f(yl(t) + 34 * (1 - 0.55 * t * t))}" for t in reversed(ts))
    if kind == "lick":                                                                     # the tongue, over the lips
        tx = cx + 92 * sw
        ty = yl(0) + 46 + 8 * abs(sw)
        o.append(f'<path d="M{cx - 6} {f(yl(0) - 12)} Q{f((cx + tx) / 2)} {f(yl(0) + 30)} {f(tx)} {f(ty)}" fill="none" stroke="{out}" stroke-width="40" stroke-linecap="round"/><path d="M{cx - 6} {f(yl(0) - 12)} Q{f((cx + tx) / 2)} {f(yl(0) + 30)} {f(tx)} {f(ty)}" fill="none" stroke="#ff6a8a" stroke-width="32" stroke-linecap="round"/><path d="M{cx - 6} {f(yl(0) - 12)} Q{f((cx + tx) / 2)} {f(yl(0) + 30)} {f(tx)} {f(ty)}" fill="none" stroke="#d83a62" stroke-width="3" stroke-linecap="round" opacity="0.7"/>')
    o.append(f'<polygon points="{up}" fill="{lip}" stroke="{out}" stroke-width="4" stroke-linejoin="round"/>')
    o.append(f'<polygon points="{lo}" fill="{lip}" stroke="{out}" stroke-width="4" stroke-linejoin="round"/>')
    if kind == "lick":                                                                     # the tongue lies over the lower lip too
        pass
    lines = "".join(f"M{f(cx + W * t)} {f(yu(t) - 20 * (1 - 0.55 * t * t))} l{f(-t * 2)} {f(12)}" for t in (-0.6, -0.3, 0.3, 0.6)) + "".join(f"M{f(cx + W * t + dx * (1 - t * t))} {f(yl(t) + 10)} l0 {f(18 * (1 - 0.55 * t * t))}" for t in (-0.55, -0.2, 0.2, 0.55))
    o.append(f'<path d="{lines}" fill="none" stroke="{lipd}" stroke-width="3" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="{f(cx - 24 + dx)}" cy="{f(yl(0) + 14)}" rx="26" ry="5" fill="#fff" opacity="0.5"/><ellipse cx="{f(cx + 30)}" cy="{f(yu(0) - 14)}" rx="14" ry="3" fill="#fff" opacity="0.4"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 180" data-size="32,18">{"".join(o)}</svg>'


def generate(seed):
    return ArtSvg(mouth("grin", 0.0, seed or 0), "👄")
