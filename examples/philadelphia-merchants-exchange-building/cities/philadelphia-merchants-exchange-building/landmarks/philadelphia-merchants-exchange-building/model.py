"""Merchants' Exchange Building, William Strickland, 1832-1834.

The origin is under the lantern. Dock Street and the curved portico are on the
negative Y side, Walnut Street on negative X and Third Street on positive Y.
Extents, roof planes and heights follow federal lidar flown in 2015.
"""
from math import cos, pi, radians, sin, tau

from art import (ashlar, brass, glass, metal, standing_seam, warm)

HALF = 14.45                        # north and south walls
EAST, WEST = -3.1, 31.45            # shoulder and Third Street walls
EAVE = 15.5                         # outer edge of the main cornice
BACK, FRONT = 32.5, -4.1            # the same edge on the short sides
BOW = -3.7                          # center of the curved portico
FLOOR, CAP, CORNICE = 4.65, 13.1, 15.1
GROUND = 3.9                        # top of the ground-floor openings


def bow(r, deg):
    """A point on the curved front. Zero faces Dock Street, positive is north."""
    a = radians(deg)
    return r * sin(a), BOW - r * cos(a)


def bowl(r, n, back=EAST):
    return [bow(r, -90 + 180 * i / n) for i in range(n + 1)] + [(r, back), (-r, back)]


PLACE = dict(
    name="Merchants' Exchange Building",
    at=[-75.14585947, 39.94724853],
    angle=79.7,
    group="attraction",
    view=[0, 6, 11, 19.0, 60, -52],
    detail=60,
    replace=[[(-HALF, WEST), (-HALF, EAST)] + [bow(11.6, a) for a in range(-80, 81, 20)]
             + [(HALF, EAST), (HALF, WEST)]],
    lot=dict(ground=[(-16.2, 33), (-16.2, -11)] + [bow(13.6, a) for a in range(-45, 46, 15)]
             + [(16.2, -11), (16.2, 33)], surface="plaza"),
)

MARBLE = ashlar("d2cdc2")
BLUE = ashlar("bfc0be")             # the weathered stone of the east front
PALE = "d8d3c8"
SHAFT = "d6d2c8"
FLUTE = "aaa8a1"
SHADE = "a5a29a"
FRAME = "e9e5d9"
DOOR = "dcd6c6"
TIN = standing_seam("9fa3a5")
DECK = "c3c6c7"
WHITE = "ece9e0"
COPPER = standing_seam("90b5a4")
STEP = "b4b2ab"
IRON = metal("25282b")
GOLD = brass("d9ae4c")
PANE = glass("35424c")
LAMP = warm("35424c")               # the same glass by day, lit at night

PITCH = 20.5                        # spacing of the curved front, in degrees
COLUMNS = [PITCH * (i - 3.5) for i in range(8)]
OPENINGS = [PITCH * i for i in range(-3, 4)]
TRIPLES = [WEST - 17.275 + d for d in (-12.8, -5.75, 0, 5.75, 12.8)]


def window(m, w, s, z, width, h, lit=False, across=4, up=5, sill=True, out=.03):
    """A pale wood sash. Muntins only appear up close."""
    w.panel(s, z, width, h, LAMP if lit else PANE, out + .03)
    if not m.detail:
        return
    for a, b, c, d in ((s, z + h - .09, width, .09), (s, z, width, .09),
                       (s - width / 2 + .045, z, .09, h), (s + width / 2 - .045, z, .09, h),
                       (s, z + h / 2 - .05, width, .1)):
        w.panel(a, b, c, d, FRAME, out + .06)
    for i in range(1, across):
        w.panel(s - width / 2 + width * i / across, z, .04, h, FRAME, out + .055)
    for i in range(1, up):
        w.panel(s, z + h * i / up - .02, width, .04, FRAME, out + .05)
    if sill:
        w.box(s, z - .16, width + .2, .26, .16, PALE)


def triple(m, w, s, z, h, lit=()):
    """The ABA window group of the long walls, divided by stone piers."""
    for k, (d, width, across) in enumerate(((-1.75, .8, 2), (0, 1.7, 4), (1.75, .8, 2))):
        window(m, w, s + d, z, width, h, k in lit, across, 5 if h > 3 else 4, False)
    if m.detail:
        for d in (-1.1, 1.1):
            w.box(s + d, z, .42, .16, h, PALE)
        w.box(s, z - .18, 4.5, .3, .18, PALE)


