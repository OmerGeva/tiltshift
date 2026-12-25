"""HSBC main office, 52/60 Mahatma Gandhi Road, Fort, Mumbai (1950).

Local +X runs north along M.G. Road and -Y faces the road, so the corner
entrance looks north-east toward Flora Fountain. Bay and storey counts come
from photographs. Every length is an estimate, see source.json.
"""
from math import hypot

from art import ashlar, glass, metal, pavers, rectangle, warm, washed

# Street fronts, counterclockwise. The entrance pavilion bows out of the cut corner.
SOUTH, NORTH, ROAD, REAR = -28, 28, -13.5, 14
R = .5 ** .5
B, E = (18, -11), (25.5, -3.5)                       # where the pavilion meets the wings


def corner(t, out):
    """A point on the pavilion: t along its front from B, out toward the fountain."""
    return (B[0] + (t + out) * R, B[1] + (t - out) * R)


CHORD = hypot(E[0] - B[0], E[1] - B[1])
P1, P2 = corner(2.35, 1), corner(CHORD - 2.35, 1)
RING = [(SOUTH, ROAD), (18, ROAD), B, P1, P2, E, (NORTH, -3.5), (NORTH, REAR), (SOUTH, REAR)]
PLAZA = [(SOUTH - .6, ROAD - 1.1), (18.9, ROAD - 1.1), (29.1, -4.4), (29.1, REAR + .6), (SOUTH - .6, REAR + .6)]

PLACE = dict(name="HSBC Main Office", at=[72.831094, 18.931403], angle=90,
             group="attraction", view=[3, -3, 13, 18.55, 60, -122], detail=62,
             replace=[RING], lot=dict(ground=PLAZA, surface="plaza"))

STONE = ashlar("e2d6c2")
PALE = ashlar("eee5d4")
SHADE = ashlar("cfc0aa")
BASE = ashlar("b99a80")
BELT = ashlar("a97c6c")
PORTAL = ashlar("75818b")
NAVY = metal("27324a")
SHUTTER = metal("566878")
DARK = glass("2b333b")
GREEN = glass("3f7370")
GREY = glass("4a5965")
LIT = warm("6f7571")
IRON = metal("71787c")
DECK = "b3aa9b"
BLANK = washed("efede6")

BELT_Z = 7.5
PITCH = 3.45
SILL = BELT_Z + .55
HEAD = BELT_Z + 4 * PITCH + .15                      # underside of the frieze
WING = 24.7                                          # parapet over the fifth storey
ATTIC = 27.8
TOWER = 28.7
RECESS = .85

BAYS = [-17.05 + 3.35 * i for i in range(10)]        # ten bays along the road
NORTH_BAYS = [5.6 + 3.1 * i for i in range(3)]       # distance along the north front


def notched(cuts):
    """RING with rectangular recesses. cuts: edge index -> [(from, to, depth)]."""
    out = []
    for i, (a, b) in enumerate(zip(RING, RING[1:] + RING[:1])):
        n = hypot(b[0] - a[0], b[1] - a[1])
        u, v = (b[0] - a[0]) / n, (b[1] - a[1]) / n
        out.append(a)
        for s0, s1, d in cuts.get(i, []):
            for s, k in ((s0, 0), (s0, d), (s1, d), (s1, 0)):
                out.append((a[0] + u * s - v * k, a[1] + v * s + u * k))
    return out


def occupied(face, floor, bay):
    k = face * 7919 + floor * 613 + bay * 101 + 37
    k = (k ^ (k >> 5)) * 2654435761 % 2 ** 32
    return (k >> 16) % 100 < 17


def pane(m, w, face, floor, bay, s, z, width, h, out, tint=None):
    """One window. Occupied rooms stay the same at both levels of detail."""
    on = occupied(face, floor, bay)
    tint = LIT if on else tint or (GREEN if floor < 2 else GREY)
    w.panel(s, z, width, h, tint, out)
    if m.detail:
        w.panel(s, z + h * .7, width, .07, NAVY, out + .02)
        w.box(s, z - .13, width + .16, .2, .13, PALE, out + .04)


def pair(m, w, face, floor, bay, s, z, width, h, out):
    """Twin lights with a stone post. Dark pairs merge in the overview."""
    if m.detail or occupied(face, floor, bay * 2) or occupied(face, floor, bay * 2 + 1):
        for k in (0, 1):
            pane(m, w, face, floor, bay * 2 + k, s + (k - .5) * (width / 2 + .07), z, width / 2 - .07, h, out)
    else:
        w.panel(s, z, width, h, GREEN if floor < 2 else GREY, out)


