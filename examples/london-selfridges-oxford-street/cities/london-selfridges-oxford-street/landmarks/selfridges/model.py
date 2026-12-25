"""Selfridges, the island block between Orchard Street and Duke Street, London.

The plan follows a generalized OS outline. Every height is an estimate.
Sign faces are blank and the 1931 entrance sculpture is left out.
"""
from math import hypot
from art import ashlar, glass, lit, metal, warm

FRONT, BACK = -57.9, -4.6
SW, SE = (-71.8, FRONT), (80.8, FRONT)
NE, NW = (74.9, BACK), (-76.7, BACK)
STORE = [SW, SE, NE, NW]
BLOCK = [SW, SE, (66.8, 68), (56.1, 65.4), (5.1, 61.6), (1.3, 54.2),
         (-37.1, 51.4), (-45.4, 49.3), (-45.9, 56.1), (-82.2, 54.7)]

PLACE = dict(name="Selfridges", at=[-0.15282, 51.51466], angle=10.587,
             group="attraction", view=[4, -36, 9, 17.8, 59, -22],
             detail=60, replace=[BLOCK],
             lot=dict(ground=[(-73, -59.1), (82.1, -59.1), (67.9, 69.4), (56, 66.6),
                              (4.4, 62.8), (.6, 55.4), (-37.2, 52.6), (-44.7, 51),
                              (-44.8, 57.3), (-83.5, 55.9)], surface="plaza"))

STONE = ashlar("ddd3bf")
PALE = ashlar("ebe3d2")
SHADE = ashlar("bfb29b")
BRONZE = metal("38302c")
FRAME = metal("4d423b")
PANE = glass("60757a")
SHOP = glass("35434a")
ROOF = "8b8c89"
DECK = "a3a29b"
PLANT = "8f9493"
GLOW = warm("f0cf98")
FLAG = "e3bd35"

LEDGE, SPRING, ATTIC, EAVES, PARAPET = 6.4, 20.3, 21.9, 25.1, 27.5
FLOORS = ((6.75, 4.35), (11.55, 3.95), (15.95, 3.7))


def inset(ring, d):
    """Move every side of a counterclockwise ring inward by d metres."""
    lines = []
    for (x, y), (u, v) in zip(ring, ring[1:] + ring[:1]):
        r = hypot(u-x, v-y)
        nx, ny = -(v-y)/r, (u-x)/r
        lines.append((nx, ny, nx*x+ny*y+d))
    out = []
    for (a, b, c), (d1, e, f) in zip(lines[-1:] + lines[:-1], lines):
        k = a*e-b*d1
        out.append(((c*e-b*f)/k, (a*f-c*d1)/k))
    return out


def bays(face, front):
    """Bay centres, bay width and column stations along one classical front."""
    if front:
        half, end, pier, gap = face.length/2, 3.8, 2.8, 9.4
        w = (half-end-pier-gap)/9
        left = [end+w*(i+.5) for i in range(9)]
        right = [face.length-s for s in left[::-1]]
        cols = [end+w*i for i in range(1, 9)]
        cols += [face.length-s for s in cols[::-1]] + [half-3.9, half+3.9]
        piers = [(end/2, end), (face.length-end/2, end),
                 (half-gap-pier/2, pier), (half+gap+pier/2, pier)]
        return left+right, w, cols, piers
    end = 3.8
    w = (face.length-2*end)/7
    return ([end+w*(i+.5) for i in range(7)], w, [end+w*i for i in range(1, 7)],
            [(end/2, end), (face.length-end/2, end)])


def ionic(m, face, s):
    x, y = face.xy(s, -.98)
    if not m.detail:
        m.column(x, y, LEDGE, .9, SPRING-LEDGE, PALE, 6, .8, cap=False)
        return
    face.box(s, LEDGE, 2.02, 1.9, .38, STONE, -.98)
    m.column(x, y, LEDGE+.38, 1.02, .42, PALE, 12, .88, cap=False)
    m.column(x, y, LEDGE+.8, .86, 11.75, PALE, 12, .76, cap=False)
    m.column(x, y, 18.95, .8, .5, SHADE, 12, .95, cap=False)
    face.box(s, 19.45, 2.0, 1.6, .85, PALE, -.98, top=False)
    for t in (-.88, .88):
        face.box(s+t, 19.0, .52, 1.75, .8, STONE, -.98, top=False)


