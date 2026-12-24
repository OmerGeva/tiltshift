"""727-731 Boylston Street. Paired oriels under an arcaded top floor."""
from zlib import crc32

from art import ashlar, brick, glass, metal, rectangle, standing_seam, warm
from details import archway

# X runs east along Boylston Street and Y runs back to the alley.
W, MID, E = -7.5, .11, 7.36
FRONT, SET = -13.55, -13.1

PLACE = dict(name="727 Boylston Street", group="building",
             at=[-71.08030136, 42.34957631], angle=19.95,
             view=[0, -9, 11.5, 19.8, 56, -27], detail=62,
             replace=[[3.5, 12, 6.3, 7.8]],
             buildingCut=[[-.06, .9, 14.98, 31.0]])

STONE = ashlar("d6cab8")
TRIM = "e0d5c4"
SHADE = "a89c8c"
IRON = metal("40545b")
IRON_LIGHT = "587079"
COPPER = metal("8db3a0")
ROOF = "4b5053"
COPING = "c9ccc9"
BRICK = brick("9d7a69")
SIDING = standing_seam("7b8184")
DARK = glass("35434d")
ROOM = warm("6a5d4e")
FRAME = metal("33393c")
WHITE = "ebeae4"

FLOORS = (5.45, 8.95, 12.4)      # sills of the three oriel storeys
ARCHES = (-6.45, -4.75, -1.95, 1.81, 4.61, 6.31)


def pane(*key):
    """A stable, sparse set of occupied rooms shared by both detail levels."""
    return ROOM if crc32(repr(("a", key)).encode()) % 11 < 2 else DARK


def shells(m):
    # One facade slab across both bays, with the roofs starting behind it.
    m.box((W+E)/2, (FRONT+SET)/2, -1, E-W, SET-FRONT, 20.9, STONE, top=SHADE, bottom=False)
    west = [(W, SET), (MID, SET), (MID, 9.8), (-2.1, 9.8), (-2.1, 16.12), (W, 16.12),
            (W, 2.8), (-4.3, 2.8), (-4.3, -2.8), (W, -2.8)]
    m.prism(west, -1, 24, BRICK, ROOF)
    east = [(MID, SET), (E, SET), (E, -3.05), (2.95, -3.05), (2.95, -.6), (E, -.6),
            (E, 7.3), (MID, 7.3)]
    m.prism(east, -1, 19.5, BRICK, ROOF)
    rear = [(2.12, 7.3), (6.61, 7.3), (6.52, 15.96), (.25, 15.93), (.19, 10.2), (2.12, 10.2)]
    m.prism(rear, -1, 10.2, BRICK, ROOF)
    # Floors of the two light wells.
    m.cap([(W, -2.8), (-4.3, -2.8), (-4.3, 2.8), (W, 2.8)], 5, ROOF)
    m.cap([(2.95, -3.05), (E, -3.05), (E, -.6), (2.95, -.6)], 5, ROOF)


def oriel(m, x, side):
    """Three glazed storeys. The canted plan narrows toward the street."""
    def plan(grow=0):
        return [(x-1.66-grow, FRONT), (x-.98-grow*.6, FRONT-1.02-grow),
                (x+.98+grow*.6, FRONT-1.02-grow), (x+1.66+grow, FRONT)]
    m.prism(plan(), 5.05, 15.35, IRON, cap=False)
    m.prism([(x-1.2, FRONT), (x-.6, FRONT-.3), (x+.6, FRONT-.3), (x+1.2, FRONT)],
            4.6, 5.05, IRON, cap=False, roof=plan())
    m.prism(plan(.17), 15.35, 15.68, IRON, bottom=True)
    top = [(x-1.5, FRONT), (x-.8, FRONT-.12), (x+.8, FRONT-.12), (x+1.5, FRONT)]
    m.prism(plan(.17), 15.68, 16.16, COPPER, roof=top)
    ring = plan()
    faces = [m.wall(a, b) for a, b in zip(ring, ring[1:])]
    for k, z in enumerate(FLOORS):
        for j, w in enumerate(faces):
            c, wide = w.length/2, 1.46 if j == 1 else .82
            w.panel(c, z+.05, wide, 2.18, pane(side, k, 1 if j == 1 else 0), .05)
            if m.detail:
                w.box(c, z+1.12, wide, .07, .08, IRON_LIGHT, .08)
                for u in (-1, 1):
                    w.box(c+u*(wide/2+.05), z, .1, .12, 2.3, IRON_LIGHT, .06)
                if k:
                    n = 4 if j == 1 else 2
                    for i in range(n):
                        w.panel(c+(i-(n-1)/2)*.37, z-.86, .25, .42, IRON_LIGHT, .045)
        if m.detail:
            m.prism(plan(.08), z-.16, z-.02, IRON, bottom=True)
            m.prism(plan(.1), z+2.32, z+2.46, IRON, bottom=True)


