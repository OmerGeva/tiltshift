"""Dupont Circle Building, a brick and limestone wedge between two streets."""
from math import atan2, hypot
from zlib import crc32
from art import (along, brick, ashlar, glass, metal, warm,
                 standing_seam, rectangle)

PLACE = dict(
    name="Dupont Circle Building",
    at=[-77.0431029, 38.9083649],
    angle=0,
    group="landmark",
    order=121,
    detail=62,
    replace=[[0, 0, 7, 7]],
    view=[0, 6, 17, 18.25, 58, 207],
)

pink = brick("cda18b")
stone = ashlar("cfc4ae")
trim = "d8ccb4"
band = "c9b7a0"
patina = "7f9a8a"
spandrel = "a3ab98"
roofing = standing_seam("c6cccb")
bronze = metal("3d4341")
gravel = "b9a78c"
void = "343b3e"
panes = [glass(c) for c in ("4b5a62", "56656b", "43525b", "6a767a")]
rooms = [warm("665a4a"), warm("5d5549")]

# Survey corners. The Connecticut Avenue wall is one straight run. A small
# pocket at the head of the court cuts into the penthouse above it.
POCKET = [(-1, -5.81), (-2.3, -3.48), (.72, -2.25), (1.86, -4.65)]
SW, COURT_W, HEAD_W = (-12.94, -41.03), (-1.02, -35.33), (-.65, -6.77)
HEAD_E, COURT_E = (2.53, -4.33), (12.84, -29.2)
SE, NE, NW = (25.76, -23.59), (-7.21, 46.81), (-12.96, 44.27)
OUT = [SW, COURT_W, HEAD_W, *POCKET, HEAD_E, COURT_E, SE, NE, NW]
SECOND, STOREY = 5.3, 2.9
TERRACE, ROOF = 34.3, 37.15


def level(floor):
    return SECOND+(floor-2)*STOREY


