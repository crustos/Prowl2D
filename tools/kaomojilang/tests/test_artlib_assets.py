"""The music-video assets of artlib/ (📺 💿 📼 ⚙ 💡 🐀 🔥 🏭 😁 🌀 🪦 👻 🧟 🦇 🌳 🧪 🧬 🔬 ⚛ 🥼 🚨 🤖 👄 👁 🛸 👽 🐄 🌽 🌌 🍔 and the older 💩 👯 🎛 🔊): valid SVG, sized, deterministic, animated, light enough for a crowd."""
import importlib.util
import os
import sys
import xml.etree.ElementTree as ET

import pytest

sys.dont_write_bytecode = True
ART = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))), "artlib")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "kaomojilang", ".."))
ALLOWED = {"svg", "g", "path", "circle", "ellipse", "rect", "line", "polyline", "polygon", "text"}

# symbol -> (function, [kwargs of each thing to draw], does it move when the phase changes?)
CASES = {
    "📺": ("tv", [dict(kind=k, style=s) for k in ("static", "bars", "face", "scope", "text", "off") for s in ("grime", "acid")], True),
    "💿": ("deck", [dict(style=s, hands=h) for s in ("grime", "acid") for h in (False, True)], True),
    "📼": ("reel", [dict(style=s) for s in ("grime", "acid")], True),
    "⚙": ("machine", [dict(kind=k, style=s) for k in ("gears", "piston", "conveyor", "fan") for s in ("grime", "acid")], True),
    "💡": ("lamp", [dict(kind=k, style=s) for k in ("bulb", "strobe", "mover", "neon") for s in ("grime", "acid")], True),
    "🐀": ("vermin", [dict(kind=k, style=s) for k in ("rat", "roach", "flies") for s in ("grime", "acid")], True),
    "🔥": ("fire", [dict(kind=k, style=s) for k in ("barrel", "torch", "candle", "pile") for s in ("grime", "acid")], True),
    "🏭": ("skyline", [dict(style=s) for s in ("grime", "acid")], True),
    "😁": ("person", [dict(kind=k, mud=m, style=s) for k in ("suit", "leather", "hoodie", "dress") for m in (0, 0.8) for s in ("grime", "acid")], True),
    "🪦": ("grave", [dict(kind=k, style=s) for k in ("round", "cross", "obelisk", "angel", "mound") for s in ("grime", "acid")], True),
    "👻": ("ghost", [dict(kind=k, style=s) for k in ("sheet", "wisp", "skull", "grin") for s in ("grime", "acid")], True),
    "🧟": ("zombie", [dict(kind=k, style=s) for k in ("walk", "lurch", "rise", "crawl") for s in ("grime", "acid")], True),
    "🦇": ("bats", [dict(kind=k, style=s) for k in ("one", "swarm", "moon") for s in ("grime", "acid")], True),
    "🌳": ("dead", [dict(kind=k, style=s) for k in ("tree", "fence", "gate", "lantern") for s in ("grime", "acid")], True),
    "🧪": ("glass", [dict(kind=k, style=s) for k in ("flask", "beaker", "tubes", "tank") for s in ("grime", "acid")], True),
    "🧬": ("helix", [dict(kind=k, style=s) for k in ("dna", "cell", "virus", "molecule") for s in ("grime", "acid")], True),
    "🔬": ("scope", [dict(kind=k, style=s) for k in ("microscope", "petri", "jar", "view") for s in ("grime", "acid")], True),
    "⚛": ("reactor", [dict(kind=k, style=s) for k in ("atom", "core", "tesla", "portal") for s in ("grime", "acid")], True),
    "🥼": ("scientist", [dict(kind=k, style=s) for k in ("coat", "hazmat", "mad", "android") for s in ("grime", "acid")], True),
    "🚨": ("alarm", [dict(kind=k, style=s) for k in ("siren", "hazard", "console", "screen") for s in ("grime", "acid")], True),
    "🤖": ("robot", [dict(kind=k, style=s) for k in ("arm", "drone", "walker", "head") for s in ("grime", "acid")], True),
    "👄": ("mouth", [dict(kind=k, style=s) for k in ("grin", "sing", "lick", "chew") for s in ("grime", "acid")], True),
    "👁": ("eye", [dict(kind=k, style=s) for k in ("close", "machine", "flip") for s in ("grime", "acid")], True),
    "🛸": ("ufo", [dict(kind=k, style=s) for k in ("saucer", "mother", "beam") for s in ("grime", "acid")] + [dict(kind="abduct", who=w, style=s) for w in ("cow", "person", "bale") for s in ("grime", "acid")], True),
    "👽": ("alien", [dict(kind=k, style=s) for k in ("grey", "tall", "blob", "cyclops") for s in ("grime", "acid")], True),
    "🐄": ("cow", [dict(kind=k, style=s) for k in ("stand", "dance", "float") for s in ("grime", "acid")], True),
    "🌽": ("farm", [dict(kind=k, style=s) for k in ("corn", "barn", "windmill", "silo", "scarecrow", "circle") for s in ("grime", "acid")], True),
    "🍔": ("fate", [dict(kind=k, style=s) for k in ("probe", "tank", "mill", "clone", "party", "orbit") for s in ("grime", "acid")], True),
    "🌌": ("sky", [dict(kind=k, style=s) for k in ("stars", "planet", "galaxy", "nebula") for s in ("grime", "acid")], True),
    "🌀": ("hypno", [dict(kind=k) for k in ("tunnel", "spiral", "sunburst", "glitch", "grid", "checker")], True),
}
BUDGET = {"📺": 150, "💿": 170, "📼": 120, "⚙": 120, "💡": 90, "🐀": 60, "🔥": 80, "🏭": 700, "😁": 130, "🌀": 120, "🪦": 60, "👻": 50, "🧟": 90, "🦇": 160, "🌳": 80, "🧪": 90, "🧬": 90, "🔬": 80, "⚛": 60, "🥼": 70, "🚨": 70, "🤖": 60, "👄": 70, "👁": 90, "🛸": 90, "👽": 70, "🐄": 50, "🌽": 80, "🌌": 90, "🍔": 150}