def bay(m, face, s, w, k, side):
    """Three storeys of bronze-framed windows between two columns."""
    clear = w-2.05
    for f, (z, h) in enumerate(FLOORS):
        key = (k*7+f*5+side*3+k*f) % 11
        on = key < 4
        if m.detail:
            face.panel(s, z, clear*.5, h, GLOW if on else PANE, -1.62)
            for t in (-1, 1):
                face.panel(s+t*clear*.39, z, clear*.18, h,
                           GLOW if key in (0, 3) else PANE, -1.62)
                face.box(s+t*clear*.275, z, .17, .3, h, FRAME, -1.6, top=False)
            face.box(s, z+h, clear, .42, .3, FRAME, -1.55)
            face.panel(s, z+h*.74, clear*.96, .11, BRONZE, -1.55)
        else:
            face.panel(s, z, clear*.9, h, PANE, -1.62)
            if on:
                face.panel(s, z, clear*.5, h, GLOW, -1.5)
    # Stone reveal beside every column, seen obliquely from the street.
    if m.detail:
        for t in (-1, 1):
            face.box(s+t*(clear/2+.18), LEDGE, .36, .9, SPRING-LEDGE, SHADE, -1.35, top=False)


def attic(m, face, stations, w, cols, side):
    for k, s in enumerate(stations):
        on = (k*5+side*4) % 9 < 2
        if m.detail:
            face.box(s, ATTIC+.42, 2.75, .22, 2.25, PALE, -.36)
            face.panel(s, ATTIC+.62, 2.2, 1.8, GLOW if on else PANE, -.2)
            face.panel(s, ATTIC+.62, .12, 1.8, FRAME, -.16)
            for t in (-1, 1):
                face.panel(s+t*w*.31, ATTIC+.62, .85, 1.8, PANE, -.41)
            for i in range(6):
                face.box(s+w*(i-2.5)/6, EAVES-.12, .48, .95, .42, PALE, .2, top=False)
        else:
            face.panel(s, ATTIC+.62, w*.72, 1.8, PANE, -.41)
            if on:
                face.panel(s, ATTIC+.62, 2.2, 1.8, GLOW, -.3)
    if m.detail:
        for s in cols:
            face.box(s, ATTIC+.55, 1.15, .4, 1.95, PALE, -.3)
            face.box(s, ATTIC+.85, .72, .16, 1.35, SHADE, -.06)
            face.box(s, 26.35, 1.5, .5, 1.55, PALE, -.3)


def arcade(m, face, stations, w, side):
    for k, s in enumerate(stations):
        on = (k*3+side*2) % 5 < 3
        face.panel(s, .55, w-1.55, 4.25, SHOP, .04)
        if on:
            face.panel(s, .75, w-2.3, 2.75, GLOW, .08)
        if m.detail:
            face.panel(s, 3.72, w-1.6, .85, BRONZE, .11)  # blank fascia
            face.panel(s, .55, .1, 3.2, BRONZE, .12)
            face.box(s+w/2, 0, 1.18, .42, .62, SHADE, .08)
            face.box(s+w/2, 4.55, 1.22, .38, .5, PALE, .08)


def entrance(m, face):
    """Deep loggia, two free columns, a bronze screen and the long canopy."""
    c = face.length/2
    for i in range(5):
        s = c+(i-2)*3.55
        for f, (z, h) in enumerate(FLOORS):
            on = (i*3+f*4) % 7 < 3
            if m.detail or on:
                face.panel(s, z+.2, 2.75, h-.25, GLOW if on else PANE, -5.24)
            if m.detail:
                face.box(s, z+h, 3.3, .3, .26, FRAME, -5.15)
        if m.detail and i < 4:
            face.box(s+1.775, LEDGE, .34, .5, 13.4, FRAME, -5.1, top=False)
    face.box(c, LEDGE, 5.1, 2.2, 1.1, STONE, -2.7)  # plain plinth, no sculpture
    face.panel(c, .3, 17.4, 4.3, SHOP, .04)
    for i in range(5):
        s = c+(i-2)*3.5
        face.panel(s, .3, 2.5, 3.1, GLOW, .09)
        if m.detail:
            face.panel(s, .3, .11, 3.1, BRONZE, .14)
            face.box(s+1.75, .1, .5, .4, 4.4, BRONZE, .1, top=False)
    face.box(c, 4.75, 20.7, 2.9, .95, BRONZE, 1.45)
    if m.detail:
        for i in range(24):
            face.panel(c+(i-11.5)*.84, 4.95, .27, .52, lit("ffd48c"), 2.94)
        for i in range(5):
            x, y, z = face.pt(c+(i-2)*4.6, 5.7, 2.55)
            m.wire((x, y, z), face.pt(c+(i-2)*4.6, 8.7, -.05), .045, FRAME)
    else:
        for i in range(6):
            face.panel(c+(i-2.5)*3.4, 4.95, .75, .52, lit("e2b97c"), 2.94)
    m.light(*face.xy(c, 1.7), 4.1, 9, "ffcf90")


