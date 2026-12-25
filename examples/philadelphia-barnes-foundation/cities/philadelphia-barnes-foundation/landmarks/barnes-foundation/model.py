"""The Barnes Foundation on the Benjamin Franklin Parkway, Philadelphia.

X runs along the building toward Logan Square, and the Parkway is on the
negative Y side. The origin is under the middle of the light box. Outlines and
roof heights follow the federal lidar. Zero is the terrace around the walls.
"""
from random import Random

from art import glass, leaf, metal, pavers, warm, washed, water

PLACE = dict(
    name="Barnes Foundation",
    at=[-75.17283306, 39.96065748],
    angle=-43.45,
    group="attraction",
    view=[4, 0, 7, 18.7, 58, 72],
    detail=80,
    replace=[
        [-31.3, 9.4, 56.8, 23.05],
        [-42.9, -5.3, 56.8, 9.4],
        [-25.1, -21.1, 44.3, -5.3],
        [44.3, -10.2, 56.8, -5.3],
    ],
    lot=dict(ground=[[-45, -31], [48, -31], [48, -17], [61, -17], [61, 20], [69, 20],
                     [69, 37], [3, 37], [3, 24], [-31.4, 24], [-31.4, 12], [-45, 12]], surface="lawn"),
)

SLABS = ["ded2bd", "d5c8b1", "e6dccb", "cdc0aa", "dbccb0"]
COPING = "ddd7cb"
JOINT = "57534e"                      # shadow gaps between the stone panels
CONCRETE = "b9b6ae"
TERRACE = pavers("c9c3b7")
ROOF = "c6c8c7"
MONITOR = "d3d5d3"
FROST = [washed("e4e6da"), washed("ecebdf"), washed("dce1d7")]
FIN = metal("9db0b3")
RIM = metal("8d989b")
SOLAR = glass("2f456b")
SOLARLINE = "8394a8"
SEDUM = leaf("85844c")
OAK = "8a5a35"
PANE = glass("39434a")
ROOM = warm("5a5348")
SOFFIT = washed("e3d3b6")
POOL = water("35434a")
CURB = "4c5052"

BASE, LOW, MID, WALL, TOP = .3, 4.2, 7.9, 11.5, 11.75
DECK = 11.25                          # roof surface behind the parapet
GX0, GX1, GY0, GY1 = -25.1, 42.47, -21.08, -5.3        # gallery block
PX0, PX1, PY0, PY1 = -31.3, 56.8, 9.4, 23.05           # pavilion bar
EX0, EY0 = 44.3, -10.2                                  # its return to the south
BX0, BX1, BY0, BY1 = -42.9, 42.87, -5.3, 9.4            # light box
BOX, SPLIT, CROWN = 9.2, 14.2, 19.1
COURT = (26.8, -17.3, 32.0, -7.2)     # garden inside the gallery block
ENTRY = (28.8, 32.8)                  # visitors' portal on the north side
PIT = (-17, 16.8, -12.1, 21.8)        # small light well in the green roof


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def window(m, w, s0, s1, z0, z1, lit=False, across=3, up=4, frame=OAK):
    """An oak window set back into the stone."""
    s, width = (s0 + s1) / 2, s1 - s0
    w.panel(s, z0, width, z1 - z0, frame, -.2)
    w.panel(s, z0 + .1, width - .2, z1 - z0 - .2, ROOM if lit else PANE, -.17)
    if m.detail:
        for i in range(1, across):
            w.panel(s0 + width * i / across, z0 + .1, .07, z1 - z0 - .2, frame, -.14)
        for i in range(1, up):
            w.panel(s, z0 + (z1 - z0) * i / up - .035, width - .2, .07, frame, -.13)


def slab(m, w, rnd, s0, s1, z0, z1):
    """One stone panel. Close up it is a patchwork of large slabs."""
    tone = rnd.randrange(len(SLABS))
    cut = s0 + (s1 - s0) * rnd.choice((.36, .5, .64))
    splits = [[rnd.uniform(.25, .42), rnd.uniform(.6, .78)] for _ in range(2)]
    tones = [rnd.randrange(len(SLABS)) for _ in range(6)]
    if not m.detail or s1 - s0 < 1.5 or z1 - z0 < 2:
        w.panel((s0 + s1) / 2, z0, s1 - s0, z1 - z0, SLABS[tone], 0)
        return
    for c, (a, b) in enumerate(((s0, cut), (cut, s1))):
        rows = [0, *splits[c], 1]
        for r in range(3):
            lo, hi = z0 + (z1 - z0) * rows[r], z0 + (z1 - z0) * rows[r + 1]
            w.panel((a + b) / 2, lo, b - a, hi - lo, SLABS[tones[c * 3 + r]], 0)


