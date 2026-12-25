"""Love Library · 1940s south building and cupola, the Link and the 1972 north wing.

Local metres. The origin lies in the Link, east +X and north +Y. Principal
outlines and roof levels are measured from USGS lidar, see source.json.
"""
from zlib import crc32

from art import (ashlar, brick, clear_glass, edges, floodlit, glass,
                 lit, metal, rectangle, shingle, warm)

PLACE = dict(name="Love Library", at=[-96.70256896, 40.81815401], angle=0,
             group="attraction", view=[0, -20, 9, 18.3, 55, -30], detail=62,
             anchor=[0, -20.2, 39], replace=[])

BRICK = brick("9b5344")
STONE = ashlar("dfc393")
TRIM = "e9d3a8"
WHITE = "f3f0e7"
SLATE = shingle("7d7b80")
GRAVEL = "b3a48c"
BRONZE = "5a4238"
PANE = glass("4c626d")
ROOM = warm("8b8266")
EAVE = 17.65


def pane(*key):
    """About one room in five is occupied. Both detail levels agree."""
    return ROOM if crc32(repr(key).encode()) % 5 == 0 else PANE


def octagon(x, y, half, cut=.46):
    c = half*cut
    return [(x-half+c, y-half), (x+half-c, y-half), (x+half, y-half+c), (x+half, y+half-c),
            (x+half-c, y+half), (x-half+c, y+half), (x-half, y+half-c), (x-half, y-half+c)]


def opening(m, f, s, z, w, h, tint, out=.04, bars=1):
    """White timber sash. Glass keeps the same size and place at distance."""
    if not m.detail:
        f.panel(s, z, w, h, tint, out+.05)
        return
    f.panel(s, z-.1, w+.26, h+.2, WHITE, out)
    f.panel(s, z, w, h, tint, out+.05)
    for i in range(bars):
        f.panel(s+w*((i+1)/(bars+1)-.5), z, .07, h, WHITE, out+.09)
    f.panel(s, z+h*.5-.04, w, .08, WHITE, out+.1)


def south_building(m):
    # Brick wings, a stone frontispiece to the garden, and a shallow north bay.
    w, e, s, n = -32.6, 31.7, -55.5, -10.4
    main = [(w, s), (-21.6, s), (-21.6, -57.05), (-13.5, -57.05), (-13.5, -56.7), (12.5, -56.7),
            (12.5, -57.05), (20.6, -57.05), (20.6, s), (e, s), (e, n), (20, n), (20, n+.35),
            (-20.9, n+.35), (-20.9, n), (w, n)]
    front = {1, 2, 3, 4, 5, 6, 7}
    for k, (a, b) in enumerate(edges(main)):
        f = m.wall(a, b)
        stone = k in front
        body = STONE if stone else BRICK
        m.quad(f.pt(0, -1.5), f.pt(f.length, -1.5), f.pt(f.length, 15.1), f.pt(0, 15.1), body)
        if f.length < 1:
            continue
        mid = f.length/2
        if not stone:
            f.panel(mid, -1.5, f.length, 2.5, STONE, .05)
            f.panel(mid, 13.55, f.length, 1.55, STONE, .05)
        f.box(mid, 15.1, f.length+.8, .95, .5, TRIM, .05)
        if m.detail:
            f.box(mid, 14.75, f.length+.3, .4, .2, TRIM, .1)
            count = round(f.length/1.05)
            for j in range(count):
                f.panel((j+.5)*f.length/count, 14.9, .42, .19, "b9a47e", .34)
        f.box(mid, 15.6, f.length, .42, .85, STONE if stone else BRICK, -.24)
        f.box(mid, 16.45, f.length+.1, .55, .13, TRIM, -.24)
    # Flat gutter behind the parapet, open to the lower south terrace.
    well = [(-15.3, -24.4), (-15.3, -55.6), (14.3, -55.6), (14.3, -24.4)]
    m.cap(main, 15.38, "a59a87", [well])
    m.sides(well[::-1], 14.3, well[::-1], 15.38, "a59a87")
    m.sides(well, 14.3, well, 15.38, "a59a87")
    m.box(-.5, -40, 14.3, 30, 31.6, .15, "a69d8d", bottom=False)

    south_front(m, main)
    for k in (0, 8):
        f = m.wall(main[k], main[k+1])
        for floor, z in enumerate((1.7, 6.0, 10.4)):
            for j in range(3):
                opening(m, f, f.length*(j+.5)/3+(-.1 if k == 0 else .1), z, 1.4, 2.7, pane(k, floor, j), bars=2)
        corner = .45 if k == 0 else f.length-.45
        f.panel(corner, 1, .9, 12.55, STONE, .055)
    # Sides group in 3, 5 and 3 bays.
    for k in (9, 15):
        f = m.wall(main[k], main[(k+1) % 16])
        half = [3.1, 6.3, 9.5]
        bays = half+[f.length/2+3.8*j for j in range(-2, 3)]+[f.length-q for q in half[::-1]]
        for floor, z in enumerate((1.7, 6.0, 10.4)):
            for j, u in enumerate(bays):
                opening(m, f, u, z, 1.55, 2.7, pane(k, floor, j), bars=2)
        for u in (.55, 11.7, f.length-11.7, f.length-.55):
            f.box(u, 1, 1.0, .3, 12.55, STONE, .08)
    # The north entrance facade survives above the Link roof.
    f = m.wall((e, n), (w, n))
    c = f.length/2-.45
    for side in (-1, 1):
        for j in range(3):
            for floor, z in enumerate((1.7, 6.0, 10.4)):
                opening(m, f, c+side*(23.4+3.2*j), z, 1.5, 2.7, pane(side+3, floor, j, 4), bars=2)
        f.box(c+side*20.9, 1, 1.3, .3, 12.55, STONE, .3)
        f.box(c+side*5.6, 10.1, .9, .25, 3.45, STONE, .43)
        for j in range(3):
            u = c+side*(8.4+3.9*j)
            for floor, z in enumerate((1.7, 6.0, 10.4)):
                if z > 10 or j == 2:
                    opening(m, f, u, z, 2.2, 2.7, pane(side+5, floor, j, 9), .39, 2)
    f.panel(c, 10.1, 10.4, 3.45, STONE, .41)
    for j in (-1, 0, 1):
        opening(m, f, c+j*3.1, 10.4, 1.5, 2.7, pane(j+3, 8), .43, 2)