def store(m):
    faces = m.walls(STORE)
    m.prism(STORE, 0, 5.45, STONE, cap=False)
    m.prism(inset(STORE, -.32), 5.45, LEDGE, PALE, bottom=True)
    # The upper wall stands behind the columns and folds back at the loggia.
    a, b, c, d = inset(STORE, 1.7)
    mid = (SW[0]+SE[0])/2
    y = FRONT+5.3
    core = [a, (mid-9.4, a[1]), (mid-9.4, y), (mid+9.4, y), (mid+9.4, b[1]), b, c, d]
    m.prism(core, LEDGE, SPRING, BRONZE, cap=False)
    for side, face in ((0, faces[0]), (1, faces[1]), (3, faces[3])):
        stations, w, cols, piers = bays(face, side == 0)
        arcade(m, face, stations, w, side)
        for k, s in enumerate(stations):
            bay(m, face, s, w, k, side)
        for s in cols:
            ionic(m, face, s)
        for s, wide in piers:
            face.box(s, LEDGE, wide, 1.9, SPRING-LEDGE, STONE, -.95, top=False)
            if m.detail:
                face.box(s, 19.35, wide+.24, 2.0, .95, PALE, -.95, top=False)
                face.box(s, LEDGE, wide+.2, 2.0, .8, PALE, -.95)
        if side == 0:
            for t in (-1, 1):  # stone cheeks of the loggia
                face.box(face.length/2+t*9.6, LEDGE, .5, 4.4, SPRING-LEDGE, STONE, -3.1, top=False)
        attic(m, face, stations, w, cols, side)
    faces[2].panel(faces[2].length/2, LEDGE, faces[2].length-3.5, SPRING-LEDGE, SHADE, -1.6)
    m.prism(inset(STORE, .1), SPRING, 21.45, STONE, bottom=True)
    m.prism(inset(STORE, -.18), 21.45, ATTIC, PALE, bottom=m.detail)
    m.prism(inset(STORE, .48), ATTIC, EAVES, STONE, cap=False)
    m.prism(inset(STORE, .3), EAVES, 25.55, SHADE, cap=False, roof=inset(STORE, -.75))
    m.prism(inset(STORE, -.95), 25.55, 26.3, PALE, bottom=True)
    outer, inner = inset(STORE, .15), inset(STORE, .8)
    m.sides(outer, 26.3, outer, PARAPET, STONE)
    m.sides(inner[::-1], 26.3, inner[::-1], PARAPET, SHADE)
    m.cap(outer, PARAPET, PALE, holes=[inner])
    m.cap(inner, 26.33, DECK)
    entrance(m, faces[0])


def flags(m):
    face = m.wall(SW, SE)
    stations = bays(face, True)[0]
    c = face.length/2
    for s in stations+[c-6.5, c, c+6.5]:
        x, y = face.xy(s, -.9)
        m.wire((x, y, 26.3), (x, y, 34), .07, "dfe0dc")
        q = [(x, y, 31.9), (x+1.5, y+.35, 31.6), (x+1.5, y+.35, 33.1), (x, y, 33.6)]
        m.quad(*q, FLAG)
        m.quad(*q[::-1], FLAG)


def roofscape(m):
    """Set-back plant rooms and rooflights. Layout and heights estimated."""
    for x, y, w, d, h in ((-49, -29, 24, 17, 3.5), (56, -28, 23, 18, 3.5), (4, -20, 38, 15, 4.1)):
        m.box(x, y, 26.33, w, d, h, SHADE, top=ROOF, bottom=False)
        if m.detail:
            for i in range(4):
                m.box(x+(i-1.5)*w*.22, y, 26.33+h, w*.13, d*.5, .8, PLANT, bottom=False)
    for x in (-24, 32):
        m.box(x, -31, 26.33, 13, 18, 1.1, FRAME, top=PANE, bottom=False)
        if m.detail:
            for i in range(5):
                m.box(x, -38+i*3.5, 27.43, 13, .16, .12, PLANT, bottom=False)


def windows(m, face, n, floors, w, h, seed, a=2, b=None, every=7):
    """Dark panes merge into bays at a distance, while occupied rooms stay put."""
    b = b or face.length-2
    step = (b-a)/n
    zs = list(floors)
    for i in range(n):
        s = a+step*(i+.5)
        if not m.detail:
            face.panel(s, zs[0], step*w, zs[-1]+h-zs[0], SHOP, .05)
        for f, z in enumerate(zs):
            on = (i*5+f*3+i*f+seed) % every == 0
            if m.detail or on:
                face.panel(s, z, step*w, h, GLOW if on else PANE, .06 if m.detail else .12)


def shell(m, ring, z, top, wall, coping=PALE):
    m.prism(ring, z, top, wall, cap=False)
    m.prism(inset(ring, -.12), top, top+.7, coping, cap=ROOF)
    return m.walls(ring)


