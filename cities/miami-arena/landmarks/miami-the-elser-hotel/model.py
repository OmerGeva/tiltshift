"""The Elser Hotel & Residences, 398 NE 5th Street, Miami.

+Y faces NE 5th Street. The slanted east side follows Biscayne Boulevard.
"""
from art import (ashlar, clear_glass, display, edges, glass, metal, pavers,
                 turf, warm, water)

# Slab edge of the hotel floors, then the podium at the pavement.
TOWER = [(-29.5, -12.64), (2.1, -12.64), (10.3, -4.36), (31.7, -4.36),
         (25.95, 14.8), (21.2, 19.48), (-29.5, 19.48)]
PODIUM = [(-37, -19), (3.7, -19), (3.7, -19.7), (36.5, -19.7), (33.7, -13.5),
          (32.7, -7.5), (24.9, 17.4), (17.5, 20.8), (17.5, 18.5), (-31, 18.5),
          (-31, 13.9), (-37, 13.9)]

PLACE = dict(name="The Elser Hotel", at=[-80.18922316, 25.77880444],
             group="attraction", angle=2, view=[0, 0, 84, 17.45, 60, -142],
             detail=54, replace=[PODIUM])

TERRACE = 38.38
SOFFIT = 47.1
FIRST = 61.62       # first balcony slab
STEP = 3.023
FLOORS = 34
ROOF = 165.12
CROWN = 171.88

WHITE = metal("e3e4e1")
PANEL = metal("b9bfc3")
SLOT = metal("30363b")
CONCRETE = "a19d95"
COLUMN = "c6c2b8"
SLAB = "c4c1b9"
CHARCOAL = metal("34373b")
RAIL = glass("272d34")
PANE = glass("4d6475")
OFFICE = glass("264a6c")
SEAM = metal("8d979e")
TEAL = glass("1c6486")
SHOP = glass("2b3a43")
LAMP = warm("77807f")
DESK = warm("48647a")
DECK = pavers("b8b3a8")
MEMBRANE = "d6d6d2"
PLANT = metal("a7acad")


def inset(ring, d):
    """Move each side of a counterclockwise ring inward by d metres."""
    lines = []
    for (ax, ay), (bx, by) in edges(ring):
        n = ((bx-ax)**2+(by-ay)**2)**.5
        ux, uy = (bx-ax)/n, (by-ay)/n
        lines.append((ax-uy*d, ay+ux*d, ux, uy))
    out = []
    for i, (x, y, u, v) in enumerate(lines):
        px, py, pu, pv = lines[i-1]
        t = ((x-px)*v-(y-py)*u)/(pu*v-pv*u)
        out.append((px+t*pu, py+t*pv))
    return out


def ledge(m, outer, inner, z, tint):
    for (a, b), (c, d) in zip(edges(outer), edges(inner)):
        m.quad((*a, z), (*b, z), (*d, z), (*c, z), tint)


def parapet(m, ring, thick, z, top, tint):
    """Outer face, coping and inner face of a thin wall."""
    inner = inset(ring, thick)
    m.prism(ring, z, top, tint, cap=False)
    ledge(m, ring, inner, top, tint)
    for a, b in edges(inner):
        m.quad((*b, z), (*a, z), (*a, top), (*b, top), tint)


