"""Rutledge College · University of South Carolina, Columbia.

Local x follows the long axis (east positive), y points to the Horseshoe lawn.
The plan, ridges, eaves, parapets and cupola heights are fitted to USGS lidar.
"""
from math import pi
from art import circle, glass, metal, standing_seam, warm
from details import shrub

PLACE = dict(name="Rutledge College", at=[-81.02768689, 33.99798339], angle=20.27,
             group="attraction", view=[0, 0, 7, 19.35, 60, 186], detail=60,
             anchor=[0, -.6, 21.4], replace=[])

STUCCO = "e1c09b"
BAND = "d0a67e"
TRIM = "f3eee2"
ROOF = standing_seam("66727b")
EDGE = "ddd5c6"
PANE = glass("4b5a62")
BLIND = glass("8d9693")
LAMP = warm("d8c398")
IRON = metal("353a3a")
BASE = -1.9          # The lawn drops 1.2 m toward the west end.
FLAT = 5.55          # Half depth of the wing walls


def slope(m, along_x, c, half, ridge, eave, a, b, paint, thick=.24):
    """Two roof slabs, one shared ridge. The run a-b follows x or y."""
    def p(s, across, z):
        return (s, c+across, z) if along_x else (c-across, s, z)
    for k in (-1, 1):
        def q(*pts):
            pts = [p(*v) for v in pts]
            m.quad(*(pts if k < 0 else pts[::-1]), paint)
        q((a, k*half, eave), (b, k*half, eave), (b, 0, ridge), (a, 0, ridge))
    for k in (-1, 1):
        def e(*pts):
            pts = [p(*v) for v in pts]
            m.quad(*(pts if k < 0 else pts[::-1]), EDGE)
        lo = eave-thick
        e((a, k*half, lo), (b, k*half, lo), (b, k*half, eave), (a, k*half, eave))
        e((b, k*half, lo), (a, k*half, lo), (a, 0, ridge-thick), (b, 0, ridge-thick))
        e((b, k*half, lo), (b, 0, ridge-thick), (b, 0, ridge), (b, k*half, eave))
        e((a, 0, ridge-thick), (a, k*half, lo), (a, k*half, eave), (a, 0, ridge))


def opening(f, s, z, w, h, key, hood=0, lights=1):
    """White timber sash, stucco lintel and sill. A few rooms are occupied."""
    pane = LAMP if key % 9 == 4 else BLIND if key % 5 in (1, 3) else PANE
    if not f.model.detail:
        f.panel(s, z-.08, w+.2, h+.16, TRIM, .05)
        f.panel(s, z, w, h, pane, .13)
        return
    f.panel(s, z-.09, w+.24, h+.18, TRIM, .05)
    f.panel(s, z, w, h, pane, .09)
    f.box(s, z-.29, w+.62, .3, .18, BAND, .1)
    f.box(s, z+h+.13, w+.56, .26, .19, BAND, .08)
    if hood:
        a, b, c = f.pt(s-w/2-.36, z+h+.32, .22), f.pt(s+w/2+.36, z+h+.32, .22), f.pt(s, z+h+.54, .22)
        a2, b2, c2 = f.pt(s-w/2-.36, z+h+.32), f.pt(s+w/2+.36, z+h+.32), f.pt(s, z+h+.54)
        f.model.tri(a, b, c, BAND)
        f.model.quad(b, b2, c2, c, BAND)
        f.model.quad(c, c2, a2, a, BAND)
    for j in range(1, lights):
        f.panel(s-w/2+j*w/lights, z, .15, h, TRIM, .125)
    f.panel(s, z+h/2-.045, w, .09, TRIM, .13)
    for j in range(lights):
        x = s-w/2+(j+.5)*w/lights
        for d in (-1, 1):
            f.panel(x+d*w/lights/6, z, .045, h, TRIM, .115)
    for r in (.25, .75):
        f.panel(s, z+h*r-.02, w, .045, TRIM, .12)


def entry(m, f, s, floor):
    """Residents' doors in the third and eighth bay of each wing."""
    f.panel(s, floor, 1.36, 2.98, TRIM, .05)
    f.panel(s, floor+.02, 1.04, 2.18, "4c4640", .09)
    f.panel(s, floor+2.32, 1.04, .5, LAMP, .09)
    f.box(s, floor+3.05, 1.8, .28, .2, BAND, .09)
    f.box(s, BASE, 1.9, 1.3, floor-BASE, "a59b8d", .65)
    for j in range(3):
        f.box(s, BASE, 1.9, .34, floor-.2*(j+1)-BASE, "a59b8d", 1.47+.34*j)
    if m.detail:
        for d in (-1, 1):
            m.rail([f.pt(s+d*.88, floor+.92, .15), f.pt(s+d*.88, floor+.92, 1.3),
                    f.pt(s+d*.88, floor+.25, 2.35)], .035, IRON, 4)
            for out, z in ((1.3, floor), (2.3, floor-.65)):
                m.wire(f.pt(s+d*.88, z, out), f.pt(s+d*.88, z+.92, out), .03, IRON)
            f.box(s+d*1.16, floor+1.86, .24, .26, .42, IRON, .2)
            f.panel(s+d*1.16, floor+1.93, .15, .27, LAMP, .345)
    m.light(*f.pt(s, floor+2.1, 1.0), 4.2, "ffc98a")