def doorway(m, w, s, lit=False, out=.9):
    """Ground floor: paneled doors and two sidelights behind stubby columns."""
    for d in (-1.8, 1.8):
        window(m, w, s + d, .55, .95, 3.2, lit, 2, 4, False)
    w.panel(s, .25, 1.6, 2.6, DOOR, .05)
    w.panel(s, 2.95, 1.6, .8, LAMP if lit else PANE, .06)
    if m.detail:
        w.panel(s, .25, .05, 2.6, SHADE, .07)
        for d in (-.4, .4):
            w.panel(s + d, 1.45, .5, 1.25, PANE, .07)
    for d in (-1.08, 1.08):
        x, y = w.xy(s + d, out - .3)
        m.column(x, y, 0, .27, GROUND, SHAFT, 8 if m.detail else 5, .23, cap=False)
        if m.detail:
            w.box(s + d, 0, .62, .62, .3, PALE, out - .3)
            w.box(s + d, 3.62, .64, .6, .28, PALE, out - .3)
    if m.detail:
        w.box(s, 0, 2.1, .8, .22, STEP, .45)


def fluted(m, x, y, z, r, h):
    """A Corinthian column. Alternating strips stand in for the flutes."""
    n = 16 if m.detail else 6
    top, cap = z + h, 1.05
    neck = top - cap
    def ring(k, i):
        a = tau * i / n
        return x + k * cos(a), y + k * sin(a)
    for i in range(n):
        a, b = ring(r, i), ring(r, i + 1)
        c, d = ring(r * .86, i + 1), ring(r * .86, i)
        m.quad((*a, z + .3), (*b, z + .3), (*c, neck), (*d, neck), FLUTE if m.detail and i % 2 else SHAFT)
    if not m.detail:
        m.column(x, y, neck, r * .86, cap, PALE, 6, r * 1.3, cap=False)
        return
    m.column(x, y, z, r * 1.32, .32, PALE, 12, r * 1.08)
    # A ring of leaves under a flared bell, then the square block.
    m.column(x, y, neck, r * .95, .5, PALE, 8, r * 1.22)
    m.column(x, y, neck + .5, r * .95, .4, PALE, 8, r * 1.4)
    for i in range(4):
        a = pi / 4 + i * pi / 2 + ANGLE.get((round(x, 2), round(y, 2)), 0)
        u, v = x + r * 1.32 * cos(a), y + r * 1.32 * sin(a)
        m.box(u, v, neck + .62, .22, .22, .28, PALE, a, top=False)
    m.box(x, y, top - .15, r * 2.6, r * 2.6, .15, PALE, ANGLE.get((round(x, 2), round(y, 2)), 0))


ANGLE = {}                          # how far each capital turns with the bow


def pilaster(m, w, s, z, h, width=.95):
    w.box(s, z, width, .24, h, SHAFT)
    if m.detail:
        w.box(s, z, width + .24, .42, .3, PALE)
        for i in range(1, 4):
            w.panel(s - width / 2 + width * i / 4, z + .4, .06, h - 1.6, FLUTE, .13)
        w.box(s, z + h - 1.0, width + .1, .34, .5, PALE)
        w.box(s, z + h - .5, width + .34, .46, .5, PALE)


def belt(m, ring, outer, z, top, tint, under=None):
    """A stone course with its own soffit. `under` is the wall below."""
    m.sides(outer, z, outer, top, tint)
    if under:
        m.cap(outer[::-1], z, SHADE)


def rect(o, w=WEST, e=EAST):
    return [(-HALF - o, e - o), (HALF + o, e - o), (HALF + o, w + o), (-HALF - o, w + o)]


