"""Seattle Union Gospel Mission, the former Ace Hotel, 318 2nd Avenue Extension South.

A 1904 brick hotel sliced by the new avenue, which gave it a second front in
1930. +X is east and +Y is north. The parking lot and Main Street lie on the
negative Y side. Plan and heights follow the 2021 federal lidar.
"""
from math import hypot

from art import ashlar, brick, glass, metal, warm

# Outer wall faces: south-west, south-east, north-east, north-west.
SW, SE, NE, NW = RING = [(-7.05, -9.2), (9.0, -9.2), (9.0, 9.4), (-18.7, 9.4)]

PLACE = dict(
    name="Seattle Union Gospel Mission",
    at=[-122.33052, 47.60054],
    angle=0,
    group="building",
    view=[-3.5, 0, 12, 19.1, 60, 42],
    detail=60,
    replace=[[list(p) for p in RING]],
    lot=dict(ground=[[-7.6, -10.1], [9.9, -10.1], [9.9, 9.5], [-19.85, 9.5]], surface="plaza"),
)

BUFF = brick("c9ad83")            # 1930 west front
SPAN = brick("b8996f")
OCHRE = brick("c69a66")           # 1904 east front
OCHRE2 = brick("b3885a")
CREAM = brick("dccdb5")           # painted south wall
NORTH = brick("b39f88")
STONE = ashlar("ddd3bf")
SILL = "d8ccb6"
BASE = ashlar("b9ae9b")
DARK = "3f4340"                   # painted cornice
FRAME = "4a463f"
COPING = "bdb3a1"
DECK = "b3b1a9"
UNIT = metal("a7adae")
PANE = glass("44535b")
LAMP = warm("56605f")

FIRST = 6.85                      # sill of the second floor
STEP = 3.55
HEAD = 2.15
FLOORS = [FIRST + STEP * i for i in range(5)]
BELT = 5.7
TOP = 25.6
DEPTH = .28


def occupied(face, floor, i):
    return (face * 5 + floor * 7 + i * 11 + floor * i * 3) % 13 in (1, 4, 9)


def slab(m, w, a, b, z0, z1, tint, out=0., back=-DEPTH, ends=(True, True), top=False):
    """A raised strip on a wall: front, two reveals, and top and soffit if asked."""
    m.quad(w.pt(a, z0, out), w.pt(b, z0, out), w.pt(b, z1, out), w.pt(a, z1, out), tint)
    if ends[0]:
        m.quad(w.pt(a, z0, back), w.pt(a, z0, out), w.pt(a, z1, out), w.pt(a, z1, back), tint)
    if ends[1]:
        m.quad(w.pt(b, z0, out), w.pt(b, z0, back), w.pt(b, z1, back), w.pt(b, z1, out), tint)
    if top:
        m.quad(w.pt(a, z1, out), w.pt(b, z1, out), w.pt(b, z1, back), w.pt(a, z1, back), tint)
        m.quad(w.pt(a, z0, back), w.pt(b, z0, back), w.pt(b, z0, out), w.pt(a, z0, out), tint)


def sash(m, w, s, z, width, h, lit, out, arch=False):
    pane = LAMP if lit else PANE
    if m.detail:
        w.panel(s, z - .05, width + .16, h + .1, FRAME, out)
        if arch:
            top = [w.pt(s + (width / 2 + .08) * t, z + h + .05 + .2 * (1 - t * t), out) for t in (1, .5, 0, -.5, -1)]
            for a, b in zip(top[1:], top[2:]):
                m.tri(top[0], a, b, FRAME)
        half = h / 2
        w.panel(s, z + half + .03, width, half - .03, pane, out + .03)
        w.panel(s, z, width, half - .03, pane, out + .03)
        slab(m, w, s - width / 2 - .14, s + width / 2 + .14, z - .2, z - .05, SILL, out + .13, out, top=True)
    else:
        w.panel(s, z, width + .1, h + (.12 if arch else 0), pane, out + .03)


def shopfront(m, w, a, b, top, out, door=False):
    """A wide ground-floor opening with a transom and a low bulkhead."""
    s, width = (a + b) / 2, b - a
    w.panel(s, .1, width, top - .1, FRAME, out)
    parts = 4
    step = width / parts
    for i in range(parts):
        x = a + step * (i + .5)
        opening = door and i == 1
        low = .12 if opening else .7
        w.panel(x, low, step - .14, 3.0 - low, LAMP if i % 2 else PANE, out + .04)
        w.panel(x, 3.15, step - .14, top - 3.3, PANE, out + .04)
        if opening and m.detail:
            w.panel(x, .12, .06, 2.88, FRAME, out + .07)
            w.panel(x, 1.05, step - .14, .06, metal("9a978d"), out + .07)


