"""Draws the frames of SciFi into svg/ (run from this folder: python3 make_assets.py). Everything comes from artlib/ (the music-video assets, all in the "acid" look):

  scientists  🥼  coats, hazmat suits, mad ones, androids       zombies  🧟  the experiments that got out
  hardware    📺 🧪 🧬 🔬 ⚛ 🚨 🤖 ⚙ 💡                          the lab: screens, glassware, helixes, microscopes, reactors, alarms, robots, machines, lamps
  backdrops   🌀  hypnotic windows and walls                      faces      😁 👄 👁  the big grin, lips and teeth to the beat, the eye and the eye that flips (the close-up rooms)

Frames are svg/NAME_F.svg: the people have 12 frames (dancing, three or four beats a loop), the equipment 8 (a slow loop), the far crowd 6.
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


nin = None


def mud_tools():
    """The mud of NIN2 (the muddy water and the stream over the lip) and the mud over people of artlib/👯.py."""
    global nin
    spec = importlib.util.spec_from_file_location("nin2_assets", os.path.join(REPO, "Samples", "NIN2", "make_assets.py"))
    nin = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(nin)
    nin.OUT = OUT
    d = os.path.join(REPO, "Samples", "NIN2", "svg")
    if os.path.isdir(d) and not os.listdir(d):
        os.rmdir(d)                                            # (importing NIN2's script made an empty folder)
    return load("👯")


def muddy(text, girls, seed, amount):
    """Lays mud over a 70 x 92 person (caked on the legs and the body, a handprint, drips)."""
    return text.replace("</svg>", f"<g>{girls.mud_over(70, 92, seed, amount, False)}</g></svg>")


def write(name, text):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as fh:
        fh.write(text)


def frames(name, n, make):
    """n frames of one loop: make(phase) -> svg text."""
    for i in range(n):
        write(f"{name}_{i}.svg", make(i / n))


# (who, kind, variant): the audience; the lab is full of them
CROWD = [("coat", 0), ("coat", 1), ("coat", 3), ("hazmat", 0), ("hazmat", 2), ("mad", 1), ("mad", 4), ("android", 0), ("android", 2)]
ZOMBIES = [("walk", 0), ("walk", 1), ("lurch", 2)]
EQ = 8                                                       # frames of a slow loop


def people():
    """Everybody is covered in mud (the mud of NIN: caked on, handprints, drips); the far rows less so."""
    sci = load("🥼")
    zom = load("🧟")
    girls = mud_tools()
    for i, (k, v) in enumerate(CROWD):
        frames(f"crowd_{i}", 12, lambda p: muddy(sci.scientist(k, v, p, "acid", cycles=3), girls, 10 + i, 0.8))
        frames(f"crowdfar_{i}", 6, lambda p: muddy(sci.scientist(k, v, p, "acid", cycles=3), girls, 30 + i, 0.5))
    for i, (k, v) in enumerate(ZOMBIES):
        frames(f"zombie_{i}", 12, lambda p: muddy(zom.zombie(k, p, v, "acid", cycles=2), girls, 50 + i, 0.6))
        frames(f"zombiefar_{i}", 6, lambda p: muddy(zom.zombie(k, p, v, "acid", cycles=2), girls, 60 + i, 0.4))
    frames("hero", 16, lambda p: muddy(sci.scientist("mad", 3, p, "acid", cycles=4), girls, 70, 1.0))       # the mad one, the singer: drenched
    for i, v in enumerate((0, 2, 4)):                                                                      # the androids at the synths
        frames(f"android_{i}", 12, lambda p: muddy(sci.scientist("android", v, p, "acid", cycles=4), girls, 80 + i, 0.6))
    nin.mud_water()                                                                                         # the muddy water (mud_*.svg) and the stream over the lip (fall_*.svg)
    nin.fall()


def hardware():
    tv, glass, helix, scope = load("📺"), load("🧪"), load("🧬"), load("🔬")
    reactor, alarm, robot = load("⚛"), load("🚨"), load("🤖")
    mach, lamp = load("⚙"), load("💡")
    for k in ("static", "bars", "face", "scope", "text"):
        frames(f"tv_{k}", EQ, lambda p: tv.tv(k, p, 0, "acid"))
    for name, k, v in (("tubes", "tubes", 0), ("tubes2", "tubes", 3), ("flask", "flask", 0), ("flask2", "flask", 2), ("beaker", "beaker", 1), ("tank0", "tank", 3), ("tank1", "tank", 0), ("tank2", "tank", 4)):
        frames(f"glass_{name}", EQ, lambda p: glass.glass(k, p, v, "acid"))
    for name, k, v in (("dna0", "dna", 0), ("dna1", "dna", 2), ("dna2", "dna", 4), ("cell", "cell", 1), ("virus", "virus", 3), ("molecule", "molecule", 0)):
        frames(f"helix_{name}", EQ, lambda p: helix.helix(k, p, v, "acid"))
    for name, k, v in (("microscope", "microscope", 0), ("petri", "petri", 1), ("jar", "jar", 2), ("view", "view", 4)):
        frames(f"scope_{name}", EQ, lambda p: scope.scope(k, p, v, "acid"))
    for name, k, v in (("atom", "atom", 0), ("core0", "core", 1), ("core1", "core", 4), ("tesla", "tesla", 2), ("portal", "portal", 5)):
        frames(f"reactor_{name}", 12 if k == "tesla" else EQ, lambda p: reactor.reactor(k, p, v, "acid"))
    for name, k, v in (("siren0", "siren", 0), ("siren1", "siren", 2), ("hazard", "hazard", 1), ("console0", "console", 0), ("console1", "console", 3), ("screen0", "screen", 0), ("screen1", "screen", 3)):
        frames(f"alarm_{name}", 12 if k in ("console", "screen") else (4 if k == "hazard" else EQ), lambda p: alarm.alarm(k, p, v, "acid"))
    for name, k, v in (("arm", "arm", 0), ("drone0", "drone", 1), ("drone1", "drone", 3), ("walker", "walker", 2), ("head0", "head", 0), ("head1", "head", 3), ("head2", "head", 5)):
        frames(f"robot_{name}", EQ, lambda p: robot.robot(k, p, v, "acid"))
    for k in ("gears", "piston", "conveyor", "fan"):
        frames(f"machine_{k}", EQ, lambda p: mach.machine(k, p, 0, "acid"))
    frames("lamp_bulb", EQ, lambda p: lamp.lamp("bulb", p, 0, "acid"))
    frames("lamp_strobe", 4, lambda p: lamp.lamp("strobe", p, 1, "acid"))
    frames("lamp_mover", EQ, lambda p: lamp.lamp("mover", p, 2, "acid"))
    for v in range(6):
        frames(f"neon_{v}", EQ, lambda p: lamp.lamp("neon", p, v, "acid"))


def closeups():
    """The close-up rooms: lips and teeth working to a fast beat (16 frames, 4 beats a loop), the eye (pulsing, blinking), the machine eye, and the eye that flips between the two. Mud drips over them."""
    mo, ey = load("👄"), load("👁")
    girls = mud_tools()

    def mud(text, seed, amount=0.8):
        return text.replace("</svg>", f"<g>{girls.mud_over(320, 180, seed, amount, True)}</g></svg>")

    for name, k, v in (("grin", "grin", 0), ("gold", "grin", 3), ("sing", "sing", 2), ("lick", "lick", 1), ("chew", "chew", 4)):
        frames(f"mouth_{name}", 16, lambda p: mud(mo.mouth(k, p, v, "acid"), 200 + v))
    for name, k, v in (("close0", "close", 0), ("close1", "close", 4), ("machine", "machine", 0), ("flip", "flip", 2)):
        frames(f"eye_{name}", 16, lambda p: mud(ey.eye(k, p, v, "acid"), 220 + v, 0.5))


def backdrops():
    hy, gp = load("🌀"), load("😁")
    for i, k in enumerate(("tunnel", "spiral", "sunburst", "glitch", "grid", "checker")):
        frames(f"hypno_{k}", 12, lambda p: hy.hypno(k, p, i))
    for s in (0, 2):
        frames(f"bigface_{s}", 6, lambda p: gp.face(s, (0.1, 0.4, 0.8, 1.0, 0.7, 0.3)[int(round(p * 6)) % 6], True, 0.0, s == 0, 0.0, style="acid"))


if __name__ == "__main__":
    people()
    hardware()
    backdrops()
    closeups()
    print("wrote", len(os.listdir(OUT)), "svg files in", OUT)