def stone(m, a, b, seed, openings=()):
    """A wall of staggered panels in three courses over recessed joints.

    An opening is (from, to, bottom, top, kind). A blank stone panel fills the
    rest of its course, set back like the ones over the gallery windows.
    """
    w, rnd = m.wall(a, b), Random(seed)
    m.quad(w.pt(0, 0, -.22), w.pt(w.length, 0, -.22), w.pt(w.length, WALL, -.22), w.pt(0, WALL, -.22), JOINT)
    for k, (z0, z1) in enumerate(((BASE, LOW), (LOW, MID), (MID, WALL))):
        holes = sorted(o for o in openings if o[2] < z1 - .05 and o[3] > z0 + .05)
        at = 0
        for hole in holes + [None]:
            end = hole[0] if hole else w.length
            n = max(1, round((end - at) / 3.35))
            cuts = [at + (end - at) * i / n for i in range(n + 1)]
            for i in range(1, n):
                cuts[i] += rnd.uniform(-.75, .75)
            for i, (s0, s1) in enumerate(zip(cuts, cuts[1:])):
                gap = rnd.choice((.05, .09, .16)) if i else 0
                if s1 - s0 - gap > .1:
                    slab(m, w, rnd, s0 + gap, s1, z0 + .03, z1 - .03)
            if hole:
                s0, s1, lo, hi, kind = hole
                if kind != "void":
                    if lo - z0 > .15:
                        w.panel((s0 + s1) / 2, z0, s1 - s0, lo - z0, SLABS[1], -.05)
                    if z1 - hi > .15:
                        w.panel((s0 + s1) / 2, hi, s1 - s0, z1 - hi, SLABS[3], -.16)
                at = s1
    for s0, s1, z0, z1, kind in openings:
        if kind == "slit":
            window(m, w, s0, s1, z0, z1, False, 1, 1)
        elif kind != "void":
            window(m, w, s0, s1, z0, z1, kind.startswith("lit"), 2 if s1 - s0 > 3 else 3, 2 if s1 - s0 > 3 else 4)
    return w


def parapet(m, ring):
    """Pale coping around a roof, with its inner face."""
    for w in m.walls(ring):
        m.quad(w.pt(0, DECK, 0), w.pt(w.length, DECK, 0), w.pt(w.length, TOP, 0), w.pt(0, TOP, 0), COPING)
        m.quad(w.pt(0, TOP, 0), w.pt(w.length, TOP, 0), w.pt(w.length - .4, TOP, -.4), w.pt(.4, TOP, -.4), COPING)
        m.quad(w.pt(w.length, DECK, -.4), w.pt(0, DECK, -.4), w.pt(0, TOP, -.4), w.pt(w.length, TOP, -.4), COPING)