def body(m):
    notch, deep = 8.75, WEST - 2.5
    # Ground floor: recessed walls behind stone piers.
    inset = .9
    x, y0, y1 = HALF - inset, EAST, WEST - inset
    m.sides([(-x, y0), (x, y0), (x, y1), (-x, y1)], 0, [(-x, y0), (x, y0), (x, y1), (-x, y1)], GROUND, SHADE)
    for side in (-1, 1):
        stops = [EAST] + [e for c in TRIPLES for e in (c - 2.42, c + 2.42)] + [WEST]
        for a, b in zip(stops[::2], stops[1::2]):
            m.box(side * (HALF - inset / 2), (a + b) / 2, 0, inset, b - a, GROUND, MARBLE, top=False, bottom=False)
        w = m.wall((side * x, EAST if side > 0 else y1), (side * x, y1 if side > 0 else EAST))
        for i, c in enumerate(TRIPLES):
            doorway(m, w, c - EAST if side > 0 else y1 - c, (i * 2 + side) % 5 == 1)
    for a, b in ((-HALF, -13.42), (-8.58, -7.55), (-5.45, -3.6), (3.6, 5.45), (7.55, 8.58), (13.42, HALF)):
        m.box((a + b) / 2, WEST - inset / 2, 0, b - a, inset, GROUND, MARBLE, top=False, bottom=False)
    w = m.wall((x, y1), (-x, y1))
    for s in (-11, 11):
        doorway(m, w, x - s, s > 0)
    for s in (-6.5, 6.5):
        window(m, w, x - s, .6, 1.9, 3.1, s < 0, 4, 5)
    window(m, w, x, .15, 2.0, 3.5, True, 4, 4, False)
    for s in (-2.4, 2.4):
        window(m, w, x - s, .6, 1.2, 3.1, True, 3, 4, False)
    for s in (-1.65, 1.65):
        n = 18 if m.detail else 8
        m.column(s, WEST - .45, 0, .8, .3, PALE, n)
        m.column(s, WEST - .45, .3, .62, 3.2, SHAFT, n, .56, cap=False)
        m.column(s, WEST - .45, 3.45, .58, .45, PALE, n, .78, cap=False)
    # Podium course around the block.
    m.prism(rect(.12), GROUND, 4.36, MARBLE, cap=False, bottom=True)
    m.prism(rect(.42), 4.36, FLOOR, PALE, bottom=True)
    # Two upper floors, with the Third Street portico cut into the west end.
    ring = [(-HALF, EAST), (HALF, EAST), (HALF, WEST), (notch, WEST), (notch, deep),
            (-notch, deep), (-notch, WEST), (-HALF, WEST)]
    m.sides(ring, FLOOR, ring, CAP, MARBLE)
    m.cap(rect(.06)[::-1], CAP, SHADE)
    m.sides(rect(.06), CAP, rect(.06), 14.5, MARBLE)
    m.prism(rect(.5), 14.45, 14.75, PALE, cap=False, bottom=True)
    outer = [(-EAVE, FRONT), (EAVE, FRONT), (EAVE, BACK), (-EAVE, BACK)]
    m.sides(outer, 14.75, outer, CORNICE, PALE)
    m.cap(outer[::-1], 14.75, SHADE)
    if m.detail:
        m.sides(rect(.14), 13.72, rect(.14), 13.86, PALE)
    lights = {(-1, 0, 1), (-1, 1, 3), (-1, 0, 4), (1, 0, 0), (1, 1, 2), (1, 0, 3)}
    for side in (-1, 1):
        w = m.wall((side * HALF, EAST if side > 0 else WEST), (side * HALF, WEST if side > 0 else EAST))
        for i, c in enumerate(TRIPLES):
            s = c - EAST if side > 0 else WEST - c
            triple(m, w, s, 5.55, 3.55, (0, 1, 2) if (side, 0, i) in lights else ())
            triple(m, w, s, 10.55, 2.4, (1, 2) if (side, 1, i) in lights else ())
    w = m.wall((HALF, WEST), (-HALF, WEST))
    for s in (-11.55, 11.55):
        triple(m, w, HALF - s, 5.55, 3.55, (0, 1, 2) if s > 0 else ())
        triple(m, w, HALF - s, 10.55, 2.4, (0, 1) if s < 0 else ())
    for s in (-8.25, 8.25):
        pilaster(m, w, HALF - s, FLOOR, CAP - FLOOR, 1.0)
    w = m.wall((notch, deep), (-notch, deep))
    for s, width, across in ((-6.4, 1.6, 4), (-3.9, .95, 2), (0, 1.7, 4), (3.9, .95, 2), (6.4, 1.6, 4)):
        window(m, w, notch - s, 5.1 if not s else 5.55, width, 4 if not s else 3.55, s in (0, 3.9), across)
        window(m, w, notch - s, 10.55, width, 2.4, s in (-6.4,), across, 4)
    for s in (-1.4, 1.4) if m.detail else ():
        window(m, w, notch - s, 5.55, .6, 3.55, True, 2, sill=False)
    for s in (-4.95, -1.65, 1.65, 4.95):
        fluted(m, s, WEST - .55, FLOOR, .5, CAP - FLOOR)


