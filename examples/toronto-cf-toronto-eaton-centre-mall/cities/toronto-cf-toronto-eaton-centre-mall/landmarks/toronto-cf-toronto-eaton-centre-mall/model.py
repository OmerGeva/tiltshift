"""CF Toronto Eaton Centre: galleria, shops, Yonge parkade and Dundas corner.

Local +Y runs up Yonge Street and +X faces it. Neighbouring towers stay with the map.
"""
from math import asin, cos, sin, pi
from art import (ashlar, brick, curved_glass, glass, metal, pavers, warm)

FOOTPRINT = [
    (-46.1, 43.2), (-46, -64), (-42.3, -64.2), (-37, -66), (-33.3, -68.6), (-30, -72.7), (-28.3, -77.2),
    (-29.2, -87), (-30.8, -87), (-32.7, -91), (-35.6, -94.3), (-39.8, -96.8), (-44.9, -98.5),
    (-45, -163.1), (-23.9, -162.7), (-22.1, -163.4), (1.2, -185.9), (2.3, -188), (2.3, -203.4),
    (9.6, -203.4), (9.6, -209), (30.3, -209), (30.3, -189.2), (29.4, -189.2), (29.4, -171.6),
    (55.4, -171.6), (55.2, -105), (54.2, -97), (54.2, -75), (54.8, -62), (54.3, 43), (50.6, 43),
    (50.6, -31.2), (10.9, -31.2), (10.9, 45.6), (36, 45.6), (40, 56), (49.4, 56.1), (50.5, 98),
    (50, 151), (46.4, 153.6), (46.5, 158.8), (41.5, 168.3), (43.3, 170), (43.3, 179.3), (47.5, 183),
    (48.4, 188), (46.4, 195), (43.3, 196.4), (43, 210.7), (40.3, 212.2), (1.3, 212.3), (17.8, 194),
    (19.2, 190), (17.8, 186.3), (7.8, 177.2), (-35.6, 177.3), (-45.3, 167.6), (-54.6, 167.6),
    (-54.6, 123.7), (-52.2, 115.2), (-15.5, 115.1), (-15.5, 97.3), (-27, 97.3), (-27, 85.4),
    (-15.5, 85.4), (-15.5, 65.6), (-22.7, 65.6), (-22.7, 56.1), (-15.5, 56.1), (-15, 43.3),
]
GROUND = [
    (-47.4, 44.5), (-47.3, -65.2), (-42.5, -65.5), (-37.6, -67.2), (-34.2, -69.6), (-31.1, -73.4), (-29.6, -77.4),
    (-30.1, -82.5), (-33.8, -90.3), (-36.4, -93.3), (-40.3, -95.6), (-46.2, -97.6), (-46.3, -164.4), (-24.1, -164),
    (-22.8, -164.5), (0.1, -186.7), (1, -188.3), (1, -204.7), (8.3, -204.7), (8.3, -210.3), (31.6, -210.3),
    (31.6, -172.9), (56.7, -172.9), (56.5, -104.9), (55.5, -96.9), (55.5, -75), (56.1, -62), (55.6, 44.3),
    (50.4, 44.3), (51.8, 98), (51.3, 151.7), (47.7, 154.3), (47.8, 159.1), (44.6, 165.2), (44.6, 178.7),
    (48.7, 182.3), (49.7, 188.1), (47.5, 195.9), (44.6, 197.2), (44.3, 211.5), (40.6, 213.5), (-1.6, 213.6),
    (16.7, 193.3), (17.8, 190), (16.7, 187.1), (7.3, 178.5), (-36.1, 178.6), (-45.8, 168.9), (-55.9, 168.9),
    (-55.9, 123.5), (-53.2, 113.9), (-28.3, 113.8), (-28.3, 84.1), (-16.8, 84.1), (-16.8, 66.9), (-24, 66.9),
    (-24, 44.6),
]
PLACE = dict(name="CF Toronto Eaton Centre", at=[-79.380837, 43.654183], angle=16.5, group="attraction",
             view=[0, -15, 14, 16.8, 47, 75], detail=150, anchor=[1.85, -60, 30],
             replace=[FOOTPRINT], lot=dict(ground=GROUND, surface="plaza"))

