"""Pacific Tower, the former U.S. Marine Hospital on Beacon Hill, Seattle.

The origin is under the middle of the tower. The entrance court is on the
negative Y side and Z is measured from the entrance grade. Outlines, roof
tiers and parapets follow the 2021 federal lidar.
"""
from math import cos, pi, sin

from art import (ashlar, brass, brick, curtain, glass, leaf, metal, rectangle,
                 warm)

PLACE = dict(
    name="Pacific Tower",
    at=[-122.31598968, 47.59280988],
    angle=-.1,
    group="attraction",
    view=[10, 0, 23, 18.2, 60, -28],
    detail=80,
    replace=[[[-39.8, -18.9], [-30.4, -18.9], [-30.4, -17], [-26.3, -17], [-26.3, -8], [-7, -8], [-7, -11.6],
              [7, -11.6], [7, -8], [26.3, -8], [26.3, -17], [30.4, -17], [30.4, -18.9], [39.8, -18.9],
              [39.8, -8.7], [56.7, -8.7], [56.7, -18.6], [70.3, -18.6], [70.3, 24], [57, 24], [57, 28],
              [16, 28], [16, 27], [6, 30.6], [-6, 30.6], [-16, 27], [-23.6, 26], [-27, 23], [-27, 5.9],
              [-26.3, 3.9], [-39.8, 3.9]]],
    lot=dict(ground=[[-40.3, -19.4], [40.4, -19.4], [40.4, -9.2], [56.1, -9.2], [56.1, -19.1], [70.8, -19.1],
                     [70.8, 24.5], [57.5, 24.5], [57.5, 28.5], [16.4, 28.5], [6.3, 31.1], [-6.3, 31.1],
                     [-16.4, 27.5], [-23.9, 26.5], [-27.5, 23.3], [-27.5, 4.4], [-40.3, 4.4]], surface="plaza"),
)

BUFF = brick("c99b72")
PIER = brick("d6aa80")
DARK = brick("935845")            # rust bands of the end wings
SPANDREL = brick("b27c56")        # woven panels between the piers
TERRA = "b0644a"
COPING = "b98a68"
NEW = brick("c1916a")             # the 1994 addition
STONE = ashlar("b9ab97")
STONE2 = ashlar("a2947f")
WHITE = "ded9cd"
WEAVE = "8c5a40"
PANE = glass("43525d")
LAMP = warm("56616a")             # the same glass by day, a lit room at night
SKIN = curtain("6f97a0")
ROOF = "77766f"
PALE = "d3d0c7"
GEAR = metal("a7aca9")
BRONZE = brass("6b5638")

# Window centres above the entrance grade. The ornamented storey is taller.
FLOORS = [3.3 + 3.75 * i for i in range(8)] + [35.2, 38.9, 42.5]
BAYS = [10.35, 12.9, 15.1, 17.3, 19.5, 21.7, 24.5]


def room(i, j, k=0):
    """A fixed scatter of occupied rooms, about one in six."""
    return LAMP if (i * 37 + j * 59 + k * 83 + i * j * 13 + (i + k) * (j + 3) * 7) % 53 < 9 else PANE


def tier(m, ring, z, top, roof, tint=BUFF, deck=ROOF, wall=.55, edge=COPING):
    """Walls, a coping, and a roof deck sunk behind the parapet."""
    m.sides(ring, z, ring, top, tint)
    if not m.detail:
        m.cap(ring, top, deck)
        return
    inner = inset(ring, wall)
    n = len(ring)
    for i in range(n):
        j = (i + 1) % n
        m.quad((*ring[i], top), (*ring[j], top), (*inner[j], top), (*inner[i], top), edge)
        m.quad((*inner[j], roof), (*inner[i], roof), (*inner[i], top), (*inner[j], top), tint)
    m.cap(inner, roof, deck)


def inset(ring, d):
    out = []
    for i, (x, y) in enumerate(ring):
        a, b = ring[i - 1], ring[(i + 1) % len(ring)]
        u, v = (x - a[0], y - a[1]), (b[0] - x, b[1] - y)
        p, q = (u[0] ** 2 + u[1] ** 2) ** .5, (v[0] ** 2 + v[1] ** 2) ** .5
        n1, n2 = (-u[1] / p, u[0] / p), (-v[1] / q, v[0] / q)
        k = d / (1 + n1[0] * n2[0] + n1[1] * n2[1])
        out.append((x + (n1[0] + n2[0]) * k, y + (n1[1] + n2[1]) * k))
    return out