def occupied(f, i, j):
    return (f*7+i*11+j*5+f*i*3+(f*f+i)//3) % 19 < 3


def rooms(m):
    wall = inset(TOWER, 1.55)
    m.prism(wall, FIRST, ROOF, CHARCOAL, cap=False)
    for f in range(FLOORS+1):
        z = FIRST+f*STEP if f < FLOORS else ROOF
        m.prism(TOWER, z-.3, z, SLAB, cap=False)
        ledge(m, TOWER, wall, z, SLAB)
        if f == FLOORS:
            break
        rail = inset(TOWER, .07)
        m.prism(rail, z, z+1.08, RAIL, cap=False)
        if m.detail:
            ledge(m, rail, inset(TOWER, .16), z+1.08, SEAM)
    for j, face in enumerate(m.walls(wall)):
        n = max(2, round(face.length/3.4))
        pitch = face.length/n
        for f in range(FLOORS):
            z = FIRST+f*STEP+.12
            if not m.detail:
                face.panel(face.length/2, z, face.length-.7, 2.4, PANE, .05)
            for i in range(n):
                on = occupied(f, i, j)
                if m.detail:
                    face.panel((i+.5)*pitch, z, pitch*.74, 2.4,
                               LAMP if on else PANE, .06)
                elif on:
                    face.panel((i+.5)*pitch, z, pitch*.74, 2.4, LAMP, .16)
        # Continuous partitions divide the balconies into suites.
        if m.detail:
            for i in range(2, n, 2):
                face.box(i*pitch, FIRST, .16, 1.32, ROOF-FIRST-.3, CHARCOAL, .67, top=False)


def offices(m):
    ring = inset(TOWER, .82)
    m.prism(ring, SOFFIT, SOFFIT+.8, WHITE, cap=False, bottom=True)
    m.prism(ring, SOFFIT+.8, 60.25, OFFICE, cap=False)
    m.prism(ring, 60.25, FIRST-.3, SEAM, cap=False)
    for j, face in enumerate(m.walls(ring)):
        n = max(3, round(face.length/2.1))
        pitch = face.length/n
        for k in range(3):
            z = SOFFIT+.8+k*4.12
            if k:
                face.panel(face.length/2, z-.17, face.length, .34, SEAM, .06)
            for i in range(n):
                if (i//2*5+k*7+j*3) % 11 < 2:
                    face.panel((i+.5)*pitch, z+.35, pitch-.2, 3.3, DESK, .04)
        if m.detail:
            for i in range(n+1):
                face.panel(min(max(i*pitch, .08), face.length-.08), SOFFIT+.8,
                           .13, 12.35, SEAM, .1)


def amenities(m):
    """Two glazed levels below the offices, open to the terrace on three sides."""
    ring = [(-25, -6), (4, -6), (9.2, -1), (13, -1), (13, 18.42), (-25, 18.42)]
    m.prism(ring, TERRACE, SOFFIT, glass("2f5a66"), cap=False)
    for j, face in enumerate(m.walls(ring)):
        face.panel(face.length/2, TERRACE+4.2, face.length, .42, WHITE, .06)
        n = max(1, round(face.length/3))
        for i in range(n):
            if (i*5+j*3) % 7 < 2:
                face.panel((i+.5)*face.length/n, TERRACE+.3, face.length/n-.3, 3.6, DESK, .05)
            if m.detail:
                face.panel((i+.5)*face.length/n+face.length/n/2-.07, TERRACE, .14,
                           SOFFIT-TERRACE, SEAM, .09)
    for x, y in [(-27.4, -11), (-20, -11), (-12.4, -11), (-4.9, -11), (1.2, -11),
                 (9.8, -3), (16.2, -2.9), (23, -2.9), (29.4, -2.9), (27, 4.8),
                 (24.7, 12.2), (20.2, 17.1), (-27.4, -3), (-27.4, 5.5), (-27.4, 13.4)]:
        m.column(x, y, TERRACE, .78, SOFFIT-TERRACE, COLUMN, 12 if m.detail else 6, cap=False)


def terrace(m):
    pool = [(-35.4, -17.5), (4.6, -17.5), (4.6, -13.6), (-31.3, -13.6),
            (-31.3, 2.1), (-35.4, 2.1)]
    m.cap(PODIUM, TERRACE, DECK)
    m.prism(inset(pool, -.35), TERRACE, TERRACE+.14, WHITE)
    m.cap(pool, TERRACE+.24, water("3fb3c6"))
    m.cap([(15, -13), (32, -13), (31.1, -5.8), (24, 16.6), (18.4, 18.8), (15, 18)],
          TERRACE+.1, turf("6d9a4c"))
    m.box(-34.1, 7.4, TERRACE, 4.4, 6.2, .55, ashlar("8d8a80"), top=turf("5e7f45"))
    # Stair enclosure behind the raised corner, and the blank poolside screen.
    m.prism([(28.3, -19.4), (36, -19.4), (34.3, -15.5), (28.3, -15.5)],
            TERRACE, 41.5, WHITE, cap=MEMBRANE)
    m.box(-35.4, -17.9, TERRACE, 2.7, 2.2, 2.9, WHITE, top=MEMBRANE)
    m.box(-36.6, -12.7, TERRACE, .6, 7, 8.8, CHARCOAL)
    m.quad((-36.25, -9.4, 42), (-36.25, -16, 42), (-36.25, -16, 46.9), (-36.25, -9.4, 46.9),
           display("26343d"))
    if m.detail:
        # The rail stops where the glass rooms meet the 5th Street wall.
        rim = inset(PODIUM, .35)
        path = [(-25.2, 18.15)]+rim[9:]+rim[:9]+[(13.2, 18.15)]
        for a, b in zip(path, path[1:]):
            m.quad((*a, TERRACE+.7), (*b, TERRACE+.7), (*b, 39.8), (*a, 39.8), clear_glass("a9c6cf"))
            m.beam((*a, 39.8), (*b, 39.8), .05, SLOT, 4)
        for i in range(11):
            m.box(-29+i*2.9, -12.3, TERRACE+.02, .85, 1.9, .42, metal("eceae3"))
        for x, y in [(17, -11), (21, -11.5), (25.4, -11.2)]:
            m.box(x, y, TERRACE+.1, 2.6, .9, .7, metal("eceae3"))
    for x, y, h in [(-34.6, 5.6, 4.5), (-33.4, 9, 4.8), (12.2, -12.2, 4), (25.6, -14.4, 4.3)]:
        m.tree(x, y, TERRACE+.4, h, "palm")
    m.light(-14, -15.5, TERRACE+.6, 12, "73d9e6")
    m.light(22, 4, TERRACE+1, 9, "6b5238")


def banded(m, face, start, end):
    """Perforated garage panels between white spandrels."""
    mid, width = (start+end)/2, end-start
    for k in range(8):
        face.panel(mid, 5.5+k*4.12, width, .85, WHITE, .12)
    if m.detail:
        n = max(2, round(width/1.9))
        for i in range(n+1):
            face.panel(min(max(start+i*width/n, start+.04), end-.04), 6.35, .07, 31.2, SEAM, .07)


def slots(m, face, start, end):
    """White bay with long dark ventilation openings."""
    mid, width = (start+end)/2, end-start
    face.panel(mid, 5.2, width, 33.18, WHITE, .1)
    for k in range(7):
        face.panel(mid, 8.9+k*4.12, width-.7, 1.05, SLOT, .17)
    if m.detail:
        for i in range(1, 5):
            face.panel(start+i*width/5, 5.2, .05, 33.1, SEAM, .14)


def shops(m, face, start, end, seed=0):
    width = end-start
    face.panel((start+end)/2, .35, width, 4.25, SHOP, .08)
    n = max(1, round(width/3))
    for i in range(n):
        s = start+(i+.5)*width/n
        if (i*5+seed) % 7 < 3:
            face.panel(s, .55, width/n-.35, 3.2, LAMP, .13)
        if m.detail:
            face.panel(start+i*width/n+.06, .35, .12, 4.25, SLOT, .16)


def podium(m):
    m.prism(PODIUM, 0, TERRACE, PANEL, cap=False)
    walls = m.walls(PODIUM)
    south_low, east_low, east, corner, north, west = (
        walls[3], walls[4], walls[5], walls[6], walls[8], walls[11])
    for face in (south_low, east_low, east, corner):
        banded(m, face, 0, face.length)
        shops(m, face, .3, face.length-.3, 2)
    walls[2].panel(walls[2].length/2, 0, walls[2].length, TERRACE, CONCRETE, .02)
    walls[0].panel(walls[0].length/2, 0, walls[0].length, TERRACE, CONCRETE, .02)

    # Angular blue glazing and a two-storey loggia face the boulevard.
    p = east.pt
    m.quad(p(6.4, 5.5, .2), p(12.8, 5.5, .2), p(13.6, 24.9, .2), p(5.5, 35.4, .2), TEAL)
    for k in range(1, 5):
        east.panel(9.6, 5.5+k*4.12, 6.9, .2, metal("3b86a4"), .27)
    # The loggia sits across the corner between the two boulevard walls.
    q = south_low.pt
    s = south_low.length
    m.quad(q(s*.12, 13.8, .2), q(s-.2, 13.8, .2), q(s-.2, 21.3, .2), q(s*.28, 21.3, .2), SLOT)
    q = east_low.pt
    s = east_low.length
    m.quad(q(.15, 13.8, .2), q(s-.2, 13.8, .2), q(s-.8, 21.3, .2), q(.15, 21.3, .2), SLOT)
    for face, at in ((south_low, 3.6), (east_low, 3.1)):
        face.panel(at, 13.8, .95, 7.5, COLUMN, .26)
        face.panel(face.length/2, 13.8, face.length*.76, 1.05, clear_glass("a9c6cf"), .3)

    # The parapet climbs to a point at the southeast corner.
    q, s = south_low.pt, south_low.length
    m.quad(q(0, TERRACE, .1), q(s, TERRACE, .1), q(s, 40.1, .1), q(0, 41.95, .1), PANEL)
    m.quad(q(s, TERRACE, -.2), q(0, TERRACE, -.2), q(0, 41.95, -.2), q(s, 40.1, -.2), PANEL)
    m.quad(q(0, 41.95, .1), q(s, 40.1, .1), q(s, 40.1, -.2), q(0, 41.95, -.2), WHITE)
    q, s = east_low.pt, east_low.length
    m.quad(q(0, TERRACE, .1), q(s, TERRACE, .1), q(s, 39.12, .1), q(0, 40.1, .1), PANEL)
    m.quad(q(s, TERRACE, -.2), q(0, TERRACE, -.2), q(0, 40.1, -.2), q(s, 39.12, -.2), PANEL)

    # NE 5th Street: glass corner, slotted bays and the plain concrete wall.
    s = north.length
    banded(m, north, .1, 7.5)
    shops(m, north, .3, 7.4, 4)
    slots(m, north, 7.5, 14.7)
    north.panel(11.1, .2, 6.6, 4.8, SLOT, .12)
    for at in (9.7, 12.5):
        north.panel(at, .3, 2.2, 3.6, LAMP, .18)
    north.panel(27.6, 7.2, 25.8, TERRACE-7.2, CONCRETE, .06)
    north.panel(27.6, 5.2, 25.8, 2, WHITE, .1)
    shops(m, north, 15, 40.3, 1)
    slots(m, north, 40.5, s)
    north.panel((40.5+s)/2, .3, 6.4, 4.1, SLOT, .1)
    slots(m, west, 21.5, west.length-.2)
    slots(m, west, .2, 5)
    west.panel(13.2, 5.2, 16.4, 33.18, WHITE, .05)
    # Outriggers above the concrete wall.
    if m.detail:
        for i in range(11):
            a = 15.5+i*2.42
            m.beam(north.pt(a, 38, 0), north.pt(a, 38, 2.7), .07, SLOT, 4)
        m.beam(north.pt(15.5, 38, 2.7), north.pt(39.7, 38, 2.7), .07, SLOT, 4)
        for i in range(4):
            north.box(18+i*6.2, 4.65, 4.6, 1.6, .16, SLOT, .85)
        north.box(11.1, 4.95, 7, 2.2, .25, SLOT, 1)
        for level in range(8):
            z = 5.5+level*4.12+.85
            for face in (east, corner):
                face.panel(face.length/2, z, face.length, .08, SEAM, .15)
    m.light(*north.xy(11.1, 1.5), 2.8, 7, "ffd39a")
    m.light(*east.xy(14, 1.5), 2.8, 8, "ffd39a")


def crown(m):
    ring = inset(TOWER, 1.03)
    parapet(m, ring, .45, ROOF, CROWN, WHITE)
    m.cap(inset(ring, .45), ROOF+.08, MEMBRANE)
    m.box(-10.4, 12.55, ROOF, 17.2, 10.7, 3.6, WHITE, top=MEMBRANE)
    m.box(-10.4, 1.55, ROOF, 17.2, 11.3, 6.95, WHITE, top=MEMBRANE)
    m.box(1.15, 2.3, ROOF, 5.9, 11, 3.6, WHITE, top=MEMBRANE)
    m.box(-15.2, -.6, 172.07, 1, 1, 1.05, PLANT)
    # Two cooling towers inside their own enclosure.
    for y in (9.9, 14.1):
        m.box(-23.7, y, ROOF, 6.2, 3.9, 6.45, PLANT)
        m.column(-23.7, y, 171.57, 1.55, .3, SLOT, 16 if m.detail else 8)
    m.box(-24.6, -2, ROOF, 2.6, 11.6, 4, PLANT, top=WHITE)
    m.box(14, 8.3, ROOF, 7, 4.7, 3.7, PLANT, top=WHITE)
    m.box(15.2, 2.3, ROOF, 10.4, 4.6, 4.3, PLANT, top=WHITE)
    for x in (-18.9, -4.9):
        m.box(x, -7.6, ROOF, .3, 6.8, 3.1, WHITE)
    if m.detail:
        for x, y, w, d, h in [(-14.6, -6.3, 3, 1.5, 1.6), (-9, -9.6, 1.6, 1.6, 1.3),
                              (-1.8, -5.5, 2.2, 1.7, 2.1), (6.7, 6, 2, 3.4, 2.2),
                              (6.8, 12.9, 3.4, 1.4, 1.9), (22.8, 9.5, 1.3, 1.5, 1.4),
                              (26.5, 0, 1.5, 1.1, 1.2), (-6.1, 8, 2.1, 1.1, 5.2)]:
            m.box(x, y, ROOF, w, d, h, PLANT)
        for y in (3.8, 4.7, 5.6):
            m.beam((4.6, y, 166.4), (10.6, y, 166.4), .16, metal("a8705a"), 5)


def build(m):
    podium(m)
    terrace(m)
    amenities(m)
    offices(m)
    rooms(m)
    crown(m)