def south_front(m, main):
    f = m.wall(main[4], main[5])
    pitch = 1.94
    c = f.length/2
    for j in range(13):
        u = c+(j-6)*pitch
        f.panel(u, 1.35, .88, 11.95, BRONZE, .025)
        for i in range(6):
            z = 1.6+i*2.0
            f.panel(u, z, .8, 1.3, pane(j, i, 11), .055)
            if m.detail:
                f.panel(u, z+.62, .8, .06, WHITE, .085)
    for j in range(14):
        u = c+(j-6.5)*pitch
        m.box(*f.xy(u, .14), .9, 1.02, .28, 12.3, TRIM, f.angle, bottom=False)
        if m.detail:
            for q in (-.3, -.1, .1, .3):
                f.panel(u+q, 1.3, .08, 11.3, "b7a27c", .3)
            f.box(u, 13.0, 1.14, .38, .24, TRIM, .19)
    # End pavilions with the two garden doors below tall windows.
    for k in (2, 6):
        f = m.wall(main[k], main[k+1])
        u = f.length/2
        f.box(u, -.7, 3.5, .3, 5.1, TRIM, .15)
        f.box(u, 4.4, 3.9, .65, .32, TRIM, .3)
        f.panel(u, .2, 2.1, 3.4, BRONZE, .33)
        f.panel(u, 2.65, 1.8, .8, lit("e6bd7c"), .37)
        for q in (-.48, .48):
            f.panel(u+q, .35, .76, 2.05, PANE, .37)
        for step in range(3 if m.detail else 1):
            f.box(u, -1.2, 3.6+step*.5, .55, 1.3-.24*step, "cabb9b", .45+step*.45)
        f.panel(u, 5.3, 2.1, 7.95, BRONZE, .05)
        opening(m, f, u, 5.4, 2.0, 3.05, pane(k, 3), .08, 2)
        opening(m, f, u, 10.1, 2.0, 3.05, pane(k, 1), .08, 2)
        if m.detail:
            for side in (-1, 1):
                for j in range(13):
                    f.panel(u+side*(f.length/2-.62), 1+j*1.02, .95, .07, "ad9973", .03)
        m.light(*f.pt(u, 3.1, 1.4), 5.5, "ffc985")