def spandrels(m, w, s, width, out):
    """Dark cast panels between the four storeys of a recessed bay."""
    for f in range(1, 4):
        z = BELT_Z + PITCH * f
        w.panel(s, z - .82, width, 1.36, NAVY, out)
        if m.detail:
            for k in (-1, 1):
                w.panel(s + k * width * .25, z - .55, .5, .8, metal("35435f"), out + .025)
            w.panel(s, z + .47, width, .07, metal("424f68"), out + .03)


def bay(m, w, face, i, s, width):
    spandrels(m, w, s, width, -RECESS + .03)
    for f in range(4):
        pair(m, w, face, f, i, s, SILL + PITCH * f, width, 2.05, -RECESS + .05)
        if m.detail and (i * 5 + f * 3 + face) % 7 == 0 and f > 1:
            w.box(s + .5, SILL + PITCH * f + .05, .72, .5, .48, IRON, -RECESS + .3)


def pillar(m, w, s, r=.53):
    """Round shaft on a square block, with the dark collar below the frieze."""
    x, y = w.xy(s, -.42)
    n = 12 if m.detail else 7
    w.box(s, BELT_Z + .3, 1.3, .98, 1.75, PALE, -.42)
    m.column(x, y, BELT_Z + 2.05, r, HEAD - BELT_Z - 3.1, PALE, n, r * .93, cap=False)
    m.column(x, y, HEAD - 1.05, r * 1.02, 1.05, NAVY, n, r * 1.18, cap=False)
    if m.detail:
        m.column(x, y, BELT_Z + 2.05, r * 1.16, .22, PALE, n, r)
        m.column(x, y, HEAD - 1.12, r * 1.08, .1, SHADE, n, cap=False)


def body(m):
    east, north = (9.35, 43.0), (4.05, 13.35)
    door = hypot(P2[0] - P1[0], P2[1] - P1[1]) / 2
    ground = notched({
        0: [(1.7, 7.1, 1.8)] + [(10.1 + 6.7 * i, 15.05 + 6.7 * i, 2.1) for i in range(5)],
        3: [(door - 1.45, door + 1.45, 1.7)]})
    m.prism(ground, 0, 5.3, BASE, cap=False)
    m.prism(RING, 5.3, BELT_Z, BASE, cap=False, bottom=True)
    m.prism(notched({0: [(1.8, 7, .5), (*east, RECESS)], 3: [(door - 2.05, door + 2.05, RECESS)],
                     6: [(*north, RECESS)]}), BELT_Z, HEAD, STONE, cap=False)
    m.cap(RING, BELT_Z, SHADE)                       # floor of every recess
    m.prism(RING, HEAD, WING, STONE, cap=DECK, bottom=True)
    # The set-back attic, then the taller entrance pavilion in front of it.
    attic = [(SOUTH + .9, ROAD + .9), (17.1, ROAD + .9), (17.1, -10.1), (24.6, -2.6),
             (27.1, -2.6), (27.1, REAR - .9), (SOUTH + .9, REAR - .9)]
    m.prism(attic, WING, ATTIC, STONE, cap=DECK)
    tower = [B, P1, P2, E, (E[0] - 3.6, E[1] + 3.6), (B[0] - 3.6, B[1] + 3.6)]
    m.prism(tower, WING, TOWER, STONE, cap=DECK)
    # Red stone belt over the banking floor, and copings on each upper edge.
    for i, w in enumerate(m.walls(RING)):
        w.box(w.length / 2, BELT_Z - .28, w.length + .3, .5, .48, BELT, .08)
        if m.detail or i in (0, 3, 6):
            w.box(w.length / 2, WING - .02, w.length + .08, .5, .24, PALE, -.17)
    for z, ring in ((ATTIC, attic), (TOWER, tower)):
        for w in m.walls(ring):
            w.box(w.length / 2, z - .02, w.length + .08, .42, .3, PALE, -.12)
    return attic