def bays(length, first, last, pier, count=3):
    """Edges of the recessed bays between the broad piers."""
    width = (length - first - last - (count - 1) * pier) / count
    return [(first + i * (width + pier), first + i * (width + pier) + width) for i in range(count)]


def west(m):
    """The 1930 Moderne front on Second Avenue Extension."""
    w = m.wall(NW, SW)
    n = w.length
    openings = bays(n, 1.35, 1.35, 1.2)
    crown = FLOORS[4] + HEAD + .45
    at = 0
    for i, (a, b) in enumerate(openings + [(n, n)]):
        slab(m, w, at, a, 0, crown, BUFF, ends=(i > 0, i < 3))
        # Stone facing on the feet of the broad piers.
        slab(m, w, at + (.0 if i else .05), a - (0 if i < 3 else .05), 0, 1.5, STONE, .07, 0, top=True)
        at = b
    slab(m, w, 0, n, crown, TOP - .3, BUFF, ends=(False, False))
    for j, (a, b) in enumerate(openings):
        m.quad(w.pt(a, crown, -DEPTH), w.pt(b, crown, -DEPTH), w.pt(b, crown), w.pt(a, crown), BUFF)
        shopfront(m, w, a, b, 4.55, -DEPTH + .03, door=j == 1)
        slab(m, w, a, b, 4.55, BELT, STONE, -.08, top=True)
        third = (b - a) / 3
        for k in (1, 2):
            s = a + third * k
            slab(m, w, s - .19, s + .19, BELT + .3, crown, BUFF, -.06)
        for f, z in enumerate(FLOORS):
            for k in range(3):
                s = a + third * (k + .5)
                sash(m, w, s, z, 1.18, HEAD, occupied(1, f, 3 * j + k), -DEPTH + .03)
                if m.detail and f:
                    # Shallow brick panels under each window, angled at the top floor.
                    x0, x1, z0, z1 = s - .62, s + .62, z - 1.2, z - .3
                    if f < 4:
                        w.panel(s, z0, 1.24, z1 - z0, SPAN, -DEPTH + .03)
                    else:
                        for q in range(4):
                            u = x0 + .31 * q
                            m.quad(w.pt(u, z0, -.22), w.pt(u + .16, z0, -.22),
                                   w.pt(u + .31, z1 - .1, -.22), w.pt(u + .15, z1 - .1, -.22), SPAN)
    # Belt under the second floor, and the pale ribbon above the fifth.
    slab(m, w, -.02, n + .02, BELT, BELT + .32, STONE, .12, -DEPTH, top=True)
    ribbon = FLOORS[3] + HEAD + .12
    slab(m, w, 0, n, ribbon, ribbon + .28, STONE, .05, -DEPTH + .01, top=True)
    slab(m, w, 0, n, TOP - .3, TOP, STONE, .08, -.5, ends=(True, True), top=True)
    if m.detail:
        # Diaper brickwork on the parapet.
        count = 30
        pitch = (n - 1.2) / count
        for row in range(2):
            for i in range(count - row):
                s, z = .6 + pitch * (i + .5 + row * .5), crown + .5 + row * .42
                m.quad(w.pt(s, z - .3, .02), w.pt(s + .25, z, .02), w.pt(s, z + .3, .02), w.pt(s - .25, z, .02), SPAN)
        for a, b in [(0, openings[0][0])] + [(openings[i][1], openings[i + 1][0]) for i in (0, 1)] + [(openings[2][1], n)]:
            for q in range(4):
                s, z = (a + b) / 2, FLOORS[4] + .15 + q * .52
                m.quad(w.pt(s - .3, z, .02), w.pt(s, z + .22, .02), w.pt(s, z + .4, .02), w.pt(s - .3, z + .18, .02), SPAN)
                m.quad(w.pt(s, z + .22, .02), w.pt(s + .3, z, .02), w.pt(s + .3, z + .18, .02), w.pt(s, z + .4, .02), SPAN)
    # The hanging sign, blank, near the north end.
    s = openings[0][0] - .55
    m.quad(w.pt(s - .1, 5.95, .75), w.pt(s - .1, 5.95, 3.1), w.pt(s - .1, 7.05, 3.1), w.pt(s - .1, 7.05, .75), "a9b0ae")
    m.quad(w.pt(s + .1, 5.95, 3.1), w.pt(s + .1, 5.95, .75), w.pt(s + .1, 7.05, .75), w.pt(s + .1, 7.05, 3.1), "a9b0ae")
    for z0, z1 in ((5.86, 5.96), (7.04, 7.14)):
        slab(m, w, s - .14, s + .14, z0, z1, FRAME, 3.14, .0, top=True)
    if m.detail:
        for d in (.72, 3.1):
            slab(m, w, s - .13, s + .13, 5.95, 7.05, FRAME, d + .05, d - .03)
        m.beam(w.pt(s, 8.4, .02), w.pt(s, 7.1, 2.7), .035, FRAME, 4)
    a, b = openings[1]
    m.light(*w.pt((a + b) / 2, 3.2, 1.1), 4.5, "ffc987")