def gallery(m):
    """The collection galleries, with the old house's window rhythm to the Parkway."""
    mid = 8.7 - GX0
    front = []
    for i, d in enumerate((-27.3, -16.2, -11.8, 11.8, 16.2, 27.3)):
        front.append((mid + d - .8, mid + d + .8, .95, 3.75, "lit" if i in (2, 5) else "dark"))
    for i, d in enumerate((-16.2, -11.8, 11.8, 16.2)):
        front.append((mid + d - .75, mid + d + .75, MID + .1, 9.85, "lit" if i == 3 else "dark"))
    for i, d in enumerate((-4.6, 0, 4.6)):
        front.append((mid + d - 1.05, mid + d + 1.05, .45, 4.15, "lit" if i == 1 else "dark"))
    stone(m, (GX0, GY0), (GX1, GY0), 11, front)
    stone(m, (GX1, GY0), (GX1, -10.6), 12)
    # A tall slot parts the west wall, beside the terrace.
    stone(m, (GX0, -9.9), (GX0, GY0), 13)
    stone(m, (GX0, GY1), (GX0, -7.7), 14)
    for y, d in ((-7.7, 1), (-9.9, -1)):
        p = [(GX0, y, 0), (-22, y, 0), (-22, y, TOP), (GX0, y, TOP)]
        m.quad(*(p if d < 0 else p[::-1]), SLABS[3])
    w = m.wall((-22, -7.7), (-22, -9.9))
    w.panel(1.1, 0, 2.2, TOP, JOINT, 0)
    w.panel(1.1, .1, 1.1, 2.6, PANE, .05)
    # East end: a glazed slot between the two stone blocks.
    m.quad((GX1, -10.6, 0), (40.2, -10.6, 0), (40.2, -10.6, TOP), (GX1, -10.6, TOP), SLABS[1])
    w = m.wall((40.2, -7.4), (EX0, -7.4))
    w.panel(w.length / 2, 0, w.length, TOP, OAK, 0)
    for i in range(3):
        w.panel(w.length / 2, .2 + 3.8 * i, w.length - .3, 3.6, ROOM if i < 2 else PANE, .05)
    if m.detail:
        w.panel(w.length / 2, .2, .09, 11.2, OAK, .09)
    m.cap(rect(40.2, -7.4, EX0, PY0), DECK, ROOF)
    # Roof, open over the garden and stepped around the slots.
    ring = [(GX0, GY0), (GX1, GY0), (GX1, -10.6), (40.2, -10.6), (40.2, GY1), (-22, GY1), (-22, -9.9), (GX0, -9.9)]
    m.cap(ring, DECK, ROOF, [rect(*COURT)[::-1]])
    m.cap(rect(GX0, -7.7, -22, GY1), DECK, ROOF)
    parapet(m, ring)
    x0, y0, x1, y1 = COURT
    for w in m.walls(rect(*COURT)[::-1]):
        m.quad(w.pt(0, 0), w.pt(w.length, 0), w.pt(w.length, DECK), w.pt(0, DECK), SLABS[1])
        w.panel(w.length / 2, .3, w.length * .8, 3.5, PANE, .05)
        w.panel(w.length / 2, 5, w.length * .8, 3.2, PANE, .05)
    m.cap(rect(*COURT), .05, "6d7050")
    m.tree(29.4, -12.8, .05, 5.4, "Acer rubrum")
    # Clerestory monitors light the rooms from above.
    for x0, y0, x1, y1, z in ((-21.3, -19.5, -16.3, -5.6, 12.65), (-15, -17.5, -10.3, -7.8, 12.7),
                              (-9, -11.7, 1.3, -5.7, 13.5), (-7.8, -19.3, -1, -14.3, 12.8),
                              (1.3, -12, 15, -9, 12.3), (6, -8.7, 10.3, -5.6, 13),
                              (15, -11.7, 25.6, -5.8, 13.5), (17.9, -19.3, 24.9, -13.1, 12.85),
                              (33, -19.5, 38.2, -5.6, 12.65)):
        m.prism(rect(x0, y0, x1, y1), DECK, z, "aeb7b8", cap=MONITOR)
        if m.detail:
            for w in m.walls(rect(x0, y0, x1, y1)):
                w.panel(w.length / 2, z - .75, w.length - .6, .5, PANE, .04)


