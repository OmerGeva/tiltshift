"""The Palace Theatre on Broadway: terracotta arcade, auditorium and stagehouse.

Local frame: Broadway lies on -Y, -X is toward 6th Street, +X toward 7th.
"""
from math import cos, pi, sin
from art import (Paint, alabaster, ashlar, brick, clay, glass, lit, metal,
                 rectangle, standing_seam, warm)

PLACE = dict(name="Palace Theatre", at=[-118.25240816, 34.04571229], angle=231.8,
             group="attraction", view=[-1, -12, 12, 19.0, 57, 153], detail=54,
             replace=[[(-18.8, -23.1), (18.7, -23.1), (18.7, -8.4), (-18.8, -8.4)],
                      [(-15.7, -8.4), (15.9, -8.4), (15.9, 12.7), (-15.7, 12.7)],
                      [(-18.2, 12.7), (15.9, 12.7), (15.9, 23.1), (-18.2, 23.1)]],
             lot=dict(ground=[-19.3, -24.0, 18.9, 23.15], surface="plaza"))

W, FRONT, BACK = 18.8, -23.1, -8.4
ROOF, CORNICE = 23.85, 25.4
BAYS = [-12.1, -6.05, 0, 6.05, 12.1]

BUFF = brick("c4ae92")
CREAM = ashlar("eee2c6")
TRIM = Paint("f3e8cf")
SHADE = Paint("cdbb99")
GREEN = clay("7f9f78")
ROSE = clay("bd7f77")
SIDE = Paint("c4a985")
REAR = Paint("b9a688")
MEMBRANE = Paint("d3d5d2")
PANE = glass("37424c")
SASH = Paint("503a33")
DARK = metal("33383d")
STEEL = metal("7d8385")
SHUTTER = standing_seam("8d8f90")
BLUE = metal("2d4e7d")
YELLOW = lit("e9b54a")
PINK = metal("c97f86")
WHITE = alabaster("f6f1df")


def occupied(bay, side, floor):
    """The same few lit rooms at both levels of detail."""
    return (bay*7 + side*3 + floor*5 + bay*floor) % 11 in (1, 6)


def arc(m, wall, s, z, r1, r2, tint, out, n, a0=0., a1=pi):
    """A flat half ring standing proud of the wall, with its inner reveal."""
    for i in range(n):
        a, b = (a0+(a1-a0)*(i+j)/n for j in (0, 1))
        p = lambda t, r, o: wall.pt(s+r*cos(t), z+r*sin(t), o)
        m.quad(p(a, r1, out), p(a, r2, out), p(b, r2, out), p(b, r1, out), tint)
        if m.detail:
            m.quad(p(a, r1, 0), p(a, r1, out), p(b, r1, out), p(b, r1, 0), SHADE)
            m.quad(p(a, r2, out), p(a, r2, 0), p(b, r2, 0), p(b, r2, out), tint)


def disc(m, wall, s, z, r, tint, out, n):
    p = [wall.pt(s+r*cos(2*pi*i/n), z+r*sin(2*pi*i/n), out) for i in range(n)]
    for i in range(1, n-1):
        m.tri(p[0], p[i], p[i+1], tint)


def pane(m, wall, s, z, w, h, tint, arched=False, out=.09):
    if arched:
        wall.arch(s, z, w, h, tint, out, 8 if m.detail else 4)
    else:
        wall.panel(s, z, w, h, tint, out)
    if m.detail:
        wall.panel(s, z, .07, h*.62, SASH, out+.03)
        wall.panel(s, z+h*.62, w, .08, SASH, out+.03)


