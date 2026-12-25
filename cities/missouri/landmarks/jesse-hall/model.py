"""Jesse Hall · University of Missouri, Columbia.

Local frame: origin on the dome axis, +X along the long front, +Y toward the
Francis Quadrangle. Block edges, eaves, ridges and the dome profile are lidar
measurements. Openings and mouldings are estimates in the map's style.
"""
from math import cos, pi, sin, tau
from art import (ashlar, brick, brass, circle, floodlit, glass, rectangle,
                 shingle, window)
from details import doric, hip, pediment, roundel

PLACE = dict(name="Jesse Hall", at=[-92.328825, 38.945256], angle=-1.2,
             group="building", view=[8, 0, 17, 18.0, 60, 204], detail=60,
             replace=[], anchor=[0, 0, 55])

BRICK = brick("9d4636")
LIME = ashlar("ddd5c3")
TRIM = "ece5d6"
WHITE = floodlit("e9e4d8")
RIB = floodlit("d5d0c4")
SLATE = shingle("5a6068")
FLAT = "8b8c8c"
DARK = glass("3c4a58")
LOW = -2.6      # the site falls about two metres from east to west
BELT = 7.9      # top of the limestone storey and of all the porches
EAVE = 17.6
POLE = 9.4      # flagpoles, upper lidar returns above the attic roof
TWELVE = pi/12  # puts a flat dome face on the main axis


def pane(*key):
    """The same few occupied rooms at both detail levels."""
    n = 0.
    for i, k in enumerate(key):
        n += (k+1.7)*(12.9898, 78.233, 37.719, 9.137)[i]
    return window("56616b") if (sin(n)*43758.5453) % 1 < .18 else DARK


def opening(w, s, z, width, h, key, arched=False, hood=False):
    fill = pane(*key)
    if not w.model.detail:
        w.panel(s, z, width, h, fill, .09)
        return
    if arched:
        w.arch(s, z-.12, width+.72, h+.48, TRIM, .07, 6)
        w.arch(s, z, width, h, fill, .12, 6)
    else:
        w.panel(s, z-.12, width+.44, h+.36, TRIM, .07)
        w.panel(s, z, width, h, fill, .12)
        if hood:
            w.box(s, z+h+.2, width+.85, .34, .26, TRIM, .12)
    w.panel(s, z+(h-width/2 if arched else h*.5), width, .1, TRIM, .15)
    w.panel(s, z, .1, h-(width*.5 if arched else 0), TRIM, .15)


def storeys(w, bays, side, width=1.55, hooded=False, pair=0, skip=()):
    """Basement light, tall limestone storey, then two brick storeys."""
    c = w.length/2
    for i, t in enumerate(bays):
        for d in ((-pair, pair) if pair else (0,)):
            s = c+t+d
            k = (side, i, d)
            if i not in skip:
                if w.model.detail:
                    w.panel(s, .35, width*.85, 1.0, DARK, .09)
                opening(w, s, 2.9, width, 3.3, (*k, 1))
            opening(w, s, 8.75, width, 2.95, (*k, 2), True)
            opening(w, s, 13.0, width, 2.45 if hooded else 2.7, (*k, 3),
                    not hooded, hooded)


def piers(w, at, low=BELT, high=15.95):
    """Shallow brick pilasters with limestone capitals."""
    if w.model.detail:
        for t in at:
            s = w.length/2+t
            w.box(s, low, .95, .3, high-low-.5, BRICK, .1)
            w.box(s, high-.5, 1.12, .42, .5, TRIM, .12)


def block(m, x0, x1, y0, y1, inset=.55, eave=EAVE):
    """Limestone base, brick upper wall and a bracketed cornice. Outer
    dimensions are the surveyed eave line."""
    x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    a, b = w-2*inset, d-2*inset
    m.box(x, y, LOW, a+.24, b+.24, 7.25-LOW, LIME, top=False, bottom=False)
    m.box(x, y, 7.25, a+.6, b+.6, BELT-7.25, TRIM, bottom=m.detail)
    m.box(x, y, BELT, a, b, 16-BELT, BRICK, top=False, bottom=False)
    m.box(x, y, 16, a+.2, b+.2, .95, TRIM, top=False, bottom=False)
    m.box(x, y, 16.95, w, d, eave-16.95, TRIM, top="aaa79f")