def south_roofs(m):
    # Attic storey, a U around the flat roofed court.
    w, wi, ei, e = -29.2, -14.9, 13.9, 28.4
    n, inner, s = -13.9, -24.8, -53.4
    ring = [(w, s), (wi, s), (wi, inner), (ei, inner), (ei, s), (e, s), (e, n), (w, n)]
    inset = [(w+.4, s+.4), (wi-.4, s+.4), (wi-.4, inner+.4), (ei+.4, inner+.4), (ei+.4, s+.4),
             (e-.4, s+.4), (e-.4, n-.4), (w+.4, n-.4)]
    m.prism(inset, 14.4, EAVE-.24, BRICK, cap=False)
    m.prism(ring, EAVE-.24, EAVE, TRIM, cap=False)
    m.box(-.5, -17, 14.9, 34.6, 7.4, EAVE-15.14, BRICK, top=False, bottom=False)
    m.box(-.5, -17, EAVE-.24, 35.4, 8.2, .24, TRIM, top=False)
    ridge, back = 22.7, -21.1
    p, q = (-22, back, ridge), (21, back, ridge)
    a, b = (-22, -46.3, ridge), (21, -46.3, ridge)
    at = lambda v: (*v, EAVE)
    sw, swi, nwi, nei, sei, se, ne, nw = map(at, ring)
    m.quad(nw, sw, a, p, SLATE)
    m.tri(sw, swi, a, SLATE)
    m.quad(swi, nwi, p, a, SLATE)
    m.quad(nwi, nei, q, p, SLATE)
    m.quad(nei, sei, b, q, SLATE)
    m.tri(sei, se, b, SLATE)
    m.quad(se, ne, q, b, SLATE)
    m.quad(ne, nw, p, q, SLATE)
    # Slightly higher hip over the middle of the north range.
    k1, k2, k3, k4 = map(at, rectangle(-.5, -18.85, 35.4, 11.9))
    r1, r2 = (-10, back, 23.4), (9, back, 23.4)
    m.quad(k1, k2, r2, r1, SLATE)
    m.tri(k2, k3, r2, SLATE)
    m.quad(k3, k4, r1, r2, SLATE)
    m.tri(k4, k1, r1, SLATE)
    if m.detail:
        ridgecap = "8e8b91"
        for u, v in ((p, a), (q, b), (r1, r2), (sw, a), (se, b), (nw, p), (ne, q), (k3, r2), (k4, r1)):
            m.wire(tuple(c+(.04 if i == 2 else 0) for i, c in enumerate(u)),
                   tuple(c+(.04 if i == 2 else 0) for i, c in enumerate(v)), .07, ridgecap)
    # Attic windows.
    for wall, count in ((m.wall((e-.4, s+.4), (e-.4, n-.4)), 11), (m.wall((w+.4, n-.4), (w+.4, s+.4)), 11),
                        (m.wall((17.2-.4, -13.3), (-18.2+.4, -13.3)), 15)):
        for j in range(count):
            opening(m, wall, wall.length*(j+.5)/count, 16.05, 1.0, 1.05, pane(j, count, 6))
    # Two flat levels on the court, and small estimated roof plant.
    m.box(-.65, -33.9, 14.45, 26.7, 13.8, 4.55, BRICK, top="aaa8a2", bottom=False)
    m.box(-.65, -45.1, 14.45, 26.7, 8.6, 3.55, BRICK, top="b3b1aa", bottom=False)
    m.box(4.6, -34.5, 19, 2.2, 1.7, .5, metal("a8aba9"))
    m.box(-5.2, -45, 18, 1.6, 1.3, .45, metal("a8aba9"))