def road_front(m, w):
    """M.G. Road: the staff entrance bay, then ten bays between round pillars."""
    for k in range(2):
        s = 3.07 + 2.66 * k
        for f in range(1, 4):
            w.panel(s, BELT_Z + PITCH * f - .82, 2.3, 1.36, NAVY, -.46)
        for f in range(4):
            pane(m, w, 1, f, 30 + k, s, SILL + PITCH * f, 2.3, 2.05, -.44)
        pane(m, w, 1, 4, 30 + k, s, SILL + PITCH * 4 + .1, 1.95, 1.65, .04)
    w.box(4.4, BELT_Z + .02, .36, .5, HEAD - BELT_Z - .02, STONE, -.25)
    for i, x in enumerate(BAYS):
        s = x - SOUTH
        bay(m, w, 1, i, s, 2.12)
        pair(m, w, 1, 4, i, s, SILL + PITCH * 4 + .1, 1.9, 1.65, .04)
        if i:
            pillar(m, w, s - 1.675)
    canopy(m, w, 9.1, 43.3, [x - SOUTH - 1.675 for x in BAYS[1:]])
    # Deep openings of the covered way. The glazing stands well behind the piers.
    for i in range(5):
        s = 12.575 + 6.7 * i
        w.panel(s, .5, 4.7, 4.6, DARK, -2.05)
        if m.detail:
            for t in (-1.35, 1.35):
                w.box(s + t, 0, .5, .35, 5.3, SHADE, -1.85)
            w.panel(s, 3.55, 4.7, .1, IRON, -2.0)
            w.panel(s, .02, 4.95, .5, SHADE, -2.03)
        if i % 2 == 0:
            w.panel(s, 1, 1.7, 2.4, LIT, -1.98)
    w.panel(4.4, 0, 3.2, 4.1, DARK, -1.75)
    w.panel(4.4, 0, 1.6, 2.9, LIT, -1.7)
    w.box(4.4, 5.35, 6, .22, 1.5, SHADE, .1)
    w.panel(4.4, 5.47, 5.76, 1.26, BLANK, .24)       # sign panel, left blank


def canopy(m, w, s0, s1, blocks):
    """The thin concrete eyebrow over the fifth-storey windows."""
    w.box((s0 + s1) / 2, WING - 1.0, s1 - s0, 1.5, .3, PALE, .7)
    if m.detail:
        w.box((s0 + s1) / 2, WING - .7, s1 - s0, 1.2, .1, SHADE, .55)
        for s in blocks:
            w.box(s, WING - 1.3, .62, .95, .3, PALE, .45)


def north_front(m, w):
    """Three pillared bays between plain stone flanks, above shuttered openings."""
    for i, s in enumerate(NORTH_BAYS):
        bay(m, w, 2, i, s, 2.0)
        pair(m, w, 2, 4, i, s, SILL + PITCH * 4 + .1, 1.8, 1.65, .04)
        if i:
            pillar(m, w, s - 1.55, .5)
    for k, s in enumerate((2.0, 15.4)):
        for f in range(5):
            pane(m, w, 2, f, 20 + k, s, SILL + PITCH * f + .1, 1.15, 1.75, .04)
    canopy(m, w, 3.6, 13.8, [NORTH_BAYS[1] - 1.55, NORTH_BAYS[2] - 1.55])
    for s, width in ((1.9, 1.2), (5.2, 2.2), (8.7, 2.2), (12.2, 2.2), (15.6, 1.2)):
        w.panel(s, 1.15, width, 4.0, SHUTTER, .035)
        if m.detail:
            w.panel(s, 4.35, width, .1, NAVY, .06)
            w.box(s, 1.0, width + .2, .22, .15, SHADE, .1)


def entrance(m, left, front, right):
    """The bowed corner toward the fountain: portal, two pillars and a balcony."""
    s = front.length / 2
    bay(m, front, 3, 0, s, 1.75)
    for t in (-1.47, 1.47):
        pillar(m, front, s + t, .47)
    for f in (4, 5):
        pair(m, front, 3, f, 0, s, SILL + PITCH * f + .05, 1.75, 1.6, .04)
    for j, w in enumerate((left, right)):
        for f in range(6):
            pane(m, w, 3, f, 8 + j, w.length / 2, SILL + PITCH * f + .1, 1.0, 1.65, .04)
        w.panel(w.length / 2, 1.1, .95, 3.7, DARK, .04)
    # Balcony on brackets below the sixth storey.
    z = SILL + PITCH * 5 - .75
    front.box(s, z, 3.1, 1.15, .28, PALE, .57)
    front.box(s, z + 1.05, 3.1, .22, .16, PALE, 1.03)
    for t in (-1.2, 1.2):
        front.box(s + t, z - .75, .32, .85, .75, PALE, .42)
    if m.detail:
        for i in range(8):
            front.box(s - 1.36 + i * .39, z + .28, .13, .13, .77, PALE, 1.03)
        for t in (-1.45, 1.45):
            front.box(s + t, z + 1.05, .16, 1.0, .16, PALE, .5)
    else:
        front.panel(s, z + .28, 2.9, .77, SHADE, 1.03)
    # Blue-grey stone portal with lanterns and an unlettered board.
    for t in (-2.15, 2.15):
        front.box(s + t, 0, 1.3, .45, 5.35, PORTAL, .2)
    front.box(s, 4.55, 3.0, .45, .8, PORTAL, .2)
    front.panel(s, 0, 2.9, 4.55, DARK, -1.65)
    front.panel(s, 0, 1.7, 2.8, LIT, -1.6)
    front.box(s, 5.45, 5.5, .24, 1.45, SHADE, .3)
    front.panel(s, 5.57, 5.26, 1.21, BLANK, .45)
    front.box(s, TOWER - 2.0, 2.0, .24, 1.75, SHADE, .1)
    front.panel(s, TOWER - 1.88, 1.76, 1.51, BLANK, .24)
    for t in (-2.15, 2.15):
        front.box(s + t, 2.5, .36, .34, 1.05, NAVY, .6)
        if m.detail:
            front.panel(s + t, 2.65, .22, .72, warm("f0cf93"), .79)
            front.box(s + t, 0, .9, .5, .35, SHADE, .55)
    m.light(*front.xy(s, 1.4), 3.1, 6.5, "ffcf94")


