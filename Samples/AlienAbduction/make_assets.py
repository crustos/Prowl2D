"""Draws the frames of AlienAbduction into svg/ (run from this folder: python3 make_assets.py). Everything comes from artlib/ (the "acid" look) plus the mud of NIN2:

  🛸 saucers, the mothership, tractor beams and the abductions      👽 greys, tall ones, blobs and cyclops (and their portraits)     🐄 cows (dancing, floating, a portrait)   🍔 what happens to the cows in the mothership
  🌽 corn, the barn, the windmill, the silo, the scarecrow, a crop circle   🌌 skies   😁 the villagers   🔥 🌳 🦇 🚨 🌀 👄 👁 the rest of the night
  mud: the muddy water and the stream over the lip (from Samples/NIN2), and the mud of artlib/👯.py over everybody

Frames are svg/NAME_F.svg: the people 12 (three or four beats a loop), the far crowd 6, the abductions 16 (one lift a loop), the equipment 8.
"""
import importlib.util
import os
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
ART = os.path.join(REPO, "artlib")
OUT = os.path.join(HERE, "svg")
os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, os.path.join(REPO, "tools"))


def load(symbol):
    spec = importlib.util.spec_from_file_location("art_" + str(ord(symbol[0])), os.path.join(ART, symbol + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def write(name, text):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as fh:
        fh.write(text)


def frames(name, n, make):
    for i in range(n):
        write(f"{name}_{i}.svg", make(i / n))


girls = load("👯")
EQ = 8


def mud(text, seed, amount, w=70, h=92, band=False):
    """Mud over a drawing of viewBox w x h (a band dripping from the top for a close-up, caked on for a person)."""
    return text.replace("</svg>", f"<g>{girls.mud_over(w, h, seed, amount, band)}</g></svg>")


VILLAGERS = [("suit", 0), ("leather", 1), ("hoodie", 3), ("dress", 5), ("dress", 2), ("leather", 4)]
ALIENS = [("grey", 0), ("tall", 2), ("blob", 1), ("cyclops", 3), ("grey", 4)]


def people():
    gp, al, cow = load("😁"), load("👽"), load("🐄")
    for i, (k, v) in enumerate(VILLAGERS):                    # the villagers: already muddy (the mud of 😁 itself)
        frames(f"crowd_{i}", 12, lambda p: gp.person(k, v, p, 0.8, 3, "acid"))
        frames(f"crowdfar_{i}", 6, lambda p: gp.person(k, v, p, 0.5, 3, "acid"))
    for i, (k, v) in enumerate(ALIENS):
        j = i + len(VILLAGERS)
        frames(f"crowd_{j}", 12, lambda p: mud(al.alien(k, v, p, "acid", 3), 30 + i, 0.7))
        frames(f"crowdfar_{j}", 6, lambda p: mud(al.alien(k, v, p, "acid", 3), 40 + i, 0.4))
    frames("hero", 16, lambda p: mud(al.alien("cyclops", 1, p, "acid", 4), 70, 1.0))               # the singer: a cyclops, drenched
    for i, (k, v) in enumerate((("grey", 0), ("tall", 2), ("blob", 4))):                          # the band at the consoles
        frames(f"band_{i}", 12, lambda p: mud(al.alien(k, v, p, "acid", 4), 80 + i, 0.6))
    frames("cow_dance0", 12, lambda p: cow.cow("dance", p, 0, "acid", 4))
    frames("cow_dance1", 12, lambda p: cow.cow("dance", p, 3, "acid", 4))
    frames("cow_float", EQ, lambda p: cow.cow("float", p, 2, "acid"))
    frames("cow_stand", EQ, lambda p: cow.cow("stand", p, 1, "acid"))


def night():
    ufo, farm, sky, alarm = load("🛸"), load("🌽"), load("🌌"), load("🚨")
    fire, dead, bats, hy = load("🔥"), load("🌳"), load("🦇"), load("🌀")
    for name, v in (("a", 0), ("b", 2), ("c", 1)):
        frames(f"ufo_saucer_{name}", EQ, lambda p: ufo.ufo("saucer", p, v, "acid"))
    frames("ufo_mother", EQ, lambda p: ufo.ufo("mother", p, 0, "acid"))
    frames("ufo_beam", EQ, lambda p: ufo.ufo("beam", p, 0, "acid"))
    for name, who, v in (("cow", "cow", 0), ("person", "person", 2), ("bale", "bale", 1)):
        frames(f"abduct_{name}", 16, lambda p: ufo.ufo("abduct", p, v, "acid", who))
    for k in ("corn", "barn", "windmill", "silo", "scarecrow", "circle"):
        frames(f"farm_{k}", EQ, lambda p: farm.farm(k, p, 0, "acid"))
    frames("farm_barn2", EQ, lambda p: farm.farm("barn", p, 5, "acid"))
    for k, v in (("stars", 0), ("planet", 4), ("galaxy", 3), ("nebula", 0)):
        frames(f"sky_{k}", 12, lambda p: sky.sky(k, p, v, "acid"))
    frames("sky_night", 12, lambda p: sky.sky("stars", p, 0, "acid", 960, 540, 0.22))             # the whole night, laid over the world
    frames("fire_barrel", EQ, lambda p: fire.fire("barrel", p, 0, "acid"))
    frames("dead_tree", EQ, lambda p: dead.dead("tree", p, 1, "acid"))
    frames("dead_fence", EQ, lambda p: dead.dead("fence", p, 0, "acid"))
    frames("bats_swarm", 12, lambda p: bats.bats("swarm", p, 0, "acid"))
    frames("alarm_siren", EQ, lambda p: alarm.alarm("siren", p, 0, "acid"))
    frames("alarm_console", 12, lambda p: alarm.alarm("console", p, 2, "acid"))
    for i, k in enumerate(("tunnel", "spiral", "sunburst", "glitch", "grid", "checker")):
        frames(f"hypno_{k}", 12, lambda p: hy.hypno(k, p, i))


def closeups():
    """The close-up rooms: big faces (mud dripping over them), lips and teeth to a fast beat, the eye and the eye that flips."""
    al, cow, mo, ey = load("👽"), load("🐄"), load("👄"), load("👁")
    for name, k, v in (("grey0", "grey", 0), ("grey1", "grey", 3), ("cyclops", "cyclops", 1), ("blob", "blob", 2)):
        frames(f"portrait_{name}", 16, lambda p: mud(al.portrait(k, p, v, "acid", 4), 90 + v, 0.7, 320, 180, True))
    frames("portrait_cow", 16, lambda p: mud(cow.portrait(p, 0, "acid", 4), 99, 0.7, 320, 180, True))
    for name, k, v in (("grin", "grin", 0), ("lick", "lick", 1)):
        frames(f"mouth_{name}", 16, lambda p: mud(mo.mouth(k, p, v, "acid"), 200 + v, 0.8, 320, 180, True))
    fa = load("🍔")
    for k in fa.KINDS:                                         # what happens to the cows inside the mothership
        frames(f"fate_{k}", 16, lambda p: mud(fa.fate(k, p, fa.KINDS.index(k), "acid"), 300 + fa.KINDS.index(k), 0.45, 320, 180, True))
    frames("eye_flip", 16, lambda p: mud(ey.eye("flip", p, 2, "acid"), 222, 0.5, 320, 180, True))


def mud_water():
    """The muddy water (mud_*.svg) and the stream over the lip (fall_*.svg), drawn by NIN2's code."""
    spec = importlib.util.spec_from_file_location("nin2_assets", os.path.join(REPO, "Samples", "NIN2", "make_assets.py"))
    nin = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(nin)
    nin.OUT = OUT
    d = os.path.join(REPO, "Samples", "NIN2", "svg")
    if os.path.isdir(d) and not os.listdir(d):
        os.rmdir(d)                                            # (importing NIN2's script made an empty folder)
    nin.mud_water()
    nin.fall()


if __name__ == "__main__":
    people()
    night()
    closeups()
    mud_water()
    print("wrote", len(os.listdir(OUT)), "svg files in", OUT)