def duke_street(m):
    """The dark, glazed link of 2018 and the plainer stone range to its north."""
    link = [(30, BACK), (73.7, BACK), (72.1, 9.8), (30, 9.8)]
    walls = shell(m, link, 0, 16.4, BRONZE, BRONZE)
    f = walls[1]
    for i in range(4):
        s = f.length*(i+.5)/4
        face_w = f.length/4-.55
        f.panel(s, .4, face_w, 7.6, GLOW if i in (1, 2) else SHOP, .06)
        f.panel(s, 8.8, face_w, 6.9, PANE, .06)
    for i in range(5):
        f.box(.3+(f.length-.6)*i/4, 0, .4 if i % 4 else 1.1, .7, 16.4, FRAME, .3)
    f.box(f.length/2, 8.0, f.length, .9, .7, BRONZE, .4)
    ring = [(5.1, 9.8), (73.25, 9.8), (66.8, 68), (56.1, 65.4), (5.1, 61.6)]
    walls = shell(m, ring, 0, 25.2, STONE)
    floors = [6.3+3.75*i for i in range(5)]
    for j, n in ((1, 12), (2, 2), (3, 10)):
        f = walls[j]
        windows(m, f, n, floors, .56, 2.35, j*2)
        f.box(f.length/2, 5.0, f.length, .5, .45, PALE, .2)
        for i in range(n):
            s = 2+(f.length-4)*(i+.5)/n
            f.panel(s, .6, (f.length-4)/n-1.1, 3.7, GLOW if (i+j) % 4 == 1 else SHOP, .05)
        if m.detail:
            for i in range(n+1):
                f.box(2+(f.length-4)*i/n, 5.45, .5, .35, 19.7, PALE, .13, top=False)
    m.box(38, 34, 25.9, 36, 24, 3.2, SHADE, top=ROOF, bottom=False)
    if m.detail:
        for i in range(5):
            m.box(25+i*6.5, 34, 29.1, 3.8, 9, .8, PLANT, bottom=False)


def mews(m):
    """Car park on Edwards Mews: long bands of glass over blue panels."""
    ring = [(-45.4, 14), (5.1, 14), (5.1, 61.6), (1.3, 54.2), (-37.1, 51.4), (-45.4, 49.3)]
    walls = shell(m, ring, 0, 24.3, SHADE)
    f = walls[3]
    blue, floors = "3f62a3", 7
    for k in range(floors):
        z = 4.2+k*2.85
        f.panel(f.length/2, z, f.length-1.4, 1.15, blue, .06)
        f.panel(f.length/2, z+1.15, f.length-1.4, 1.6, PANE, .06)
        for i in range(12):
            if (i*5+k*3+i*k) % 13 == 0:
                f.panel(.7+(f.length-1.4)*(i+.5)/12, z+1.25, 2.6, 1.35, GLOW, .12)
    f.panel(f.length-6, .1, 9, 3.6, SHOP, .06)  # car entrance at the hotel end
    if m.detail:
        for i in range(13):
            f.box(.7+(f.length-1.4)*i/12, 4.2, .16, .22, 20, PALE, .14, top=False)
    g = walls[2]
    g.panel(g.length/2, 4.2, g.length-1, 20, metal("aaa04f"), .06)
    # Low roofs joining the old store to the rear ranges.
    m.prism([(-46, BACK), (30, BACK), (30, 9.8), (5.1, 9.8), (5.1, 14), (-46, 14)],
            0, 21.8, SHADE, cap=ROOF)
    if m.detail:
        for x in (-34, -20, -6, 8):
            m.box(x, 2, 21.8, 8, 5.5, .9, FRAME, top=PANE, bottom=False)
    m.box(-22, 32, 25, 16, 10, 2.6, SHADE, top=ROOF, bottom=False)


def hotel(m):
    """Former hotel on Orchard Street, pale concrete with dark window slots."""
    ring = [(-46, BACK), (-46, 56.1), (-82.2, 54.7), (-76.7, BACK)]
    concrete = "c8c2b5"
    walls = shell(m, ring, 0, 28.6, concrete, "d8d2c5")
    floors = [6.4+3.1*i for i in range(7)]
    windows(m, walls[1], 6, floors, .34, 2.2, 1, every=8)
    windows(m, walls[2], 12, floors, .36, 2.2, 4, every=8)
    f = walls[2]
    f.box(f.length/2, 4.7, f.length, .8, .6, "d8d2c5", .3)
    for i in range(10):
        f.panel(2+(f.length-4)*(i+.5)/10, .5, 4.3, 3.7, GLOW if i % 4 == 1 else SHOP, .05)
    m.box(-63, 24, 29.3, 17, 28, 2.4, SHADE, top=ROOF, bottom=False)
    if m.detail:
        for i in range(3):
            m.box(-63, 15+i*9, 31.7, 8, 4.5, .7, PLANT, bottom=False)


def build(m):
    store(m)
    flags(m)
    roofscape(m)
    duke_street(m)
    mews(m)
    hotel(m)