def gable_roof(m, x, y0, y1, half, z, top, along="y"):
    """Two slopes, with the ridge running along one axis."""
    def p(a, b, c):
        return (a, b, c) if along == "y" else (b, a, c)
    for s in (-1, 1):
        q = [p(x+s*half, y0, z), p(x+s*half, y1, z), p(x, y1, top), p(x, y0, top)]
        flip = (s < 0) == (along == "y")
        m.quad(*(q[::-1] if flip else q), SLATE)


def porch(m, x0, x1, y0, y1, facing, floor, columns, steps):
    """One-storey limestone porch carrying a balustraded terrace."""
    x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    m.box(x, y, LOW, w, d, floor-LOW, LIME, bottom=False)
    m.box(x, y, 6.55, w, d, .7, TRIM, top="c9c1b0")
    front = y1-.55 if facing > 0 else y0+.55
    for cx in columns:
        if m.detail:
            doric(m, cx, front, floor, 6.55-floor, .3, TRIM, TRIM)
        else:
            m.box(cx, front, floor, .5, .5, 6.55-floor, TRIM, top=False, bottom=False)
    if m.detail:
        edge = y1-.2 if facing > 0 else y0+.2
        m.box(x, edge, 7.72, w, .22, .16, TRIM)
        n = int(w/.62)
        for i in range(n+1):
            m.box(x0+.12+(w-.24)*i/n, edge, 7.25, .17, .17, .47, TRIM, top=False, bottom=False)
    n = 7 if m.detail else 3
    edge = y1 if facing > 0 else y0
    for i in range(n):
        h = (floor-.15)*(n-i)/(n+1)
        m.box(x, edge+facing*(i+.5)*2.5/n, LOW, steps, 2.5/n, h-LOW+.1, "cfc7b6", bottom=False)


def wing(m, x0, x1, y0, y1, ridge, r0, r1, outer, tag):
    block(m, x0, x1, y0, y1)
    # Hipped roof on the long axis, crossed by the lower pedimented ridge.
    hip(m, ridge, (r0+r1)/2, EAVE, 20.2, r1-r0+20, 6.15, SLATE, r1-r0)
    gable_roof(m, ridge, y0+.35, y1-.35, 6.4, EAVE, 21.4)
    c = .55
    north = m.wall((x1-c, y1-c), (x0+c, y1-c))
    south = m.wall((x0+c, y0+c), (x1-c, y0+c))
    for j, w in enumerate((north, south)):
        bays = (-8.7, -2.9, 2.9, 8.7)
        storeys(w, bays, tag+j, 1.6, skip=(1, 2) if j == 0 else ())
        piers(w, (-11.3, -5.8, 0, 5.8, 11.3))
        s = (x1-c-ridge) if j == 0 else (ridge-x0-c)
        pediment(w, s, EAVE, 12.8, 3.8, TRIM, TRIM, .25)
        if m.detail:
            roundel(w, s, 19.0, .62, DARK, TRIM, .3, .16, 10)
    # One bay on each short return beside the recessed ranges.
    s = 1 if outer else -1
    u = x1-c if outer else x0+c
    for y in ((10.6, -17) if outer else (10.4,)):
        storeys(m.wall((u, y-s*2.5), (u, y+s*2.5)), (0,), tag+3+(y < 0), 1.5)
    if outer:
        w = m.wall((x0+c, y1-c), (x0+c, y0+c))
        storeys(w, [5.85*(i-2.5) for i in range(6)], tag+2, 1.6)
        piers(w, [5.85*(i-3) for i in range(7)])


