"""70 Rainey · Austin, Texas.

A slab turned fourteen degrees clockwise over a straight garage. Its two ends
stay square to the garage, so the plan is a parallelogram that just fits the
surveyed block. The concrete core also stays square and shows in a deep notch
on the Rainey Street side.
"""
from math import radians, tan
from art import (
    along, curtain, glass, leaf, metal, mirror, pavers, rectangle, warm, water,
)

PLACE = {'name': '70 Rainey',
 'at': [-97.73915653, 30.25855336],
 'angle': -17.07,
 'group': 'building',
 'order': 86,
 'view': [0, 0, 55, 17.95, 56, -7],
 'detail': 67,
 'replace': [[0.03, 0.05, 3, 3]],
 'anchor': [2, 0, 128.2]}

STREET = 7.6        # underside of the garage
DECK = 32.74        # tenth-floor garden
SOFFIT = 41.7       # underside of the residences
ROOF = 122.2
TOP = 128.0         # surveyed maximum
FLOORS = 22
RISE = (ROOF-SOFFIT)/FLOORS
SOUTH, NORTH = -28.0, 27.8
LEAN = tan(radians(14))

CONCRETE = "bdb8ae"
PALE = "d8d3c8"
CHARCOAL = metal("3b4047")
SLAT = "63686c"
STEEL = metal("2f3439")
WOOD = "a8683d"
CORTEN = "a4532f"
GREEN = leaf("6f8f4a")
FERN = leaf("85a052")
RAIL = glass("5d7c89")


def west(y): return -17.6+(y-SOUTH)*LEAN
def east(y): return west(y)+21.4


def underside(m, ring, z, tint):
    """A ceiling, seen from the street or the garden."""
    n = len(m.faces)
    m.cap(ring, z, tint)
    m.faces[n:] = [(a, c, b, t) for a, b, c, t in m.faces[n:]]


def stripe(w, s, width, low, high, tint=CHARCOAL, out=.13):
    """Opaque panel between two floor numbers, counted from the soffit."""
    w.panel(s, SOFFIT+low*RISE, width, (high-low)*RISE, tint, out)


def balconies(m, w, s, width, low, high, deep):
    """Projecting concrete slabs with dark rails and a glass front."""
    for j in range(low, high):
        z = SOFFIT+j*RISE
        if m.detail:
            w.box(s, z+.02, width, deep, .3, CONCRETE, deep/2)
            w.panel(s, z+.32, width-.1, .98, RAIL, deep-.06)
            w.panel(s, z+1.3, width, .1, STEEL, deep-.03)
        elif not j%2:
            w.box(s, z+.02, width, deep, .5, CONCRETE, deep/2)


def loggias(m, w, s, width, low, high):
    """A dark vertical slot with a slab edge and a rail at each floor."""
    stripe(w, s, width, low, high, glass("20272e"), .16)
    for j in range(low, high):
        z = SOFFIT+j*RISE
        if m.detail:
            w.panel(s, z+.02, width, .3, CONCRETE, .24)
            w.panel(s, z+.4, width, .8, RAIL, .22)
        elif not j%2:
            w.panel(s, z+.02, width, .5, CONCRETE, .24)


def curtainwall(m, w, bay=2.55):
    """Slab lines and slim mullions over the shared reflective glass."""
    w.panel(w.length/2, SOFFIT, w.length, .85, CHARCOAL, .18)
    w.panel(w.length/2, ROOF-.45, w.length, .45, CHARCOAL, .18)
    if not m.detail:
        return
    for j in range(1, FLOORS):
        w.panel(w.length/2, SOFFIT+j*RISE-.09, w.length, .18, metal("50677a"), .05)
    n = max(1, round(w.length/bay))
    for j in range(1, n):
        w.panel(w.length*j/n, SOFFIT+.85, .1, ROOF-SOFFIT-1.3, metal("50677a"), .08)


def planter(m, w, s, z, width, k):
    """Steel trough with foliage above and a few trailing runs below."""
    w.box(s, z, width, .85, .55, STEEL, .42)
    w.box(s, z+.5, width-.15, .8, .8+.3*(k%3), FERN if k%2 else GREEN, .45)
    if m.detail and k%3 != 1:
        w.panel(s+width*(.22 if k%2 else -.2), z-.95, width*.38, 1.1, GREEN, .9)