def facade(m):
    w = m.wall((W, FRONT), (E, FRONT))

    def at(x):
        return x-W

    # A flat window beside each oriel on every middle floor.
    for side, x in enumerate((-1.95, 1.81)):
        for k, z in enumerate(FLOORS):
            if m.detail:
                w.panel(at(x), z-.02, 1.42, 2.36, TRIM, .05)
                w.box(at(x), z+2.3, 1.72, .3, .2, TRIM, .1)
                w.box(at(x), z-.16, 1.6, .26, .16, TRIM, .09)
            w.panel(at(x), z+.1, 1.06, 2.1, pane(k, side, 5), .1)
            if m.detail:
                w.panel(at(x), z+1.13, 1.06, .07, SHADE, .15)
    # Six arches, paired above the oriels.
    for i, x in enumerate(ARCHES):
        w.arch(at(x), 16.24, .92, 2.42, pane(i, 2, 4), .07, 8 if m.detail else 4)
        if m.detail:
            archway(w, at(x), 18.2, .46, .24, .16, TRIM, SHADE, .17, 8)
            w.panel(at(x), 17.3, .92, .07, SHADE, .12)
            w.box(at(x), 18.62, .2, .22, .36, TRIM, .16)
            for u in (-1, 1):
                w.box(at(x)+u*.6, 18.06, .27, .2, .16, TRIM, .1)
    mid = w.length/2
    w.box(mid, 4.62, w.length, .26, .24, TRIM, .13)
    # Bracketed cornice. The copper crest is exposed over the lower east bay.
    w.box(mid, 19.28, w.length, .3, .16, TRIM, .15)
    w.box(mid, 19.7, w.length, .62, .26, TRIM, .31)
    w.box(mid, 19.96, w.length, .72, .14, COPPER, .3)
    if m.detail:
        for i in range(31):
            w.box((i+.5)*w.length/31, 19.44, .2, .42, .26, TRIM, .21)
    a, b = MID, E
    m.prism([(a, FRONT-.36), (b, FRONT-.36), (b, SET), (a, SET)], 20.1, 20.72, COPPER,
            roof=[(a, FRONT+.15), (b, FRONT+.15), (b, SET), (a, SET)])
    if m.detail:
        for i in range(24):
            m.box(a+(i+.5)*(b-a)/24, FRONT+.28, 20.72, .17, .15, .17, COPPER, bottom=False)


def attic(m):
    w = m.wall((W, SET), (MID, SET))
    w.panel(w.length/2, 19.9, w.length, 4.1, "bdb1a2", .04)
    for i, x in enumerate((-6.1, -3.7, -1.3)):
        s = x-W
        if m.detail:
            w.panel(s, 20.72, 1.32, 2.2, TRIM, .08)
        w.panel(s, 20.82, 1.02, 2.0, pane(i, 5, 1), .12)
        if m.detail:
            w.panel(s, 21.8, 1.02, .07, SHADE, .16)
            w.box(s, 20.62, 1.42, .16, .12, TRIM, .1)
    w.box(w.length/2, 23.78, w.length, .3, .5, TRIM, .1)
    # The flank rises above the terrace, capped by pale coping.
    side = m.wall((MID, SET), (MID, 7.3))
    side.panel(side.length/2, 19.5, side.length, 4.5, "aaa297", .04)
    m.box(MID-.1, -1.5, 24, .32, 22.4, .34, COPING, bottom=False)


