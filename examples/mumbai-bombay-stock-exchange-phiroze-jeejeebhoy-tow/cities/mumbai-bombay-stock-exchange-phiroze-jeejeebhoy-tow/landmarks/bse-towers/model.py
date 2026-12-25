"""Phiroze Jeejeebhoy Towers (BSE), Fort, Mumbai.

Local -Y points north-east, from the tower through the round trading hall to the
street corner. Two wings stand back to back in an hourglass. Each has a concave
front, splayed glass ends and a convex back.
"""
from math import cos, sin, radians, hypot
from art import ashlar, circle, glass, metal, warm

HALL = (0, -44)


def bulge(r, a0, a1, n):
    return [(HALL[0] + r*cos(radians(a0 + (a1-a0)*i/n)),
             HALL[1] + r*sin(radians(a0 + (a1-a0)*i/n))) for i in range(n+1)]


def podium(grow=0, n=14):
    g = grow
    return bulge(23+g, 192, 348, n) + [
        (16.8+g, -13.4), (16.2+g, -10.6), (13.6+g, 0), (16.2+g, 10.6), (12.2+g, 24+g*.2),
        (-12.2-g, 24+g*.2), (-16.2-g, 10.6), (-13.6-g, 0), (-16.2-g, -10.6), (-16.8-g, -13.4)]


PLACE = dict(name="Phiroze Jeejeebhoy Towers", at=[72.8331817, 18.9296866],
             group="attraction", angle=132, view=[0, -14, 50, 18.05, 62, -118],
             detail=54, replace=[podium(0, 10)],
             lot=dict(ground=podium(.5, 10), surface="plaza"))

CREAM = ashlar("e6e0d0")
PIER = ashlar("ece7da")
SHADE = ashlar("c9c1ae")
TILE = ashlar("e9e8e0")
TAN = ashlar("d8bd98")
TANSHADE = ashlar("b99d7b")
PINK = ashlar("b08078")
MAROON = ashlar("7d5450")
ROOF = ashlar("a9a59b")
DARK = glass("35414c")
BLUE = glass("4f7084")
GRID = metal("9db0b8")
STEEL = metal("7f8a90")
BLANK = metal("23272b")
ROOM = warm("8d8069")

DECK = 16.4         # podium roof
BASE = 18.3         # first tower floor
FLOOR = 3.65
TOP = 118.0
CROWN = 7.35        # louvred plant storey and parapet


def occupied(floor, cell, face, share):
    """Scattered rooms. The same answer at both detail levels."""
    v = (floor+3)*73856093 ^ (cell+5)*19349663 ^ (face+11)*83492791
    v = (v ^ v >> 13)*1274126177 & 0xffffffff
    return (v ^ v >> 16) % 100 < share


def turn(p, s):
    return (p[0]*s, p[1]*s)


def front(x, out=0):
    """Concave face, chord 22.4 m and 5.5 m deep."""
    k = 11/11.2**2
    n = hypot(1, k*x)
    y = -17.5 - 5.5*(x/11.2)**2
    return (x - out*k*x/n, y - out/n)


def back(x, out=0):
    """Convex face, bulging to the core."""
    k = -17.8/15.4**2
    n = hypot(1, k*x)
    y = -3.5 - 8.9*(x/15.4)**2
    return (x - out*k*x/n, y + out/n)


def band(m, path, z, h, tint, lips=True):
    """A projecting curved spandrel. Path pairs run left to right from outside."""
    for (a, ia), (b, ib) in zip(path, path[1:]):
        m.quad((*a, z), (*b, z), (*b, z+h), (*a, z+h), tint)
        if lips:
            m.quad((*ia, z), (*ib, z), (*b, z), (*a, z), SHADE)
            m.quad((*a, z+h), (*b, z+h), (*ib, z+h), (*ia, z+h), tint)
    if lips:
        for (a, ia), side in ((path[0], 1), (path[-1], -1)):
            q = [(*ia, z), (*a, z), (*a, z+h), (*ia, z+h)]
            m.quad(*q[::side], tint)


def run(face, x0, x1, n, s, out):
    xs = [x0 + (x1-x0)*i/n for i in range(n+1)]
    return [(turn(face(x, out), s), turn(face(x, 0), s)) for x in xs]