def load(symbol):
    spec = importlib.util.spec_from_file_location("art_" + str(ord(symbol[0])), os.path.join(ART, symbol + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.mark.parametrize("symbol", sorted(CASES))
def test_valid_sized_deterministic_and_inside_the_supported_elements(symbol):
    fn, cases, _ = CASES[symbol]
    mod = load(symbol)
    for kw in cases:
        a = getattr(mod, fn)(phase=0.3, **kw)
        assert a == getattr(mod, fn)(phase=0.3, **kw), kw                       # the same call, the same drawing
        root = ET.fromstring(a)
        assert root.get("viewBox") and root.get("data-size"), kw
        tags = {e.tag.split("}")[-1] for e in root.iter()}
        assert tags <= ALLOWED, (kw, tags - ALLOWED)
        assert not any(e.get("id") for e in root.iter()), kw                    # ids would collide when tiles share a page


@pytest.mark.parametrize("symbol", sorted(CASES))
def test_they_move(symbol):
    fn, cases, moves = CASES[symbol]
    mod = load(symbol)
    for kw in cases:
        frames = {getattr(mod, fn)(phase=k / 12, **kw) for k in range(12)}
        assert len(frames) > 1, kw


@pytest.mark.parametrize("symbol", sorted(CASES))
def test_light_enough_for_a_crowd(symbol):
    fn, cases, _ = CASES[symbol]
    mod = load(symbol)
    worst = max(sum(1 for _ in ET.fromstring(getattr(mod, fn)(phase=0.4, **kw)).iter()) for kw in cases)
    assert worst <= BUDGET[symbol], (symbol, worst)


def test_the_machines_loop_without_a_jump():
    """The machines turn a whole number of times: the picture at the end of the loop is the picture at the start (compared as pixels, so the order of a polygon's points does not matter)."""
    cairosvg = pytest.importorskip("cairosvg")
    mod = load("⚙")
    for kind in ("gears", "piston", "conveyor", "fan"):
        a, b = (cairosvg.svg2png(bytestring=mod.machine(kind, p).encode(), output_width=120) for p in (0.0, 1.0))
        assert a == b, kind


def test_every_symbol_has_a_default_generate():
    from kaomojilang.artlib import ArtSvg
    for symbol in CASES:
        art = load(symbol).generate(1)
        assert isinstance(art, ArtSvg) and "<svg" in art.text


def test_the_girls_and_the_person_faces_have_close_ups_and_overlays():
    girls = load("👯")
    assert ET.fromstring(girls.face(1, 0.5)).get("viewBox")
    assert "<path" in girls.mud_over(220, 160, 3, 1.0, "cap")
    face = load("😁").face(2, 0.8, False, 0.5, True, 0.6)
    assert ET.fromstring(face).get("viewBox")