def storefront(m):
    """Shallow shop bays and a square glazed entrance canopy. No signs."""
    y = FRONT-.62
    m.box((W+E)/2, y, 0, E-W-.1, 1.24, 4.2, FRAME, top=ROOF, bottom=False)
    m.box((W+E)/2, y-.05, 4.2, E-W, 1.42, .28, TRIM)
    w = m.wall((W+.05, y-.62), (E-.05, y-.62))
    for i in range(7):
        s = (i+.5)*w.length/7
        if i == 3:
            w.panel(s, .12, 1.6, 2.6, DARK, .05)
            w.panel(s, 2.82, 1.6, .7, ROOM, .05)
        else:
            w.panel(s, .62, 1.8, 2.88, ROOM if i in (1, 5) else DARK, .05)
        if m.detail:
            w.box(s, 3.56, 1.8, .1, .1, IRON_LIGHT, .07)
            w.panel(s, .12 if i == 3 else .62, .07, 2.6, FRAME, .1)
    if m.detail:
        for i in range(8):
            w.box(min(max(i*w.length/7, .17), w.length-.17), 0, .3, .2, 4.18, SHADE, .1)
    # The canopy keeps within the parcel frontage.
    cy = -16.0
    m.box(0, cy, 3.1, 2.9, 2.2, .24, FRAME)
    m.prism(rectangle(0, cy, 2.7, 2.0), 3.34, 3.95, glass("7c8785"), roof=rectangle(0, cy, .3, .2))
    for x in (-1.3, 1.3):
        m.box(x, -16.95, 0, .16, .16, 3.1, FRAME, top=False, bottom=False)
    if m.detail:
        m.light(0, cy, 2.95, 4.2, "ffc68f")


def rears(m):
    groups = [(m.wall((-2.1, 16.12), (W, 16.12)), 2, 7, 1, 3.28),
              (m.wall((E, 7.3), (MID, 7.3)), 3, 3, 11, 2.95),
              (m.wall((-2.1, 9.8), (-2.1, 16.12)), 2, 4, 10.84, 3.28),
              (m.wall((6.52, 15.96), (.25, 15.93)), 2, 3, 1, 3.28)]
    for g, (w, n, floors, low, step) in enumerate(groups):
        for k in range(floors):
            z = low+k*step
            for i in range(n):
                s = (i+.5)*w.length/n
                w.panel(s, z, 1.0, 1.7, pane(g, k, i), .05)
                if m.detail:
                    w.box(s, z-.13, 1.24, .18, .13, SHADE, .07)
                    w.panel(s, z+.83, 1.0, .06, TRIM, .09)


def condenser(m, x, y, z):
    m.box(x, y, z, .82, .82, .95, "c4c7c3", bottom=False)
    if m.detail:
        m.column(x, y, z+.95, .32, .03, "5e6466", 8)


def roofs(m):
    # The stair and lift house wraps the west light well.
    house = [(-4.04, -2.93), (0, -2.93), (0, .14), (-2.9, .14), (-2.9, 1.85), (-4.04, 1.85)]
    m.prism(house, 24, 26.6, SIDING, ROOF)
    for y in (-2.95, 2.95):
        m.box(-5.78, y, 24, 3.15, .24, .3, COPING, bottom=False)
    for x in (-4.9, -3.7, -2.5, -1.3):
        condenser(m, x, -8.6, 24)
    for x in (-6.0, -4.7, -3.4, -2.1):
        condenser(m, x, 7.6, 24)
    # Curb around the east light well.
    m.box(2.85, -1.82, 19.5, .24, 2.9, .55, COPING, bottom=False)
    for y in (-3.17, -.48):
        m.box(5.15, y, 19.5, 4.36, .24, .55, COPING, bottom=False)
    # Pale roof terrace between the light well and the copper crest.
    x, y = 3.75, -6.15
    m.box(x, y, 19.86, 6.9, 5.1, .16, "ddd9cd")
    if m.detail:
        for w in m.walls(rectangle(x, y, 6.8, 5.0)):
            w.box(w.length/2, 21.0, w.length, .09, .09, WHITE)
            w.box(w.length/2, 20.12, w.length, .06, .06, WHITE)
            n = round(w.length/.34)
            for i in range(n):
                w.box((i+.5)*w.length/n, 20.18, .06, .05, .82, WHITE, top=False)
        for px, py in ((1.2, -4.2), (6.4, -7.9), (5.5, -8.0)):
            m.box(px, py, 20.02, .5, .5, .42, "6b5a4d", bottom=False)
            m.ellipsoid(px, py, 20.72, .38, .38, .42, "6f8a5c", 6, 4)
        m.column(4.4, -5.8, 20.02, .5, .7, "777b7b", 10)
    m.box(6.95, -10.2, 19.5, .72, 1.5, 1.9, BRICK, top=COPING, bottom=False)
    # Low equipment and a hatch on the rear extension.
    m.box(4.6, 9.6, 10.2, 2.4, 2.3, 1.2, "969b99", bottom=False)
    m.box(1.7, 13.4, 10.2, 1.2, 1.2, .8, "b7bbb7", bottom=False)


def build(m):
    shells(m)
    facade(m)
    for side, x in enumerate((-5.6, 5.46)):
        oriel(m, x, side)
    attic(m)
    storefront(m)
    rears(m)
    roofs(m)
