"""Heinsohn Hall, University United Methodist Church · Austin, Texas.

Local axes follow the building. +X faces the Littlefield Home, -X faces Guadalupe.
Zero is courtyard grade. Guadalupe is about 1.2 m lower, the east yard 1.3 m higher.
"""
from math import pi
from art import ashlar, clay, glass, metal, rectangle, warm
from details import sash

PLACE = dict(name="Heinsohn Hall", at=[-97.741184, 30.2882915], angle=-3.36,
             group="attraction", view=[-1, -1, 5.5, 19.4, 52, 128], detail=62,
             replace=[[(-19, -16), (17, -16), (17, 14), (-19, 14)]],
             anchor=[-1.7, 12.9, 15.6])

FOOT = -2.4
CREAM = ashlar("e6d8bd")
PALE = "ecdfca"
BASE = ashlar("c9b591")
TRIM = "f1e6cf"
TILE = clay("bc5a3d")
EAVE = "6e4636"
MEMBRANE = "e9e7df"
DARK = glass("3a4850")
ROOM = warm("5a5648")
FRAME = "59605e"
SLATE = metal("687275")

RIDGE, PITCH = 12.95, .402       # main east-west gable, ridge at y=4
WING, WPITCH = 12.25, .385       # east wing, ridge at x=11.2


def main_roof(y):
    return RIDGE-PITCH*abs(y-4)


def wing_roof(x):
    return WING-WPITCH*abs(x-11.2)


def plate(m, a, b, c, d, paint, edge, thick=.26, rims=(0, 1, 2, 3)):
    """A sloping roof plane, counterclockwise from above, with a real edge."""
    p = [a, b, c, d]
    q = [(x, y, z-thick) for x, y, z in p]
    m.quad(*p, paint)
    m.quad(*q[::-1], edge)
    for i in rims:
        j = (i+1) % 4
        m.quad(q[i], q[j], p[j], p[i], edge)


def gable(m, a, b, z, peak, paint):
    """A wall triangle between two plan points, facing right of a to b."""
    m.tri((*a, z), (*b, z), ((a[0]+b[0])/2, (a[1]+b[1])/2, peak), paint)


def lit_bay(key):
    # A fixed scatter. Both detail levels keep exactly the same rooms.
    return (key*37+key*key*11) % 23 in (2, 7, 13, 20)


def bays(m, wall, places, z, w, h, key, framed=True):
    for i, s in enumerate(places):
        pane = ROOM if lit_bay(key+i) else DARK
        if framed:
            sash(wall, s, z, w, h, pane, TRIM, arched=False)
        else:
            wall.panel(s, z, w, h, pane, .07)