def arcade_bay(m, wall, bay, x):
    s, spring = x+W, 20.1
    wall.arch(s, 11.2, 3.86, spring+1.93-11.2, CREAM, .045, 12 if m.detail else 6)
    arc(m, wall, s, spring, 1.9, 2.48, CREAM, .3, 14 if m.detail else 7)
    for t in (-2.19, 2.19):
        wall.box(s+t, 11.2, .58, .3, spring-11.2, CREAM, .15)
    for side, t in enumerate((-.88, .88)):
        for floor, (z, h) in enumerate(((11.45, 2.1), (14.95, 2.35), (18.35, 2.25))):
            tint = warm("d8b98a") if occupied(bay, side, floor) else PANE
            pane(m, wall, s+t, z, 1.42, h, tint, floor == 2)
            if m.detail and floor:
                # Iron balconette over a polychrome spandrel.
                wall.box(s+t, z, 1.48, .16, .62, DARK, .2)
                wall.panel(s+t, z-.78, 1.3, .3, ROSE, .075)
                for u in (-.55, .55):
                    wall.panel(s+t+u, z-.8, .22, .34, GREEN, .1)
    disc(m, wall, s, 21.28, .53, GREEN, .07, 12 if m.detail else 8)
    disc(m, wall, s, 21.28, .4, PANE, .1, 12 if m.detail else 8)
    if m.detail:
        for t in (-1.72, 0, 1.72):
            xx, yy = wall.xy(s+t, .16)
            m.column(xx, yy, 11.2, .12, 8.1, TRIM, 6, cap=False)
            wall.box(s+t, 19.3, .36, .34, .36, ROSE, .17)
        for t in (-1, 1):
            m.tri(wall.pt(s+t*.62, 20.92, .08), wall.pt(s+t*1.6, 20.92, .08),
                  wall.pt(s+t*.78, 21.6, .08), GREEN) if t > 0 else \
                m.tri(wall.pt(s+t*1.6, 20.92, .08), wall.pt(s+t*.62, 20.92, .08),
                      wall.pt(s+t*.78, 21.6, .08), GREEN)
        wall.box(s, 22.3, .5, .3, .5, GREEN, .3)


def spandrels(m, wall):
    if not m.detail:
        return
    for x in (-9.07, -3.02, 3.02, 9.07):
        s = x+W
        for k, tint, out in ((1, CREAM, .05), (.72, GREEN, .08), (.36, ROSE, .11)):
            m.tri(wall.pt(s, 21.75-1.35*k, out), wall.pt(s+1.02*k, 21.75+.65*k, out),
                  wall.pt(s-1.02*k, 21.75+.65*k, out), tint)


def end_bay(m, wall, x, index):
    s = x+W
    for floor, (z, h, arched) in enumerate(((11.45, 2.1, False), (14.95, 2.3, False), (18.35, 2.1, True))):
        tint = warm("d8b98a") if (index, floor) == (0, 1) else PANE
        if m.detail:
            wall.panel(s, z-.16, 1.3, h+.3-(.65 if arched else 0), CREAM, .05)
            if arched:
                arc(m, wall, s, z+h-.5, .5, .72, CREAM, .12, 8)
        pane(m, wall, s, z, 1.0, h, tint, arched)
    if m.detail:
        # Blank cartouche framing under the frieze.
        wall.panel(s, 21.7, 2.3, .85, CREAM, .1)
        wall.panel(s, 21.85, 1.5, .5, ROSE, .13)
        wall.box(s, 21.05, .8, .22, .65, GREEN, .11)


def second_floor(m, wall):
    wall.box(W, 6.3, 2*W, .55, .55, TRIM, .27)
    wall.panel(W, 6.85, 2*W, 2.95, CREAM, .05)
    wall.box(W, 9.75, 2*W, .75, .4, TRIM, .37)
    wall.panel(W, 10.15, 2*W, 1.05, CREAM, .05)
    for i, x in enumerate(BAYS):
        s = x+W
        for side, t in enumerate((-1.03, 1.03)):
            tint = warm("d8b98a") if occupied(i, side, 3) else PANE
            pane(m, wall, s+t, 7.25, 1.75, 2.05, tint)
        if not m.detail:
            continue
        wall.box(s, 9.32, 4.1, .16, .18, TRIM, .12)
        if i != 2:
            # Low balustrades below the arches. The central band stays blank.
            wall.panel(s, 10.3, 3.7, .7, SHADE, .07)
            for j in range(9):
                wall.box(s-1.6+j*.4, 10.3, .16, .14, .7, TRIM, .14)
            wall.box(s, 11.0, 3.9, .3, .16, TRIM, .17)
        else:
            wall.box(s, 10.2, 4.3, .16, .9, TRIM, .1)
            wall.panel(s, 10.38, 3.5, .52, ashlar("e6d6b4"), .2)
    for x in (-16.4, 16.4):
        pane(m, wall, x+W, 7.25, 1.1, 2.05, PANE)
    if m.detail:
        for x in (-9.07, -3.02, 3.02, 9.07):
            # Plain framed niches mark the four sculpted panels.
            wall.box(x+W, 7.1, 1.1, .14, 2.35, TRIM, .1)
            wall.panel(x+W, 7.35, .68, 1.75, ashlar("c3ad83"), .19)
            wall.box(x+W, 9.3, .8, .3, .4, GREEN, .22)
    for x in (-3.02, 3.02):
        # Bracketed globe lamps either side of the middle bay.
        wall.box(x+W, 10.2, .55, .65, 1.1, metal("55584c"), .4)
        xx, yy = wall.xy(x+W, .55)
        m.column(xx, yy, 11.3, .1, .5, metal("55584c"), 5)
        if m.detail:
            m.ellipsoid(xx, yy, 12.05, .3, .3, .32, lit("ffe2ae"), 8, 5)
        else:
            m.box(xx, yy, 11.8, .45, .45, .5, lit("ffe2ae"))