def garage(m):
    plan = rectangle(0, 0, 35.5, 62.9)
    m.prism(plan, STREET, DECK, "41464b", pavers("c3b7a3"))
    underside(m, plan, STREET, WOOD)
    walls = m.walls(plan)
    for i, w in enumerate(walls):
        # Horizontal louvres, with the pale slab edge of the garden above.
        n = 26 if m.detail else 8
        step = (DECK-1.1-STREET-.5)/n
        for j in range(n):
            w.panel(w.length/2, STREET+.5+j*step, w.length, step*.46, SLAT, .06)
        w.panel(w.length/2, STREET, w.length, .5, STEEL, .12)
        w.box(w.length/2, DECK-.75, w.length+.3, .34, 1.05, PALE, .02)
    south, street, _, river = walls
    # Open corner bay in the louvres, facing south and Rainey Street.
    for w, s, width in ((south, 28.4, 13.6), (street, 3.4, 6.4)):
        w.panel(s, 23.3, width, 3.0, glass("252b30"), .11)
        n = max(2, round(width/2.7))
        for j in range(n+1):
            w.panel(s+(width-.3)*(j/n-.5), 23.3, .3, 3.0, PALE, .17)
        w.panel(s, 24.55, width, .16, PALE, .15)
    # Staggered troughs. They gather around the southeast corner.
    for k, (s, z, width) in enumerate((
            (28.6, 21.6, 13.2), (30.4, 18.3, 8.6), (21.4, 17.2, 7.8),
            (26.2, 14.6, 9.0), (31.8, 11.9, 6.6), (17.0, 13.4, 6.2),
            (4.2, 27.0, 2.3), (4.2, 23.0, 2.3), (4.2, 19.0, 2.3), (4.2, 15.0, 2.3),
            (11.0, 11.6, 5.0))):
        planter(m, south, s, z, width, k)
    for k, (s, z, width) in enumerate((
            (4.0, 21.6, 7.4), (5.4, 17.2, 9.6), (3.6, 12.6, 6.2),
            (15.0, 24.3, 8.6), (17.4, 19.6, 11.0), (13.2, 14.9, 7.2), (18.6, 10.9, 10.4),
            (29.6, 26.6, 7.0), (31.0, 21.9, 12.4), (28.2, 17.0, 9.2), (32.8, 12.7, 11.8),
            (43.6, 24.2, 9.6), (46.0, 18.9, 11.2), (42.6, 14.4, 7.8), (47.4, 10.6, 9.4),
            (57.0, 26.4, 7.2), (58.2, 21.3, 6.0), (56.0, 16.2, 9.0))):
        planter(m, street, s, z, width, k)
    for k, (s, z, width) in enumerate(((59.0, 27.0, 2.6), (59.0, 22.0, 2.6), (59.0, 17.0, 2.6),
                                      (46.0, 13.0, 6.4), (30.0, 11.0, 7.0))):
        planter(m, river, s, z, width, k)