def ribbon(m, wall, s, z, w, h, n, key):
    """Joined metal casements, as in the dormers and the low north rooms."""
    wall.panel(s, z-.09, w+.18, h+.18, FRAME, .045)
    step = w/n
    for i in range(n):
        pane = ROOM if lit_bay(key+i//2) else DARK
        wall.panel(s-w/2+(i+.5)*step, z, step-.1, h, pane, .08)
        if m.detail:
            wall.panel(s-w/2+(i+.5)*step, z+h*.52, step-.1, .06, FRAME, .10)


def spread(length, n, margin=1.4):
    return [margin+(length-2*margin)*(i+.5)/n for i in range(n)]


def flat(m, x0, x1, y0, y1, z, over=.35):
    m.box((x0+x1)/2, (y0+y1)/2, z-.24, x1-x0+2*over, y1-y0+2*over, .24, EAVE, top=MEMBRANE)


def main_block(m):
    x0, x1, y0, y1 = -18.05, 5, -4.55, 12.7
    m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], FOOT, main_roof(y1)-.1, CREAM, cap=False)
    south, west, north = (m.wall((x0, y0), (x1, y0)), m.wall((x0, y1), (x0, y0)),
                          m.wall((x1, y1), (x0, y1)))
    # Gable faces Guadalupe above the flat entry roof.
    lo = main_roof(y1)-.12
    m.quad((x0, y1, lo), (x0, y0, lo), (x0, y0, main_roof(y0)-.2), (x0, 4, RIDGE-.2), CREAM)
    m.tri((x0, y1, lo), (x0, 4, RIDGE-.2), (x0, y1, main_roof(y1)-.2), CREAM)
    v, e, s, n = -18.75, 9.7, -5.3, 13.3
    plate(m, (v, s, main_roof(s)), (4.2, s, main_roof(s)), (e, 4, RIDGE), (v, 4, RIDGE),
          TILE, EAVE, rims=(0, 3))
    plate(m, (v, 4, RIDGE), (e, 4, RIDGE), (4.2, n, main_roof(n)), (v, n, main_roof(n)),
          TILE, EAVE, rims=(2, 3))
    # The ridge dies into the lower east wing.
    m.tri((e, 4, RIDGE), (4.2, s, main_roof(s)), (11.2, 4, 12.1), TILE)
    m.tri((e, 4, RIDGE), (11.2, 4, 12.1), (4.2, n, main_roof(n)), TILE)
    m.beam((v, 4, RIDGE+.02), (e, 4, RIDGE+.02), .13, TILE, 4)

    bays(m, south, [9.9, 12.2, 14.5, 16.8, 19.1, 21.4], 3.45, 1.25, 1.85, 3)
    bays(m, south, [9.9, 12.2, 14.5, 16.8, 19.1, 21.4], 6.6, 1.25, 1.75, 31)
    bays(m, north, [11.1, 13.3, 15.5, 17.7, 19.9, 21.8], 3.75, 1.2, 1.75, 11)
    bays(m, north, [11.1, 13.3, 15.5, 17.7, 19.9, 21.8], 6.65, 1.2, 1.7, 45)
    bays(m, west, [3.2, 5.6, 11.6, 14.0], 7.05, 1.15, 1.75, 57)
    bays(m, west, [8.68], 9.55, 1.0, 1.55, 70)
    bays(m, west, [1.9, 4.2], 3.0, 1.1, 2.2, 62)

    # Flat-roofed dormers break both slopes, with the tile showing between them.
    for k, (a, b, side) in enumerate([(-12.9, -9.5, -1), (-7.8, -4.1, -1), (-2.4, 1.4, -1),
                                      (-12.9, -9.1, 1), (-7.2, 6.0, 1)]):
        yf = -3.7 if side < 0 else 11.45
        low, high = 11.62, 12.86
        y4 = 4+side*.15
        sill = main_roof(yf)-.35
        for x in (a, b):
            tri = [(x, yf, sill), (x, yf, low-.2), (x, y4, high-.2)]
            if (x == a) == (side < 0):
                tri = tri[::-1]
            m.tri(*tri, PALE)
        front = m.wall((a, yf), (b, yf)) if side < 0 else m.wall((b, yf), (a, yf))
        front.panel(front.length/2, sill, front.length, low-.2-sill, PALE, 0)
        yo = yf+side*.45
        ring = [(a-.25, yo, low), (b+.25, yo, low), (b+.25, y4, high), (a-.25, y4, high)]
        if side > 0:
            ring = [ring[3], ring[2], ring[1], ring[0]]
        plate(m, *ring, MEMBRANE, EAVE, .2)
        if front.length > 8:
            # The stair tower stands in front of the middle of this dormer.
            ribbon(m, front, 2.75, 10.2, 3.9, 1.0, 4, 80)
            ribbon(m, front, front.length-1.3, 10.2, 1.7, 1.0, 2, 86)
        else:
            ribbon(m, front, front.length/2, 10.2, front.length-.9, 1.0, 4, 90+7*k)