STONE = ashlar("cfc8b8")
BUFF = brick("c4ae88")
RED = brick("9c614c")
WHITE = metal("e6e8e6")
STEEL = metal("d3d9d9")
GREY = metal("8f979b")
DARK = metal("464d52")
ROOF = pavers("b9b6ad")
PALE = pavers("d2d3cf")
DECK = pavers("aaa498")
SHADE = metal("5b5e5f")
GLASS = glass("3e525b")
SHOP = glass("33434b")
TEAL = glass("5c8486")
VAULT = curved_glass("7ea3a4")
ROOM = warm("8f7f69")
LINE = "dcdad2"


def busy(a, b, c=0):
    return (a*7+b*13+c*29+a*b*3) % 19 < 4


def block(m, ring, z, top, wall, roof=ROOF, lip=.9):
    """Solid mass, with a parapet standing around its flat roof."""
    m.prism(ring, z, top, wall, cap=roof)
    if lip and m.detail:
        for f in m.walls(ring):
            if f.length > 3:
                f.box(f.length/2, top, f.length, .4, lip, wall, -.2)


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def glazing(m, f, z, h, floors, pitch, key, tint=GLASS, a=0, b=None, out=.06):
    """One dark sheet with a few occupied rooms and light framing up close."""
    b = f.length if b is None else b
    f.panel((a+b)/2, z, b-a, h, tint, out)
    n = max(1, round((b-a)/pitch))
    w, t = (b-a)/n, h/floors
    for i in range(n):
        for k in range(floors):
            if busy(i, k, key):
                f.panel(a+(i+.5)*w, z+k*t+.35, w*.82, t-.8, ROOM, out+.05)
    if m.detail:
        for i in range(n+1):
            f.panel(min(b-.08, max(a+.08, a+i*w)), z, .16, h, STEEL, out+.1)
        for k in range(floors+1):
            f.panel((a+b)/2, z+k*t-.1, b-a, .2, STEEL, out+.12)


def south_end(x):
    """The office tower at Queen cuts the vault's western side on a diagonal."""
    if x <= 1.2:
        return -177.8-(x+7.2)*8.1/8.4
    return -188 if x < 2.29 else -203.4