def wing(m, s, floors):
    """s=1 is the lower north-east wing. s=-1 is the taller south-west wing."""
    fine = m.detail
    crown = BASE + floors*FLOOR
    top = crown + CROWN
    n = 8 if fine else 4
    ring = [front(-11.2 + 22.4*i/n) for i in range(n+1)]
    ring += [back(15.4 - 30.8*i/(n+2)) for i in range(n+3)]
    ring = [turn(p, s) for p in ring]
    m.prism(ring, DECK, top-1.1, DARK, ROOF)

    faces = [run(front, -10.8, 10.8, n, s, .75)]
    for a, b in ((15.0, 6.6), (-6.6, -15.0)):
        faces.append(run(back, a, b, 4 if fine else 2, s, .75))
    for j, path in enumerate(faces):
        band(m, path, DECK, BASE-DECK+.9, CREAM, fine)
        for f in range(1, floors+1):
            # A deeper shaded floor breaks the stack part way up.
            h = 1.05 if f == 10 else 1.95
            band(m, path, BASE + f*FLOOR - 1.0, h, CREAM, fine)
        band(m, path, top-3.3, 3.3, CREAM, fine)
        if fine:
            for z in (top-4.65, top-6.05):
                band(m, path, z, .42, CREAM)
        wide = len(path)-1
        for f in range(floors):
            z = BASE + f*FLOOR + (.98 if f != 10 else .1)
            h = FLOOR - 2.0
            for i in range(wide):
                a, b = path[i][1], path[i+1][1]
                w = m.wall(a, b)
                # The coarse face has half the segments. Both draw the same bays.
                bays = range(1) if fine else range(2)
                for q in bays:
                    cell = i if fine else i*2+q
                    on = occupied(f, cell, j + (s < 0)*3, 12)
                    span = w.length if fine else w.length/2
                    c = span*(q+.5)
                    if on:
                        w.panel(c, z, span*.84, h*.9, ROOM, .16 if fine else .3)
                if fine:
                    w.panel(w.length*.5, z, .12, h, SHADE, .2)
                    w.panel(.05, z, .16, h, SHADE, .2)
                    if (f*5 + i*3 + j*7) % 13 == 0 and f != 10:
                        w.box(w.length*.72, z-.05, .85, .5, .62, SHADE, .36)

    # Glass ends in white piers.
    for a, b in ((front(11.2), back(15.4)), (back(-15.4), front(-11.2))):
        w = m.wall(turn(a, s), turn(b, s))
        length = w.length
        for t, wd in ((1.1, 2.5), (length-1.1, 2.5)):
            w.box(t, DECK, wd, 1.7, top-DECK, PIER, -.2, PIER)
        mid, gw = length/2, length-4.6
        w.box(mid, top-3.0, gw, 1.1, 3.0, PIER, -.1, PIER)
        w.box(mid, DECK, gw, 1.1, 2.2, PIER, -.1, PIER)
        w.panel(mid, DECK+2.2, gw, top-DECK-5.2, BLUE, .22)
        w.box(mid, top-3.5, gw+.2, .9, .5, BLANK, .3)
        cells = 5
        for f in range(floors):
            for i in range(cells):
                if occupied(f, i, 6 + (s < 0)*2 + (a[0] > 0), 7):
                    w.panel(mid-gw/2+gw*(i+.5)/cells, BASE+f*FLOOR+.95, gw/cells*.84,
                            1.55, ROOM, .29)
        if fine:
            for i in range(cells+1):
                w.panel(mid-gw/2+gw*i/cells, DECK+2.2, .11, top-DECK-5.7, GRID, .33)
            for f in range(floors+2):
                for dz in (0, 1.82):
                    z = BASE + f*FLOOR + dz + .6
                    if z < top-3.7:
                        w.panel(mid, z, gw, .1, GRID, .32)
            for i in range(5):
                w.panel(mid-3+1.5*i, top-1.25, .42, .5, BLANK, .47)
    # Raised parapet behind the curved fronts.
    if fine:
        inner = [turn(front(x, -.35), s) for x in (-10.8, -6, 0, 6, 10.8)]
        for a, b in zip(inner, inner[1:]):
            m.quad((*b, top-1.1), (*a, top-1.1), (*a, top), (*b, top), SHADE)
    for path in faces:
        for (a, ia), (b, ib) in zip(path, path[1:]):
            m.quad((*ib, top-1.1), (*ia, top-1.1), (*ia, top), (*ib, top), SHADE)
            if not fine:
                m.quad((*a, top), (*b, top), (*ib, top), (*ia, top), CREAM)
    return top


