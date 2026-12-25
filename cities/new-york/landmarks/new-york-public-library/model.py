"""Marble wings around two courts, below the hipped reading room and hall roofs."""
from math import cos, pi, sin
from art import ashlar, glass, leaf, metal, pavers, rectangle, standing_seam, warm
from details import flag, hip, pediment

PLACE = dict(name="New York Public Library", at=[-73.98222085, 40.75319353], angle=-29.037,
             group="landmark", order=90, detail=64, view=[8, 0, 14, 17.96, 48.0, -57],
             anchor=[4, 0, 41.1], replace=[[-2.13, -0.24, 9, 9]])

MARBLE = ashlar("efe4cd")
TRIM = "f3e8d1"
SHADE = "cfc3af"
LEDGE = "bfb5a4"               # weathered tops of cornices and gutters
SEAM = standing_seam("94806f")
FLAT = standing_seam("c4bcae")
GLASS = glass("4c5a6a")
ROOM = warm("6b6459")
PAVING = pavers("d5cab5")
MID = -.7                    # the axis of the Fifth Avenue entrance


def block(m, x0, x1, y0, y1, z, top, tint=MARBLE, cap=None):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=cap, bottom=False)


def band(m, x0, x1, y0, y1, z, top, out, tint=TRIM):
    """A mitred cornice. The four strips never overlap."""
    a = rectangle((x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0)
    b = rectangle((x0+x1)/2, (y0+y1)/2, x1-x0+2*out, y1-y0+2*out)
    m.sides(b, z, b, top, tint)
    m.sides(b, top, a, top, LEDGE)
    m.sides(a, z, b, z, tint)


def slope(m, tint, *p):
    """A roof plane, wound to face the sky."""
    area = sum(a[0]*b[1]-a[1]*b[0] for a, b in zip(p, p[1:]+p[:1]))
    if area < 0:
        p = p[::-1]
    for i in range(1, len(p)-1):
        m.tri(p[0], p[i], p[i+1], tint)


def arched(m, w, s, z, width, h, lit=False, mullions=2):
    if m.detail:
        w.arch(s, z-.12, width+.62, h+.43, TRIM, .07, 8)
    w.arch(s, z, width, h, ROOM if lit else GLASS, .13, 8 if m.detail else 4)
    if m.detail:
        for i in range(mullions):
            u = width*((i+1)/(mullions+1)-.5)
            w.panel(s+u, z, .12, h-width*.28, SHADE, .17)
        w.panel(s, z+h-width/2-.1, width, .16, SHADE, .18)


def bay(m, w, s, i):
    """An arched main-floor window below a rectangular upper window."""
    arched(m, w, s, 7.7, 2.7, 7.2, i in (1, 7, 12, 18))
    w.panel(s, 16.6, 2.1, 2.8, ROOM if i in (3, 9, 14) else GLASS, .1)
    if m.detail:
        w.panel(s, 3.1, 1.7, 1.7, GLASS, .1)
        w.box(s, 16.3, 2.9, .4, .25, TRIM, .12)
        w.panel(s, 16.6, .12, 2.8, SHADE, .14)
        w.panel(s, 23.55, 3.1, .85, SHADE, -1.55 if w.sn > .5 else -.62)


def order(m, w, s, r=.48):
    """An engaged column from the main floor to the entablature."""
    x, y = w.xy(s, .22)
    if m.detail:
        w.box(s, 6.3, 1.5, 1.1, .85, TRIM, .3)
        m.column(x, y, 7.15, r, 12, MARBLE, 8, r*.88, cap=False)
        m.column(x, y, 19.15, r*.9, 1.05, TRIM, 8, r*1.45)
    else:
        w.box(s, 6.3, .9, .6, 13.9, TRIM, .2)


def pilaster(m, w, s):
    w.box(s, 7.1, .9, .3, 13.1, TRIM, .12)


def gable(m, w, s, width, out, back):
    """A shallow pediment with its own roof, returned to the parapet."""
    pediment(w, s, 23.25, width, 2.2, MARBLE, TRIM, out)
    for k in (-1, 1):
        a, b = w.pt(s+k*width/2, 23.2, out), w.pt(s, 25.45, out)
        c, d = w.pt(s, 25.45, -back), w.pt(s+k*width/2, 23.2, -back)
        slope(m, LEDGE, a, b, c, d)


def wings(m):
    # Outer blocks stop at the surveyed cornice. The parapet stands behind it.
    block(m, -42.9, 38.5, 38.1, 58, -3, 23.1)
    block(m, -42.9, 38.5, -60.15, -40.2, -3, 23.1)
    block(m, 10.4, 38.5, -40.2, 38.1, -3, 23.1)
    block(m, -13.5, 10.6, -40.4, 38.3, -3, 8.5, cap=PAVING)
    band(m, -42.9, 38.5, -60.15, 58, 21.7, 23.1, .85)
    band(m, -42.9, 38.5, -60.15, 58, 20.2, 20.55, .22)
    band(m, -42.9, 38.5, -60.15, 58, 5.9, 6.3, .3)
    a = rectangle(-2.35, -1.02, 78.5, 116.9)
    m.sides(a, 23.1, a, 24.9, MARBLE)
    # Ridge lines at 27.4 m, and paler inner roofs draining to the courts.
    for s, eave, ridge, inner, court, bend, start in (
            (1, 57.4, 51.6, 45.8, 38.1, 22.4, 19.5),
            (-1, -59.45, -53.4, -47.9, -40.2, 22.4, -22.1)):
        slope(m, SEAM, (36.9, eave, 24.9), (-41.6, eave, 24.9), (-35.8, ridge, 27.4), (30.7, ridge, 27.4))
        slope(m, SEAM, (-41.6, eave, 24.9), (-41.6, inner, 24.9), (-35.8, ridge, 27.4))
        slope(m, SEAM, (-41.6, inner, 24.9), (bend, inner, 24.9), (30.7, ridge, 27.4), (-35.8, ridge, 27.4))
        slope(m, SEAM, (36.9, start, 24.9), (36.9, eave, 24.9), (30.7, ridge, 27.4), (30.7, start, 27.4))
        slope(m, SEAM, (bend, start, 24.9), (30.7, start, 27.4), (30.7, ridge, 27.4), (bend, inner, 24.9))
        slope(m, FLAT, (10.4, start, 23.6), (bend, start, 24.9), (bend, inner, 24.9), (10.4, court, 23.6))
        slope(m, FLAT, (-13.3, court, 23.6), (10.4, court, 23.6), (bend, inner, 24.9), (-13.3, inner, 24.9))
        # Small upstands close the court edge under those roofs.
        m.box(-1.45, court+s*.15, 23.1, 23.7, .3, .75, TRIM, bottom=False)
        m.box(10.55, (start+court)/2, 23.1, .3, abs(court-start), .75, TRIM, bottom=False)
    # The raised south-east lantern and the two smaller north roofs.
    block(m, 12.8, 26.7, -47.9, -23.4, 23.5, 27.5)
    hip(m, 19.75, -35.65, 27.5, 13.9, 24.5, 3.7, SEAM, 11.1)
    hip(m, 5.8, 41.4, 24, 11, 5.2, 2.1, SEAM, 4.4)
    hip(m, 14, 35.2, 23.95, 6, 4.8, 1.35, SEAM, 1.7)
    # Cooling equipment follows the city's planimetric footprints.
    for x, y, w, d, fans in ((2.75, -44.4, 14.5, 4.4, (-1.2, 6.7)), (-9.8, -44.5, 3.8, 5.6, (-9.8,))):
        m.box(x, y, 24, w, d, 2.1, metal("a3a9a8"), bottom=False)
        for u in fans:
            m.column(u, y, 26.1, 1.65, .3, "59626a", 12 if m.detail else 6)


def facades(m):
    east = m.wall((38.5, -60.15), (38.5, 58))
    south = m.wall((-42.9, -60.15), (38.5, -60.15))
    north = m.wall((38.5, 58), (-42.9, 58))
    west = m.wall((-42.9, 58), (-42.9, -60.15))
    # Five colonnaded bays lead to a pedimented pavilion at each corner.
    for side, first, end in ((0, -22.1, -54.8), (1, 19.5, 52.5)):
        s = 1 if side else -1
        for j in range(5):
            bay(m, east, first+s*5.46*(j+.5)+60.15, side*6+j)
        for j in range(6):
            order(m, east, first+s*(5.46*j if j else .55)+60.15)
        centre = end+60.15
        bay(m, east, centre, side*6+5)
        for d in (-2.75, 2.75):
            order(m, east, centre+d, .56)
        gable(m, east, centre, 8.6, .85, 2.6)
        # Niches and tablets beside the entrance.
        u = (-18.75 if s < 0 else 16.75)+60.15
        east.arch(u, 6.9, 2.8, 7.4, SHADE, .1, 8)
        east.panel(u, 16.3, 3.6, 2.6, TRIM, .12)
    for k, wall in enumerate((south, north)):
        def at(x):
            return x+42.9 if wall is south else 38.5-x
        for j in range(5):
            for q, sx in enumerate((-1, 1)):
                bay(m, wall, at(-2.05+sx*(9.1+5.75*j)), 5*q+j+7*k)
                pilaster(m, wall, at(-2.05+sx*(6.25+5.75*j)))
        for sx in (-1, 1):
            pilaster(m, wall, at(-2.05+sx*35))
            pilaster(m, wall, at(-2.05+sx*39.6))
        centre = at(-2.05)
        wall.box(centre, -2, 11.2, .7, 25.1, MARBLE, .35)
        door = m.wall(wall.xy(0, .7), wall.xy(wall.length, .7))
        arched(m, door, centre, 7.7, 3.4, 7.4)
        if k:
            door.panel(centre, .3, 3, 4.6, ROOM, .1)
            door.box(centre, 5, 4.6, .9, .5, TRIM, .4)
        for d in (-3.6, 3.6):
            x, y = wall.xy(centre+d, 1)
            wall.box(centre+d, -2, 1.5, 1.2, 8.3, TRIM, 1)
            m.column(x, y, 6.3, .56, 13.9, MARBLE, 8 if m.detail else 5, .5)
        gable(m, wall, centre, 11.7, 1.1, 2)
    for s in (5.4, 112.8):
        bay(m, west, s, 4)


def reading_room(m):
    block(m, -43.5, -13.3, -49.3, 47, -3, 35.4, cap=LEDGE)
    band(m, -43.5, -13.3, -49.3, 47, 34.1, 35.4, .75)
    hip(m, -28.75, -1.05, 35.4, 25.9, 91.7, 5.7, SEAM, 66.3)
    m.box(-28.75, -1.05, 40.9, .7, 66.3, .25, "8a7768", bottom=False)
    west = m.wall((-43.5, 47), (-43.5, -49.3))
    # Nine high reading-room windows over the narrow windows of the stacks.
    for i in range(9):
        s = 48.1+(i-4)*8.4
        arched(m, west, s, 25.2, 5, 8, i in (1, 4, 5, 7), 3)
        for d in (-2.1, 0, 2.1):
            west.panel(s+d, 8, .8, 13.6, GLASS, .1)
            if m.detail:
                for z in (11.3, 14.7, 18.1):
                    west.panel(s+d, z, .8, .22, TRIM, .13)
    for i in range(10):
        west.box(48.1+(i-4.5)*8.4, 5.6, 1.2, .5, 28.5, TRIM, .2)
    west.box(48.15, 22.6, 76.4, .8, .8, TRIM, .3)
    west.box(48.15, 5.2, 96.3, .7, .6, TRIM, .2)
    for s in (5.1, 91.2):
        west.panel(s, 8.5, 2.7, 12, SHADE, .1)
        west.panel(s, 26, 3.8, 5.8, SHADE, .1)
    east = m.wall((-13.3, -49.3), (-13.3, 47))
    for i in (0, 1, 2, 6, 7, 8):
        arched(m, east, 48.1+(i-4)*8.4, 26.2, 4.6, 7.2, i == 6, 3)


def catalog_hall(m):
    block(m, -13.3, 24.8, -15.8, 13.6, -3, 35.1, cap=LEDGE)
    for y, s in ((-15.8, -1), (13.6, 1)):
        m.box(5.4, y+s*.3, 34, 37.4, .6, 1.1, TRIM, top=LEDGE)
        slope(m, SEAM, (-28.7, -1.1, 41.1), (-15.8, -1.1+s*12.9, 35.4), (25.1, -1.1+s*12.9, 35.4), (25.1, -1.1, 41.1))
        wall = m.wall((-13.3, y), (24.8, y)) if s < 0 else m.wall((24.8, y), (-13.3, y))
        for i in range(3):
            arched(m, wall, 7+i*12, 27.8, 6, 5, i == 1, 3)
    gable = m.wall((24.8, -15.8), (24.8, 13.6))
    m.tri((24.8, -15.8, 35.1), (24.8, 13.6, 35.1), (24.8, -1.1, 41), MARBLE)
    gable.box(14.7, 34, 30.8, .9, 1.1, TRIM, .35)
    m.rail([(25, -16, 35.1), (25, -1.1, 40.75), (25, 13.8, 35.1)], .34, TRIM, 4)


def courts(m):
    # Glass infill in the south court, and the low skylit hall in the north one.
    block(m, -13, 8.2, -38.1, -16.7, 8.5, 23.9, glass("71909c"), "bcb9ae")
    block(m, 4.8, 8.2, -33.9, -29.9, 23.9, 25.8, "b2afa5")
    block(m, -10.1, 5.4, 16.5, 33.7, 8.5, 11.1, MARBLE)
    a, b = rectangle(-2.35, 25.1, 15.5, 17.2), rectangle(-2.45, 25.15, 4.1, 6.1)
    m.sides(a, 11.1, b, 12.6, glass("9fb6b8"))
    m.sides(b, 12.6, b, 13.7, TRIM)
    hip(m, -2.45, 25.15, 13.7, 4.1, 6.1, 1.2, glass("9fb6b8"), 2)
    for y0, y1 in ((13.6, 38.1), (-40.2, -15.8)):
        outer = ((-13.3, y1), (10.4, y1)) if y1 > 0 else ((10.4, y0), (-13.3, y0))
        for w in (m.wall((-13.3, y0), (-13.3, y1)), m.wall((10.4, y1), (10.4, y0)), m.wall(*outer)):
            for j, z in enumerate((10, 14.6, 19.2)):
                for i in range(5):
                    w.panel(w.length*(i+.5)/5, z, 2, 2.9, ROOM if (i*3+j*5) % 11 == 3 else GLASS, .1)


def pavilion(m):
    block(m, 21.9, 38.5, -22.1, 19.5, 23, 27.4, cap=LEDGE)
    band(m, 21.9, 38.5, -22.1, 19.5, 26.6, 27.4, .35)
    hip(m, 30.75, -1.05, 27.4, 11.9, 38.3, 3.1, SEAM, 25.9)
    # The deep porch: floor, piers, barrel arches, paired columns and attic.
    block(m, 38.5, 45, -15.4, 14, -3, 6.3, cap=PAVING)
    for y0, y1 in ((-15.4, -10.3), (8.9, 14)):
        block(m, 38.5, 44.2, y0, y1, 6.3, 20)
    for y in (MID-3.65, MID+3.65):
        block(m, 38.5, 42.2, y-1.35, y+1.35, 6.3, 20)
        m.box(43.1, y, 6.3, 2.2, 3.1, 1.2, TRIM, bottom=False)
    m.box(41.35, MID, 20, 5.7, 29.4, 1.7, MARBLE)
    band(m, 38.5, 44.2, -15.4, 14, 21.7, 23.1, .95)
    m.cap(rectangle(41.35, MID, 5.7, 29.4), 23.1, TRIM)
    front = m.wall((42.2, -15.4), (42.2, 14))
    back = m.wall((38.5, -15.4), (38.5, 14))
    n = 12 if m.detail else 6
    for k in (-1, 0, 1):
        s = 14.7+7.3*k
        for i in range(n):
            (c, h), (d, g) = [(2.3*cos(pi*q/n), 16.3+2.3*sin(pi*q/n)) for q in (i, i+1)]
            m.quad(front.pt(s+d, g), front.pt(s+c, h), front.pt(s+c, 20), front.pt(s+d, 20), MARBLE)
            m.quad(front.pt(s+c, h), front.pt(s+d, g), front.pt(s+d, g, -3.7), front.pt(s+c, h, -3.7), SHADE)
        back.arch(s, 6.3, 3.9, 11.3, GLASS, .08, 8)
        back.panel(s, 6.3, 2.1, 4.3, ROOM, .16)
        if m.detail:
            back.box(s, 10.6, 3.4, .5, .45, TRIM, .25)
            pediment(back, s, 11.2, 3.4, .9, TRIM, TRIM, .35)
            front.box(s, 18.1, .8, .6, 1.5, TRIM, .25)
            m.column(41, MID+7.3*k, 13.2, .38, 1.2, warm("ffd39a"), 6)
            m.wire((41, MID+7.3*k, 14.4), (41, MID+7.3*k, 18.4), .04, "4c4a45")
    for y in (-10.1, -4.4, -2.9, 2.9, 4.4, 10.1):
        x, y = 43.3, MID+y
        if abs(y-MID) > 9:
            m.box(43.4, y, 6.3, 1.7, 1.5, 1.2, TRIM, bottom=False)
        m.column(x, y, 7.5, .64, 11.1, MARBLE, 12 if m.detail else 6, .55, cap=False)
        m.column(x, y, 18.6, .58, 1.4, TRIM, 10 if m.detail else 6, .92)
    block(m, 38.5, 43.6, -15, 13.6, 23.1, 27, cap=FLAT)
    band(m, 38.5, 43.6, -15, 13.6, 26.5, 27.4, .4)
    for k in (-1, 0, 1):
        m.box(41, MID+8.2*k, 27, 2.5, 2.9, .35, "7a6a5e", bottom=False)
    attic = m.wall((43.6, -15), (43.6, 13.6))
    for k in (-1, 0, 1):
        attic.panel(14.3+7.3*k, 23.9, 4.7, 2.1, SHADE, .08)
    if m.detail:
        # Plain upright figures mark the rhythm of the six attic statues.
        for y in (-10.1, -4.4, -2.9, 2.9, 4.4, 10.1):
            m.lathe(44.15, MID+y, [(.46, 23.1), (.4, 24.4), (.45, 25.2), (.16, 25.6), (.24, 25.85), (0, 26.2)], TRIM, 7)


def lion(m, y):
    stone = "e6d2c2"
    m.box(64.2, y, 1.2, 4.6, 2.1, 1.9, TRIM, bottom=False)
    if not m.detail:
        m.box(64.2, y, 3.1, 3.3, 1, 1.2, stone, bottom=False)
        return
    m.ellipsoid(63.7, y, 3.75, 1.6, .62, .68, stone, 9, 5)
    m.ellipsoid(65, y, 4.35, .72, .68, .85, stone, 8, 5)
    m.ellipsoid(65.5, y, 4.75, .5, .36, .42, stone, 7, 4)
    for s in (-1, 1):
        m.box(65.6, y+s*.42, 3.1, 1.7, .32, .36, stone, bottom=False)


def terrace(m):
    y0, y1, a, b = -58, 56, MID-11.3, MID+11.3
    block(m, 38.5, 62, y0, y1, -1.5, 1.6, cap=PAVING)
    for u, v in ((y0, a), (b, y1)):
        block(m, 62, 66.2, u, v, -1.5, 1.6, cap=PAVING)
        block(m, 65.7, 66.2, u, v, 1.6, 2.6, TRIM)
        block(m, 62.4, 65.7, u+.6 if u == y0 else u+6.2, v-6.2 if u == y0 else v-.6, 1.6, 2.1, leaf("638d49"))
        # Planting below the wing windows.
        block(m, 39.2, 43.2, u+1 if u == y0 else u+9, v-9 if u == y0 else v-1, 1.6, 2.2, leaf("638d49"))
    with m.drape():
        m.cap(rectangle(67.2, MID, 2.2, y1-y0), .13, PAVING)
    for y in (y0+.25, y1-.25):
        m.box(52.6, y, 1.6, 26.7, .5, 1, TRIM, bottom=False)
    # Sidewalk steps, then the monumental flight to the porch.
    low, high = (8, 18) if m.detail else (3, 6)
    for j in range(low):
        d = 5.4/low
        m.box(67.4-(j+.5)*d, MID, -1, d, 22.6, 1.2+1.4*(j+1)/low, TRIM, bottom=False)
    for j in range(high):
        d = 8.4/high
        m.box(53.4-(j+.5)*d, MID, 1, d, 22.6, .6+4.7*(j+1)/high, TRIM, bottom=False)
    for y in (MID-12.6, MID+12.6):
        block(m, 45, 50, y-1.25, y+1.25, 1.6, 5, MARBLE, TRIM)
        if m.detail:
            m.lathe(48.4, y, [(.8, 5), (.35, 5.5), (.45, 5.9), (1, 6.6), (.95, 7.2), (1.15, 7.4), (0, 7.3)], TRIM, 10)
        lion(m, y)
    for y in (-37, 35.6):
        m.box(56, y, 1.6, 2.6, 2.6, 1.3, TRIM, bottom=False)
        flag(m, 56, y, 2.9, 24, 1.7)
        if not m.detail:
            for tint, z in (("d14f48", 24.9), ("fff9ea", 24.2)):
                m.box(59.4, y, z-.5, 6.6, .12, 1.4, tint)


def build(m):
    wings(m)
    facades(m)
    reading_room(m)
    catalog_hall(m)
    courts(m)
    pavilion(m)
    terrace(m)