def build(m):
    # Pedimented end pavilions and their cross roofs.
    wing(m, -50, -25.3, -22.2, 14.4, -37.5, -11, 3, True, 1)
    wing(m, 25.2, 49.7, -22.7, 13.8, 37.4, -11.2, 2.4, False, 11)
    # The library wing has three low dormers on its west slope.
    for y in (-10, -3.8, 2.1):
        for s in (-1, 1):
            q = [(-45.3, y+s*1.25, 18.95), (-41.2, y+s*1.25, 21.45),
                 (-41.2, y, 21.5), (-45.3, y, 21.45)]
            m.quad(*(q if s < 0 else q[::-1]), SLATE)
        m.tri((-45.3, y+1.25, 18.95), (-45.3, y-1.25, 18.95), (-45.3, y, 21.45), TRIM)

    # Recessed connecting ranges.
    for side, (x0, x1) in enumerate(((-25.3, -14), (13.5, 25.2))):
        y0, y1 = -12.5, 7.7
        block(m, x0, x1, y0, y1)
        a, b = (x0-9, x1+.6) if side == 0 else (x0-.6, x1+9)
        gable_roof(m, -2.5, a, b, 8, EAVE, 21.8, "x")
        w = m.wall((x1, y1-.55), (x0, y1-.55))
        storeys(w, (-3.6, 0, 3.6), 20+side, 1.65, True)
        piers(w, (-1.8, 1.8))
        w = m.wall((x0, y0+.55), (x1, y0+.55))
        storeys(w, (-3.6, 0, 3.6) if side == 0 else (-3.8, -.2), 22+side, 1.65, True)
    # Fire wall across the east roof and the stair projection behind it.
    for y in (-10.5, 5.5):
        m.beam((25.9, y, 17.75), (25.9, -2.5, 21.95), .3, TRIM, 4)
    m.box(22.8, -16.3, LOW, 4.9, 7.6, 15.3-LOW, BRICK, bottom=False, top=False)
    m.box(22.8, -16.3, 15.3, 5.1, 7.9, .6, TRIM, top=FLAT)
    w = m.wall((20.35, -20.1), (25.25, -20.1))
    for z, k in ((3.2, 1), (8.4, 2), (12.2, 3)):
        opening(w, 2.45, z, 1.5, 2.4, (31, k), False, True)

    centre(m)
    dome(m)
    addition(m)