def rect(w, s, e, n):
    return [(w, s), (e, s), (e, n), (w, n)]


def flip(ring, side):
    """The east half of the plan, or its mirror image."""
    return ring if side > 0 else [(-x, y) for x, y in ring[::-1]]


def face(m, side, a, b):
    """A wall of the east half, or its mirror image. B follows A anticlockwise."""
    return m.wall(a, b) if side > 0 else m.wall((-b[0], b[1]), (-a[0], a[1]))


def pane(m, w, s, z, tint, width=1.2, h=2.05, out=.07, frame=False):
    if frame:
        w.panel(s, z - h / 2 - .1, width + .2, h + .2, WHITE, out - .03)
    w.panel(s, z - h / 2, width, h, tint, out)
    if m.detail:
        w.panel(s, z - .04, width, .08, WHITE, out + .03)
        if frame:
            for t in (-width / 6, width / 6):
                w.panel(s + t, z - h / 2, .08, h, WHITE, out + .03)


def grid(m, w, bays, floors, key, width=1.2, sill=None, out=.07):
    for i, s in enumerate(bays):
        for j, z in enumerate(floors):
            pane(m, w, s, z, room(i, j, key), width, out=out)
            if sill and m.detail:
                w.panel(s, z - 1.25, width + .3, .2, sill, out)


def woven(m, w, s, floors, width):
    """Two dark courses in each spandrel between rows of windows."""
    if m.detail:
        for z, up in zip(floors, floors[1:]):
            if up - z < 4:
                for k in (1.45, 1.95, 2.45):
                    w.panel(s, z + k, width, .16, WEAVE, .06)


def tower(m):
    # Three nested plans give the notched corners.
    shoulder = [(-9, -7.6), (-7.6, -9), (7.6, -9), (9, -7.6), (9, 7.4), (7.6, 8.8), (-7.6, 8.8), (-9, 7.4)]
    tier(m, shoulder, 0, 53.75, 52.5)
    tier(m, [(-7.1, -10.1), (7.1, -10.1), (7.1, -3.9), (9.2, -3.9), (9.2, 3.1), (7.1, 3.1), (7.1, 10),
             (-7.1, 10), (-7.1, 3.1), (-9.2, 3.1), (-9.2, -3.9), (-7.1, -3.9)], 0, 58.3, 56.65)
    # The fin wall along the roof, taller at both fronts.
    for y0, y1, x, h in ((-10.5, -5, .5, 60.6), (-5, 3.5, .5, 59.1), (3.5, 10.4, .5, 60.6),
                         (-10.4, -8.1, 3, 59.2), (7, 10.3, 3, 59.2)):
        m.box(0, (y0 + y1) / 2, 56.4, 2 * x, y1 - y0, h - 56.4, PIER, top=COPING, bottom=False)
    m.box(-5.4, -.4, 56.6, 2.4, 2.4, 2.7, GEAR, bottom=False)
    if m.detail:
        m.box(-4.4, 4.6, 56.6, 2.6, 3.4, 1.3, GEAR, bottom=False)
        m.box(3.6, -5.4, 56.6, 3.4, 1.8, .9, GEAR, bottom=False)

    for north in (0, 1):
        w = m.wall((7.1, 10), (-7.1, 10)) if north else m.wall((-7.1, -10.1), (7.1, -10.1))
        c = 7.1
        base = 41.4 if north else 9.6
        floors = [z for z in FLOORS + [46.4] if z - 1.2 > base]
        for i, u in enumerate((-3.75, -1.25, 1.25, 3.75)):
            w.panel(c + u, base, 1.36, 48.2 - base, SPANDREL, .03)
            for j, z in enumerate(floors):
                pane(m, w, c + u, z, room(i, j, 3 + north), 1.3)
            woven(m, w, c + u, floors, 1.2)
            w.panel(c + u, 48.1, 1.5, .9, TERRA, .1)
            if abs(u) < 2:                    # paired lancets in the crown
                w.panel(c + u, 49.7, 1.3, 5.2, PANE, .07)
                m.tri(w.pt(c + u - .65, 54.9, .07), w.pt(c + u + .65, 54.9, .07), w.pt(c + u, 55.8, .07), PANE)
                w.panel(c + u, 56.3, 1.3, .85, TERRA, .07)
                w.panel(c + u, 57.3, 1, 1.1, PANE, .07)
            else:
                w.panel(c + u, 55.1, 1.5, 1.1, TERRA, .07)
        for u, h, d in ((0, 60.3, .75), (-2.5, 59.2, .6), (2.5, 59.2, .6), (-5, 48.9, .45), (5, 48.9, .45)):
            w.box(c + u, base - .3 if north else 0, 1.0 if abs(u) < 4 else .8, d, h - (base - .3 if north else 0), PIER, .12, top=TERRA)
        if m.detail:
            for z in FLOORS[8:9] + [57.6]:
                for u in (-6, 6):
                    w.panel(c + u, z + .8, 1.5, .22, TERRA, .04)
            for i in range(9):                # beaded coping at the crown
                for u in (-1, 1):
                    w.box(c + u * (3.35 + i * .42), 58.2, .24, .3, .3, TERRA, -.1)
    # Chamfered corner windows stack beside the shaft.
    for side in (-1, 1):
        for k, (a, b) in enumerate((((7.6, -9), (9, -7.6)), ((9, 7.4), (7.6, 8.8)))):
            w = face(m, side, a, b)
            for j, z in enumerate(FLOORS + [46.4]):
                if k and z < 38:
                    continue
                pane(m, w, w.length / 2, z, room(j, k, 5 + side), 1.5, 2.1, frame=True)
            w.panel(w.length / 2, 52.2, 1.9, .5, TERRA, .04)
        w = face(m, side, (9.2, -3.9), (9.2, 3.1))
        for s in (1.4, 3.5, 5.6):
            w.panel(s, 49.7, 1.2, 5.2, PANE, .07)
            w.panel(s, 55.6, 1.4, .9, TERRA, .07)