def cornice(m, wall):
    wall.panel(W, 22.8, 2*W, .75, ROSE, .1)
    if m.detail:
        wall.box(W, 22.66, 2*W, .2, .14, TRIM, .12)
        for i in range(44):
            s = 2*W*(i+.5)/44
            disc(m, wall, s, 23.17, .24, TRIM if i % 2 else GREEN, .14, 6)
        for i in range(62):
            wall.box(2*W*(i+.5)/62, 23.72, .3, .3, .24, TRIM, .3, top=False)
    m.box(0, FRONT+.1, 23.55, 2*W, .8, .42, TRIM, top=False)
    m.box(0, FRONT-.05, 23.97, 2*W, 1.7, .43, CREAM)
    m.box(0, FRONT-.06, 24.4, 2*W, 1.98, .35, TRIM)
    m.box(0, FRONT+.05, 24.75, 2*W, 1.7, CORNICE-24.75, GREEN, top=MEMBRANE)
    if m.detail:
        for i in range(38):
            s = 2*W*(i+.5)/38
            wall.box(s, 23.99, .34, .5, .4, GREEN if i % 2 else ROSE, .98, top=False)
            wall.box(s, 24.8, .5, .12, .5, TRIM if i % 2 else ROSE, .84)
        for x in (-13, -7.8, -2.6, 2.6, 7.8, 13):
            # Gooseneck sign lamps along the coping.
            m.beam((x, FRONT-.5, 25.4), (x, FRONT-1.9, 25.75), .035, DARK, 4)
            m.column(x, FRONT-1.95, 25.35, .22, .35, metal("6f7c6d"), 6, .07)


def storefronts(m, wall):
    wall.panel(W, 0, 2*W, 6.3, ashlar("d5c5a5"), .03)
    for i, (x0, x1) in enumerate(((-17.9, -11.4), (-11.0, -4.8), (4.8, 11.0), (11.4, 17.0))):
        s, w = (x0+x1)/2+W, x1-x0
        wall.panel(s, 3.5, w, 2.6, metal("3d4146" if i % 3 == 0 else "77777a"), .08)
        wall.box(s, 3.05, w, .3, .4, Paint("a8a399"), .2)
        if i == 1:
            wall.panel(s, .1, w, 2.95, SHUTTER, .08)
        else:
            wall.panel(s-w/4, .5, w/2-.3, 2.4, warm("d7b585") if i == 0 else PANE, .08)
            wall.panel(s+w/4, .1, w/2-.3, 2.8, SHUTTER if i == 3 else PANE, .08)
        if m.detail:
            wall.panel(s, .1, w, .36, DARK, .1)
            for t in (-1/4, 0, 1/4):
                wall.panel(s+t*w, 3.5, .06, 2.6, Paint("918d85"), .11)
    # Theatre entrance: a shadowed vestibule under a warm soffit.
    wall.panel(W, .05, 8.6, 4.0, DARK, .08)
    for t in (-4.5, 4.5):
        wall.box(W+t, 0, .7, .45, 6.3, CREAM, .22)
    for j, t in enumerate((-3.1, -1.55, 0, 1.55, 3.1)):
        wall.panel(W+t, .15, 1.2, 2.5, warm("d9ab6c") if j in (1, 3) else PANE, .12)
        if m.detail:
            wall.panel(W+t, .15, .06, 2.5, metal("a88b54"), .15)
    m.light(0, FRONT-1.4, 3.6, 7.5, "ffc27a")