def centre(m):
    x0, x1, y0, y1 = -14.1, 13.6, -23.7, 18.5
    block(m, x0, x1, y0, y1)
    x, y = (x0+x1)/2, (y0+y1)/2
    m.box(0, 18.6, LOW, 16.2, 2.4, 7.4-LOW, LIME, top=False, bottom=False)
    m.box(0, 18.6, 7.4, 16.2, 2.4, 9.55, BRICK, top=False, bottom=False)
    m.box(0, 18.6, 16.95, 16.4, 2.9, .65, TRIM, top="aaa79f")
    # Attic storey, deep cornice and a very shallow slate roof.
    a, b = 25.9, 40.4
    m.box(x, y, 17.5, a+.25, b+.25, .75, TRIM, top="aaa79f", bottom=False)
    m.box(x, y, 18.25, a, b, 2.75, BRICK, top=False, bottom=False)
    m.box(x, y, 21, a+.2, b+.2, .6, TRIM, top=False, bottom=False)
    m.box(x, y, 21.6, x1-x0, y1-y0, .75, TRIM, top="96989a")
    m.box(0, 18.35, 17.5, 15.8, 2, 3.5, BRICK, top=False, bottom=False)
    m.box(0, 18.6, 21, 16.2, 2.9, 1.35, TRIM, top="96989a")
    hip(m, x, y, 22.37, 26.7, 41.2, .68, SLATE)
    if m.detail:
        # Low parapet and corner blocks. Sizes are illustrative.
        for px in (x0+.35, x1-.35):
            m.box(px, y, 22.35, .3, y1-y0-.7, .4, TRIM, bottom=False)
            for py in (y0+.55, y1-.55):
                m.box(px, py, 22.35, 1.0, 1.0, .8, TRIM, bottom=False)
        for py in (y0+.35, y1-.35):
            m.box(x, py, 22.35, x1-x0-.7, .3, .4, TRIM, bottom=False)
        for i in range(44):
            t = x0+.45+i*(x1-x0-.9)/43
            m.box(t, y0+.38, 21.35, .24, .5, .25, TRIM, top=False)
            if abs(t) > 8.2:
                m.box(t, y1-.38, 21.35, .24, .5, .25, TRIM, top=False)
        for px, py, s in ((-9.2, 3.9, 2.4), (-11.1, -10.4, 2.4), (8.4, 1.9, 1.4),
                          (10.7, -3.8, 1.6), (4.2, -15, 1.3), (8.7, -14.7, 1.2)):
            m.box(px, py, 22.4, s, s, 1.15, "c8c8c2", bottom=False)
    for px in (-6, -1.8, 1.8, 6.2):
        m.column(px, 15.7, 22.4, .1, POLE, "e8e6de", 6 if m.detail else 3, .06)

    c = .55
    # Paired windows either side of the portico on the quadrangle front.
    north = m.wall((x1-c, y1-c), (x0+c, y1-c))
    for u, tag in ((10.75, 40), (-10.95, 41)):
        t = north.length/2-(x1-c-u)
        storeys(north, (-t,), tag, 1.45, pair=1.12)
        up = m.wall((13, 18.05), (-13.5, 18.05))
        for d in (-1.12, 1.12):
            opening(up, 13-u+d, 18.65, 1.35, 1.9, (tag, d, 9))
    piers(north, (-12.9, -8.9, 8.9, 12.9))
    attic = m.wall((7.9, 19.35), (-7.9, 19.35))
    for i, t in enumerate((-6.1, -5.0, 5.0, 6.1)):
        opening(attic, 7.9+t, 19.75, .75, 1.0, (43, i))
    portico(m)

    # Five broad bays and an engaged pediment face the south lawn.
    south = m.wall((x0+c, y0+c), (x1-c, y0+c))
    storeys(south, (-10.6, -5.3, 0, 5.3, 10.6), 50, 1.95, skip=(1, 2, 3))
    piers(south, (-12.8, -7.95, -2.65, 2.65, 7.95, 12.8))
    up = m.wall((-13.2, -22.8), (12.7, -22.8))
    for i, t in enumerate((-10.6, 10.6)):
        for d in (-.75, .75):
            opening(up, up.length/2+t+d, 18.65, 1.2, 1.9, (55, i, d))
    pediment(up, up.length/2, EAVE, 15.6, 3.35, TRIM, TRIM, .55)
    if m.detail:
        roundel(up, up.length/2, 18.95, .7, DARK, TRIM, .6, .2, 12)
    south.panel(south.length/2, 2.2, 2.6, 3.8, DARK, .16)
    for t in (-5.3, 5.3):
        opening(south, south.length/2+t, 2.9, 1.7, 3.3, (56, t))
    porch(m, -8.7, 8.1, -27.2, -23.4, -1, 2.0, (-8.1, -7.1, -2.7, 2.1, 6.5, 7.5), 6)
    for u, y, tag in ((x0, 13, 60), (x0, -18, 61), (x1, 13, 62), (x1, -18, 63)):
        s = -1 if u < 0 else 1
        w = m.wall((u-s*c, y-s*5), (u-s*c, y+s*5))
        storeys(w, (-2.3, 2.3), tag, 1.55)
        up = m.wall((u-s*.9, y-s*5), (u-s*.9, y+s*5))
        for i, t in enumerate((-2.3, 2.3)):
            opening(up, 5+t, 18.65, 1.4, 1.9, (tag, i, 9))
    # The side porches seen at the outer pavilions.
    porch(m, -44, -31.5, 14, 17.4, 1, 1.4, (-43.4, -42.5, -37.7, -33, -32.1), 8.5)
    porch(m, 31, 43.6, 13.4, 16.7, 1, 2.0, (31.6, 32.5, 37.3, 42.1, 43), 8.5)
    for u, y in ((-37.7, 13.85), (37.3, 13.25)):
        w = m.wall((u+5, y), (u-5, y))
        for t in (-2.7, 2.7):
            w.panel(5+t, 1.9, 1.9, 4, DARK, .16)