def frontage(m):
    """Deep porch on two streets, set behind heavy square columns."""
    inner = [(-17.65, -27.6), (14.0, -27.6), (14.0, 31.35), (-17.65, 31.35)]
    m.prism(inner, -3, STREET, "55585a", cap=False)
    south, street = m.walls(inner)[:2]
    # Garage entry, lobby and bar. Only some of the bays are occupied.
    for w, n, lit, solid in ((south, 7, (5,), (1, 2)), (street, 13, (1, 2, 6, 10), (4, 8, 12))):
        step = w.length/n
        for j in range(n):
            s = (j+.5)*step
            if j in solid:
                w.panel(s, 0, step*.86, 5.0, STEEL, .06)
                continue
            w.panel(s, .3, step*.86, 3.6, warm("d9a566") if j in lit else glass("3c5057"), .07)
            w.panel(s, 4.5, step*.86, 2.4, glass("465c63"), .07)
            if m.detail:
                w.panel(s, .3, .12, 6.6, STEEL, .12)
        w.panel(w.length/2, 3.95, w.length, .5, WOOD, .13)
    for y in (-30.4, -21.3, -11.6, -2, 7.6, 17.2, 26.8):
        m.box(16.6, y, -3, 1.15, 1.35, STREET+3, CONCRETE, top=False, bottom=False)
    for x in (-16.4, -7.6, 1.2, 9.4):
        m.box(x, -30.4, -3, 1.3, 1.15, STREET+3, CONCRETE, top=False, bottom=False)
    # Slatted steel awnings over the Rainey Street pavement.
    outer = m.walls(rectangle(0, 0, 35.5, 62.9))[1]
    for s, z, width in ((9.4, 5.9, 11.8), (25.2, 5.0, 14.4), (45.0, 5.9, 15.0)):
        if m.detail:
            for j in range(7):
                outer.box(s, z, width, .2, .24, STEEL, .2+j*.36)
            for side in (-1, 0, 1):
                outer.box(s+side*(width/2-.1), z+.02, .22, 2.5, .3, STEEL, 1.2)
        else:
            outer.box(s, z, width, 2.4, .3, STEEL, 1.2)
        m.light(*outer.xy(s, -.9), 4.6, 5.2, "ffc588")


def garden(m):
    """Pool on the lake side, planting around the south and east edges."""
    # Timber terrace and long lap pool in the open northwest triangle.
    m.box(-11.7, 13.9, DECK, 10.6, 32.4, .14, "9c7252", bottom=False)
    m.box(-13.3, 14.0, DECK+.14, 6.0, 23.6, .3, "e6e0d2", bottom=False)
    m.box(-13.3, 14.0, DECK+.44, 4.3, 21.2, .05, water("4fbccb"), bottom=False)
    m.box(-15.2, -7.0, DECK, 4.2, 6.4, .5, "d9d1c1", bottom=False)
    m.box(-15.2, -7.0, DECK+.5, 2.3, 3.6, .05, water("4fbccb"), bottom=False)
    if m.detail:
        for j in range(8):
            y = 5.4+j*2.35
            m.box(-8.6, y, DECK+.14, 2.0, .8, .36, "e9dfc8", bottom=False)
            m.box(-7.8, y, DECK+.5, .5, .8, .32, "e9dfc8", bottom=False)
    # Lawn, beds and the weathered steel pavilion beneath the notch.
    m.box(8.2, -26.0, DECK, 12.6, 6.0, .12, leaf("7d9a50"), bottom=False)
    for x, y, w, d in ((-1.2, -30.3, 32.0, 1.7), (16.4, -7.0, 1.8, 44.0),
                       (-16.9, -19.6, 1.3, 17.0), (15.6, 22.0, 2.4, 11.0)):
        m.box(x, y, DECK, w, d, .8, CORTEN, top=leaf("627f42"), bottom=False)
    for k, (x, y) in enumerate(((-13.5, -30.2), (-6.6, -30.2), (1.4, -30.2), (8.4, -30.1),
                                (14.8, -29.6), (16.3, -23.4), (16.3, -17.6), (16.4, -4.4),
                                (16.4, 2.8), (16.3, 9.6), (-16.8, -24.0), (-16.8, -15.2))):
        m.tree(x, y, DECK+.7, 3.1+(k*5)%4*.55, "oak")
    m.box(9.9, -13.2, DECK, 9.6, 11.4, 5.6, CORTEN, bottom=False)
    m.box(9.9, -13.2, DECK+5.6, 9.2, 11.0, 1.1, glass("35434a"), bottom=False, top=False)
    m.box(9.9, -13.2, DECK+6.7, 10.8, 12.6, .35, STEEL)
    if m.detail:
        pavilion = m.walls(rectangle(9.9, -13.2, 9.6, 11.4))
        for w in pavilion[:2]:
            for j in range(1, 7):
                w.panel(w.length*j/7, DECK, .09, 5.6, "7e3f25", .04)
            w.panel(w.length*.66, DECK, 2.0, 2.7, glass("303b40"), .07)
        rim = rectangle(0, 0, 35.2, 62.6)
        for w in m.walls(rim):
            w.panel(w.length/2, DECK+.3, w.length, .95, RAIL, .02)
            w.panel(w.length/2, DECK+1.25, w.length, .08, STEEL, .03)