def east(m):
    """The 1904 front on Third Avenue South, under its dark bracketed cornice."""
    w = m.wall(SE, NE)
    n = w.length
    openings = bays(n, 1.15, 1.15, 1.1)
    crown = FLOORS[4] + HEAD + .35
    at = 0
    for i, (a, b) in enumerate(openings + [(n, n)]):
        slab(m, w, at, a, 0, crown, OCHRE, ends=(i > 0, i < 3))
        slab(m, w, at, a, 0, 4.7, STONE, .05, 0, top=True)
        at = b
    slab(m, w, 0, n, crown, TOP - .55, OCHRE, ends=(False, False))
    for j, (a, b) in enumerate(openings):
        m.quad(w.pt(a, crown, -DEPTH), w.pt(b, crown, -DEPTH), w.pt(b, crown), w.pt(a, crown), OCHRE)
        shopfront(m, w, a, b, 4.2, -DEPTH + .03, door=j == 2)
        slab(m, w, a, b, 4.2, BELT, STONE, -.06, top=True)
        if m.detail:
            for s in (a + .09, b - .09):          # brick roll moulding
                m.beam(w.pt(s, BELT + .3, -DEPTH + .1), w.pt(s, crown, -DEPTH + .1), .1, OCHRE2, 6)
        for f, z in enumerate(FLOORS):
            for k in range(2):
                s = (a + b) / 2 + (k - .5) * 2.15
                sash(m, w, s, z, 1.5, HEAD, occupied(3, f, 2 * j + k), -DEPTH + .03)
            if m.detail and f:
                w.panel((a + b) / 2, z - 1.15, b - a - .7, .75, OCHRE2, -DEPTH + .03)
    slab(m, w, 0, n, BELT, BELT + .35, STONE, .15, -DEPTH, top=True)
    # Continuous belt-course, set in a little from both edges, ties the brackets.
    slab(m, w, .35, n - .35, 23.72, 23.94, DARK, .14, -.02, top=True)
    slab(m, w, 0, n, 24.72, 25.0, DARK, .3, 0, top=True)
    slab(m, w, 0, n, 25.0, TOP, DARK, .5, -.5, top=True)
    centres = [.58] + [(openings[i][1] + openings[i + 1][0]) / 2 for i in (0, 1)] + [n - .58]
    for s in centres:
        slab(m, w, s - .27, s + .27, 23.5, 24.75, DARK, .42, 0, top=True)
        if m.detail:
            for k in (-1, 0, 1):                  # triglyph under the bracket
                slab(m, w, s + k * .17 - .055, s + k * .17 + .055, 22.75, 23.4, DARK, .08, 0, top=True)
    if m.detail:
        count = 30
        for i in range(count):
            s = .3 + (n - .6) * i / (count - 1)
            slab(m, w, s - .1, s + .1, 24.8, 25.0, DARK, .45, .3)
    a, b = openings[2]
    m.light(*w.pt((a + b) / 2, 3.2, 1.1), 4, "ffc987")


def south(m):
    """The painted side wall over the parking lot, two arched windows a floor."""
    w = m.wall(SW, SE)
    n = w.length
    m.quad(w.pt(0, 0), w.pt(n, 0), w.pt(n, TOP - .1), w.pt(0, TOP - .1), CREAM)
    slab(m, w, 0, n, BELT, BELT + .26, CREAM, .12, 0, top=True)
    slab(m, w, 0, n, TOP - .24, TOP - .04, COPING, .06, -.45, top=True)
    for k, s in enumerate((n - 9.9, n - 6.4)):
        for f, z in enumerate(FLOORS):
            sash(m, w, s, z, 1.25, HEAD - .1, occupied(2, f, k), .02, arch=True)
        sash(m, w, s, 2.35, 1.45, 2.2, False, .02, arch=True)
    if m.detail:
        m.beam(w.pt(n - .22, .2, .14), w.pt(n - .22, 25.1, .14), .09, "6d5247", 6)
        for z in (3.5, 8.3, 13.1, 17.9, 22.7):
            slab(m, w, n - .38, n - .06, z, z + .16, "6d5247", .26, 0, top=True)