def portico(m):
    """Three open bays at the door, then giant columns under a pediment."""
    front, floor = 24.2, 2.1
    m.box(0, 22, LOW, 16.2, 4.8, floor-LOW, LIME, top="c9c1b0", bottom=False)
    for u in (-7.35, -2.65, 2.65, 7.35):
        m.box(u, front-.55, floor, 1.35, 1.1, 5.15, LIME, top=False, bottom=False)
    for u in (-7.65, 7.65):
        m.box(u, 20.9, floor, .7, 2.4, 5.15, LIME, top=False, bottom=False)
    m.box(0, 22, 6.35, 16.5, 5, .9, LIME)
    m.box(0, 22, 7.25, 16.8, 5.3, BELT-7.25, TRIM)
    w = m.wall((8.1, 19.8), (-8.1, 19.8))
    for i, u in enumerate((-4.95, 0, 4.95)):
        # Entrance lanterns stay lit; the leaded doors remain dark.
        w.panel(8.1+u, floor, 2.6, 3.7, DARK, .1)
        opening(w, 8.1+u, 8.75, 1.95, 3, (70, i, 2), True)
        opening(w, 8.1+u, 12.9, 1.95, 2.8, (70, i, 3), True)
        m.light(u, 21.6, 5.8, 7, "ffc476", False)
    shafts = [(-7.35, front-.6), (-6.05, front-.6), (-2.5, front-.6),
              (2.5, front-.6), (6.05, front-.6), (7.35, front-.6)]
    for u, y in shafts:
        if m.detail:
            m.box(u, y, BELT, 1.15, 1.15, .95, TRIM, bottom=False)
            doric(m, u, y, BELT+.95, 16-BELT-.95, .46, TRIM, TRIM)
            m.box(u, y, 15.55, 1.12, 1.12, .45, TRIM, top=False)
        else:
            m.column(u, y, BELT, .46, 16-BELT, TRIM, 6, .4, cap=False)
    if m.detail:
        for a, b in ((-5.4, -3.1), (-1.9, 1.9), (3.1, 5.4)):
            m.box((a+b)/2, front-.6, 8.65, b-a+.4, .3, .17, TRIM)
            n = round((b-a)/.42)
            for i in range(n+1):
                m.box(a+(b-a)*i/n, front-.6, BELT, .17, .17, .75, TRIM, top=False, bottom=False)
    m.box(0, 21.9, 16, 16, 4.6, .95, TRIM, top=False)
    m.box(0, 22.05, 16.95, 16.8, 5.1, .65, TRIM, top=FLAT)
    gable_roof(m, 0, 19.3, 24.6, 8.3, EAVE, 21.1)
    w = m.wall((8.3, 24.05), (-8.3, 24.05))
    pediment(w, 8.3, EAVE, 16.4, 3.45, TRIM, TRIM, .42)
    if m.detail:
        # A plain medallion stands in for the relief on the building.
        roundel(w, 8.3, 18.95, .85, "cdbb92", TRIM, .47, .16, 14)
        for i in range(27):
            m.box(-7.8+i*.6, 24.45, 16.75, .26, .3, .2, TRIM, top=False)
    n = 9 if m.detail else 3
    for i in range(n):
        h = (floor-.1)*(n-i)/(n+1)
        m.box(0, front+.2+(i+.5)*4/n, LOW, 13.4, 4/n, h-LOW+.1, "cfc7b6", bottom=False)
    for u in (-7.4, 7.4):
        m.box(u, front+1.1, LOW, 1.4, 2, 1.55-LOW, LIME, top=TRIM, bottom=False)


def ring(m, profile, tint):
    for (r1, z1), (r2, z2) in zip(profile, profile[1:]):
        m.column(0, 0, z1, r1, z2-z1, tint, 12, r2, False, TWELVE)