def shoulders(m, side):
    ring = flip(rect(7, -8, 26.3, 5.9), side)
    tier(m, ring, 0, 45.4, 44.2)
    m.prism(flip(rect(8.8, -3.9, 13.3, 5.7), side), 44.1, 47.8, BUFF, ROOF)
    w = face(m, side, (7, -8), (26.3, -8))
    at = (lambda x: x - 7) if side > 0 else (lambda x: 26.3 - x)
    for i, x in enumerate(BAYS):
        s = at(x)
        if 0 < i < 6:
            w.panel(s, 1.6, 1.34, 42.6, SPANDREL, .03)
            woven(m, w, s, FLOORS, 1.15)
            if m.detail:                      # carved panels under the upper rows
                for z, tint in ((31.4, "d8ae84"), (32.5, "d8ae84"), (43.8, TERRA)):
                    w.panel(s, z, 1.1, .75, tint, .06)
        for j, z in enumerate(FLOORS):
            pane(m, w, s, z, room(i, j, 9 + side), 1.25)
    for x in (11.8, 14, 16.2, 18.4, 20.6, 22.8):
        w.box(at(x), 0, .85, .4, 44.8, PIER, .1, top=COPING)
    for z in (36.8, 40.6, 44.1):              # brick stripes on the plain corners
        for x, width in ((24.8, 2.9), (10.1, 2.2)):
            w.panel(at(x), z, width, .34, DARK, .04)
    if m.detail:
        for x in (24.5, 10.35):               # small hexagons at the tall storey
            s = at(x)
            p = [w.pt(s + .42 * cos(pi * i / 3), 32.4 + .42 * sin(pi * i / 3), .06) for i in range(6)]
            for i in range(1, 5):
                m.tri(p[0], p[i], p[i + 1], TERRA)
    # The end wall above the wings, and the north wall above the addition.
    w = face(m, side, (26.3, -8), (26.3, 5.9))
    grid(m, w, (3.2, 7, 10.8), FLOORS[9:], 14 + side, sill=TERRA)
    w = face(m, side, (26.3, 5.9), (16, 5.9))
    grid(m, w, (1.6, 4.0, 6.4, 8.8), FLOORS[3:], 17 + side, sill=TERRA)
    w = face(m, side, (16, 5.9), (9, 5.9))
    grid(m, w, (1.4, 3.8), FLOORS[9:], 20 + side, sill=TERRA)