def plain_sides(m, back, south, jog):
    """Rear and party walls were not photographed, so they stay simple."""
    for i in range(12):
        s = 3.0 + 4.55 * i
        for f in range(5):
            pane(m, back, 4, f, i, s, SILL + PITCH * f, 1.5, 1.7, .04)
        back.panel(s, 1.5, 1.7, 2.6, SHUTTER, .04)
    for i in range(3):
        for f in range(3, 5):
            pane(m, south, 5, f, i, 6 + 7.7 * i, SILL + PITCH * f, 1.3, 1.6, .04)
    # The road wing turns into the corner with one more pair of windows.
    for f in range(5):
        pair(m, jog, 6, f, 0, jog.length / 2, SILL + PITCH * f, 1.6, 1.8, .04)


def attic_and_roof(m, attic):
    walls = m.walls(attic)
    for i, x in enumerate(BAYS):
        for k in (-.52, .52):
            walls[0].panel(x + k - attic[0][0], WING + .75, .8, .5, GREY, .03)
    for s in NORTH_BAYS:
        for k in (-.5, .5):
            walls[4].panel(s - .9 + k, WING + .75, .75, .5, GREY, .03)
    # Plant and lift rooms: plausible service massing below the pavilion top.
    m.box(-9, 6, ATTIC, 9, 5.5, 2.3, PALE, top=DECK, bottom=False)
    m.box(12, 7.5, ATTIC, 5.5, 5, 2.1, PALE, top=DECK, bottom=False)
    for x in (-21.5, -18.3):
        m.column(x, 7, ATTIC, 1.15, 1.7, metal("4a4f52"), 10 if m.detail else 7)
    for x in (-2.5, .4, 3.3):
        m.box(x, 7.5, ATTIC, 2.0, 1.5, 1.5, IRON, bottom=False)
    rail = [(-20, attic[0][1] + .3), (12, attic[0][1] + .3)]
    for h in (.65, 1.15) if m.detail else (1.15,):
        m.wire((*rail[0], ATTIC + h), (*rail[1], ATTIC + h), .035, IRON)
    if m.detail:
        for i in range(17):
            m.wire((-20 + 2 * i, rail[0][1], ATTIC + .2), (-20 + 2 * i, rail[0][1], ATTIC + 1.15), .03, IRON)
        m.box(-9, 3.15, ATTIC, 1.0, .12, 2.0, NAVY)
        for x in (-2.5, .4, 3.3):
            m.column(x, 7.5, ATTIC + 1.5, .55, .1, DARK, 10)
    # Cap and flagpole on the axis of the entrance.
    x, y = corner(CHORD / 2, .35)
    m.column(x, y, TOWER + .25, .62, .6, PALE, 10 if m.detail else 6, .45)
    m.beam((x, y, TOWER + .8), (x, y, TOWER + 5.1), .07, metal("d5d3cc"), 5)
    m.column(x, y, TOWER + 5.1, .13, .2, metal("d5d3cc"), 5)


def build(m):
    m.cap(PLAZA, .06, pavers("b5aa9b"))
    attic = body(m)
    road, jog, left, front, right, _, north, back, south = m.walls(RING)
    road_front(m, road)
    north_front(m, north)
    entrance(m, left, front, right)
    plain_sides(m, back, south, jog)
    attic_and_roof(m, attic)