def marquee(m):
    y0, y1 = FRONT-3.05, FRONT-.05
    depth, y = y1-y0, (y0+y1)/2
    m.box(0, y, 3.75, 8.4, depth, .38, PINK)
    m.box(0, y, 4.13, 8.1, depth-.15, 2.0, metal("8d8f90"))
    m.box(0, y, 6.13, 8.4, depth, .24, PINK, top=STEEL)
    front, sides = m.wall((-4.2, y0), (4.2, y0)), (m.wall((-4.2, y1), (-4.2, y0)), m.wall((4.2, y0), (4.2, y1)))
    front.panel(4.2, 4.25, 7.4, 1.75, WHITE, .04)
    for f in sides:
        f.panel(f.length/2, 4.25, f.length-.7, 1.75, WHITE, -.03)
    m.quad((-4, y1, 3.74), (4, y1, 3.74), (4, y0+.2, 3.74), (-4, y0+.2, 3.74), lit("e9b873"))
    # Blank crest where the lettering sits, between the rounded corner pylons.
    front.box(4.2, 6.37, 5.7, .22, .75, metal("35605f"), -.2)
    for x in (-4.1, 4.1):
        m.box(x, y0+.1, 3.7, .42, .42, 3.65, PINK)
        m.box(x, y0-.13, 3.9, .12, .06, 3.3, lit("8bb7f0"))
    if m.detail:
        for i in range(1, 7):
            front.panel(4.2, 4.25+i*.25, 7.4, .025, STEEL, .06)
        for z, tint in ((4.13, "f08a92"), (6.2, "f08a92")):
            front.box(4.2, z, 7.7, .05, .06, lit(tint), .05)
        for f in sides:
            f.box(f.length/2, 6.37, f.length-.8, .18, .6, metal("35605f"), -.2)
            for i in range(1, 7):
                f.panel(f.length/2, 4.25+i*.25, f.length-.7, .025, STEEL, -.01)
        for z in (6.55, 6.75, 6.95):
            front.box(4.2, z, 5.4, .04, .04, lit("7fd6a0"), -.06)
        for x in (-3, 3):
            m.beam((x, y0+.8, 6.37), (x, FRONT, 9.7), .04, DARK, 4)


def blade(m, x):
    """A blank vertical sign, edge-on to Broadway, with its flared crest."""
    y, z0, z1 = FRONT-1.28, 9.3, 23.3
    d = .68
    ring = [(y-d, z0+.75), (y-d*.45, z0), (y+d*.45, z0), (y+d, z0+.75),
            (y+d, z1), (y-d, z1)]
    def slab(points, half, tint, rim):
        lo = [(x-half, *p) for p in points]
        hi = [(x+half, *p) for p in points]
        for i in range(1, len(points)-1):
            m.tri(hi[0], hi[i], hi[i+1], tint)
            m.tri(lo[0], lo[i+1], lo[i], tint)
        for (a, b), (c, e) in zip(zip(lo, lo[1:]+lo[:1]), zip(hi, hi[1:]+hi[:1])):
            m.quad(a, b, e, c, rim)
    slab(ring, .17, BLUE, BLUE)
    slab([(y-d-.45, 24.9), (y-d, 23.3), (y+d, 23.3), (y+d, 24.3)], .2, metal("d9b45d"), metal("d9b45d"))
    for side in (-.2, .2):
        # A slim lit outline around each blank face.
        pts = [(x+side, *p) for p in ring]
        for a, b in zip(pts, pts[1:]+pts[:1]):
            m.beam(a, b, .05, YELLOW, 4 if m.detail else 3)
    for z in (11.2, 15, 19, 22.6):
        m.box(x, (y+d+FRONT)/2, z, .1, abs(FRONT-y-d)+.1, .12, DARK)