def core(m, tall):
    """Pink service core in the waist, rising into the roof penthouse."""
    m.box(0, 0, DECK, 18.8, 13.6, tall-DECK, PINK, top=False, bottom=False)
    shape = [(-9.8, -5.2), (-7.5, -7.8), (3.5, -7.8), (9.2, -5.4), (10, -1.5),
             (10, 5.2), (7.4, 8.4), (-3.4, 9.4), (-9.8, 6.6)]
    m.prism(shape, BASE + 22*FLOOR + 3, TOP, PINK, ROOF)
    m.prism([(9.0, -8.2), (11.4, -6.6), (11.4, -1.6), (9.8, -1.6)],
            BASE + 22*FLOOR + 3, TOP-2.4, PINK, ROOF)
    for sx in (1, -1):
        w = m.wall((sx*9.4, -6.8*sx), (sx*9.4, 6.8*sx))
        mid = w.length/2
        if sx > 0:
            # Street-side recess with ribbed bays.
            for u in (-1.25, 1.25):
                w.box(mid+u, DECK, .55, .7, tall-DECK-1, MAROON, .2)
            for f in range(24):
                z = BASE + f*FLOOR + 1
                on = (f*7) % 23 < 3
                if on or not m.detail:
                    if on:
                        w.panel(mid, z, 1.7, 1.5, ROOM, .12)
                    continue
                w.panel(mid, z, 1.7, 1.5, DARK, .1)
                for u in (-2.4, 2.4):
                    w.panel(mid+u, z-.1, 1.2, 1.7, DARK, .1)
        else:
            w.panel(mid, DECK+1, 6.6, tall-DECK-3, BLUE, .1)
            if m.detail:
                for f in range(25):
                    w.panel(mid, BASE+f*FLOOR, 6.6, .22, GRID, .2)
                for u in (-3.2, -1.1, 1.1, 3.2):
                    w.panel(mid+u, DECK+1, .12, tall-DECK-3, GRID, .22)
    # Roof mast, whips and the empty frame that carries the sky sign.
    m.beam((2.4, 1, TOP), (2.4, 1, TOP+3), .09, STEEL, 4)
    m.beam((9.4, -4.6, TOP), (9.4, -4.6, TOP+2.6), .07, STEEL, 4)
    a, b = (12.6, 13.4), (10.6, 20.6)
    n = 6 if m.detail else 3
    for i in range(n+1):
        x, y = a[0]+(b[0]-a[0])*i/n, a[1]+(b[1]-a[1])*i/n
        m.beam((x, y, tall-1.1), (x, y, TOP-.3), .08, STEEL, 4)
        if m.detail:
            m.beam((x-2, y-.3, tall-1.1), (x, y, TOP-1.3), .06, STEEL, 3)
    for z in ((tall+.5, tall+2.0, tall+3.3, TOP-.3) if m.detail else (tall+.8, TOP-.3)):
        m.beam((*a, z), (*b, z), .07, STEEL, 4)
    if m.detail:
        m.rail([(x*.97, y*.97, TOP+1) for x, y in shape], .035, STEEL, 3, True)
        for x, y, w, d, h in [(-4.5, 16.5, 5, 3, 1.5), (4.5, 16, 3, 2.4, 1.3)]:
            m.box(x, y, tall-1.1, w, d, h, SHADE)
        for x, y, w, d, h in [(5, -13, 5, 3, 1.5), (-4.5, -12.8, 3, 2.4, 1.3)]:
            m.box(x, y, tall-1.1-2*FLOOR, w, d, h, SHADE)