def transfer(m):
    """Leaning columns, amenity glass and the timber ceiling."""
    room = [(west(-17)+5.2, -17), (east(-17)-6.0, -17),
            (east(21)-5.4, 21), (west(21)+5.2, 21)]
    m.prism(room, DECK, SOFFIT, curtain("3f5c66"), cap=False)
    for w in m.walls(room):
        w.panel(w.length/2, DECK+4.4, w.length, .45, STEEL, .08)
        if m.detail:
            n = round(w.length/3.4)
            for j in range(n+1):
                w.panel(.1+(w.length-.2)*j/n, DECK, .2, SOFFIT-DECK, STEEL, .1)
    r = .74
    for k, y in enumerate((-26.4, -17.6, -7.2, 3.2, 14.0, 25.8)):
        tilt = 1.7 if k%2 else -1.2
        for x in (west(y)+1.4, east(y)-1.5):
            if x > 5 and -20 < y < -6:       # the pavilion and core stand here
                continue
            base = max(-16.6, min(16.4, x+(.7 if x < 0 else -.7)))
            m.beam((base, y+tilt, DECK), (x, y, SOFFIT+.1), r, CONCRETE, 4)
    for x in (-10.6, -3.6):
        m.beam((x+.6, -25.4, DECK), (x, -26.4, SOFFIT+.1), r, CONCRETE, 4)
    for x in (3.6, 10.2):
        m.beam((x-.6, 24.8, DECK), (x, 25.8, SOFFIT+.1), r, CONCRETE, 4)
    for x, y in ((-9, -23), (0, -23), (-9, -4), (-3.5, 17), (13, 8), (13, 23)):
        m.light(x, y, SOFFIT-1.1, 7.5, "ffcf98")


def tower(m):
    a, b = -18.4, -7.7       # south and north sides of the notch
    back = 5.4
    ring = [(west(SOUTH), SOUTH), (east(SOUTH), SOUTH), (east(a), a), (back, a),
            (back, b), (east(b), b), (east(NORTH), NORTH), (west(NORTH), NORTH)]
    m.prism(ring, SOFFIT, ROOF, mirror("4a7ea0"), "e3e1da")
    underside(m, ring, SOFFIT, WOOD)
    south, short, inner, _, cheek, street, north, lake = m.walls(ring)
    for w in (south, short, street, north, lake):
        curtainwall(m, w)
    for w in (inner, cheek):
        w.panel(w.length/2, SOFFIT, w.length, ROOF-SOFFIT, CHARCOAL, .04)

    # Panels change width part way up, never at the same floor.
    for s, width, low, high in ((9.0, 1.6, 0, 22), (12.4, 1.8, 12, 22), (16.0, 1.5, 12, 22),
                                (18.2, .8, 0, 10), (.5, .8, 0, 22)):
        stripe(south, s, width, low, high)
    for s, width, low, high in ((3.3, .9, 11, 22), (4.6, 1.3, 0, 15), (7.0, 1.1, 5, 22),
                                (9.4, 1.0, 0, 22)):
        stripe(short, s, width, low, high)
    for s, width, low, high in ((1.0, 1.0, 9, 22), (3.4, .8, 17, 22), (14.4, 1.9, 0, 22),
                                (18.0, 1.0, 0, 20), (19.3, 1.7, 0, 22), (23.6, .9, 7, 22),
                                (25.6, 1.8, 0, 19), (27.0, 1.0, 14, 22), (30.0, 1.4, 0, 12)):
        stripe(street, s, width, low, high)
    for s, width, low, high in ((8.2, 1.7, 0, 22), (11.4, 1.1, 6, 22), (14.0, 1.8, 0, 17),
                                (17.4, 1.0, 9, 22), (19.6, 1.3, 0, 13)):
        stripe(north, s, width, low, high)
    for s, width, low, high in ((2.6, 1.2, 0, 18), (5.2, 1.8, 6, 22), (15.6, 1.3, 0, 22),
                                (18.4, 1.7, 0, 13), (21.6, 1.0, 9, 22), (25.0, 1.8, 0, 22),
                                (28.6, 1.1, 4, 22), (38.8, 1.7, 0, 22), (41.6, 1.0, 0, 16),
                                (45.2, 1.8, 7, 22), (49.0, 1.2, 0, 22), (53.4, 1.6, 0, 11)):
        stripe(lake, s, width, low, high)

    # Two stacks on the south end. The one nearer Rainey Street stops half way.
    stripe(south, 4.6, 6.6, 0, 22, glass("26323b"), .11)
    stripe(south, 14.2, 5.0, 0, 11, glass("26323b"), .11)
    balconies(m, south, 4.6, 6.8, 1, 22, 2.3)
    balconies(m, south, 14.2, 4.8, 1, 11, 2.1)
    # North end, projecting below and drawn into a slot above.
    balconies(m, north, 3.8, 4.4, 1, 11, 1.9)
    loggias(m, north, 3.8, 3.0, 11, 21)
    # Paired slots, separated by a dark pier.
    for w, s in ((street, 8.8), (lake, 11.0), (lake, 33.8)):
        stripe(w, s, .7, 0, 21, CHARCOAL, .28)
        loggias(m, w, s-1.6, 2.5, 0, 19)
        loggias(m, w, s+1.6, 2.5, 0, 21)

    # Core in the notch, with a full-height glass seam between two shear walls.
    m.box(2.0, (a+b)/2, SOFFIT-9, 8.8, b-a-.1, TOP-1.3-SOFFIT+9, CONCRETE, bottom=False)
    face = m.wall((6.4, a), (6.4, b))
    face.panel(5.0, SOFFIT, 1.9, ROOF-SOFFIT+1.4, mirror("4a7ea0"), .06)
    if m.detail:
        for j in range(1, FLOORS+1):
            face.panel(face.length/2, SOFFIT+j*RISE-.05, face.length, .1, "9f9a90", .1)


