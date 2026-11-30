"""A contact sheet of the music-video assets of artlib/ (the generators with a `kind`, a `style` and a `phase`), to see what there is.

    python3 artlib_sheet.py sheet.png                 every family, both looks, one moment of the loop
    python3 artlib_sheet.py sheet.png --phase 0.6     another moment
    python3 artlib_sheet.py sheet.png --only 📺 🔥     some families
    python3 artlib_sheet.py loop.gif --only 🐀 --gif   a family's loop, as an animated gif (12 frames)

Needs cairosvg and Pillow.
"""
import argparse
import importlib.util
import io
import os
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.join(os.path.dirname(HERE), "artlib")
sys.path.insert(0, HERE)

# symbol -> (function, [(label, kwargs)]) : what to draw for each family
FAMILIES = {
    "📺": ("tv", [(k, dict(kind=k)) for k in ("static", "bars", "face", "scope", "text", "off")]),
    "💿": ("deck", [("decks", dict(hands=True))]),
    "📼": ("reel", [("reel", {})]),
    "⚙": ("machine", [(k, dict(kind=k)) for k in ("gears", "piston", "conveyor", "fan")]),
    "💡": ("lamp", [(k, dict(kind=k)) for k in ("bulb", "strobe", "mover")] + [(f"neon{v}", dict(kind="neon", variant=v)) for v in range(6)]),
    "🐀": ("vermin", [(k, dict(kind=k)) for k in ("rat", "roach", "flies")]),
    "🔥": ("fire", [(k, dict(kind=k)) for k in ("barrel", "torch", "candle", "pile")]),
    "🏭": ("skyline", [("skyline", {})]),
    "😁": ("person", [(k, dict(kind=k, variant=v, mud=m)) for k, v, m in (("suit", 0, 0), ("leather", 1, 0.7), ("hoodie", 3, 0), ("dress", 5, 0.7))]),
    "🪦": ("grave", [(k, dict(kind=k)) for k in ("round", "cross", "obelisk", "angel", "mound")]),
    "👻": ("ghost", [(k, dict(kind=k)) for k in ("sheet", "wisp", "skull", "grin")]),
    "🧟": ("zombie", [(k, dict(kind=k)) for k in ("walk", "lurch", "rise", "crawl")]),
    "🦇": ("bats", [(k, dict(kind=k)) for k in ("one", "swarm", "moon")]),
    "🌳": ("dead", [(k, dict(kind=k)) for k in ("tree", "fence", "gate", "lantern")]),
    "🧪": ("glass", [(k, dict(kind=k)) for k in ("flask", "beaker", "tubes", "tank")]),
    "🧬": ("helix", [(k, dict(kind=k)) for k in ("dna", "cell", "virus", "molecule")]),
    "🔬": ("scope", [(k, dict(kind=k)) for k in ("microscope", "petri", "jar", "view")]),
    "⚛": ("reactor", [(k, dict(kind=k)) for k in ("atom", "core", "tesla", "portal")]),
    "🥼": ("scientist", [(k, dict(kind=k, variant=v)) for k, v in (("coat", 0), ("hazmat", 1), ("mad", 3), ("android", 4))]),
    "🚨": ("alarm", [(k, dict(kind=k)) for k in ("siren", "hazard", "console", "screen")]),
    "🤖": ("robot", [(k, dict(kind=k)) for k in ("arm", "drone", "walker", "head")]),
    "👄": ("mouth", [(k, dict(kind=k)) for k in ("grin", "sing", "lick", "chew")]),
    "👁": ("eye", [(k, dict(kind=k)) for k in ("close", "machine", "flip")]),
    "🛸": ("ufo", [(k, dict(kind=k)) for k in ("saucer", "mother", "beam")] + [("abduct-" + w, dict(kind="abduct", who=w)) for w in ("cow", "person", "bale")]),
    "👽": ("alien", [(k, dict(kind=k, variant=v)) for k, v in (("grey", 0), ("tall", 2), ("blob", 1), ("cyclops", 3))]),
    "🐄": ("cow", [(k, dict(kind=k)) for k in ("stand", "dance", "float")]),
    "🌽": ("farm", [(k, dict(kind=k)) for k in ("corn", "barn", "windmill", "silo", "scarecrow", "circle")]),
    "🍔": ("fate", [(k, dict(kind=k)) for k in ("probe", "tank", "mill", "clone", "party", "orbit")]),
    "🌌": ("sky", [(k, dict(kind=k)) for k in ("stars", "planet", "galaxy", "nebula")]),
    "🌀": ("hypno", [(k, dict(kind=k)) for k in ("tunnel", "spiral", "sunburst", "glitch", "grid", "checker")]),
}


def load(symbol):
    path = os.path.join(ART, symbol + ".py")
    spec = importlib.util.spec_from_file_location("artlib_" + str(ord(symbol[0])), path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def render(svg, height):
    import cairosvg
    from PIL import Image
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode("utf-8"), output_height=height))).convert("RGBA")


def cells(symbol, phase, styles=("grime", "acid")):
    mod = load(symbol)
    fn, kinds = FAMILIES[symbol]
    out = []
    for st in styles:
        for label, kw in kinds:
            args = dict(kw)
            args.setdefault("phase", phase)
            if symbol != "😁" or True:
                try:
                    svg = getattr(mod, fn)(style=st, **args)
                except TypeError:
                    svg = getattr(mod, fn)(**args)
            out.append((f"{symbol} {label} {st}", svg))
    return out


def sheet(symbols, phase, path, height=150):
    from PIL import Image, ImageDraw
    rows = []
    for s in symbols:
        rows.append([(lab, render(svg, height if s not in ("🏭", "🌀", "🦇", "👄", "👁", "🌌", "🍔") else height // 2)) for lab, svg in cells(s, phase)])
    W = 1600
    imgs = []
    for row in rows:
        x, y, line_h, placed = 6, 4, 0, []
        for lab, im in row:
            if x + im.width + 6 > W:
                x, y, line_h = 6, y + line_h + 16, 0
            placed.append((x, y, lab, im))
            x += im.width + 10
            line_h = max(line_h, im.height)
        imgs.append((placed, y + line_h + 20))
    H = sum(h for _, h in imgs) + 4
    canvas = Image.new("RGBA", (W, H), "#4a4a52")
    d = ImageDraw.Draw(canvas)
    yoff = 0
    for placed, h in imgs:
        for x, y, lab, im in placed:
            canvas.paste(im, (x, yoff + y), im)
            d.text((x, yoff + y + im.height + 2), lab.split(" ", 1)[1], fill="#d8d8e0")
        yoff += h
    canvas.convert("RGB").save(path)


def gif(symbol, path, frames=12, height=200):
    from PIL import Image
    imgs = []
    for k in range(frames):
        cs = cells(symbol, k / frames)
        row = [render(svg, height) for _, svg in cs]
        W = sum(i.width + 8 for i in row)
        c = Image.new("RGBA", (min(W, 1800), height + 8), "#4a4a52")
        x = 4
        for i in row:
            if x + i.width < 1800:
                c.paste(i, (x, 4), i)
            x += i.width + 8
        imgs.append(c.convert("P", palette=Image.ADAPTIVE))
    imgs[0].save(path, save_all=True, append_images=imgs[1:], duration=int(1000 / 12), loop=0)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("out")
    ap.add_argument("--phase", type=float, default=0.3)
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--gif", action="store_true")
    a = ap.parse_args()
    syms = a.only or list(FAMILIES)
    if a.gif:
        gif(syms[0], a.out)
    else:
        sheet(syms, a.phase, a.out)
    print("wrote", a.out)