def pavilion(m):
    """The L-shaped wing with its green roof, portal and corner window."""
    s = lambda u: PX1 - u
    north = [(s(ENTRY[1]), s(ENTRY[0]), BASE, MID, "void"),
             (s(41.2), s(40.3), MID + .1, 10.7, "slit"), (s(38.0), s(37.5), 6.2, MID, "slit"),
             (s(20.3), s(19.8), 6.2, MID, "slit"), (s(12.2), s(9.7), MID + .05, 10.6, "dark"),
             (s(2.6), s(2.1), 6.4, MID, "slit"), (s(-3.4), s(-3.9), 6.4, MID, "slit"),
             (s(9.4), s(-1.6), .5, 2.7, "ribbon"), (s(-5.2), s(-7), .9, 2.8, "dark"),
             (s(-27.2), s(PX0), MID + .05, 11.1, "lit")]
    ribbon = [o for o in north if o[4] == "ribbon"][0]
    w = stone(m, (PX1, PY1), (PX0, PY1), 21, [(*o[:4], "void") if o is ribbon else o for o in north])
    a, b, z0, z1, _ = ribbon
    w.panel((a + b) / 2, z1, b - a, LOW - z1, SLABS[0], -.02)
    for i in range(6):                              # lower-level windows onto the garden
        c = a + (b - a) * (i + .5) / 6
        window(m, w, c - .85, c + .85, z0, z1, i in (1, 4), 2, 1)
    stone(m, (PX1, EY0), (PX1, PY1), 22, [(25, 27.2, MID + .1, 10.5, "dark"), (7.4, 7.8, 5.4, MID, "slit"),
                                          (15.2, 15.6, 5.4, MID, "slit")])
    stone(m, (EX0, EY0), (PX1, EY0), 23)
    stone(m, (EX0, -7.4), (EX0, EY0), 24)
    stone(m, (PX0, PY1), (PX0, PY0), 25, [(0, 3.4, MID + .05, 11.1, "lit")])
    # Portal: a dark recess with an oak and glass end, open to the sky inside.
    x0, x1 = ENTRY
    m.quad((x0, PY1, 0), (x0, 15.8, 0), (x0, 15.8, DECK), (x0, PY1, DECK), SLABS[3])
    m.quad((x1, 15.8, 0), (x1, PY1, 0), (x1, PY1, DECK), (x1, 15.8, DECK), SLABS[3])
    w = m.wall((x1, 15.8), (x0, 15.8))
    w.panel(2, 0, 4, DECK, JOINT, 0)
    w.panel(2, .1, 3.4, 5.2, OAK, .05)
    for d in (-.8, .8):
        w.panel(2 + d, .2, 1.45, 5, ROOM, .1)
    m.quad((x0, PY1 - .3, MID), (x0, PY1 - .3, DECK), (x1, PY1 - .3, DECK), (x1, PY1 - .3, MID), SLABS[1])
    m.quad((x0, PY1 - .3, MID), (x1, PY1 - .3, MID), (x1, PY1, MID), (x0, PY1, MID), SLABS[3])
    m.cap(rect(x0, 15.8, x1, PY1), .06, TERRACE)
    # Green roof in long beds between pale walks.
    ring = [(PX0, PY0), (EX0, PY0), (EX0, EY0), (PX1, EY0), (PX1, PY1), (PX0, PY1)]
    hole = rect(x0, 15.8, x1, 22.5)[::-1]
    m.cap(ring, DECK, COPING, [hole, rect(*PIT)[::-1]])
    parapet(m, ring)
    z = DECK + .16
    for bed in (rect(-30.5, 10.3, -18.6, 22.2), rect(-10.7, 10.3, 27.9, 22.2),
                [(33.8, 10.3), (EX0, 10.3), (EX0, -9.4), (56, -9.4), (56, 22.2), (39.2, 22.2), (39.2, 14), (33.8, 14)]):
        m.prism(bed, DECK, z, COPING, cap=SEDUM)
    for w in m.walls(rect(*PIT)[::-1]):
        m.quad(w.pt(0, 6.5), w.pt(w.length, 6.5), w.pt(w.length, DECK), w.pt(0, DECK), CONCRETE)
    m.cap(rect(*PIT), 6.5, "7f8483")
    m.prism(rect(34.3, 15, 37.9, 21.8), DECK, 11.95, COPING, cap="b7c1c3")     # skylight
    if m.detail:
        m.box(-14.6, 12.6, DECK, 1.5, 1.5, .9, CONCRETE)