def roof(m):
    # Tall screen square to the garage, open to the sky over the plant.
    x, y, w, d = 2.0, 5.9, 8.8, 27.0
    m.box(x, y, ROOF, w, d, 3.4, CONCRETE, top="8b9294", bottom=False)
    for u, v, p, q in ((x-w/2+.2, y, .4, d), (x+w/2-.2, y, .4, d),
                       (x, y-d/2+.2, w-.8, .4), (x, y+d/2-.2, w-.8, .4)):
        m.box(u, v, ROOF+3.4, p, q, TOP-ROOF-3.4, CONCRETE, bottom=False)
    # Four slatted light wells between the straight core and the turned walls.
    for cx, cy, width, depth in ((-10.4, -17.4, 5.2, 6.8), (-6.0, -1.4, 2.7, 8.4),
                                 (9.0, 6.2, 2.5, 9.6), (1.4, 23.4, 4.6, 5.2)):
        k = LEAN*depth/2
        well = [(cx-width/2-k, cy-depth/2), (cx+width/2-k, cy-depth/2),
                (cx+width/2+k, cy+depth/2), (cx-width/2+k, cy+depth/2)]
        m.cap(well, ROOF+.08, "3d4245")
        if m.detail:
            for j in range(1, 6):
                p, q = along(well[0], well[3], j/6), along(well[1], well[2], j/6)
                m.box((p[0]+q[0])/2, p[1], ROOF+.1, width, .22, .2, "8d9192", bottom=False)
    if not m.detail:
        return
    for j in range(6):
        v = -3.9+j*3.2
        m.box(.2, v, ROOF+3.4, 2.9, 2.3, 1.5, "aeb6b8", bottom=False)
        m.column(.2, v, ROOF+4.9, .82, .22, "596369", 10)
    m.box(4.0, 5.2, ROOF+3.4, 1.1, 21.5, 1.0, "c3c8c8", bottom=False)
    m.box(3.0, 16.6, ROOF+3.4, 4.2, 2.6, 1.8, "9ba4a7", bottom=False)
    for px, py in ((0.2, -15.6), (3.6, -15.2), (.8, -11.4), (4.2, -10.8)):
        m.box(px, py, TOP-1.3, 1.9, 1.7, 1.0, "a6afb1", bottom=False)


def build(m):
    frontage(m)
    garage(m)
    garden(m)
    transfer(m)
    tower(m)
    roof(m)
