"""18 West 27th Street. A narrow Beaux Arts loft with banded brick piers.

Local north faces 27th Street and local east meets the taller number 12.
"""
from art import ashlar, brick, glass, metal, window

PLACE = dict(name="18 West 27th Street", at=[-73.9894767, 40.7445681],
             angle=-29, group="building", view=[0, 8, 27, 19.55, 36, 172],
             detail=80,
             replace=[[(-3.7,-13.9), (3.7,-13.9), (3.7,13.9), (-3.7,13.9)]])

RING = [(-3.99,-14.25), (3.99,-14.25), (3.99,14), (-3.99,14)]
BASE, ROOF, TOP = 9.3, 45.75, 46.63
RISE = 3.65            # floors 3 to 10
MID = BASE + 8*RISE    # the lower of the two bracketed cornices
ATTIC = 3.3            # floors 11 and 12

RED = brick("a95648")
BUFF = brick("bd9c86")
STONE = ashlar("dccfb3")
TRIM = "d5c8ad"
BRONZE = metal("493f39")
IRON = metal("302f30")
DARK = glass("475661")
LIT = window("8d948f")
MEMBRANE = "bdbbb4"
GREY = metal("a8adad")


def occupied(floor, bay):
    return (floor*13 + bay*7 + floor*bay*5) % 17 in (2, 5, 11)


def bays(m, wall, floor, z, h, first=.98, width=6.02):
    """Three bays of paired sash. Lit rooms match at both detail levels."""
    middle = first + width/2
    wall.panel(middle, z, width, h, BRONZE if m.detail else DARK, .04)
    step = width/3
    for bay in range(3):
        s = first + step*(bay+.5)
        paint = LIT if occupied(floor, bay) else DARK
        if m.detail:
            for side in (-1, 1):
                wall.panel(s+side*.45, z+.1, .78, h-.2, paint, .075)
                wall.panel(s+side*.45, z+h*.52, .78, .07, BRONZE, .1)
        elif paint is LIT:
            for side in (-1, 1):
                wall.panel(s+side*.45, z+.1, .78, h-.2, LIT, .08)
    if m.detail:
        for bay in (1, 2):
            wall.box(first+step*bay, z, .17, .16, h, BRONZE, .1)


def upper_floor(m, wall, floor, z, rise):
    wall.box(4-.01, z+.22, 6.04, .2, .2, TRIM, .09)
    bays(m, wall, floor, z+.42, rise-1.13)
    wall.box(4-.01, z+rise-.71, 6.04, .16, .24, TRIM, .07)


def cornice(m, wall, z, h, depth, paint, brackets):
    wall.box(3.99, z, 7.98, .24, h*.48, paint, .12)
    wall.box(3.99, z+h*.48, 7.98, depth*.72, h*.2, paint, depth*.36)
    wall.box(3.99, z+h*.68, 8.02, depth, h*.32, paint, depth/2)
    if m.detail:
        for i in range(brackets):
            s = .3 + (7.98-.6)*i/(brackets-1)
            end = i in (0, brackets-1)
            wall.box(s, z-(.45 if end else 0), .34 if end else .2,
                     depth*.62, h*.48+(.45 if end else 0), paint, depth*.31)


def street_front(m, wall):
    # Limestone base, with coursed piers around a renovated dark shopfront.
    wall.panel(3.99, 0, 7.98, BASE, STONE, 0)
    for s in (.49, 7.49):
        wall.box(s, 0, .92, .3, BASE-.55, STONE, .15)
        if m.detail:
            for j in range(1, 14):
                wall.panel(s, j*.62, .92, .055, "a99d85", .315)
    wall.panel(3.99, 0, 6.06, 4.95, BRONZE, .04)
    wall.panel(3.05, .55, 3.9, 2.75, glass("60727a"), .09)
    wall.panel(6.05, .08, 1.45, 3.2, glass("4b5a61"), .09)
    if m.detail:
        for s in (2.4, 3.75, 5.18, 6.9):
            wall.box(s, 0, .11, .14, 3.55, BRONZE, .1)
        wall.box(6.05, .1, .07, .1, 3.1, GREY, .13)
    wall.box(3.99, 3.6, 6.06, .3, .95, metal("5b5652"), .15)
    bays(m, wall, 2, 5.4, 2.85)

    # Balcony on scrolled supports. Festoons are reduced to a plain swag.
    wall.box(3.99, BASE-.55, 7.98, .42, .3, TRIM, .21)
    wall.box(3.99, BASE-.25, 7.98, 1.05, .25, TRIM, .525)
    for s in (.49, 7.49):
        wall.box(s, BASE-1.35, .5, .72, 1.1, TRIM, .36)
        wall.box(s, BASE, .72, .5, 1.02, TRIM, .74)
    if m.detail:
        for s in (.49, 7.49):
            wall.box(s, BASE-1.7, .34, .4, .35, TRIM, .3)
        for j in range(8):
            a, b = (abs(j+k-4)/4 for k in (0, 1))
            m.beam(wall.pt(2.5+j*.375, BASE-.86+.22*a*a, .2),
                   wall.pt(2.875+j*.375, BASE-.86+.22*b*b, .2), .085, TRIM, 4)
        m.ellipsoid(*wall.pt(3.99, BASE-.68, .24), .36, .15, .36, TRIM, 8, 4,
                    wall.angle)
        for j in range(25):
            wall.box(.98+j*.25, BASE+.06, .035, .035, .84, IRON, .92)
        wall.box(3.99, BASE+.45, 6.3, .045, .04, IRON, .92)
    wall.box(3.99, BASE+.9, 6.3, .07, .07, IRON, .92)

    # Brick field and piers. Stone courses stay flush at the far scale.
    wall.panel(3.99, BASE, 7.98, ROOF-BASE, RED, 0)
    for s in (.49, 7.49):
        wall.box(s, BASE, .92, .2, ROOF-BASE, RED if m.detail else brick("bd8372"), .1)
    if m.detail:
        for j in range(round((ROOF-BASE)/.73)):
            z = BASE+.2+j*.73
            if MID-.4 < z < MID+.75 or z > 44.4:
                continue
            for s in (.49, 7.49):
                wall.panel(s, z, .92, .31, TRIM, .225)
    for i in range(8):
        upper_floor(m, wall, i+3, BASE+i*RISE, RISE)
    cornice(m, wall, MID-.15, .95, .85, "b5a68f", 11)
    for i in range(2):
        upper_floor(m, wall, i+11, MID+.5+i*ATTIC, ATTIC)
    cornice(m, wall, TOP-1.35, 1.35, 1.15, metal("51463f"), 13)