def pane(i, floor, face):
    """Stable occupied rooms, identical in both levels of detail."""
    k = crc32(f"{face}/{floor}/{i}".encode())
    return rooms[k//100 % 2] if k % 100 < 13 else panes[k//200 % 4]


def opening(m, w, s, z, wide, high, paint, out=.12, sill=True):
    w.panel(s, z, wide, high, paint, out)
    if m.detail:
        w.panel(s, z+high*.49, wide, .09, trim, out+.05)
        if sill:
            w.box(s, z-.16, wide+.24, .2, .16, trim, .1)


def street_front(m, w, face, north, south, groups):
    """Five-window groups with a central stone panel, read from the north."""
    size = w.length
    pos = lambda t: size-t if face == 0 else t
    # Alternating stone courses pass behind each group.
    for floor in range(3, 9):
        for dz in (.52, 2.42):
            w.panel(size/2, level(floor)+dz, size, .27, band, .035)
    step = (size-north-south)/groups
    bay = step/5.45
    column = 0
    for g in range(groups):
        mid = north+step*(g+.5)
        c = pos(mid)
        w.panel(c, level(4)+.2, bay*3+.36, level(8)-level(4)+.25, stone, .07)
        w.panel(c, level(10), step, TERRACE-level(10), stone, .07)
        for j in range(5):
            s = pos(mid+(j-2)*bay)
            if 0 < j < 4:
                w.panel(s, level(4)+.75, 1.14, level(7)-level(4), spandrel, .1)
            w.panel(s, level(10)+.7, 1.14, STOREY, spandrel, .1)
            for floor in range(2, 12):
                opening(m, w, s, level(floor)+.72, 1.14, 1.72,
                        pane(column, floor, face), .13,
                        floor in (2, 3, 8, 9) or (floor < 8 and j in (0, 4)))
            column += 1
        if m.detail:
            for j in range(4):
                s = pos(mid+(j-1.5)*bay)
                w.box(s, level(4)+.2, .3, .3, level(8)-level(4)+.65, trim, .1)
            for j in range(4):
                s = pos(mid+(j-1.5)*bay)
                w.box(s, level(10)+.1, .3, .3, TERRACE-level(10)-.1, trim, .1)
        # Plain niche shapes stand in for the figure reliefs at group ends.
        s = pos(north+step*g)
        w.box(s, level(10), .74, .38, TERRACE+.55-level(10), trim, .12)
        if m.detail:
            w.arch(s, level(9)-.6, .66, 2.95, trim, .15, 6)
    w.box(pos(size-south), level(10), .74, .38, TERRACE+.55-level(10), trim, .12)
    pavilion = [(north*.52, 1)]
    pavilion += [(size-south*(.5+k), 1) for k in ((-.27, .27) if south > 5 else (0,))]
    for t, _ in pavilion:
        s = pos(t)
        w.panel(s, level(10)+.7, 1.14, STOREY, spandrel, .1)
        for floor in range(2, 12):
            opening(m, w, s, level(floor)+.72, 1.14, 1.72,
                    pane(column, floor, face), .13)
        column += 1


def courses(w):
    c, size = w.length/2, w.length
    w.box(c, SECOND-.55, size+.3, .5, .55, trim, .12)
    w.panel(c, SECOND, size, STOREY-.2, stone, .05)
    w.box(c, level(3)-.22, size+.24, .4, .36, trim, .1)
    w.panel(c, level(9)-.25, size, .62, trim, .075)
    w.box(c, level(10)-.2, size+.1, .28, .25, trim, .06)
    w.box(c, TERRACE-.2, size+.16, .42, .72, trim, -.02)
    if w.model.detail:
        for z in (.35, .7):
            w.model.beam(w.pt(.7, TERRACE+.52+z, -.1),
                         w.pt(size-.7, TERRACE+.52+z, -.1), .035, bronze, 3)


def shops(m, w, face, skip):
    """Bronze shopfronts between narrow stone piers, with varied interiors."""
    n = round(w.length/4.75)
    step = w.length/n
    for i in range(n):
        s = step*(i+.5)
        if abs(s-skip) < 4:
            continue
        w.panel(s, .1, step-.7, 4.05, bronze, .06)
        lit_shop = (i*3+face) % 5 == 0
        w.panel(s, .55, step-1.1, 2.45, rooms[0] if lit_shop else panes[i % 3], .11)
        if m.detail:
            w.panel(s, 3.2, step-1.1, .7, panes[(i+1) % 3], .11)
            for t in (-.5, 0, .5):
                w.panel(s+t*(step-1.1), .5, .1, 3.4, bronze, .16)
            w.box(s-step/2, 0, .55, .3, 4.7, trim, .1)
            if i % 3 == 1:
                w.box(s, 3.05, step-1.0, 1.0, .14, bronze, .55)


def entrance(m, w, s):
    """Projecting glass canopy at each street entrance."""
    w.box(s, 0, 7.2, .4, 4.75, trim, .12)
    w.panel(s, .1, 4.8, 3.3, bronze, .36)
    for t in (-1.55, 0, 1.55):
        w.panel(s+t, .2, 1.3, 2.9, rooms[1] if t == 0 else panes[1], .41)
    w.box(s, 3.55, 7.2, 2.1, .22, bronze, 1.35, top=glass("8fb0a4"))
    if m.detail:
        for j in range(7):
            w.box(s+(j-3)*1.1, 3.77, .07, 2.0, .06, metal("9aa9a2"), 1.35)
    m.light(*w.xy(s, 1.5), 3.4, 5, "ffc27c")


def nose(m, w):
    c = w.length/2
    for floor in range(3, 9):
        for dz in (.52, 2.42):
            w.panel(c, level(floor)+dz, w.length, .27, trim, .035)
    w.panel(c, level(3)+.1, 3.35, level(8)-level(3)+.55, stone, .07)
    for k, t in enumerate((-.83, .83)):
        w.panel(c+t, level(4)+.75, 1.1, level(7)-level(4), patina, .1)
        for floor in range(2, 10):
            opening(m, w, c+t, level(floor)+.72, 1.1, 1.72,
                    pane(k+2, floor, 2), .13, floor in (2, 3, 8, 9))
        if m.detail:
            w.arch(c+t*2.75, level(9)-.6, .66, 2.95, trim, .15, 6)
    if m.detail:
        for t in (-1.65, 0, 1.65):
            w.box(c+t, level(4)+.1, .3, .3, level(8)-level(4)+.5, trim, .1)
    w.panel(c, level(10)+.1, 2.6, TERRACE-level(10), stone, .07)
    w.panel(c, level(10)+.7, 1.6, STOREY, patina, .1)
    for floor in (10, 11):
        opening(m, w, c, level(floor)+.72, 1.6, 1.72, pane(4, floor, 2), .13)
    w.panel(c, .5, 3.1, 3.4, bronze, .06)
    w.panel(c, .75, 2.7, 2.9, panes[2], .11)


def corner_blocks(m, w, places):
    """Stepped limestone blocks rise above the terrace rail."""
    for s in places:
        w.box(s, TERRACE-1.15, 1.7, .95, 3.0, stone, -.36)
        w.box(s, TERRACE+1.85, 1.45, .75, .5, trim, -.36)


def inset_ring():
    """The recessed twelfth floor, inside the terrace on both streets."""
    size = hypot(NE[0]-SE[0], NE[1]-SE[1])
    nx, ny = (NE[1]-SE[1])/size, (SE[0]-NE[0])/size
    east = lambda t: tuple(p-2*n for p, n in zip(along(SE, NE, t), (nx, ny)))
    return [(-10.9, -40.05), COURT_W, HEAD_W, *POCKET, HEAD_E, COURT_E,
            (23.8, -24.42), east(.93), (-10.9, 39.1)]


def twelfth(m):
    ring = inset_ring()
    m.prism(ring, TERRACE, ROOF, pink, gravel)
    for i, w in enumerate(m.walls(ring)):
        w.box(w.length/2, ROOF-.1, w.length+.1, .4, .45, trim, -.12)
        if i not in (9, 10, 11):
            continue
        n = max(2, round(w.length/1.95))
        for j in range(n):
            if j % 6 == 5:
                continue
            s = w.length*(j+.5)/n
            w.panel(s, TERRACE+.55, 1.12, 1.75, pane(j, 12, i), .08)
            if m.detail:
                w.panel(s, TERRACE+2.38, 1.2, .24, trim, .08)
                w.panel(s+w.length/n/2, TERRACE+.2, .24, 2.45, trim, .09)


def penthouse(m):
    south_w, south_e = (-6, -8.3), (8.5, -1.8)
    ring = [south_w, *POCKET, south_e, (1.3, 13.6), (-6, 11)]
    eave, peak, fall = 41.7, 45, .35
    m.prism(ring, ROOF, eave, pink, void)
    east, north, west = m.wall(*ring[5:7]), m.wall(*ring[6:]), m.wall(ring[7], ring[0])
    for w in (east, west):
        mid = w.length/2
        # A stepped brick parapet climbs toward a low central gable.
        for a, b, top in ((0, w.length, .55), (mid-6, mid+6, 1.05), (mid-4.2, mid+4.2, 1.5)):
            w.box((a+b)/2, eave-.02, b-a, .5+top*.04, top, pink, -.23, top=trim)
        for j in range(4):
            s = mid+(j-1.5)*1.45
            w.panel(s, ROOF+1.05, .55, 4.0, trim, .1)
            if m.detail:
                w.box(s+.72, ROOF+.4, .28, .26, 5.55, trim, .1)
        for s in (mid-5, mid+5):
            w.panel(s, ROOF+1.1, .95, 1.7, panes[0], .1)
    for a, b in zip(ring[:6], ring[1:6]):
        w = m.wall(a, b)
        w.box(w.length/2, eave-.02, w.length, .3, .57, pink, -.13, top=trim)
    north.box(north.length/2, eave-.02, north.length, .5, .57, pink, -.23, top=trim)
    # The ridge joins the two gables. A long slope drains south to the court,
    # and a short one stops at the open equipment well.
    e, w = east.xy(east.length/2, -.15), west.xy(west.length/2, -.15)
    run = hypot(e[0]-w[0], e[1]-w[1])

    def at(p):
        away = abs((e[0]-w[0])*(p[1]-w[1])-(e[1]-w[1])*(p[0]-w[0]))/run
        return (*p, peak-fall*away)

    p1, p2, p3, p4 = POCKET
    for cell in ((south_w, p1, p2), (south_w, p2, w), (p2, p3, w),
                 (p3, e, w), (p3, p4, south_e), (p3, south_e, e)):
        m.tri(*map(at, cell), roofing)
    for a, b in zip(ring[:5], ring[1:6]):
        m.quad((*a, eave), (*b, eave), at(b), at(a), pink)
    ne, nw = east.xy(east.length/2+2.3, -.15), west.xy(west.length/2-2.3, -.15)
    m.quad(at(e), at(ne), at(nw), at(w), roofing)
    m.quad((*ne, eave), (*nw, eave), at(nw), at(ne), pink)
    for side, south in ((east, 0), (west, west.length)):
        mid, turn = side.length/2, 1 if south == 0 else -1
        low = peak-fall*4.2
        pt = lambda t, z: side.pt(mid+t*turn, z, -.15)
        face = [pt(-4.2, eave), pt(4.2, eave), pt(4.2, low), pt(0, peak+.05), pt(-4.2, low)]
        edge = [pt(-mid, eave), pt(-4.2, eave), pt(-4.2, low), at(side.xy(south, -.15))]
        if turn < 0:
            face, edge = face[::-1], edge[::-1]
        m.quad(*edge, pink)
        for k in (1, 2, 3):
            m.tri(face[0], face[k], face[k+1], pink)
            m.tri(face[0], face[k+1], face[k], pink)
        if m.detail:
            m.rail([pt(-4.2, low), pt(0, peak+.05), pt(4.2, low)], .16, trim, 4)
    if m.detail:
        # One beam crosses the equipment well.
        m.beam((*along(ne, nw, .6), eave+.3), (*along(ring[6], ring[7], .6), eave+.3), .16, stone, 4)


def roof_plant(m):
    turn = atan2(NE[1]-SE[1], NE[0]-SE[0])
    for x, y, w, d, h, a in ((-6.4, -14.3, 4.2, 2.9, 2.1, 0),
                             (9.3, -12.1, 4.6, 2.5, 2.1, turn),
                             (14, -18.8, 5.6, 3.1, 1.4, turn-1.571)):
        m.box(x, y, ROOF+.35, w, d, h, "d3d3cb", a, top="aeb4b2")
        if m.detail:
            for k in (-.24, .24):
                q = rectangle(x, y, abs(k)*2*w, .01, a)[0 if k < 0 else 1]
                m.column(*q, ROOF+.35+h, .75, .16, "4c5659", 9)
    # Open steel frame at the head of the rear court.
    if m.detail:
        frame = rectangle(.5, -8.5, 5.4, 4.1, .4)
        for z in (ROOF+1.1, ROOF+2.7):
            m.edge(frame, z, .09, metal("a8b2b1"), 4)
        for p in frame:
            m.beam((*p, ROOF+.05), (*p, ROOF+2.7), .09, metal("a8b2b1"), 4)
        for j in range(8):
            m.box(-7.9+.62*j, 35.4-2.9*j, ROOF+.03, .95, .95, .12, "cbc7ba", .15)
        for x, y in ((-6.7, 9), (-6.7, 5), (3.7, 9.4), (5.3, 5.8)):
            m.column(x, y, ROOF, .07, 6.4, metal("8f9998"), 5)
            m.box(x, y, ROOF+4.4, .32, .25, 1.9, "d8d9d4")
        for x, y in ((-7, -21.5), (-6.2, -26), (-7.8, -30.5), (16.5, -21.8)):
            m.box(x, y, ROOF+.03, 1.5, 1.2, 1, "aeb2ad")


def court(m):
    m.cap([COURT_W, COURT_E, HEAD_E, *POCKET[::-1], HEAD_W], SECOND, "77766f")
    for face, (a, b) in enumerate(((COURT_W, HEAD_W), (HEAD_E, COURT_E))):
        w = m.wall(a, b)
        n = round(w.length/3.6)
        for floor in range(3, 13):
            for j in range(n):
                w.panel(w.length*(j+.5)/n, level(floor)+.72, 1.15, 1.6,
                        pane(j, floor, face+4), .08)


def build(m):
    m.prism(OUT, -3, TERRACE, pink, "c3bcae")
    # Street walls, including a limestone base at the point.
    east, tip, west = m.wall(SE, NE), m.wall(NE, NW), m.wall(NW, SW)
    for w in (east, tip, west):
        w.panel(w.length/2, -3, w.length, SECOND+3, stone, .025)
        courses(w)
    street_front(m, east, 0, 5.2, 5.6, 7)
    street_front(m, west, 1, 5.2, 5.6, 8)
    nose(m, tip)
    corner_blocks(m, east, (.9, 5.6, east.length-5.2, east.length-.86))
    corner_blocks(m, west, (.86, 5.2, west.length-5.6, west.length-.9))
    corner_blocks(m, tip, (.86, tip.length-.86))
    doors = 31.7, 50.1
    for face, (w, s) in enumerate(zip((east, west), doors)):
        shops(m, w, face, s)
        entrance(m, w, s)
    twelfth(m)
    penthouse(m)
    roof_plant(m)
    court(m)