def east_wing(m):
    x0, x1, y0, y1, cut = 4.65, 18.25, -20.0, 16.2, -.2
    m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], FOOT, 9.35, CREAM, cap=False)
    # The northeast rooms rise a full storey under a nearly flat roof.
    m.prism([(11.2, cut), (x1, cut), (x1, y1), (11.2, y1)], 9.3, 11.3, CREAM, cap=False)
    top = lambda x: wing_roof(x)-.2
    m.quad((x0, y0, 9.33), (x1, y0, 9.33), (x1, y0, top(x1)), (11.2, y0, WING-.2), CREAM)
    m.tri((x0, y0, 9.33), (11.2, y0, WING-.2), (x0, y0, top(x0)), CREAM)
    m.quad((11.2, y1, 9.33), (x0, y1, 9.33), (x0, y1, top(x0)), (11.2, y1, WING-.2), CREAM)
    m.tri((x1, y1, 11.28), (11.2, y1, 11.28), (11.2, y1, WING-.2), CREAM)
    w, e, s, n = 3.95, 18.9, -20.6, 16.75
    plate(m, (w, s, wing_roof(w)), (11.2, s, WING), (11.2, n, WING), (w, n, wing_roof(w)),
          TILE, EAVE, rims=(0, 2, 3))
    plate(m, (11.2, s, WING), (e, s, wing_roof(e)), (e, cut, wing_roof(e)), (11.2, cut, WING),
          TILE, EAVE, rims=(0, 1))
    plate(m, (11.2, cut-.3, WING+.02), (e, cut-.3, 11.42), (e, n, 11.42), (11.2, n, WING+.02),
          MEMBRANE, EAVE, rims=(0, 1, 2))
    m.beam((11.2, s, WING+.02), (11.2, n, WING+.02), .13, TILE, 4)

    south, east, north, west = m.walls([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    # Cross dormer near the south end, white roofed on both sides of the ridge.
    m.prism(rectangle(11.15, -10.5, 11.7, 3.6), 9.0, 12.2, PALE, cap=False)
    flat(m, 5.3, 17.0, -12.3, -8.7, 12.42, .25)
    ribbon(m, m.wall((17, -12.3), (17, -8.7)), 1.8, 10.35, 2.7, 1.1, 3, 121)
    ribbon(m, m.wall((5.3, -8.7), (5.3, -12.3)), 1.8, 10.35, 2.7, 1.1, 3, 126)
    m.box(12.65, .4, 11.8, 1.35, 1.55, 3.0, CREAM)
    m.box(12.65, .4, 14.8, 1.6, 1.8, .17, TRIM)

    left, right = spread(20.2, 8, .9), [21.6+i*2.35 for i in range(6)]
    for f, z in enumerate((2.0, 4.65, 7.2)):
        bays(m, east, left+right, z, 1.25, 1.65, 140+f*19)
    bays(m, east, right, 9.65, 1.25, 1.2, 201, False)
    for f, z in enumerate((3.0, 6.3)):
        bays(m, south, spread(south.length, 5), z+1.55*(f == 0), 1.2, 1.6, 211+f*7)
        bays(m, north, spread(north.length, 5), z, 1.2, 1.75, 227+f*7)
        bays(m, west, [21.9, 24.3, 26.7, 29.1, 31.5, 33.9], z, 1.2, 1.75, 241+f*9)
    bays(m, south, [6.55], 9.55, 1.1, 1.3, 261)
    bays(m, north, [7.05], 9.55, 1.1, 1.3, 264)


def tower(m):
    """The 1985 lift tower on the parking side, capped by a small tile hip."""
    x0, x1, y0, y1 = -4.35, .9, 10.8, 14.9
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, FOOT, 13.55, ashlar("eadcc3"), cap=False)
    cx, cy, w, d = (x0+x1)/2, (y0+y1)/2, 6.4, 5.2
    m.box(cx, cy, 13.4, w, d, .18, EAVE)
    a, b, c, e = [(*p, 13.58) for p in rectangle(cx, cy, w, d)]
    p, q = (cx-.6, cy, 14.55), (cx+.6, cy, 14.55)
    m.quad(a, b, q, p, TILE)
    m.tri(b, c, q, TILE)
    m.quad(c, e, p, q, TILE)
    m.tri(e, a, p, TILE)
    north = m.wall((x1, y1), (x0, y1))
    north.panel(2.62, .75, 1.7, 2.15, metal("56493d"), .06)
    bays(m, north, [2.62], 5.0, 1.0, 1.7, 301)
    bays(m, north, [2.62], 8.4, 1.0, 1.7, 307)
    if m.detail:
        north.box(2.62, 3.05, 2.5, 1.1, .14, EAVE, .55)
        for x in (x0-.12, x1+.12):
            m.column(x, y1+.1, .6, .07, 12.7, "4e4841", 6)


def low_rooms(m):
    # Long window bands stand on a rough limestone base along the parking lot.
    for a, b, z, n, key in [(-14.1, -4.35, 2.95, 10, 320), (.9, 4.65, 4.1, 3, 333)]:
        m.prism(rectangle((a+b)/2, 14.6, b-a, 4.0), FOOT, z-.2, CREAM, cap=False)
        flat(m, a, b, 12.6, 16.6, z)
        wall = m.wall((b, 16.6), (a, 16.6))
        wall.box(wall.length/2, FOOT, wall.length, .3, 3.7, BASE, .06)
        ribbon(m, wall, wall.length/2, 1.55, wall.length-.7, .95, n, key)
    side = m.wall((-14.1, 16.6), (-14.1, 12.6))
    side.box(2, FOOT, 4, .3, 3.7, BASE, .06)
    ribbon(m, side, 2, 1.55, 3.0, .95, 3, 341)
    # Covered walk at the head of the south court.
    m.box(-2.55, -6.2, 2.68, 14.2, 3.5, .24, EAVE, top=MEMBRANE)
    for i in range(6):
        m.box(-9.1+i*2.65, -7.65, -.5, .28, .28, 3.18, TRIM)
    court = m.wall((-9.6, -4.55), (4.65, -4.55))
    for i in range(5):
        court.panel(1.7+i*2.65, .15, 1.5, 2.05, ROOM if i in (1, 4) else DARK, .06)


def chapel(m):
    # Low tiled wing beside Guadalupe with tall, narrow windows.
    x0, x1, y0, y1, r = -20.15, -10.15, -17.95, -4.55, -15.7
    roof = lambda x: 7.2-.33*abs(x-r)
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, FOOT, 5.1, CREAM, cap=False)
    m.quad((x0, y0, 5.09), (x1, y0, 5.09), (x1, y0, roof(x1)-.2), (r, y0, 7), CREAM)
    m.tri((x0, y0, 5.09), (r, y0, 7), (x0, y0, roof(x0)-.2), CREAM)
    m.quad((x0, y1, 5.09), (x0, y0, 5.09), (x0, y0, roof(x0)-.2), (x0, y1, roof(x0)-.2), CREAM)
    w, e, s, n = -20.8, -9.6, -18.6, -4.6
    plate(m, (w, s, roof(w)), (r, s, 7.2), (r, n, 7.2), (w, n, roof(w)), TILE, EAVE, rims=(0, 3))
    plate(m, (r, s, 7.2), (e, s, roof(e)), (e, n, roof(e)), (r, n, 7.2), TILE, EAVE, rims=(0, 1))
    m.beam((r, s, 7.22), (r, n, 7.22), .12, TILE, 4)
    south, east, _, west = m.walls(ring)
    for wall in (west, south, east):
        wall.box(wall.length/2, FOOT, wall.length+.24, .24, 3.25, BASE, .06, top=TRIM)
    for i in range(5):
        s = 1.5+i*2.6
        west.panel(s, 1.35, .98, 3.25, TRIM, .05)
        west.panel(s, 1.48, .72, 2.98, ROOM if i in (1, 3) else DARK, .09)
        if m.detail:
            west.box(s, 1.24, 1.15, .24, .14, TRIM, .08)
            for z in (2.35, 3.3):
                west.panel(s, z, .72, .055, FRAME, .11)
            if i:
                west.box(s-1.3, .85, .34, .2, 4.35, TRIM, .06)
    for i in range(4):
        bays(m, east, [2.0+i*2.75], 1.7, .95, 2.4, 360+i)
    south.panel(5, 1.5, 2.1, 3.3, TRIM, .05)
    south.panel(5, 1.65, 1.8, 3.0, ROOM, .09)
    if m.detail:
        for u in (4.4, 5, 5.6):
            south.panel(u, 1.65, .07, 3.0, FRAME, .12)
        for z in (2.6, 3.6):
            south.panel(5, z, 1.8, .07, FRAME, .12)

    # A flat-roofed entry joins the chapel to the main hall.
    m.prism(rectangle(-19.0, .85, 1.95, 10.8), FOOT, 6.1, CREAM, cap=False)
    m.box(-19.05, .85, 6.05, 2.15, 11.0, .22, TRIM, top=MEMBRANE)
    face = m.wall((-19.975, 6.25), (-19.975, -4.55))
    face.box(5.4, FOOT, 10.8, .24, 3.25, BASE, .06, top=TRIM)
    bays(m, face, [6.6, 9.0], 1.6, .85, 2.7, 371)
    face.panel(3.0, -1.0, 1.9, 3.3, TRIM, .2)
    face.panel(3.0, -1.0, 1.55, 3.05, metal("634937"), .23)
    for i in range(3):
        face.box(3.0, -1.7, 2.8+.3*i, 1.0+.36*i, .72-.2*i, TRIM, .5+.18*i)

    # Slate spire on a square louvred belfry at the southwest corner.
    x, y = -16.25, -16.95
    m.box(x, y, 6.1, 2.15, 2.15, 2.9, ashlar("e9d8c0"))
    m.box(x, y, 9.0, 2.4, 2.4, .18, TRIM)
    m.box(x, y, 9.18, 1.85, 1.85, 1.25, SLATE)
    if m.detail:
        for wall in m.walls(rectangle(x, y, 1.85, 1.85)):
            for j in range(4):
                wall.panel(.925, 9.3+j*.27, 1.35, .15, "2f393d", .04)
    m.box(x, y, 10.43, 2.15, 2.15, .15, SLATE)
    m.column(x, y, 10.58, 1.03, 1.2, SLATE, 8, .73, cap=False, phase=pi/8)
    m.column(x, y, 11.78, .73, 6.0, SLATE, 8, .06, phase=pi/8)
    m.column(x, y, 17.7, .045, .8, metal("a9a48f"), 6)


def build(m):
    main_block(m)
    east_wing(m)
    tower(m)
    low_rooms(m)
    chapel(m)
    m.light(-20.6, 3.2, 2.7, 3.2, "ffc98c", True)
    m.light(-1.7, 15.7, 2.8, 3.4, "ffc98c", True)
    if m.detail:
        # Leaders at the hall corners.
        for x, y, z, h in [(-18.2, 12.55, -1.2, 10.2), (18.4, -19.8, 1, 8.2), (4.5, -19.8, 0, 9.2)]:
            m.column(x, y, z, .07, h, "4e4841", 6)