def side_walls(m, south, east, west):
    for wall in (south, east, west):
        wall.panel(wall.length/2, 0, wall.length, ROOF, BUFF, 0)
        wall.box(wall.length/2, ROOF, wall.length, .28, TOP-.1-ROOF, BUFF, -.14)
        if m.detail:
            wall.box(wall.length/2, TOP-.1, wall.length, .36, .1, TRIM, -.14)
    # Plain courtyard windows, partly screened by the rear neighbors.
    for floor in range(1, 12):
        z = 5+(floor-1)*3.66
        for bay in range(3):
            s = 1.55+bay*2.45
            paint = LIT if occupied(floor+4, bay) else DARK
            if m.detail:
                south.panel(s, z+.72, 1.65, 2.05, BRONZE, .035)
                south.box(s, z+.58, 1.8, .16, .14, TRIM, .07)
            south.panel(s, z+.8, 1.5, 1.88, paint, .065)
            if m.detail:
                south.panel(s, z+1.7, 1.5, .07, BRONZE, .09)
    # Front masonry returns above the six-story neighbor.
    if m.detail:
        for j in range(17, 48):
            z = BASE+.2+j*.73
            if z < 44.4 and not MID-.4 < z < MID+.75:
                west.panel(.28, z, .56, .31, TRIM, .035)


def roof(m):
    m.cap(RING, ROOF, MEMBRANE)
    m.box(-1.25, 2.2, ROOF, 4.7, 5.2, 3.15, BUFF, top="cccbc4", bottom=False)
    m.box(-2.45, -2.9, ROOF, 2.3, 5, 2.45, BUFF, top="c3c3bd", bottom=False)
    # Timber tank on a small steel frame, west of the open rear roof.
    x, y, z = -1.65, -7.4, ROOF+2.1
    m.column(x, y, z, 1.6, 3.2, "95775d", 14, cap=False)
    m.column(x, y, z+3.2, 1.72, .85, "83786b", 14, upper=0)
    m.cap([(x+1.6*u, y+1.6*v) for u, v in
           ((-.7,-.7), (.7,-.7), (.7,.7), (-.7,.7))], z-.02, IRON)
    for u in (-1, 1):
        for v in (-1, 1):
            m.box(x+u*.95, y+v*.95, ROOF, .17, .17, 2.1, IRON, top=False, bottom=False)
    m.box(2.7, 4, ROOF, 1.1, 1.2, .75, GREY, bottom=False)
    for x, y in ((-2.7,-11.2), (-.9,-11.2), (1,-12.1)):
        m.box(x, y, ROOF+.18, 1.15, .9, .95, "c6cbca")
        if m.detail:
            m.column(x, y, ROOF+1.13, .34, .035, IRON, 8)
    if m.detail:
        # Stair door, tank hoops, coping seams and exposed service pipes.
        m.box(.7, 4.83, ROOF, .95, .08, 2.1, BRONZE, bottom=False)
        for h in (.35, 1.2, 2.1, 2.9):
            m.column(-1.65, -7.4, z+h, 1.63, .06, IRON, 14, cap=False)
        for y in (-9.4, -9.8):
            m.beam((-.2,y,ROOF+.35), (3.6,y,ROOF+.35), .07, GREY, 5)
        m.column(2.9, -.8, ROOF, .22, 1.1, GREY, 8)


def build(m):
    south, east, north, west = m.walls(RING)
    side_walls(m, south, east, west)
    street_front(m, north)
    roof(m)