def lightbox(m):
    """Frosted glass canopy over the court, reaching 18 m past it to the west."""
    ring = rect(BX0, BY0, BX1, BY1)
    for j, w in enumerate(m.walls(ring)):
        # Below the roofs only the overhanging end is exposed.
        long = j in (0, 2)
        n = round(w.length / (2.15 if m.detail else 6.45))
        for i in range(n):
            a, b = w.length * i / n, w.length * (i + 1) / n
            x = w.xy((a + b) / 2)[0]
            low = BOX if x < -20 else DECK
            w.panel((a + b) / 2, low, b - a, SPLIT - low, FROST[(i * 5 + j) % 3], 0)
            w.panel((a + b) / 2, SPLIT, b - a, CROWN - .25 - SPLIT, FROST[(i * 7 + j + 1) % 3], 0)
            if m.detail and i:
                w.box(a, low, .07, .16, CROWN - .25 - low, FIN, .08)
        w.panel(w.length / 2, SPLIT - .05, w.length, .1, FIN, .05)
        if long:
            c = (abs(-20 - w.a[0])) / 2
            w.panel(c if j == 0 else w.length - c, BOX, 2 * c, .14, RIM, .06)
        elif j == 3:
            w.panel(w.length / 2, BOX, w.length, .14, RIM, .06)
    # Edge upstand and the field of solar panels.
    inner = rect(BX0 + 1.1, BY0 + 1, BX1 - 1.1, BY1 - 1)
    m.sides(ring, CROWN - .25, ring, CROWN, RIM)
    for (a, b), (c, d) in zip(zip(ring, ring[1:] + ring[:1]), zip(inner, inner[1:] + inner[:1])):
        m.quad((*a, CROWN), (*b, CROWN), (*d, 18.42), (*c, 18.42), "dfe3e3")
    m.cap(inner, 18.42, "cfd5d6")
    x0, x1, y0, y1, z = -40.5, 40.3, -3.2, 7.3, 18.56
    m.prism(rect(x0, y0, x1, y1), 18.42, z, SOLARLINE, cap=SOLAR)
    if m.detail:
        for i in range(1, 6):
            y = y0 + (y1 - y0) * i / 6
            m.cap(rect(x0, y - .05, x1, y + .05), z + .03, SOLARLINE)
        for i in range(1, 27):
            x = x0 + (x1 - x0) * i / 27
            m.cap(rect(x - .05, y0, x + .05, y1), z + .04, SOLARLINE)
    # Folded ceiling over the west terrace, and the court's glass end wall.
    a, b, c, d = (BX0, BY0, BOX), (-24, BY0, BOX), (-24, BY1, BOX), (BX0, BY1, BOX)
    e, f = (-37.5, 2.05, 12.7), (-24, 2.05, 12.7)
    m.quad(a, e, f, b, SOFFIT)
    m.quad(c, f, e, d, SOFFIT)
    m.tri(d, e, a, SOFFIT)
    w = m.wall((-24, BY1), (-24, BY0))
    w.panel(w.length / 2, 0, w.length, 12.7, OAK, 0)
    for i in range(6):
        s = w.length * (i + .5) / 6
        w.panel(s, .15, 2.25, 2.9, ROOM if i in (1, 2, 4) else PANE, .05)
        w.panel(s, 3.2, 2.25, 5.8, ROOM if i in (2, 3) else PANE, .05)
    # Court walls beside the terrace, gallery on one side, pavilion on the other.
    m.quad((-24, PY0, 0), (PX0, PY0, 0), (PX0, PY0, TOP), (-24, PY0, TOP), SLABS[4])
    m.quad((-24, PY0, 0), (-24, PY0, TOP), (PX0, PY0, TOP), (PX0, PY0, 0), SLABS[4])
    m.quad((GX0, GY1, 0), (-24, GY1, 0), (-24, GY1, BOX), (GX0, GY1, BOX), SLABS[4])
    m.light(-31, 2, 5.5, 11, "ffd9a0")


def grounds(m):
    m.cap(rect(-44, BY0, -24, PY0 - .4), .06, TERRACE)
    m.box(-38.15, PY0 + .3, 0, 13.7, .4, 3.15, CONCRETE)      # terrace garden walls
    m.box(-35, -9.7, 0, 19.6, .5, 1.6, CONCRETE)
    m.cap(rect(27, PY1 + .05, 31.1, 36), .06, TERRACE)      # bridge between the pools
    for x0, x1 in ((7.2, 26.6), (31.5, 65)):
        m.prism(rect(x0, 23.3, x1, 29.4), 0, .1, CURB, cap=CURB)
        m.cap(rect(x0 + .35, 23.65, x1 - .35, 29.05), .13, POOL)
    for x, y, h in ((-17, -24.3, 3.6), (-8.2, -24.6, 3.4), (-1, -24.4, 3.8), (23, -24.4, 4), (33, -24.4, 3.5)):
        m.tree(x, y, 0, h, "Cornus florida")
    if m.detail:
        m.tree(-33.5, 5.8, .06, 5, "Acer rubrum")


def build(m):
    gallery(m)
    pavilion(m)
    lightbox(m)
    grounds(m)