def wing(m, side):
    lo, hi = sorted((side*8.15, side*33.65))
    x, length = (lo+hi)/2, hi-lo
    m.box(x, 0, BASE, length, FLAT*2, 11.72-BASE, STUCCO, top=False)
    # Raised party wall between the two entries, then the stepped end parapet.
    slope(m, True, 0, 5.92, 13.47, 11.83, *sorted((side*8.15, side*33.04)), ROOF)
    slope(m, True, 0, 5.96, 13.8, 12.16, side*20.25-.2, side*20.25+.2, EDGE, .4)
    for y, w, top in ((0, 4.8, 14.12), (-4.15, 3.5, 13.06), (4.15, 3.5, 13.06)):
        m.box(side*33.34, y, 11.4, .64, w, top-11.4-.14, STUCCO, top=False)
        m.box(side*33.34, y, top-.14, .8, w+.1, .14, EDGE)
    for u in (18.9, 21.6):
        m.box(side*u, -2.6, 12.4, .5, .5, 1.0, STUCCO, top="6d645c")
    north = m.wall((hi, FLAT), (lo, FLAT))
    south = m.wall((lo, -FLAT), (hi, -FLAT))
    seed = 11 if side > 0 else 47
    for block in range(2):
        for j in range(5):
            u = side*((8.3, 20.5)[block]+(j+.5)*(12.0, 12.6)[block]/5)
            for level, (z, h) in enumerate(((1.45, 2.1), (4.98, 2.08), (8.45, 1.88))):
                key = seed+block*23+j*7+level*13
                if level or j != 2:
                    opening(north, hi-u, z, 1.08, h, key)
                if (abs(u) < 11 and level) or abs(u) > 29.6:
                    opening(south, u-lo, z, 1.08, h, key+5)
            if j == 2:
                entry(m, north, hi-u, .88)
    north.box(length/2, 11.3, length, .2, .34, EDGE, .06)
    south.box(length/2, 11.3, length, .2, .34, EDGE, .06)
    # Continuous foundation and dark leaders are visible beneath the canopy.
    north.box(length/2, BASE, length, .16, .72-BASE, BAND, .05)
    for f in (north,):
        f.box(hi-side*20.42, .1, .13, .14, 11.3, "57483e", .1)
    # Rear service galleries are lower than the principal eaves.
    gx = side*20.4
    m.box(gx, -7.15, BASE, 16.0, 3.2, 10.72-BASE, STUCCO, top=False)
    m.box(gx, -7.2, 10.72, 16.3, 3.3, .23, EDGE, top="b7b1a5")
    rear = m.wall((gx-8, -8.75), (gx+8, -8.75))
    for j in range(6):
        for level, z in enumerate((1.4, 4.9, 8.0)):
            if level == 0 and j in (1, 4):
                rear.panel(1.33+j*2.667, .3, 1.25, 2.5, TRIM, .05)
                rear.panel(1.33+j*2.667, .3, 1.0, 2.35, "4c4640", .09)
            else:
                opening(rear, 1.33+j*2.667, z, 1.1, 1.75, seed+j*11+level*5)
    depth = 7.0 if side > 0 else 3.2
    m.box(side*10.2, -FLAT-depth/2, BASE, 4.1, depth, 4.05-BASE, STUCCO, top=False)
    m.box(side*10.2, -FLAT-depth/2, 4.05, 4.3, depth+.12, .2, EDGE, top="b7b1a5")
    if m.detail:
        with m.drape():
            for j in range(9):
                u = 9.7+j*2.52
                if min(abs(u-14.3), abs(u-26.8)) > 1.7:
                    shrub(m, side*u, FLAT+1.25+.22*(j % 2), 0, .54+.09*(j % 3),
                          ("5d8a4c", "6d9652", "507d48")[j % 3], 7)


def lantern(m):
    """Glazed octagon on a square roof deck."""
    y = -.62
    m.box(0, y, 15.6, 4.0, 4.0, 1.76, "e6d8bd", top=False)
    m.box(0, y, 17.36, 4.25, 4.25, .16, TRIM)
    ring = circle(0, y, 1.68, 8, pi/8)
    m.prism(ring, 17.52, 20.66, "ece1ca", cap=False)
    for k, f in enumerate(m.walls(ring)):
        s = f.length/2
        f.panel(s, 18.34, .84, 1.86, LAMP if k in (1, 5) else PANE, .05)
        if m.detail:
            f.panel(s, 18.34, .06, 1.86, TRIM, .08)
            for z in (18.92, 19.54):
                f.panel(s, z, .84, .06, TRIM, .085)
            f.box(s, 18.2, 1.02, .16, .12, TRIM, .05)
    m.column(0, y, 20.66, 1.8, .2, TRIM, 8, 2.05, phase=pi/8, cap=False)
    m.column(0, y, 20.86, 2.05, .22, TRIM, 8, phase=pi/8)
    m.column(0, y, 21.08, 1.92, .26, metal("a9b3ae"), 8, .3, phase=pi/8)