def banded(m, w, floors, bays, key, a=0, b=None):
    """Alternating rust bands with windows cut into them."""
    b = w.length if b is None else b
    for j, z in enumerate(floors):
        if j or z > 4:
            w.panel((a + b) / 2, z - 1.05, b - a, 2.1, DARK, .035)
            if m.detail:
                w.panel((a + b) / 2, z - 1.35, b - a, .16, TERRA, .05)
                w.panel((a + b) / 2, z - .1, b - a, .1, "6f3a2c", .05)
        for i, s in enumerate(bays):
            pane(m, w, s, z, room(i, j, key), 1.2)


def wing(m, side):
    low = FLOORS[:7]
    # Outer block with chamfered corners toward the court.
    front = flip([(30.4, -17.4), (31.9, -18.9), (38.3, -18.9), (39.8, -17.4), (39.8, -6.9), (30.4, -6.9)], side)
    tier(m, front, 0, 28.9, 27.8)
    inner = flip([(26.3, -15.5), (27.8, -17), (30.6, -17), (30.6, -6.9), (26.3, -6.9)], side)
    tier(m, inner, 0, 28.9, 27.9)
    m.prism(flip(rect(26.3, -11, 31, -6.8), side), 27.9, 34, BUFF, ROOF)
    tier(m, flip(rect(30.4, -6.9, 39.8, 3.9), side), 0, 30.8, 30.2)
    m.prism(flip(rect(31.5, -5, 39.8, 1.9), side), 30.2, 32.5, BUFF, ROOF)
    tier(m, flip(rect(26.2, -6.9, 32.1, 3.9), side), 0, 37.6, 36.9)

    w = face(m, side, (31.9, -18.9), (38.3, -18.9))
    banded(m, w, low, (2.1, 4.5) if side > 0 else (1.9, 4.3), 23 + side)
    w = face(m, side, (27.8, -17), (30.4, -17))
    banded(m, w, low, (), 0)
    w = face(m, side, (26.3, -8), (26.3, -15.5))
    banded(m, w, low, (2.2,), 26 + side)
    w = face(m, side, (39.8, -17.4), (39.8, 3.9))
    if side > 0:
        banded(m, w, [z for z in low if z > 7], (2.6, 5.2, 7.8, 10.4, 13, 18.6), 29)
    else:
        banded(m, w, low, (2.7, 8.3, 10.9, 13.5, 16.1, 18.7), 30)
    w = face(m, side, (39.8, 3.9), (26.3, 3.9))
    banded(m, w, low, (2, 4.6, 7.2, 9.8), 33 + side)
    for k, (a, b) in enumerate((((30.4, -17.4), (31.9, -18.9)), ((38.3, -18.9), (39.8, -17.4)),
                                ((26.3, -15.5), (27.8, -17)))):
        w = face(m, side, a, b)
        for j, z in enumerate(low):
            if j == 0 and k != 1:
                continue
            pane(m, w, w.length / 2, z, room(j, k, 36 + side), 1.85, 2.1, frame=True)
        if m.detail:
            for z in (27.6, 28.1):
                w.panel(w.length / 2, z, w.length, .2, DARK, .04)


def rooftop(m):
    """Plant rooms on the shoulder roofs, placed from the lidar."""
    for x0, y0, x1, y1, z, h in ((-24.6, .9, -18.9, 3.1, 44.1, 46.1), (-22.1, -2, -13.4, 0, 44.1, 47.3),
                                 (13.4, 1.4, 19.6, 5.2, 44.1, 46.1), (20.4, .6, 25, 5, 44.1, 45.8),
                                 (21, -2, 22.8, 2.4, 44.1, 46.6)):
        m.box((x0 + x1) / 2, (y0 + y1) / 2, z, x1 - x0, y1 - y0, h - z, GEAR, top=PALE, bottom=False)
    if m.detail:
        for side in (-1, 1):
            for x, y in ((32.5, -12.5), (36.5, -14)):
                m.box(side * x, y, 27.8, 1.8, 3, 1.3, GEAR, bottom=False)
            m.box(side * 28, -14, 27.9, 1.8, 1.8, 1.3, GEAR, bottom=False)