def office(m):
    # The upper footprint has two glazed cuts, one north and one at the rear.
    low = [(-W, FRONT), (W, FRONT), (W, BACK), (-W, BACK)]
    high = [(-W, FRONT), (W, FRONT), (W, BACK), (-9.3, BACK), (-9.3, -10.4), (-14.6, -10.4),
            (-14.6, BACK), (-W, BACK), (-W, -11.4), (-17.5, -11.4), (-17.5, -15.5), (-W, -15.5)]
    for ring, z0, z1 in ((low, 0, 16), (high, 16, ROOF)):
        for i, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
            m.quad((*a, z0), (*b, z0), (*b, z1), (*a, z1), BUFF if i == 0 else SIDE)
    m.cap(low, 16, MEMBRANE) if m.detail else None
    m.cap(high, ROOF, MEMBRANE)
    ribs = standing_seam("4d4a45")
    m.quad((-W, -11.4, 16.6), (-W, -15.5, 16.6), (-17.55, -15.5, 23.7), (-17.55, -11.4, 23.7), ribs)
    m.quad((-9.3, BACK, 19), (-14.6, BACK, 19), (-14.6, -10.35, 23.7), (-9.3, -10.35, 23.7), ribs)
    # Coping on the exposed parapets.
    for x, y, w, d in ((-W+.15, -19.3, .3, 7.4), (W-.15, -20.2, .3, 5.4), (-W+.15, -9.9, .3, 3),
                       (4.7, BACK-.15, 28, .3), (-16.7, BACK-.15, 4.1, .3)):
        m.box(x, y, ROOF-.02, w, d, .4, SIDE, top=SHADE)
    wall = m.wall((-W, FRONT), (W, FRONT))
    storefronts(m, wall)
    second_floor(m, wall)
    for i, x in enumerate(BAYS):
        arcade_bay(m, wall, i, x)
    for i, x in enumerate((-16.4, 16.4)):
        end_bay(m, wall, x, i)
    spandrels(m, wall)
    cornice(m, wall)
    for x in (-W+.65, W-.35):
        blade(m, x)
    for x in (-16.8, 16.8):
        # Flagpoles stand on ornate metal bases just behind the cornice.
        m.box(x, -21.6, ROOF, .8, .8, 1.9, DARK)
        m.column(x, -21.6, 25.75, .3, 1.0, DARK, 6, .1)
        m.column(x, -21.6, 26.75, .085, 6.5, STEEL, 5, .045)
        if m.detail:
            m.ellipsoid(x, -21.6, 33.3, .12, .12, .12, metal("c9ab62"), 6, 4)


def office_roof(m):
    m.box(-1.8, -11.6, ROOF, 8.8, 5.2, 2.95, SIDE, top=MEMBRANE)
    m.column(-.6, -11.5, 26.8, .55, 1.45, STEEL, 8)
    m.box(6.45, -11.7, ROOF+.5, 5.2, 2.5, 2.05, STEEL)
    m.box(17.5, -15.1, ROOF, 2.5, 6.2, 2.2, SIDE, top=MEMBRANE)
    m.box(17.5, -10.0, ROOF, 2.5, 2.8, 2.2, SIDE, top=MEMBRANE)
    for x in (-12.7, -9.4):
        # Pyramidal rooflights over the office floors.
        ring = rectangle(x, -13.2, 2.7, 2.5)
        m.prism(ring, ROOF, ROOF+.35, SHADE, cap=False)
        m.sides(ring, ROOF+.35, rectangle(x, -13.2, .1, .1), ROOF+1.1, glass("59666c"))
        if m.detail:
            for p in ring:
                m.beam((*p, ROOF+.36), (x, -13.2, ROOF+1.12), .05, STEEL, 4)
    ring = rectangle(12.3, -11.6, 2, 2)
    m.sides(ring, ROOF, rectangle(12.3, -11.6, .1, .1), ROOF+.9, glass("59666c"))
    if m.detail:
        for i in range(5):
            m.box(4.6+i*.93, -11.7, ROOF+2.55, .65, 1.7, .12, DARK)
        for x in (4.2, 8.7):
            m.box(x, -11.7, ROOF, .2, 2.4, .5, DARK)
        m.rail([(3.8, -10.7, 24.5), (3.4, -9.4, 24.5), (3.4, -7.6, 23.0)], .3, STEEL, 6)
        for x in (-14, -10, -5, 1, 6, 11):
            m.column(x, -18.4, ROOF, .13, .7, STEEL, 5)
        m.box(-1.8, -14.22, ROOF+.1, 1, .06, 2.1, DARK)