def cupola(m):
    x, y = 0, -20.2
    paint = floodlit("f2f0e8")
    m.prism(octagon(x, y, 3.05, .3), 19.0, 24.85, paint, cap=False)
    m.prism(octagon(x, y, 3.3, .3), 24.85, 25.15, paint, bottom=True)
    # Balustrade, belvedere and dark red bell roof.
    walk = octagon(x, y, 3.12, .3)
    for f in m.walls(walk):
        f.box(f.length/2, 26.05, f.length, .16, .14, WHITE)
        f.box(f.length/2, 25.25, f.length, .12, .1, WHITE)
        count = round(f.length/.3) if m.detail else 0
        for j in range(count):
            f.panel((j+.5)*f.length/count, 25.35, .12, .7, WHITE, 0)
        if m.detail:
            f.box(0, 25.15, .24, .24, 1.12, WHITE)
        else:
            f.panel(f.length/2, 25.35, f.length, .7, "d9d9d5", 0)
    m.prism(octagon(x, y, 2.3), 25.15, 26.75, paint, cap=WHITE)
    body = octagon(x, y, 2.02)
    m.prism(body, 26.75, 30.25, paint, cap=False)
    for k, f in enumerate(m.walls(body)):
        width = 1.45 if k % 2 == 0 else .7
        opening(m, f, f.length/2, 27.05, width, 2.65, ROOM, .03, 2 if k % 2 == 0 else 1)
        if m.detail:
            for j in (1, 2, 3):
                f.panel(f.length/2, 27.05+j*2.65/4, width, .045, WHITE, .135)
    m.prism(octagon(x, y, 2.2), 30.25, 30.62, paint, bottom=True)
    m.prism(octagon(x, y, 2.48), 30.62, 30.9, WHITE, bottom=True)
    red = metal("8b3737")
    bell = [(2.32, 30.9), (1.98, 31.2), (1.68, 31.8), (1.43, 32.45), (1.02, 32.95), (.38, 33.25)]
    for (r, z), (u, top) in zip(bell, bell[1:]):
        m.prism(octagon(x, y, r), z, top, red, cap=False, roof=octagon(x, y, u))
    m.column(x, y, 33.2, .38, .85, WHITE, 8, .13)
    m.column(x, y, 34.05, .12, 4.25, WHITE, 6, .05)


def panel_bay(m, f, s, width, depth, top, key):
    """One 1970s brick bay with precast bands above a recessed glass base."""
    x, y = f.xy(s, depth/2)
    m.box(x, y, 2.35, width, depth, 1.5, STONE, f.angle, top=False)
    m.box(x, y, 3.85, width, depth, top-5.25, BRICK, f.angle, top=False, bottom=False)
    m.box(x, y, top-1.4, width, depth, 1.2, STONE, f.angle, top=False, bottom=False)
    m.box(x, y, top-.2, width+.12, depth+.06, .2, "7a7063", f.angle, bottom=m.detail)
    f.panel(s-width*.13, 4.0, .45, top-5.5, pane(key, 2), depth+.04)
    count = 7
    for j in range(count):
        tint = pane(key, j, 5)
        if m.detail or tint is ROOM:
            f.panel(s+width*((j+.5)/count-.5), 2.75, .5, .62, tint, depth+.04)