def hall(m):
    """Tapered round hall. Five stepped tan bands and shaded window slots."""
    x, y = HALL
    n = 36 if m.detail else 18
    high = 35.6

    def r(z):
        return 19.5 - (z-DECK)*.19
    m.lathe(x, y, [(r(DECK)-1.1, DECK), (r(high)-1.1, high-.8)], DARK, n)
    m.cap(circle(x, y, r(high)-.9, n), high-.8, TANSHADE)
    levels = [(DECK, 1.7)] + [(DECK+2.95+3.7*i, 2.15) for i in range(4)]
    levels[-1] = (DECK+2.95+11.1, high-DECK-2.95-11.1)
    for z, h in levels:
        a, b = r(z), r(z+h)
        m.lathe(x, y, [(a-1.1, z), (a, z), (b, z+h)] if m.detail else [(a, z), (b, z+h)],
                TAN, n)
        m.lathe(x, y, [(b, z+h), (b-1.1, z+h)], TAN, n)
    m.lathe(x, y, [(r(high)-1.1, high), (r(high)-1.1, high-.8)], TANSHADE, n)
    # Occupied rooms, then window posts.
    count = 48
    for f in range(4):
        z = (DECK+1.7, DECK+5.15, DECK+8.85, DECK+12.55)[f]
        h = 1.25 if f == 0 else 1.5
        for i in range(count):
            t = radians(360*(i+.5)/count)
            if 255 < 360*(i+.5)/count < 285:
                continue
            on = (f*7 + i*5 + f*i) % 19 < 2
            if not on and not m.detail:
                continue
            R = r(z)-.75
            w = m.wall((x+R*cos(t-.055), y+R*sin(t-.055)), (x+R*cos(t+.055), y+R*sin(t+.055)))
            if on:
                w.panel(w.length/2, z, w.length*.85, h, ROOM, 0)
            if m.detail:
                w.panel(w.length, z, .22, h, TANSHADE, .05)
    # Corner bay: curved glass between two maroon shafts, under the upper band.
    face = y - r(DECK)
    m.column(x, face+1.7, DECK, 2.5, 14, BLUE, 14 if m.detail else 8)
    for u in (-3.6, 3.6):
        m.column(x+u, face+1.55, DECK, 1.35, 14, MAROON, 12 if m.detail else 6)
    if m.detail:
        for i in range(7):
            t = radians(200 + 140*i/6)
            px, py = x+2.53*cos(t), face+1.7+2.53*sin(t)
            m.box(px, py, DECK, .09, .09, 14, GRID, t)
        for z in range(1, 7):
            m.column(x, face+1.7, DECK+2*z, 2.56, .09, GRID, 14, cap=False)
        # Small square openings high in the parapet.
        for centre in (222, 252, 300, 330, 42, 72):
            for k in range(5):
                t = radians(centre + (k-2)*3.1)
                R = r(high-2.1)
                w = m.wall((x+R*cos(t-.02), y+R*sin(t-.02)), (x+R*cos(t+.02), y+R*sin(t+.02)))
                w.panel(w.length/2, high-2.6, .66, 1.05, BLANK, .1)


def base(m):
    n = 26 if m.detail else 14
    glazing, white = podium(-1.3, n), podium(0, n)
    m.prism(glazing, 0, DECK-.6, DARK, ROOF)
    for z, h in ((4.3, 2.1), (8.5, 2.1), (12.6, DECK+.7-12.6)):
        m.prism(white, z, z+h, TILE, False)
        m.cap(white, z+h, TILE, [podium(-.5, n)[::-1]])
        if m.detail:
            m.cap(white[::-1], z, SHADE, [glazing])
    m.sides(podium(-.5, n)[::-1], DECK-.6, podium(-.5, n)[::-1], DECK+.7, SHADE)
    for w in m.walls(glazing) if m.detail else ():
        bays = max(1, round(w.length/3.4))
        for q in range(bays):
            s = w.length*(q+.5)/bays
            for f, (z, h) in enumerate(((.25, 3.9), (6.45, 2.0), (10.65, 1.9))):
                w.panel(w.length*q/bays+.3, z-.2, .6, h+.2, MAROON, .1)
                if f:
                    w.panel(s, z, .1, h, GRID, .08)
    # Occupied rooms are placed by angle or along straight walls.
    for i, t in enumerate(range(197, 346, 6)):
        for f, z in enumerate((6.5, 10.7)):
            if (i*5 + f*9) % 13 < 3:
                a, b = radians(t-2.4), radians(t+2.4)
                R = 21.72
                w = m.wall((R*cos(a), HALL[1]+R*sin(a)), (R*cos(b), HALL[1]+R*sin(b)))
                w.panel(w.length/2, z, w.length*.9, 1.8, ROOM, .12)
    # Unlettered ticker band and screen. Frames stay blank.
    ticker = [bulge(R, 206, 344, 23 if m.detail else 12) for R in (23.35, 23.0)]
    band(m, list(zip(*ticker)), 13.7, 2.4, BLANK, True)
    w = m.wall(bulge(23.5, 212, 234, 1)[0], bulge(23.5, 212, 234, 1)[1])
    mid = w.length/2
    w.box(mid, 5.6, w.length, .5, 6.9, STEEL, .3)
    w.panel(mid, 5.9, w.length-.6, 6.3, BLANK, .6)
    # Corner entrance canopy.
    m.box(0, HALL[1]-22.6, 3.9, 7.5, 2.4, .35, STEEL)
    for u in (-9, 0, 9):
        m.light(u, HALL[1]-21.8, 3.6, 5, "ffd6a0")
    m.light(-17.9, -19, 3.6, 5, "ffd6a0")


def build(m):
    low = wing(m, 1, 22)
    tall = wing(m, -1, 24)
    core(m, tall)
    hall(m)
    base(m)