def auditorium(m):
    xs, ys = (-15.7, -7.25, 7.25, 15.9), (BACK, 2.15, 12.7)
    top = lambda i, j: 23.4-(2.75 if i in (0, 3) else 0)-(2.45 if j != 1 else 0)
    p = lambda i, j: (xs[i], ys[j], top(i, j))
    for i in range(3):
        for j in range(2):
            m.quad(p(i, j), p(i+1, j), p(i+1, j+1), p(i, j+1), MEMBRANE)
    g = lambda i, j: (xs[i], ys[j], 0)
    for j in range(2):
        m.quad(g(3, j), g(3, j+1), p(3, j+1), p(3, j), SIDE)
        m.quad(g(0, j+1), g(0, j), p(0, j), p(0, j+1), SIDE)
    for i in range(3):
        m.quad(g(i+1, 2), g(i, 2), p(i, 2), p(i+1, 2), SIDE)
    for y in (5.2, .3):
        m.column(.45, y, 22.4, .55, 2.0, DARK, 8)
    # The tall flue by the south rear corner is the highest point of the building.
    m.column(15.45, 13.05, 12, .3, 26.0, metal("665a50"), 8, .27)
    if m.detail:
        for a, b in (((-15.7, BACK), 0), ((15.9, BACK), 3)):
            m.beam(p(b, 0), p(b, 1), .13, SHADE, 4)
            m.beam(p(b, 1), p(b, 2), .13, SHADE, 4)
        north = m.wall((-15.7, 12.7), (-15.7, BACK))
        for s, z in ((3.2, 4.2), (6.3, 8.4), (9.4, 12.6)):
            # Escape stairs drop through the side passage.
            north.panel(s, z+.1, 1.1, 2.1, DARK, .05)
            north.box(s, z-.1, 2.6, 1.2, .12, DARK, .62)
            for h in (.55, 1.05):
                m.beam(north.pt(s-1.3, z+h, 1.2), north.pt(s+1.3, z+h, 1.2), .03, DARK, 4)
            m.beam(north.pt(s+1.2, z, .9), north.pt(s+4.6, z-4.1, .9), .11, DARK, 4)
        north.panel(14, 10, 1.4, .9, DARK, .05)


def stagehouse(m):
    m.box(-14.75, 17.9, 0, 6.9, 10.4, 12.4, SIDE, top=MEMBRANE)
    m.box(13.6, 17.9, 0, 4.6, 10.4, 12.5, SIDE, top=MEMBRANE)
    ring = rectangle(0, 17.65, 22.6, 10.9)
    m.prism(ring, 0, 24.15, REAR, cap=MEMBRANE)
    for x, y, w, d in ((0, 22.95, 22.6, .3), (0, 12.35, 22.6, .3), (-11.15, 17.65, .3, 10.3), (11.15, 17.65, .3, 10.3)):
        m.box(x, y, 24.13, w, d, .35, REAR, top=SHADE)
    for x in (-3.6, 3.3):
        m.column(x, 17.7, 24.15, .6, 2.7, DARK, 8, .7)
    rear = m.wall((11.3, 23.1), (-11.3, 23.1))
    # The faded wall sign remains only as a pale, blank panel.
    rear.panel(11.3, 7.5, 13.5, 14.5, Paint("cabda2"), .05)
    rear.panel(19.4, .1, 2.6, 3.4, metal("7c776d"), .06)
    m.light(-8.1, 23.6, 3.8, 3, "ffcf97")
    if m.detail:
        rear.panel(19.4, .1, .06, 3.4, DARK, .09)
        rear.box(19.4, 3.5, 3, .3, .18, SHADE, .1)
        for s in (5, 11.3, 17.6):
            m.beam(rear.pt(s, 24.5, 0), rear.pt(s, 24.9, 1.3), .035, DARK, 4)
            m.column(*rear.xy(s, 1.35), 24.5, .22, .35, metal("6f7c6d"), 6, .07)
        side = m.wall((-11.3, 23.1), (-11.3, 12.2))
        for t in (-.25, .25):
            m.beam(side.pt(8.6+t, 12.5, .2), side.pt(8.6+t, 25, .2), .035, DARK, 4)
        for i in range(24):
            m.beam(side.pt(8.35, 12.8+i*.5, .2), side.pt(8.85, 12.8+i*.5, .2), .025, DARK, 3)


def build(m):
    office(m)
    office_roof(m)
    auditorium(m)
    stagehouse(m)
    marquee(m)