def roofs(m):
    """Hips around a flat deck, crossed by the long low gable of the pediment."""
    outer = [(-EAVE, FRONT), (EAVE, FRONT), (EAVE, BACK), (-EAVE, BACK)]
    deck = [(-8.85, 2.5), (8.85, 2.5), (8.85, 25.9), (-8.85, 25.9)]
    m.prism(outer, CORNICE, 16.9, TIN, cap=DECK, roof=deck)
    ridge, edge, half = 17.78, 15.8, 9.35
    for side in (-1, 1):
        a, b = (side * half, edge), (0, ridge)
        q = [(a[0], 0, a[1]), (a[0], BACK, a[1]), (0, BACK, b[1]), (0, 0, b[1])]
        m.quad(*(q if side > 0 else q[::-1]), TIN)
        # Raking cornice, its soffit, and the short return at the eaves.
        q = [(a[0], BACK, a[1] - .5), (0, BACK, b[1] - .5), (0, BACK, b[1]), (a[0], BACK, a[1])]
        m.quad(*(q if side > 0 else q[::-1]), PALE)
        q = [(a[0], BACK - .5, a[1] - .5), (0, BACK - .5, b[1] - .5), (0, BACK, b[1] - .5), (a[0], BACK, a[1] - .5)]
        m.quad(*(q if side > 0 else q[::-1]), SHADE)
        q = [(a[0], 26, CORNICE), (a[0], BACK, CORNICE), (a[0], BACK, a[1]), (a[0], 26, a[1])]
        m.quad(*(q if side > 0 else q[::-1]), PALE)
    m.tri((half, BACK - .5, CORNICE), (-half, BACK - .5, CORNICE), (0, BACK - .5, ridge - .4), MARBLE)
    if m.detail:
        for i in range(44):
            m.box(-9 + 18 * i / 43, WEST + .62, 14.5, .2, .32, .24, PALE, top=False)
    for y in (9.7, 16.5, 23.7):
        m.box(0, y, 16.9, 2.5, 1.45, 2.6, "a9aaa7")
        m.box(0, y, 19.5, 2.65, 1.6, .12, "d9dbda")
    m.box(4.5, 15.7, 16.9, .9, 1.2, .3, "8d6454")
    # Low dome over the old Exchange room.
    steps = [(11.55, CORNICE), (9.3, 15.7), (7.3, 16.5), (5.2, 17.18), (3, 17.6), (.6, 17.76)]
    # Its cone runs on behind the bow until the hips cover it.
    n = 48 if m.detail else 30
    for (r, z), (q, t) in zip(steps, steps[1:]):
        for i in range(n):
            a, b = -160 + 320 * i / n, -160 + 320 * (i + 1) / n
            m.quad((*bow(r, a), z), (*bow(r, b), z), (*bow(q, b), t), (*bow(q, a), t), TIN)
    for a in (-75, -35, 35, 75):
        x, y = bow(6.8, a)
        m.box(x, y, 16.4, .95, .8, .85, "d5d8d8", radians(a))


def antefix(m, x, y, angle):
    """An upright leaf on the cornice, kept to a few faces."""
    c, s = cos(angle), sin(angle)
    def p(u, v, z): return x + u * c - v * s, y + u * s + v * c, CORNICE + z
    front = [p(-.13, 0, 0), p(.13, 0, 0), p(.2, 0, .27), p(0, 0, .48), p(-.2, 0, .27)]
    for ring in (front, front[::-1]):
        m.tri(ring[0], ring[1], ring[2], PALE)
        m.tri(ring[0], ring[2], ring[3], PALE)
        m.tri(ring[0], ring[3], ring[4], PALE)