def addition(m):
    """The 1994 north addition, brick blocks around a glazed drum."""
    for side in (-1, 1):
        tier(m, flip(rect(6.8, 5.9, 16, 11.9), side), 0, 37.6, 36.9, NEW)
        tier(m, flip(rect(8, 11.9, 16, 26.9), side), 0, 28.2, 27.6, NEW)
        w = face(m, side, (16, 26.9), (8, 26.9))
        grid(m, w, (1.5, 3.6, 5.7), FLOORS[:7], 40 + side, 1.25, WHITE)
        w = face(m, side, (16, 11.9), (16, 26.9))
        grid(m, w, (2, 5, 8, 11, 13.4), FLOORS[3:7], 43 + side, 1.25, WHITE)
        w = face(m, side, (16, 5.9), (16, 11.9))
        grid(m, w, (1.7, 4.3), FLOORS[3:8] + [35.2], 46 + side, 1.25, WHITE)
        if m.detail:
            w = face(m, side, (16, 26.9), (8, 26.9))
            for z in FLOORS[:7]:
                w.panel(4, z + 1.3, 8, .16, DARK, .03)
        # Two-storey laboratories tucked behind the wings.
        lab = [(16, 5.9), (27, 5.9), (27, 23.3), (16, 23.3)] if side > 0 else \
              [(16, 5.9), (27, 5.9), (27, 23), (23.6, 23), (23.6, 26), (16, 26)]
        tier(m, flip(lab, side), 0, 11.2, 10.4, NEW)
        w = face(m, side, (27, 5.9), (27, 23))
        grid(m, w, (2.4, 5.5, 8.6, 11.7, 14.8), FLOORS[1:2] if side > 0 else FLOORS[:2], 49 + side, 1.8, WHITE)
        y = 23.3 if side > 0 else 26
        w = face(m, side, (23.6, y), (16, y))
        grid(m, w, (1.7, 4.1, 6.2), FLOORS[:2], 52 + side, 1.5, WHITE)
    tier(m, rect(26.2, 19.2, 30, 28), 0, 10.4, 9.9, NEW)

    # Half an ellipse of glass between the blocks.
    n = 20
    arc = [(14 * cos(pi * i / n), 11.9 + 18.6 * sin(pi * i / n)) for i in range(n + 1)]
    m.prism(arc, 0, 33.9, SKIN, PALE)
    for z in [k + 1.45 for k in FLOORS[:8]]:
        for a, b in zip(arc, arc[1:]):
            # Only the bays beside the brick front show below the terraces.
            if z > 28 or (abs(a[0]) < 9.5 and abs(b[0]) < 9.5 and max(abs(a[0]), abs(b[0])) > 4.5):
                w = m.wall(a, b)
                w.panel(w.length / 2, z, w.length, .55, WHITE, .06)
    tier(m, rect(-6.9, 9.8, 6.9, 27), 33, 41.4, 41.1, NEW)
    m.box(-.2, 23.4, 41.1, 9.4, 5, 1.7, metal("9c958a"), top=PALE, bottom=False)
    front = rect(-6, 26.8, 6, 30.9)
    m.prism(front, 0, 37.7, NEW, ROOF)
    w = m.wall((6, 30.9), (-6, 30.9))
    w.panel(6, .6, 3.6, 36.6, SKIN, .06)
    for z in FLOORS[:9]:
        w.panel(6, z + 1.35, 3.6, .75, WHITE, .1)
        for i, s in enumerate((2.2, 9.8)):
            pane(m, w, s, z, room(i, int(z), 55), 1.25)
            if m.detail:
                w.panel(s, z + 1.45, 1.8, .6, DARK, .05)
    if m.detail:
        for s in (4.8, 6, 7.2):
            w.panel(s, .6, .1, 36.6, WHITE, .12)


def annex(m):
    """The low clinic buildings along the east drive."""
    tier(m, [(26.3, 3.9), (39.8, 3.9), (39.8, 5.9), (57, 5.9), (57, 28), (27, 28), (27, 5.9), (26.3, 5.9)], 0, 2.6, 1.95, NEW, "5f625f")
    tier(m, [(39.8, -8.7), (56.9, -8.7), (56.9, 5.9), (39.8, 5.9)], 0, 6.6, 5.9, BUFF, PALE)
    tier(m, rect(56.7, -18.6, 70.3, 24), 0, 6.55, 5.85, BUFF, PALE)
    tier(m, rect(39.8, -7.6, 46, .9), 0, 15.4, 14.4)
    w = m.wall((46, -7.6), (46, .9))
    grid(m, w, (2.4, 6), [10.8], 58)
    w = m.wall((39.8, -7.6), (46, -7.6))
    grid(m, w, (1.8, 4.3), [10.8], 59)
    for key, (a, b, count) in enumerate((((39.8, -8.7), (56.7, -8.7), 6), ((56.7, -18.6), (70.3, -18.6), 5),
                                         ((70.3, -18.6), (70.3, 24), 15), ((70.3, 24), (57, 24), 5),
                                         ((56.7, -8.7), (56.7, -18.6), 3))):
        w = m.wall(a, b)
        w.panel(w.length / 2, 2.3, w.length, 2.1, DARK, .035)
        for i in range(count):
            pane(m, w, w.length * (i + .5) / count, 3.35, room(i, key, 61), 1.5, 1.9)