def north_building(m):
    # Precast fins, tall beams and sloping screens recorded in 2016 are gone.
    w, e, s, n = -36.9, 37.2, 25.2, 66.7
    m.box((w+e)/2, (s+n)/2, -1.2, e-w, n-s, 11.1, "655f58", top=GRAVEL, bottom=False)
    for side, f in enumerate((m.wall((e, s+.5), (e, n+.2)), m.wall((w, n+.2), (w, s+.5)))):
        for j in range(5):
            u = f.length*(j+.5)/5
            panel_bay(m, f, u, 7.35, 1.4, 10.1, side*5+j)
        f.box(f.length/2, 9.7, f.length, .8, .2, GRAVEL, .4)
        glazed(m, f, 15, 8+side)
    f = m.wall((e, n), (w, n))
    centre = e-.2
    for i, offset in enumerate((-31.6, -21.4, -11.2, 11.2, 21.4, 31.6)):
        panel_bay(m, f, centre+offset, 9.2, .9, 10.6, 20+i)
    glazed(m, f, 26, 31)
    f = m.wall((w, s), (e, s))
    for i, u in enumerate((6.2, 17.0, f.length-17, f.length-6.2)):
        panel_bay(m, f, u, 9.6, .45, 10.3, 40+i)
    # Glass entry hall and projecting metal canopy facing the plaza.
    m.box(.2, 69.7, 0, 11.4, 5.9, 9.9, clear_glass("7ea9b1"), top=False, bottom=False)
    m.box(.2, 69.75, 9.9, 11.8, 6.2, .42, metal("b7bab7"))
    m.box(-.5, 73.55, 3.6, 8.4, 2.3, .32, metal("c9cbc8"))
    m.box(.2, 67.65, 4.4, 11, 1.7, .25, "d8d3c5")
    f = m.wall((5.95, 72.65), (-5.55, 72.65))
    for j in range(7 if m.detail else 3):
        u = f.length*j/(6 if m.detail else 2)
        f.box(u, 0, .14, .16, 9.9, metal("a5aaa9"))
    for z in ((2.5, 5.0, 7.4) if m.detail else (5.0,)):
        f.box(f.length/2, z, f.length, .14, .1, metal("a5aaa9"))
    for q in (-1.1, 1.1):
        f.panel(f.length/2+q, .1, 1.9, 2.35, PANE, .12)
    m.light(.2, 70.5, 3.3, 8, "ffd59a")
    # Measured roof hatch and low curb. The vent is approximate.
    m.box(22, 46.8, 9.9, 4.8, 5.2, 2.2, metal("9fa19d"), top="c8c8c2")
    for x, y, u, v in ((1, 42, 21, .3), (1, 34, 21, .3), (-9.35, 38, .3, 7.7), (11.35, 38, .3, 7.7)):
        m.box(x, y, 9.9, u, v, .28, "746b5f", bottom=False)
    m.column(-5.5, 36.8, 9.9, .65, .7, metal("c4c5c0"), 10)


def glazed(m, f, count, key):
    """Deep set ground floor glass, only separate rooms glow."""
    pitch = f.length/count
    for j in range(count):
        f.panel((j+.5)*pitch, .15, pitch-.25, 2.15, pane(key, j), .05)


def link(m):
    # A broad upper hall over the east-west path, with narrower throats.
    cx, wide = -.25, 39.5
    m.box(cx, 8.5, 3.8, wide, 26.8, 6.1, BRICK, top=GRAVEL)
    m.box(cx, 4.8, -1.4, wide-1.4, 19.4, 5.2, "685f57", top=False, bottom=False)
    m.box(cx, 20.7, -1.4, wide-1.4, 2.4, 5.2, "685f57", top=False, bottom=False)
    m.box(0, -7.55, -1.4, 27, 5.3, 11.3, "685f57", top=GRAVEL, bottom=False)
    m.box(0, 23.55, -1.4, 28, 3.3, 11.3, "685f57", top=GRAVEL, bottom=False)
    # Glazed throats, with a stone roof band at the same level as the hall.
    for half, a, b in ((13.5, -10, -4.95), (14, 21.95, 25.15)):
        for side in (-1, 1):
            f = m.wall((half, a), (half, b)) if side > 0 else m.wall((-half, b), (-half, a))
            f.panel(f.length/2, 8.7, f.length, 1.2, STONE, .04)
            for j in range(2):
                for z in (.2, 3.0, 5.8):
                    f.panel(f.length*(j+.5)/2, z, f.length/2-.25, 2.6, pane(int(half), side, j, int(z)), .04)
    x0, x1, y0, y1 = cx-wide/2, cx+wide/2, -4.9, 21.9
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    for k, f in enumerate(m.walls(ring)):
        c = f.length/2
        f.box(c, 8.7, f.length+.2, .22, 1.35, STONE, .02, top="6b6257")
        f.box(c, 3.7, f.length+.2, .22, .55, STONE, .02)
        if k % 2:
            for j in range(6):
                f.panel(f.length*(j+.5)/6, 4.5, .55, 3.9, pane(k, j, 3), .05)
    for side in (-1, 1):
        x = cx+side*(wide/2-.7)
        a, b = (x, -4.9), (x, 14.5)
        f = m.wall(a, b) if side > 0 else m.wall(b, a)
        glazed(m, f, 7, 50+side)
        for y in (-4.4, 1.7, 7.8, 13.9, 20.1):
            m.box(cx+side*(wide/2-.4), y, -1.4, .55, .8, 5.1, STONE, top=False, bottom=False)
        m.light(cx+side*10, 17, 3.2, 5, "ffd6a0")


def build(m):
    south_building(m)
    south_roofs(m)
    cupola(m)
    link(m)
    north_building(m)