def portico(m):
    n = 36 if m.detail else 18
    # Ground floor: doors behind square piers.
    wall = []
    for a in OPENINGS:
        wall += [bow(9.6, a - 6.4), bow(9.6, a + 6.4)]
    wall = [(-9.6, EAST), bow(9.6, -84)] + wall + [bow(9.6, 84), (9.6, EAST)]
    for i, (a, b) in enumerate(zip(wall, wall[1:])):
        m.quad((*a, 0), (*b, 0), (*b, GROUND), (*a, GROUND), BLUE)
        if i in range(2, 16, 2):
            w, k = m.wall(a, b), (i - 2) // 2
            s = w.length / 2
            w.panel(s, .25, 1.75, 3.45, DOOR, .05)
            if k != 4:
                for d in (-.42, .42):
                    window(m, w, s + d, 1.5, .6, 2.1, k in (1, 5), 3, 4, False, .05)
            if m.detail:
                w.panel(s, .25, .05, 3.45, SHADE, .1)
    for a in COLUMNS:
        x, y = bow(11.2, a)
        m.box(x, y, 0, 1.25, 1.2, GROUND, BLUE, radians(a), top=False, bottom=False)
    m.prism(bowl(13.0, n), 0, .2, STEP)
    m.prism(bowl(11.85, n), GROUND, 4.36, BLUE, cap=False, bottom=True)
    m.prism(bowl(12.05, n), 4.36, FLOOR, PALE, bottom=True)
    # Curved wall of the Exchange room, one flat face to each window.
    ring = []
    for a in OPENINGS:
        ring += [bow(8.45, a - 6.2), bow(8.45, a + 6.2)]
    ring = [(-8.45, EAST), bow(8.45, -84)] + ring + [bow(8.45, 84), (8.45, EAST)]
    for i, (a, b) in enumerate(zip(ring, ring[1:])):
        m.quad((*a, FLOOR), (*b, FLOOR), (*b, CAP), (*a, CAP), BLUE)
        if i in range(2, 16, 2):
            w = m.wall(a, b)
            window(m, w, w.length / 2, 4.95, 1.5, 4.1, (i - 2) // 2 in (2, 3, 5), 4, 6)
            if m.detail:
                w.panel(w.length / 2, 10.75, 1.6, 1.35, SHADE, .02)
                w.panel(w.length / 2, 10.85, 1.4, 1.15, BLUE, .04)
    for a in COLUMNS:
        x, y = bow(9.95, a)
        ANGLE[round(x, 2), round(y, 2)] = radians(a)
        fluted(m, x, y, FLOOR, .5, CAP - FLOOR)
    # Entablature, dentils and the row of antefixes.
    m.prism(bowl(10.55, n), CAP, 14.5, BLUE, cap=False, bottom=True)
    if m.detail:
        for z, r in ((13.72, 10.64),):
            for i in range(n):
                a, b = -90 + 180 * i / n, -90 + 180 * (i + 1) / n
                m.quad((*bow(r, a), z), (*bow(r, b), z), (*bow(r, b), z + .14), (*bow(r, a), z + .14), PALE)
        for i in range(44):
            a = -86 + 172 * i / 43
            x, y = bow(10.82, a)
            m.box(x, y, 14.42, .22, .34, .3, PALE, radians(a), top=False)
    m.prism(bowl(11.05, n), 14.66, 14.8, SHADE, cap=False, bottom=True)
    m.prism(bowl(11.55, n), 14.8, CORNICE, PALE, cap=False, bottom=True)
    if m.detail:
        for i in range(41):
            a = -87 + 174 * i / 40
            antefix(m, *bow(11.42, a), radians(a))
        for side in (-1, 1):
            for i in range(6):
                antefix(m, side * (12.05 + i * .66), FRONT + .13, 0)
    else:
        for i in range(n):
            a, b = -90 + 180 * i / n, -90 + 180 * (i + 1) / n
            m.quad((*bow(11.42, a), CORNICE), (*bow(11.42, b), CORNICE),
                   (*bow(11.42, b), CORNICE + .35), (*bow(11.42, a), CORNICE + .35), PALE)
        for x in (-13.6, 13.6):
            m.box(x, FRONT + .13, CORNICE, 3.6, .08, .35, PALE, bottom=False)


def shoulders(m):
    """The flat ends beside the bow, each with a stair, a lion and a tall door."""
    w = m.wall((-HALF, EAST), (HALF, EAST))
    for side in (-1, 1):
        s = HALF + side * 11.75
        w.panel(s, FLOOR, 1.8, 4.5, DOOR, .05)
        if m.detail:
            for d in (-.45, 0, .45):
                w.panel(s + d, FLOOR + .15, .04, 4.2, SHADE, .07)
            w.box(s, FLOOR + 4.5, 2.2, .3, .25, PALE)
            w.panel(s, 10.85, 1.9, 1.35, SHADE, .03)
            w.panel(s, 10.95, 1.7, 1.15, BLUE, .05)
        pilaster(m, w, HALF + side * 13.85, FLOOR, CAP - FLOOR, 1.0)
        pilaster(m, w, HALF + side * 9.95, FLOOR, CAP - FLOOR, .9)
        # Steps rise toward the wall.
        count = 18 if m.detail else 9
        run = 5.6 / count
        for i in range(count):
            y = -10.1 + run * i
            z = .2 + (FLOOR - .2) * (i + 1) / count
            a, b = 9.7, 12.65
            x0, x1 = (a, b) if side > 0 else (-b, -a)
            low = .2 + (FLOOR - .2) * i / count
            m.quad((x0, y, low), (x1, y, low), (x1, y, z), (x0, y, z), "9b9a94")
            m.quad((x0, y, z), (x1, y, z), (x1, y + run, z), (x0, y + run, z), STEP)
        m.box(side * 11.2, (EAST - 4.5) / 2, 4.3, 2.95, 1.42, .33, STEP)
        # Two stone blocks step up beside the stair.
        x = side * 13.45
        m.box(x, -8.75, 0, 1.6, 3.1, 2.5, BLUE, bottom=False)
        m.box(x, -8.75, 2.5, 1.8, 3.3, .22, PALE)
        m.box(x, -5.15, 0, 1.7, 4.1, 4.4, BLUE, bottom=False)
        m.box(x, -5.25, 4.4, 1.95, 4.3, .25, PALE)
        # A scroll leans on the taller block.
        k = 10 if m.detail else 6
        m.beam((x - .45, -7.75, 3.12), (x + .45, -7.75, 3.12), .42, PALE, k)
        m.beam((x - .4, -9.1, 2.95), (x + .4, -9.1, 2.95), .26, PALE, k)
        m.box(x, -8.4, 2.72, .75, 1.3, .3, PALE, bottom=False)
        lion(m, x, -5.7)
        x, y = side * 13.45, -9.9
        m.beam((x, y, 2.72), (x, y, 3.8), .05, IRON, 5)
        m.column(x, y, 3.75, .13, .42, warm("ead9ae"), 6, .2)
        m.column(x, y, 4.17, .24, .2, IRON, 6, .04)
        m.light(x, y, 4, 3.4, "ffcb8a", True)
        if m.detail:                # iron rail at the end of the curved porch
            path = [(*bow(11.8, side * t), 5.6) for t in (77, 82, 87)]
            m.rail(path, .03, IRON, 4)
            for p in path:
                m.beam((p[0], p[1], FLOOR), p, .025, IRON, 4)


def lion(m, x, y):
    """A resting lion, simplified from the marble pair of the 1830s."""
    z, n, r = 4.65, (7 if m.detail else 5), (4 if m.detail else 3)
    m.box(x, y + .35, z, .85, 2.3, .1, PALE, bottom=False)
    m.ellipsoid(x, y + .55, z + .42, .36, .95, .36, PALE, n, r)
    m.ellipsoid(x, y - .3, z + .7, .4, .42, .42, PALE, n, r)
    m.ellipsoid(x, y - .62, z + .7, .21, .28, .22, PALE, n, r)
    if m.detail:
        for d in (-.24, .24):
            m.ellipsoid(x + d, y - .55, z + .2, .12, .5, .12, PALE, 6, 3)
            m.ellipsoid(x + d * 1.3, y + 1.1, z + .32, .16, .42, .28, PALE, 6, 3)


def lantern(m):
    """The Choragic Monument of Lysicrates, rebuilt on the roof in the 1960s."""
    n = 24 if m.detail else 14
    m.column(0, 0, 16.4, 4.25, 3.6, WHITE, n, cap=False)
    m.column(0, 0, 20.0, 4.4, .2, WHITE, n)
    m.column(0, 0, 20.2, 3.35, .35, WHITE, n)
    m.column(0, 0, 20.55, 3.05, .4, WHITE, n)
    base, top = 20.95, 27.0
    k = 12
    phase = -pi / 2 - pi / k        # a flat face toward Dock Street
    ring = [(2.2 * cos(phase + tau * i / k), 2.2 * sin(phase + tau * i / k)) for i in range(k)]
    m.sides(ring, base, ring, top, WHITE)
    for i in range(6):
        a = -pi / 2 + tau * i / 6
        half = 1.35 / 2
        c, s = cos(a), sin(a)
        p = [(2.24 * c - d * s, 2.24 * s + d * c) for d in (-half, half)]
        w = m.wall(*p)
        window(m, w, half, 21.5, 1.15, 3.3, True, 4, 6, False)
        window(m, w, half, 25.35, 1.15, .7, False, 4, 2, False)
        if m.detail:
            w.box(half, 24.95, 1.35, .14, .2, WHITE)
        b = a + pi / 6
        x, y = 2.5 * cos(b), 2.5 * sin(b)
        q = 8 if m.detail else 5
        m.column(x, y, base, .3, 5.2, WHITE, q, .26, cap=False)
        m.column(x, y, top - .9, .27, .45, WHITE, q, .36)
        m.column(x, y, top - .47, .28, .47, WHITE, 8 if m.detail else 5, .46, cap=False)
        if m.detail:
            m.column(x, y, base, .4, .22, WHITE, 8)
    m.lathe(0, 0, [(2.2, top), (2.95, top), (2.95, 27.55), (3.0, 27.55), (3.0, 28.1), (3.25, 28.2),
                   (3.25, 28.45), (3.65, 28.6), (3.65, 29.0), (3.3, 29.0)] if m.detail else
            [(2.2, top), (2.95, top), (2.95, 28.1), (3.65, 28.6), (3.65, 29.0), (3.3, 29.0)], WHITE, n)
    m.lathe(0, 0, [(3.35, 29.0), (2.6, 29.2), (1.6, 29.65), (1.0, 30.2)], COPPER, n)
    if m.detail:
        for i in range(24):
            a = tau * i / 24
            x, y = 3.5 * cos(a), 3.5 * sin(a)
            m.box(x, y, 29.0, .08, .34, .26, WHITE, a, bottom=False)
        for i in range(3):          # leafy scrolls at the foot of the finial
            a = -pi / 2 + tau * i / 3
            m.beam((2.1 * cos(a), 2.1 * sin(a), 29.55), (.8 * cos(a), .8 * sin(a), 30.35), .16, WHITE, 6, .1)
    else:
        m.column(0, 0, 29.0, 3.5, .26, WHITE, n, cap=False)
    m.lathe(0, 0, [(.75, 30.1), (.4, 30.5), (.5, 30.9), (.38, 31.2), (.42, 31.6), (.75, 32.0), (.72, 32.2),
                   (.3, 32.4), (.12, 32.9)] if m.detail else
            [(.75, 30.1), (.42, 30.9), (.42, 31.6), (.75, 32.1), (.12, 32.9)], WHITE, 10 if m.detail else 6)
    m.beam((0, 0, 32.8), (0, 0, 35.0), .055, GOLD, 5, .035)
    # Gilded weathervane.
    m.beam((-1.0, 0, 34.55), (.9, 0, 34.55), .05, GOLD, 4)
    for s in (-1, 1):
        q = [(.35, s * .03, 34.3), (1.0, s * .03, 34.3), (1.0, s * .03, 34.85), (.35, s * .03, 34.6)]
        t = [(-1.0, s * .03, 34.4), (-.7, s * .03, 34.35), (-.7, s * .03, 34.8), (-1.25, s * .03, 34.55)]
        m.quad(*(q if s < 0 else q[::-1]), GOLD)
        m.quad(*(t if s < 0 else t[::-1]), GOLD)


def build(m):
    body(m)
    roofs(m)
    portico(m)
    shoulders(m)
    lantern(m)