def entrance(m):
    """Stone portal with a folded bronze and glass screen. No lettering."""
    for side in (-1, 1):
        m.box(side * 5.75, -10.7, 0, 2.7, 2.5, 8.4, STONE, top=STONE2, bottom=False)
        m.box(side * 4.05, -10.8, 0, 1.3, 2.9, 10.4, STONE, top=STONE2, bottom=False)
        w = m.wall((side * 5.75 - 1.35, -11.95), (side * 5.75 + 1.35, -11.95))
        w.panel(1.35 - side * .55, 1.6, .7, 5.4, PANE, .05)
        if m.detail:
            w.panel(1.35, 7.2, 2.7, .14, STONE2, .05)
            m.box(side * 7.4, -10.6, 0, .8, 1.8, 4.6, STONE2, bottom=False)
    m.box(0, -10.7, 0, 6.8, 1.6, 9.8, BRONZE, top=metal("3b3d3c"), bottom=False)
    w = m.wall((-3.4, -11.5), (3.4, -11.5))
    w.panel(3.4, 1, 4.4, 3.1, warm("6f6146"), .06)
    n = 6
    for i in range(n):                        # shallow folds, as in a paper screen
        a, b = -3.3 + 6.6 * i / n, -3.3 + 6.6 * (i + 1) / n
        ya, yb = (-11.62, -12) if i % 2 == 0 else (-12, -11.62)
        m.quad((a, ya, 4.7), (b, yb, 4.7), (b, yb, 8.4), (a, ya, 8.4), LAMP if i % 3 else PANE)
        if m.detail:
            m.quad((a, ya, 8.4), (b, yb, 8.4), (b, yb, 9.6), (a, ya, 9.6), metal("3b3d3c"))
            m.quad((a, ya - .04, 6.4), (b, yb - .04, 6.4), (b, yb - .04, 6.6), (a, ya - .04, 6.6), BRONZE)
            m.box(a, ya - .04, 4.6, .12, .12, 5, BRONZE, bottom=False)
    if m.detail:
        for x in (-2.2, -1.1, 0, 1.1, 2.2):
            w.panel(x + 3.4, 1, .12, 3.1, BRONZE, .1)
    for i in range(5 if m.detail else 1):
        m.box(0, -12.6 - .2 * i, 0, 7 + .3 * i, 1.6 + .4 * i, .9 - .18 * i, STONE, bottom=False)
    m.light(0, -13.2, 3.2, 8, "ffcf93")


def court(m):
    """Low planting against the walls, inside the drive."""
    for side in (-1, 1):
        m.cap(flip([(8.2, -11.6), (25.6, -14.4), (25.6, -8.2), (8.2, -8.2)], side), .1, leaf("6b8355"))
        for x, y, h in ((11.5, -10.4, 3.4), (15.5, -11, 3), (20.8, -11.6, 3.6)):
            m.tree(side * x, y, .1, h)
    # The flagpole stands on the island of the turning circle.
    m.column(.3, -33.1, 0, .13, 18, WHITE, 6 if m.detail else 4, .07)
    x, y = .37, -33.1
    n = 7 if m.detail else 3
    for i in range(n):
        tint = "b03a3c" if i % 2 == 0 else "efece4"
        z0, z1 = 15.2 + 2 * i / n, 15.2 + 2 * (i + 1) / n
        for a, b in (((x, y), (x + 3.4, y + .5)), ((x + 3.4, y + .5), (x, y))):
            m.quad((*a, z0), (*b, z0), (*b, z1), (*a, z1), tint)
    for a, b in (((x, y - .03), (x + 1.4, y + .18)), ((x + 1.4, y + .24), (x, y + .03))):
        m.quad((*a, 16.1), (*b, 16.1), (*b, 17.2), (*a, 17.2), "34436b")


def build(m):
    tower(m)
    for side in (-1, 1):
        shoulders(m, side)
        wing(m, side)
    rooftop(m)
    addition(m)
    annex(m)
    entrance(m)
    court(m)