def galleria(m):
    body = [(-7.2, -177.8), (1.2, -185.9), (2.3, -188), (2.3, -203.4), (10.9, -203.4), (10.9, 56), (-7.2, 56)]
    m.prism(body, 0, 23, STONE, cap=False)
    r, zc, xc = 10.38, 17.92, 1.85
    half = asin(9.05/r)
    n = 12
    arc = [(xc+r*sin(half*(2*i/n-1)), zc+r*cos(half*(2*i/n-1))) for i in range(n+1)]
    arc[n//2] = (2.3, 28.29)
    for (x, z), (u, w) in zip(arc, arc[1:]):
        s, t = south_end(x), south_end(u)
        if x < 2.3 <= u:
            t = -188
        m.quad((x, s, z), (u, t, w), (u, 56, w), (x, 56, z), VAULT)
        step = 5.2 if m.detail else 26
        y = 55
        while y > -203:
            if y-.3 > max(s, t):
                m.quad((x, y-.3, z+.12), (u, y-.3, w+.12), (u, y, w+.12), (x, y, z+.12), WHITE)
            y -= step
    for i in (2, 4, 6, 8, 10):
        x, z = arc[i]
        s = south_end(x)
        if m.detail or i in (4, 8):
            m.quad((x-.11, s, z+.15), (x+.11, s, z+.15), (x+.11, 56, z+.15), (x-.11, 56, z+.15), WHITE)
    # Queen Street gable, over the entrance hall.
    for (x, z), (u, w) in zip(arc[6:], arc[7:]):
        m.quad((x, -203.4, 23), (u, -203.4, 23), (u, -203.4, w), (x, -203.4, z), GLASS)
    q = m.wall((2.3, -203.4), (10.9, -203.4))
    glazing(m, q, .3, 22.2, 5, 2.15, 3, out=.1)
    m.light(6.5, -205, 4, 9, "ffd49a")
    # Trinity Square and Yonge entrances cross under the vault's north end.
    block(m, rect(-15, 43.3, -7.2, 56), 0, 14, STONE, TEAL, 0)
    w = m.wall((-15, 56), (-15, 43.3))
    glazing(m, w, .3, 13.3, 4, 2.5, 5, TEAL)
    u = m.wall((-7.2, 56), (-7.2, 43.3))
    glazing(m, u, 14.2, 8.6, 3, 2.5, 6, TEAL)
    ring = [(10.9, 45.6), (32, 45.6), (38, 56), (10.9, 56)]
    top = [23, 10, 9, 23]
    p = [(*a, 0) for a in ring]
    q = [(*a, z) for a, z in zip(ring, top)]
    m.quad(*q, TEAL)
    for i in range(4):
        j = (i+1) % 4
        m.quad(p[i], p[j], q[j], q[i], GLASS)
    door = m.wall(ring[1], ring[2])
    door.panel(door.length/2, .3, 9, 3.6, warm("a18d70"), .1)
    m.light(37, 49, 4, 10, "ffd49a")
    m.light(-18, 49.5, 3.5, 8, "ffd49a")
    if m.detail:
        for i in range(1, 9):
            t = i/9
            zt = 23-13.4*t+.1
            m.beam((10.9+21.1*t, 45.6, zt), (10.9+27.1*t, 56, zt), .14, WHITE, 4)


def west(m):
    """Offices over shops facing Trinity Square, James Street and Albert Street."""
    north = [(-38, -41.9), (-15.2, -41.9), (-15.2, -77.1), (-7.2, -77.1), (-7.2, 43.3), (-23.9, 43.3),
             (-23.9, 33.7), (-38, 33.7)]
    block(m, north, 0, 25, STONE)
    block(m, rect(-43.5, -41.9, -38, 43.2), 0, 17, STONE)
    block(m, rect(-38, 33.7, -23.9, 43.2), 0, 17, STONE)
    block(m, rect(-46.1, -41.9, -43.5, 43.1), 0, 7, GREY, GREY, 0)
    link = [(-45.5, -64), (-42.3, -64.2), (-37, -66), (-33.3, -68.6), (-30, -72.7), (-28.3, -77.2),
            (-15.2, -77.2), (-15.2, -41.9), (-45.5, -41.9)]
    block(m, link, 0, 16.5, STONE)
    south = [(-44.9, -105), (-15, -105), (-15, -87), (-30.8, -87), (-32.7, -91), (-35.6, -94.3),
             (-39.8, -96.8), (-44.9, -98.5)]
    block(m, south[::1], 0, 15, STONE)
    block(m, rect(-15, -105, -7.2, -77.1), 0, 22.5, STONE, ROOF, 0)
    main = [(-41.3, -163.1), (-23.9, -162.7), (-22.1, -163.4), (-7.2, -177.8), (-7.2, -105), (-41.3, -105)]
    block(m, main, 0, 25, STONE)
    block(m, rect(-45, -163.1, -41.3, -105), 0, 7.5, GREY, GREY, 0)
    # Long horizontal office windows on the quiet west side.
    a = m.wall((-43.5, 43.2), (-43.5, -41.9))
    for k in range(2):
        glazing(m, a, 8.3+k*4.4, 2.5, 1, 5.3, 11+k, a=2, b=a.length-2)
    a = m.wall((-38, 33.7), (-38, -41.9))
    glazing(m, a, 18.6, 4.4, 1, 5, 14, a=2, b=a.length-2)
    a = m.wall((-41.3, -105), (-41.3, -163.1))
    for k in range(3):
        glazing(m, a, 9+k*5, 2.7, 1, 5.3, 17+k, a=2, b=a.length-2)
    a = m.wall((-46.1, 43.1), (-46.1, -41.9))
    glazing(m, a, .6, 4.4, 1, 6, 21, SHOP, 2, a.length-2)
    a = m.wall((-45, -105), (-45, -163.1))
    glazing(m, a, .6, 4.6, 1, 6, 23, SHOP, 2, a.length-2)
    for i in range(3):
        a = m.wall([(-37, -66), (-33.3, -68.6), (-30, -72.7)][i], [(-42.3, -64.2), (-37, -66), (-33.3, -68.6)][i])
        a = m.wall(a.b, a.a)
        a.panel(a.length/2, 1, a.length-.8, 11, GLASS, .08)
    # Glazed barrel roof over the Albert Street doors.
    n, y0, y1 = 8, -87, -77.2
    yc, r = (y0+y1)/2, (y1-y0)/2
    pts = [(yc-r*cos(pi*i/n), 14.6+r*sin(pi*i/n)) for i in range(n+1)]
    for (y, z), (v, w) in zip(pts, pts[1:]):
        m.quad((-29.2, y, z), (-15, y, z), (-15, v, w), (-29.2, v, w), VAULT)
        if m.detail:
            for x in (-29.2, -25.7, -22.2, -18.7, -15.2):
                m.beam((x, y, z+.05), (x, v, w+.05), .13, WHITE, 4)
        m.tri((-29.2, yc, 14.6), (-29.2, y, z), (-29.2, v, w), GLASS)
    f = m.wall((-29.2, y1), (-29.2, y0))
    glazing(m, f, .2, 14.4, 5, 1.96, 25, TEAL, out=0)
    f.panel(f.length/2, .3, 7, 3, warm("a18d70"), .3)
    m.light(-33, yc, 4, 10, "ffd49a")
    # Plant rooms and the row of cooling fans.
    block(m, rect(-15.2, -67.1, -7.4, -41.7), 25, 30.5, GREY, ROOF, 0)
    block(m, rect(-35.1, -41.8, -10.1, -30.1), 25, 34.5, STONE, SHADE, 1.1)
    for x in (-31.6, -25.6, -19.6, -13.6):
        m.column(x, -36, 34.5, 2.5, 1.1, STEEL, 14 if m.detail else 8, cap=DARK)
    for x, y, w, d, h in ((-31, 20, 6, 9, 2.6), (-18, 24, 8, 4, 2), (-17, 0, 5, 12, 2.2), (-31, -125, 7, 13, 2.7),
                          (-15, -128, 8, 15, 3.1), (-27, -148, 11, 6, 2.4), (-13, -153, 6, 7, 3), (-34, -112, 7, 4, 1.8)):
        m.box(x, y, 25, w, d, h, STEEL, bottom=False)
        if m.detail:
            m.box(x+w*.2, y+d*.2, 25+h, w*.4, d*.4, .7, GREY, bottom=False)
    if m.detail:
        for y in range(-158, -108, 9):
            m.box(-37.5, y, 25, 4.6, 6, 2.4, WHITE, bottom=False)
        m.beam((-24, -120, 26), (-24, -143, 26), .5, WHITE, 6)
        m.beam((-24, -143, 26), (-12, -146, 26), .5, WHITE, 6)


def parkade(m):
    """Open parking decks behind the shops, with a spiral ramp at the north end."""
    deck = [(10.9, -189.2), (29.4, -189.2), (29.4, -171.6), (51.6, -171.6), (51.6, -110.7), (49.7, -110.7),
            (49.7, -97), (45.5, -97), (45.5, -74.7), (50.9, -74.7), (50.9, -31.2), (10.9, -31.2)]
    block(m, deck, 0, 25, STONE, DECK, 1.1)
    for a, b in (((51.6, -171.6), (51.6, -110.7)), ((50.9, -74.7), (50.9, -31.2))):
        f = m.wall(a, b)
        for z in (13.1, 17.1, 21.1):
            f.panel(f.length/2, z, f.length-1.2, 2.3, SHADE, .08)
    # The Queen Street hall, beside the heritage block on the corner.
    block(m, rect(9.6, -209, 30.3, -189.2), 0, 15, STONE)
    f = m.wall((9.6, -209), (30.3, -209))
    glazing(m, f, .5, 5.2, 1, 3.4, 31, SHOP, .8, f.length-.8)
    glazing(m, f, 7, 6.4, 2, 3.4, 33, GLASS, 1.5, f.length-1.5)
    m.light(20, -211, 4, 11, "ffd49a")
    m.box(17, -199, 15, 6, 7, 2.3, STEEL, bottom=False)
    # Ramp drum.
    n = 24 if m.detail else 12
    m.column(33, -47, 25, 8.6, 1.5, STONE, n, cap=DECK)
    m.column(33, -47, 26.5, 4.2, 1.5, STONE, n, cap=DARK)
    for x, y, w, d, h in ((14.5, -86, 4.5, 11, 3.2), (14.5, -121, 4.2, 9, 3), (46.6, -60, 6, 8, 3.4),
                          (14.5, -168, 4, 9, 2.6), (47.5, -129, 5, 5, 3.4)):
        m.box(x, y, 25, w, d, h, STONE, top=ROOF, bottom=False)
    for i, y in enumerate(range(-178, -62, 19)):
        x = 30 if y > -170 else 20
        m.light(x, y, 29.5, 12, "ffb45f")
        if m.detail:
            m.beam((x, y, 25), (x, y, 30.6), .1, GREY, 4)
            m.box(x, y, 30.5, 1.8, .4, .2, STEEL)
    if m.detail:
        for x in (22, 38):
            for i in range(32):
                y = -167+i*3
                m.quad((x-4.5, y, 25.05), (x+4.5, y, 25.05), (x+4.5, y+.16, 25.05), (x-4.5, y+.16, 25.05), LINE)
        for x, i, c in ((19.8, 4, "7c8791"), (24, 11, "b8bcbc"), (35.7, 7, "594f4d"), (40, 19, "c9c9c5"),
                        (19.8, 23, "3f4b58"), (40, 27, "8a4a42")):
            y = -167+i*3+1.6
            m.box(x, y, 25.25, 4.3, 1.8, .75, metal(c))
            m.box(x-.2, y, 26, 2.3, 1.6, .55, SHOP)


# South to north: y0, y1, front, back, height, wall, style.
SHOPS = [
    (-171.6, -160.2, 55.4, 51.6, 11.5, RED, "arch"), (-160.2, -143.5, 55.4, 51.6, 12, BUFF, "arch"),
    (-143.5, -127.5, 55.4, 51.6, 12, WHITE, "glass"), (-127.5, -110.7, 55.3, 51.6, 12, BUFF, "arch"),
    (-110.7, -97, 55.1, 49.7, 14, STONE, "glass"), (-97, -74.7, 54.1, 45.5, 16.5, GREY, "glass"),
    (-74.7, -62, 54.2, 50.9, 14, WHITE, "glass"), (-62, -46.5, 54.8, 50.9, 10.5, RED, "arch"),
    (-46.5, -31.2, 54.8, 50.9, 10.5, BUFF, "gate"), (-31.2, -12, 54.4, 50.6, 10.5, STONE, "arch"),
    (-12, 6.9, 54.4, 50.6, 10.5, GREY, "glass"), (6.9, 30.6, 54.2, 50.6, 11.5, STONE, "glass"),
    (30.6, 43, 54, 50.6, 9.5, WHITE, "glass"),
]


def yonge(m):
    """Shallow two-storey shopfronts with changing materials along Yonge Street."""
    for j, (y0, y1, x1, x0, h, wall, style) in enumerate(SHOPS):
        block(m, rect(x0, y0, x1, y1), 0, h, wall, ROOF, .7)
        f = m.wall((x1, y0), (x1, y1))
        n = max(2, round(f.length/5.4))
        w = f.length/n
        if style == "gate":
            f.panel(f.length/2, .1, 11, 4.2, DARK, .1)
            f.panel(f.length/2, 3.7, 10, .35, ROOM, .18)
            glazing(m, f, 6, 3.7, 2, 2.6, 43, GLASS, 1.2, f.length-1.2)
            m.light(x1+1, (y0+y1)/2, 4, 9, "ffd49a")
        else:
            glazing(m, f, .5, 3.7, 1, w, 45+j, SHOP, .6, f.length-.6)
            if style == "arch":
                for i in range(n):
                    s = (i+.5)*w
                    tint = ROOM if busy(i, j, 5) else GLASS
                    if m.detail:
                        f.arch(s, 5.8, w*.62, h-7.2, tint, .08, 8)
                        f.panel(s, 5.8, .14, h-7.4, STEEL, .16)
                        f.panel(s, 5.8+(h-7.2)*.5, w*.6, .14, STEEL, .17)
                    else:
                        f.panel(s, 5.8, w*.6, h-7.5, tint, .08)
            else:
                glazing(m, f, 5.8, h-7, 1 if h < 13 else 2, w/2, 61+j, TEAL, .9, f.length-.9)
        f.box(f.length/2, 4.55, f.length-.6, .5, .75, DARK, .25)
        if m.detail:
            for i in (0, n) if style == "gate" else range(n+1):
                f.box(min(f.length-.3, max(.3, i*w)), .1, .5, .3, h-.2, wall, .12)
            f.box(f.length/2, h-.5, f.length, .5, .35, STEEL, .2)
        if j % 2 == 0:
            m.light(x1+1.2, (y0+y1)/2, 3.5, 7, "ffd8a6")
    # Repeating white frames that climb past the parking decks.
    for y0, y1, x in ((-170.5, -111.5, 54.4), (-73.5, -32, 53.6)):
        n = round((y1-y0)/8.3)
        for i in range(n+1):
            y = y0+(y1-y0)*i/n
            m.box(x, y, 12, .38, .38, 13.6, WHITE, bottom=False)
            if m.detail:
                m.beam((x, y, 25), (51.2, y, 25), .16, WHITE, 4)
                m.beam((x, y, 18.6), (51.2, y, 18.6), .16, WHITE, 4)
                if i < n:
                    v = y0+(y1-y0)*(i+1)/n
                    m.beam((x, y, 18.6), (x, v, 25.3), .09, WHITE, 4)
        for z in (18.6, 25.3):
            m.box(x, (y0+y1)/2, z, .34, y1-y0, .34, WHITE)
    # Blank vertical marker over the parking entrance.
    a, b, c = (53, -88, 0), (50.6, -85.2, 0), (50.6, -90.8, 0)
    for x, y, _ in (a, b, c):
        m.beam((x, y, 16.5), (x, y, 34), .2, WHITE, 5)
    for i in range(5 if m.detail else 2):
        z = 18+i*(3.8 if m.detail else 15.4)
        for p, q in ((a, b), (b, c), (c, a)):
            m.beam((*p[:2], z), (*q[:2], z), .12, WHITE, 4)
    f = m.wall((53, -88), (50.6, -85.2))
    f.panel(f.length/2, 19, 3, 14, GREY, .3)
    f = m.wall((50.6, -90.8), (53, -88))
    f.panel(f.length/2, 19, 3, 14, GREY, .3)


STORE = [
    (-15.5, 56), (49.4, 56), (49.8, 139.9), (49.6, 151), (46.4, 153.6), (46.5, 158.8), (41.5, 168.3),
    (36.5, 163.6), (28, 159.5), (24.5, 159.5), (6.9, 177.2), (-35.6, 177.3), (-45.3, 167.6), (-54.6, 167.6),
    (-54.6, 123.7), (-52.2, 115.2), (-15.5, 115.2),
]


def store(m):
    """Former department store north of the galleria."""
    block(m, STORE, 0, 36, WHITE, PALE, 0)
    upper = [(-13, 64), (38, 64), (42, 65.6), (43.5, 69.5), (43.5, 152), (41, 159), (28, 157.5), (23.8, 157.5),
             (14.5, 167), (-54, 167), (-54, 124.4), (-13, 124.4)]
    block(m, upper, 36, 40, WHITE, PALE, .7)
    block(m, rect(-38.6, 124.4, -13.6, 167), 40, 48, STONE, ROOF, 1)
    for x in (-23.5, -17.6):
        for y in (130.5, 136.4):
            m.column(x, y, 48, 2.5, 1, STEEL, 14 if m.detail else 8, cap=DARK)
    # Yonge front: smooth pale panels, a glazed base and tall inset windows.
    f = m.wall((49.4, 56), (49.8, 139.9))
    glazing(m, f, .5, 5, 1, 5.2, 71, SHOP, 1, f.length-1)
    f.box(f.length/2, 6, f.length-1, 1.4, .5, DARK, .7)
    for j, (a, b) in enumerate(((3, 19), (24, 36), (41, 58), (63, 80))):
        glazing(m, f, 8.4, 12.8, 3, 4, 73+j, TEAL, a, b, .1)
        glazing(m, f, 24.4, 8, 2, 4, 81+j, GLASS, a, b, .1)
    if m.detail:
        for i in range(1, 16):
            f.panel(i*f.length/16, 6.8, .1, 28.8, STEEL, .05)
        for z in (7.6, 22.4, 34.6):
            f.panel(f.length/2, z, f.length, .2, STEEL, .07)
    for i in range(4):
        m.light(51.5, 66+i*21, 4, 9, "ffe0b4")
    # Open steel canopy lattice along the pavement.
    for y in range(60, 140, 8 if m.detail else 26):
        m.box(50.35, y, 7, .22, .22, 4.4, WHITE)
        if m.detail:
            m.beam((49.8, y, 11.4), (50.4, y+8, 7.4), .08, WHITE, 4)
    m.box(50.35, 98, 11.3, .3, 80, .3, WHITE)
    # South face above the entrances, west face to Trinity Square.
    f = m.wall((-15.5, 56), (49.4, 56))
    f.panel(17, 29.5, 24, 4.2, GLASS, .08)
    f = m.wall((-15.5, 115.2), (-15.5, 56))
    glazing(m, f, 15.2, 9, 2, 4.9, 87, TEAL, 5, f.length-5)
    glazing(m, f, 26.5, 6.5, 1, 4.9, 89, GLASS, 5, f.length-5)
    f = m.wall((-54.6, 167.6), (-54.6, 123.7))
    glazing(m, f, 12, 3, 1, 5.5, 91, GLASS, 3, f.length-3)
    glazing(m, f, 24, 3, 1, 5.5, 92, GLASS, 3, f.length-3)
    f = m.wall((-52.2, 115.2), (-15.5, 115.2))
    glazing(m, f, 18, 3.2, 1, 5.2, 93, GLASS, 3, f.length-3)
    block(m, rect(-22.7, 56.1, -15.5, 65.6), 0, 12.5, GREY, ROOF, .6)
    block(m, rect(-27, 85.4, -15.5, 97.3), 0, 12.5, GREY, ROOF, .6)
    # Two square skylights and scattered plant.
    for x, y in ((8, 109), (-4, 146)):
        m.box(x, y, 40, 14, 14, .7, WHITE, top=TEAL, bottom=False)
        if m.detail:
            for i in range(-2, 3):
                m.box(x+i*2.6, y, 40.7, .16, 14, .14, WHITE, bottom=False)
                m.box(x, y+i*2.6, 40.7, 14, .16, .13, WHITE, bottom=False)
    for x, y, w, d, h in ((24, 134, 15, 4, 2.6), (12, 88, 12, 4, 2.6), (32, 104, 7, 4, 2.4), (-2, 162, 11, 3, 2.4),
                          (36, 145, 3, 3, 1.6), (34, 80, 2.6, 2.6, 1.5)):
        m.box(x, y, 40, w, d, h, STEEL, bottom=False)
        if m.detail:
            m.beam((x+w/2, y, 41), (x+w/2+4, y+1.5, 41), .55, WHITE, 6)


def dundas(m):
    """Glass atrium, curved corner shop and white media tower at Yonge and Dundas."""
    step = [(24.5, 159.5), (28, 159.5), (36.5, 163.6), (41.5, 168.3), (43.3, 170), (43.3, 179.3), (47.5, 183),
            (48.4, 188), (46.4, 195), (43.3, 196.4), (43, 210.7), (40.3, 212.2), (1.3, 212.3), (17.8, 194),
            (19.2, 190), (17.8, 186.3), (7.8, 177.2), (6.9, 177.2)]
    block(m, step, 0, 14, WHITE, ROOF, .8)
    hi = [(6.9, 177.2), (26.3, 157.7)]
    mid = [(16, 186.3), (35.3, 166.7)]
    low = [(25, 195.2), (42.6, 177.5)]
    for (a, b), (c, d), z, w in ((hi, mid, 26.2, 22.8), (mid, low, 18.4, 16.6)):
        m.quad((*b, z), (*d, w), (*c, w), (*a, z), TEAL)
        for p, q, s, t in ((c, d, w, w), (d, b, w, z), (a, c, z, w)):
            m.quad((*q, 14), (*p, 14), (*p, s), (*q, t), GLASS)
        if m.detail:
            for i in range(9):
                t = i/8
                p = [a[k]+(b[k]-a[k])*t for k in (0, 1)]
                q = [c[k]+(d[k]-c[k])*t for k in (0, 1)]
                m.beam((*p, z+.1), (*q, w+.1), .11, WHITE, 4)
            for t in (.33, .67):
                p = [a[k]+(c[k]-a[k])*t for k in (0, 1)]
                q = [b[k]+(d[k]-b[k])*t for k in (0, 1)]
                h = z+(w-z)*t+.1
                m.beam((*p, h), (*q, h), .11, WHITE, 4)
    ring = step[4:13]
    for j, (a, b) in enumerate(zip(ring, ring[1:])):
        f = m.wall(a, b)
        if f.length < 3:
            continue
        glazing(m, f, .4, 4.2, 1, 3, 101+j, SHOP, .2, f.length-.2)
        f.box(f.length/2, 5, f.length, .7, .5, DARK, .35)
        glazing(m, f, 6.6, 6, 2, 3, 111+j, TEAL, .4, f.length-.4)
    for x, y in ((45.5, 176), (50, 189), (45, 204), (30, 214), (14, 214)):
        m.light(x, y, 4, 8, "ffe3bd")
    for x, y in ((14, 205), (27, 206)):
        m.box(x, y, 14, 8, 4, 2.2, STEEL, bottom=False)
    # Media tower: open steel ring around the corner, screens left blank.
    legs = [(38, 185), (41.5, 181.6), (45.4, 182), (47.3, 188), (45.4, 194), (41.5, 194.4), (38, 191)]
    r = .3 if m.detail else .36
    for p in legs:
        m.beam((*p, 13.8), (*p, 57.6), r, WHITE, 5 if m.detail else 3)
    levels = [16+i*5.2 for i in range(9)] if m.detail else [16, 26.4, 36.8, 47.2, 57.3]
    for k, z in enumerate(levels):
        for i, (p, q) in enumerate(zip(legs, legs[1:])):
            m.beam((*p, z), (*q, z), .2, WHITE, 4 if m.detail else 3)
            if m.detail and k < 8:
                u, v = (p, q) if (i+k) % 2 else (q, p)
                m.beam((*u, z), (*v, z+5.2), .12, WHITE, 3)
    for i in (1, 2, 3, 4):
        f = m.wall(legs[i], legs[i+1])
        f.panel(f.length/2, 21.4, f.length-.2, 14.6, SHADE, .4)
        f.panel(f.length/2, 21.4, f.length-.2, .3, STEEL, .5)


def build(m):
    galleria(m)
    west(m)
    parkade(m)
    yonge(m)
    store(m)
    dundas(m)
