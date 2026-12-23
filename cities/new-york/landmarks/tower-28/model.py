"""Tower 28. Local east faces 28th Street."""
from art import curtain, glass, metal, rectangle, warm

PLACE = dict(name="Tower 28", at=[-73.93963727, 40.749547], angle=-35.2,
             group="tower", replace=[[-1, 0, 29, 35], [-31, 3.7, 29, 14]],
             view=[0, 2, 99, 17.13, 61, 155], detail=48, frame=189)

ROOF = 596 * .3048
STEP = (ROOF - 6) / 56
SILL = metal("aec7cc")
FIN = metal("edf1e9")
SLATE = metal("344955")
DECK = metal("829598")


def build(m):
    # Adjacent volumes share the lowest floors. Only expose the party
    # walls above the adjoining roof.
    def facade(a, b, start, end, color, bays):
        wall = m.wall(a, b)
        w = wall.length
        z = 6 + STEP * start
        height = (end - start) * STEP
        wall.panel(w/2, z, w, height, curtain(color), 0)
        for i in range(start, end):
            level = 6 + i * STEP
            wall.panel(w/2, level, w, .38, SILL if i % 4 == 0 else metal("648895"), .08)
            if m.detail:
                wall.panel(w/2, level+.41, w, .12, SLATE, .09)
                # Offset groups of blue frit panels drift between bays.
                for j in range(bays):
                    if (j + i//3) % 5 == 1:
                        wall.panel((j+.5)*w/bays, level+.55, .85, 2.56, glass("94babc"), .07)
        if m.detail:
            for j in range(1, bays*2):
                wall.panel(j*w/(2*bays), z, .095, height, SLATE, .15)

    def roof(x, y, w, d, floors):
        z = 6 + floors * STEP
        m.cap(rectangle(x, y, w, d), z, DECK)
        m.box(x, y, z, w+.22, d+.22, .39, FIN, bottom=False)

    # The south shoulder stops short of the paired northern shafts.
    facade((-15.9,-19), (15.9,-19), 0, 40, "75a8b5", 10)
    for x in (-15.9, 15.9):
        west = x < 0
        def side(y0, y1, n, color, bays):
            a, b = (x,y0), (x,y1)
            facade(b if west else a, a if west else b, 0, n, color, bays)
        side(-19, -6, 40, "82b5bc", 4)
        side(-6, 19, 53 if west else 56, "53889e", 8)
    roof(0, -12.5, 31.8, 13, 40)
    for left, right, n, color in [(-15.9,0,53,"689ead"), (0,15.9,56,"52859c")]:
        facade((right,19), (left,19), 0, n, color, 5)
        facade((left,-6), (right,-6), 40, n, color, 5)
        roof((left+right)/2, 6.5, 15.9, 25, n)
    facade((0,19), (0,-6), 53, 56, "45697d", 8)

    # White piers and the projecting stack of west-facing loggias.
    m.box(0, 19.23, 0, 1.48, .58, 196.8, FIN)
    m.box(16.09, -6, 0, .52, 1.2, 196.8, FIN)
    m.box(-16.04, 9, 6, .36, 4, STEP*53, glass("243f50"))
    for i in range(53):
        z = 6 + i*STEP
        m.box(-16.94, 9, z, 1.92, 4.35, .24, DECK)
        if m.detail:
            m.box(-17.84, 9, z+.24, .12, 4.3, .97, glass("4f7980"))
            m.box(-17.84, 9, z+1.21, .14, 4.3, .08, SILL)

    # Louvered mechanical screen with an open upper frame.
    m.box(7.95, 6.5, ROOF+.39, 15.9, 25, 12.1, SLATE)
    for x in (.24, 15.66):
        for y in (-5.76, 18.76):
            m.box(x, y, ROOF+.39, .53, .53, 14.7, FIN)
        m.box(x, 6.5, ROOF+15.09, .5, 25, .45, SILL)
    for y in (-5.76, 18.76):
        m.box(7.95, y, ROOF+15.09, 15, .49, .45, SILL)
    if m.detail:
        for wall in m.walls(rectangle(7.95, 6.5, 15.9, 25)):
            for i in range(15):
                wall.panel(wall.length/2, ROOF+1+i*.75, wall.length, .16, metal("647785"), .09)
        for y in (0, 6.5, 13):
            m.box(8, y, ROOF+12.49, 9, 5, 1, DECK)
            for x in (6, 10):
                m.column(x, y, ROOF+13.49, 1.55, .45, SLATE, 12)

    # Double-height lobby, covered link and 27th Street amenity wing.
    m.box(0, 0, 0, 31.8, 38, 6, glass("305465"), top=False)
    for y in range(-18, 19, 3):
        m.box(16, y, 0, .5, .36, 6, FIN)
    m.box(17.4, 3, 4.1, 3.6, 11, .48, SLATE)
    for y in (0, 3, 6):
        m.box(15.97, y, .22, .16, 2.42, 3.6, warm("ae9772"))
    m.box(-21.4, 3.7, 5, 11, 6, 4, glass("637e86"))
    m.box(-36.7, 3.7, 0, 19.6, 15.2, 13, curtain("6995a2"))
    for z in (4, 8, 12.9):
        m.box(-36.7, 3.7, z, 19.9, 15.5, .38, FIN)
    m.box(-39, 3.7, 13.28, 12, 12, 3.6, glass("486775"))
    m.box(-39, 3.7, 16.88, 12.6, 12.6, .42, SILL)