def shell(m, inner):
    """Recessed wall planes, the party wall, sloping deck and parapet backs."""
    e = m.wall(SE, NE)
    w = m.wall(NW, SW)
    for wall, tint in ((e, OCHRE), (w, BUFF)):
        m.quad(wall.pt(0, 0, -DEPTH), wall.pt(wall.length, 0, -DEPTH),
               wall.pt(wall.length, TOP - .8, -DEPTH), wall.pt(0, TOP - .8, -DEPTH), tint)
    m.quad((*NE, 0), (*NW, 0), (*NW, TOP), (*NE, TOP), NORTH)
    def deck(p):
        return 24.57 + .042 * p[0]
    m.quad(*[(*p, deck(p)) for p in inner], DECK)
    for (a, b), (c, d) in zip(zip(RING, RING[1:] + RING[:1]), zip(inner, inner[1:] + inner[:1])):
        m.quad((*d, deck(d) - .1), (*c, deck(c) - .1), (*c, TOP - .02), (*d, TOP - .02), CREAM)
        m.quad((*a, TOP - .02), (*b, TOP - .02), (*d, TOP - .02), (*c, TOP - .02), COPING)


def rooftop(m):
    # Stair penthouse against the north party wall, 4.3 by 4.7 m in the survey.
    m.box(-.05, 7.02, 24, 4.35, 4.7, 3.9, CREAM, top=DECK, bottom=False)
    m.box(-.05, 7.02, 27.9, 4.6, 4.75, .22, COPING, top=DECK)
    m.box(-.6, 4.63, 24.2, .95, .1, 2.1, "6b645a", bottom=False)
    # The tallest block sits turned on the deck.
    m.box(6.7, 7.05, 24.3, 3.05, 2.95, 6.5, CREAM, .91, top=DECK, bottom=False)
    m.box(6.7, 7.05, 30.75, 3.2, 3.1, .16, COPING, .91, top=DECK)
    m.box(-4.15, -2.65, 24, 2.3, 2.3, 1.6, "9a9a93", top=glass("8fa0a4"), bottom=False)
    m.box(4.15, -5, 24.3, 1.7, 1.6, 2.75, UNIT, bottom=False)
    m.box(4.05, -7, 25.25, .8, 2.5, .7, UNIT)
    m.box(.2, -2.35, 24.2, .6, .7, 1.85, UNIT, bottom=False)
    m.beam((1.2, -4.25, 24.2), (1.2, -4.25, 28), .07, "77736a", 4)
    if m.detail:
        for y in (-6, -7, -8):
            for x in (3.72, 4.38):
                m.box(x, y, 24.3, .07, .07, .97, "77736a", bottom=False, top=False)
        m.box(4.15, -5, 27.05, 1.1, 1.1, .12, "555b5d")
        for x, y in ((-9, 4.5), (-6, 1.5), (6, .5), (-11.5, 7)):
            m.column(x, y, 24.55 + .042 * x, .13, .6, "8b8d89", 6)


def cross(a, b):
    """Where two lines meet, each given as two points."""
    (x1, y1), (x2, y2) = a
    (x3, y3), (x4, y4) = b
    d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    p, q = x1 * y2 - y1 * x2, x3 * y4 - y3 * x4
    return ((p * (x3 - x4) - (x1 - x2) * q) / d, (p * (y3 - y4) - (y1 - y2) * q) / d)


def inset(ring, t):
    lines = []
    for (x1, y1), (x2, y2) in zip(ring, ring[1:] + ring[:1]):
        k = t / hypot(x2 - x1, y2 - y1)
        ox, oy = -(y2 - y1) * k, (x2 - x1) * k
        lines.append(((x1 + ox, y1 + oy), (x2 + ox, y2 + oy)))
    return [cross(lines[i - 1], lines[i]) for i in range(len(ring))]


def build(m):
    shell(m, inset(RING, .5))
    south(m)
    east(m)
    west(m)
    rooftop(m)