def dome(m):
    """Twelve-sided white tower. Radii are to the surveyed corners."""
    ring(m, [(7.1, 22.3), (7.1, 23.4), (6.55, 24.2), (6.5, 28.6), (7.05, 28.95),
             (7.05, 29.45), (6.0, 30.35), (5.4, 30.8), (5.4, 35.1), (6.05, 35.45),
             (6.15, 35.95), (5.6, 36.3), (5.6, 39.7), (6.2, 40.1), (6.2, 40.6),
             (5.4, 40.65)], WHITE)
    shell = [(5.4, 40.65), (5.3, 41.6), (5.02, 42.6), (4.62, 43.5), (4.1, 44.4),
             (3.4, 45.3), (2.55, 46.1), (1.75, 46.7)]
    ring(m, shell if m.detail else shell[::2]+shell[-1:], SLATE)
    # Collar, little open lantern, spire and the gilded ball.
    ring(m, [(1.7, 46.55), (2.0, 47.1), (1.55, 47.6), (1.95, 48.2), (1.95, 48.6),
             (.8, 48.7), (.72, 50.1), (1.22, 50.35), (1.22, 50.6), (.95, 50.75),
             (.62, 52.1), (.28, 53.7), (.0, 53.95)], RIB)
    n = 10 if m.detail else 6
    m.ellipsoid(0, 0, 54.23, .34, .34, .34, brass("e6b553"), n, 6 if m.detail else 4)
    for w in m.walls(circle(0, 0, 5.4, 12, TWELVE)):
        c = w.length/2
        k = round(w.a[0]*3+w.a[1]*7)
        fill = window("56616b") if k % 4 == 0 else DARK
        w.panel(c, 31.1, 1.45, 3.75, fill, .09)
        if m.detail:
            w.panel(c, 30.98, 1.75, 4.0, RIB, .05)
            w.panel(c, 31.1, .11, 3.75, RIB, .12)
            for z in (32.3, 33.55):
                w.panel(c, z, 1.45, .13, RIB, .12)
    low = m.walls(circle(0, 0, 6.52, 12, TWELVE))
    high = m.walls(circle(0, 0, 5.6, 12, TWELVE))
    for a, b in zip(low, high):
        if m.detail:
            for t in (-.92, 0, .92):
                a.arch(a.length/2+t, 26.25, .52, 1.9, DARK, .09, 4)
                a.panel(a.length/2+t, 24.75, .62, 1.0, RIB, .08)
            for t in (-.72, 0, .72):
                b.arch(b.length/2+t, 38.35, .42, 1.05, DARK, .07, 4)
            b.arch(b.length/2, 36.55, 2.1, 1.5, RIB, .08, 6)
            b.arch(b.length/2, 36.55, 1.5, 1.1, WHITE, .12, 6)
        else:
            a.panel(a.length/2, 26.3, 2, 1.6, "8d9294", .07)
            b.panel(b.length/2, 38.4, 1.6, .9, "8d9294", .07)
    for i in range(12):
        a = TWELVE+tau*i/12
        def at(r, z):
            return r*cos(a), r*sin(a), z
        if m.detail:
            m.column(*at(5.5, 30.8), .26, 4.4, RIB, 6, cap=False)
            m.column(*at(5.68, 36.2), .2, 3.6, RIB, 5, cap=False)
            m.column(*at(6.0, 40.6), .26, .6, RIB, 6)
            m.ellipsoid(*at(6.0, 41.4), .27, .27, .27, RIB, 6, 4)
            m.rail([at(r+.05, z) for r, z in shell], .13, RIB, 4)
        else:
            m.rail([at(r+.06, z) for r, z in shell[::3]+shell[-1:]], .13, RIB, 3)
    # The roof-mounted floodlights around the drum.
    for i in range(4):
        a = pi/4+tau*i/4
        m.light(9.3*cos(a), 9.3*sin(a), 23.4, 6, "fff0d2", False)


def addition(m):
    """The plain 1953 auditorium stage block at the east end."""
    for x0, x1, top, roof in ((49.7, 60.3, 18.55, 18.1), (60.3, 72.6, 19.65, 18.35)):
        y0, y1 = -19, 9.7
        x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
        m.box(x, y, LOW, w, d, 5.6-LOW, LIME, top=False, bottom=False)
        m.box(x, y, 5.6, w, d, top-.5-5.6, BRICK, top=False, bottom=False)
        outer = rectangle(x, y, w, d)
        inner = rectangle(x, y, w-.8, d-.8)
        m.prism(outer, top-.5, top, TRIM, cap=False)
        for i in range(4):
            j = (i+1) % 4
            m.quad((*outer[i], top), (*outer[j], top), (*inner[j], top), (*inner[i], top), TRIM)
            m.quad((*inner[j], roof), (*inner[i], roof), (*inner[i], top), (*inner[j], top), TRIM)
        m.cap(inner, roof, FLAT)
        for a, b in (((x1, y1), (x0, y1)), ((x0, y0), (x1, y0))):
            face = m.wall(a, b)
            for z in (5.5, 7.6):
                face.panel(w/2, z, w, .32, TRIM, .08)
    east = m.wall((72.6, -19), (72.6, 9.7))
    for z in (5.5, 7.6):
        east.panel(east.length/2, z, east.length, .32, TRIM, .08)
    # Surveyed rooftop plant and stair head.
    m.box(66.5, -4.3, 18.3, 4.8, 13.6, 2.1, "c9c9c4", bottom=False)
    m.box(66, 5, 18.3, 4, 2.2, 2.2, "b8b7b0", bottom=False)
    m.box(70.9, 5.6, 18.3, 2.6, 4.8, 2.2, BRICK, top="b8b7b0", bottom=False)
    north = m.wall((72.6, 9.7), (49.7, 9.7))
    for s in (3.2, 18.5):
        north.panel(s, .8, 1.9, 2.5, DARK, .1)
    if m.detail:
        north.panel(9.8, .8, 1.5, 2.5, DARK, .1)