def centre(m):
    y0, y1 = -10.0, 9.2
    m.box(0, (y0+y1)/2, BASE, 16.3, y1-y0, 14.4-BASE, STUCCO, top=False)
    slope(m, False, 0, 8.45, 17.16, 14.56, y0-.4, y1+.5, ROOF, .3)
    north = m.wall((8.15, y1), (-8.15, y1))
    south = m.wall((-8.15, y0), (8.15, y0))
    for f in (north, south):
        m.tri(f.pt(0, 14.38, .02), f.pt(16.3, 14.38, .02), f.pt(8.15, 16.88, .02), "ead8b9")
        f.box(8.15, 14.02, 16.7, .5, .36, EDGE, .2)
    if m.detail:
        north.box(8.15, 13.82, 16.4, .28, .2, BAND, .1)
    north.box(8.15, BASE, 16.44, .2, .86-BASE, BAND, .06)
    for j in range(5):
        s = 8.15+(j-2)*3.22
        if j == 2:
            opening(north, s, 11.0, 2.55, 2.4, 10, lights=3)
            north.box(s, 7.32, 2.75, .12, 1.6, BAND, .05)       # blank name panel
            north.panel(s, 7.48, 2.4, 1.28, "e0bd98", .12)
        else:
            opening(north, s, 1.75, 1.4, 2.95, 3+j*7, 1)
            opening(north, s, 6.55, 1.4, 2.8, 5+j*4, 1)
            opening(north, s, 11.0, 1.36, 2.4, 8+j*8)
        opening(south, s, 10.1, 1.36, 2.6, 6+j*5)
    # Front door under a white pedimented porch.
    d = 8.15
    for j in range(4):
        north.box(d, BASE, 5.6, 2.1+.36*j, .8-.17*j-BASE, "a89d8d", 1.05+.18*j)
    north.panel(d, .8, 2.62, 3.7, TRIM, .05)
    for k in (-1, 1):
        north.panel(d+k*.53, .84, .98, 3.0, "e2ddd0", .1)
        if m.detail:
            for z, h in ((1.05, 1.0), (2.25, 1.4)):
                north.panel(d+k*.53, z, .66, h, "cbc7bb", .13)
            north.box(d+k*1.45, .8, .3, .16, 3.75, TRIM, .08)
        north.box(d+k*1.45, .8, .3, .3, 3.75, TRIM, 1.42)
        north.box(d+k*1.45, .8, .42, .42, .22, TRIM, 1.42)
        north.box(d+k*1.45, 4.35, .42, .42, .2, TRIM, 1.42)
    north.panel(d, 3.92, 2.0, .42, LAMP, .1)
    north.box(d, 4.55, 3.4, 1.72, .5, TRIM, .86)
    slope(m, False, 0, 1.92, 6.0, 5.2, y1, y1+1.86, "6d706c", .16)
    m.tri(north.pt(d-1.65, 5.05, 1.7), north.pt(d+1.65, 5.05, 1.7), north.pt(d, 5.78, 1.7), "f8f3e6")
    m.light(*north.pt(d, 3.9, 1.2), 6.5, "ffcc91")
    for side in (-1, 1):
        for y, w in ((2.85, 3.1), (-4.7, 1.5)):
            m.box(side*7.45, y, 14.2, .95, w, 2.98, STUCCO, top=False)
            m.box(side*7.45, y, 17.18, 1.12, w+.18, .24, EDGE, top="6d645c")
    lantern(m)
    # Two low rear additions, with their shallow central ridge and parapet.
    m.box(0, -11.4, BASE, 15.2, 2.9, 8.28-BASE, STUCCO, top=False)
    slope(m, False, 0, 7.45, 8.8, 8.3, -12.65, y0, "aaa79e", .04)
    for x, y, w, dep in ((0, -12.75, 15.4, .3), (-7.55, -11.35, .3, 2.6), (7.55, -11.35, .3, 2.6)):
        m.box(x, y, 8.1, w, dep, .82, STUCCO, top=EDGE)
    m.box(-2.35, -14.45, BASE, 11.7, 3.3, 3.62-BASE, STUCCO, top=False)
    m.box(-2.35, -14.45, 3.62, 11.9, 3.45, .2, EDGE, top="b7b1a5")
    back = m.wall((-7.6, -12.9), (7.6, -12.9))
    low = m.wall((-8.2, -16.1), (3.5, -16.1))
    for j in range(5):
        opening(back, 1.6+j*3, 4.9, 1.2, 2.2, 9+j*5)
        opening(low, 1.3+j*2.28, 1.2, 1.2, 1.6, 2+j*7)


def build(m):
    for side in (-1, 1):
        wing(m, side)
    centre(m)
