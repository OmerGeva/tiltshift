"""Centre Square East, the lower concrete tower beside Dilworth Park."""
from math import hypot
from art import edges, glass, metal, warm, window

OUTLINE = [(-9.9, -28.5), (9.9, -28.5), (19.45, -22.2), (19.45, 22.2),
           (9.9, 28.5), (-9.9, 28.5), (-19.45, 22.2), (-19.45, -22.2)]

PLACE = dict(name="Centre Square East", at=[-75.16577989, 39.95197674], angle=-8.75,
             group="attraction", view=[0, 0, 60, 17.75, 58, 214], detail=60,
             replace=[OUTLINE],
             lot=dict(ground=[(-10, -28.6), (10, -28.6), (20.45, -21.7), (20.45, 22.8),
                              (10.3, 29.5), (-10.3, 29.5), (-20.45, 22.8), (-20.45, -21.7)],
                      surface="plaza"))

CONCRETE = "cbbda8"
LEDGE = "d8ccb9"
SHADE = "968b7c"
SCREEN = "a19e96"
GLASS = glass("34424d")
SILL = "2c3136"
BAR = metal("4d5254")
LOUVRE = metal("4a4844")
GRAVEL = "aaa18f"
PLANT = metal("8f9291")

FLOORS = 27
FIRST, LAST = 20.3, 119.5          # surveyed ledges
PITCH = (LAST-FIRST)/FLOORS
BAND, ROOF, TOP = 122.9, 123.4, 126.35
PIER, CORNER = 2.1, 1.5
OPEN = -.6                         # glass line behind the concrete


def bay(length):
    """A shallow three-sided window bay between the corner piers."""
    return [(CORNER, -.35), (CORNER+1.7, .3), (length-CORNER-1.7, .3), (length-CORNER, -.35)]


def strip(m, face, path, z, top, tint, back=0.):
    for (s, a), (t, b) in zip(path, path[1:]):
        m.quad(face.pt(s, z, a+back), face.pt(t, z, b+back),
               face.pt(t, top, b+back), face.pt(s, top, a+back), tint)


def shelf(m, face, path, z, tint, depth):
    for (s, a), (t, b) in zip(path, path[1:]):
        m.quad(face.pt(s, z, a), face.pt(t, z, b), face.pt(t, z, b-depth), face.pt(s, z, a-depth), tint)


def stub(m, face, s, z, out, w=.42, h=.46):
    """Small concrete block that carries the glass above each ledge."""
    p = [face.xy(s-w/2, out), face.xy(s+w/2, out), face.xy(s+w/2, out-.5), face.xy(s-w/2, out-.5)]
    for a, b in ((0, 1), (1, 2), (3, 0)):
        m.quad((*p[a], z), (*p[b], z), (*p[b], z+h), (*p[a], z+h), CONCRETE)
    m.quad(*[(*q, z+h) for q in p], LEDGE)


def occupied(side, floor, room):
    """Scattered late rooms, the same in both versions."""
    def draw(k):
        n = (side*7919+floor*104729+k*1299709+17) & 0xffffffff
        n = ((n ^ n >> 15)*0x2c1b3c6d) & 0xffffffff
        n = ((n ^ n >> 12)*0x297a2d39) & 0xffffffff
        return (n ^ n >> 15) % 100 < (17 if floor % 5 == 2 else 11)
    # Avoid long bright runs: a neighbor on the left keeps this room dark.
    return draw(room) and not draw(room-1)


def corner_piers(m):
    n = len(OUTLINE)
    for i, p in enumerate(OUTLINE):
        q, r = OUTLINE[(i+1) % n], OUTLINE[i-1]
        def toward(a, d):
            k = d/hypot(a[0]-p[0], a[1]-p[1])
            return p[0]+(a[0]-p[0])*k, p[1]+(a[1]-p[1])*k
        after, before = (PIER, CORNER) if i % 2 == 0 else (CORNER, PIER)
        a, b = toward(q, after), toward(r, before)
        def inward(at, end):
            dx, dy = end[0]-p[0], end[1]-p[1]
            k = 1.7/hypot(dx, dy)
            side = 1 if end is q else -1
            return at[0]-dy*k*side, at[1]+dx*k*side
        ring = [p, a, inward(a, q), inward(b, r), b]
        m.prism(ring, 0, BAND, CONCRETE, cap=False)


def ribbons(m, j, face):
    chamfer = j % 2 == 1
    path = bay(face.length) if chamfer else [(PIER, -.1), (face.length-PIER, -.1)]
    start, end = path[0][0], path[-1][0]
    rooms = 3 if chamfer else 12 if j in (2, 6) else 5
    strip(m, face, path, FIRST, LAST, GLASS, OPEN)
    for i in range(FLOORS+1):
        z = FIRST+i*PITCH
        low = 17.1 if i == 0 else z-1.28
        strip(m, face, path, low, z, CONCRETE)
        if i == FLOORS:
            continue
        shelf(m, face, path, z, LEDGE, .6)
        if m.detail:
            strip(m, face, path, z, z+.5, SILL, OPEN+.05)
            if chamfer:
                stub(m, face, path[1][0], z, .2)
                stub(m, face, face.length/2, z, .2)
                stub(m, face, path[2][0], z, .2)
            else:
                for k in range(1, rooms):
                    stub(m, face, start+(end-start)*k/rooms, z, -.14)
        for k in range(rooms):
            if not occupied(j, i, k):
                continue
            tint = warm("7d766a") if (i+k+j) % 3 else window("6d7678")
            if chamfer:
                (s, a), (t, b) = path[k:k+2]
                strip(m, face, [(s+(t-s)*.05, a+(b-a)*.05), (t-(t-s)*.05, b-(b-a)*.05)],
                      z+.56, z+2.3, tint, OPEN+.08)
            else:
                w = (end-start)/rooms
                half = (i*3+k+j) % 4 == 0
                face.panel(start+w*(k+(.27 if half else .5)), z+.56, w*(.42 if half else .92), 1.74,
                           tint, -.1+OPEN+.08)
    if m.detail:
        if chamfer:
            (a, _), (b, _) = path[1:3]
            bars = [(a, .3), (b, .3)]+[(a+(b-a)*k/4, .3) for k in (1, 2, 3)]
        else:
            bars = [(start+(end-start)*k/(rooms*2), -.1) for k in range(1, rooms*2)]
        for s, out in bars:
            face.panel(s, FIRST, .09, LAST-FIRST-1.2, BAR, out+OPEN+.13)


def base(m, j, face):
    n = face.length
    if j % 2:
        # Screened walls stand back below the lowest bays.
        path = bay(n)
        face.panel(n/2, 0, n-2*CORNER, 16, SCREEN, -.5)
        for (s, a), (t, b) in zip(path, path[1:]):
            m.quad(face.pt(s, 16, -.5), face.pt(t, 16, -.5), face.pt(t, 17.1, b), face.pt(s, 17.1, a), CONCRETE)
        if m.detail:
            for k in (1, 2):
                face.panel(CORNER+(n-2*CORNER)*k/3, 0, .07, 16, SHADE, -.46)
            for z in (4, 8, 12):
                face.panel(n/2, z, n-2*CORNER, .07, SHADE, -.46)
        return
    if j == 6:
        # The atrium belongs to the neighboring structure. Keep a plain party wall.
        face.panel(n/2, 0, n-2*PIER, 17.1, CONCRETE, -.3)
        if m.detail:
            for k in range(1, 6):
                face.panel(PIER+(n-2*PIER)*k/6, 0, .1, 17.1, SHADE, -.26)
            for z in (4.3, 8.6, 12.9):
                face.panel(n/2, z, n-2*PIER, .1, SHADE, -.26)
        return
    parts = 6 if j == 2 else 2
    width = (n-2*PIER)/parts
    face.panel(n/2, 0, n-2*PIER, 8.3, glass("3d4a50"), -1.5)
    face.panel(n/2, 10.3, n-2*PIER, 2.7, GLASS, -1.1)
    face.panel(n/2, 14.1, n-2*PIER, 3, LOUVRE, -.9)
    for z, top in ((8.3, 10.3), (13, 14.1)):
        face.panel(n/2, z, n-2*PIER, top-z, CONCRETE, -.35)
        shelf(m, face, [(PIER, -.35), (n-PIER, -.35)], top, LEDGE, .8)
    for k in range(1, parts):
        s = PIER+width*k
        face.box(s, 0, 1.4, 1.5, 17.1, CONCRETE, -.8, False)
    for k in range(parts):
        s = PIER+width*(k+.5)
        w = width-1.5
        if (k+j) % 3 != 1:
            face.panel(s, .5, w*.94, 3.5, warm("8b8374"), -1.42)
        if k % 4 == 1:
            face.panel(s-w/4, 10.5, w*.42, 2.2, warm("7d766a"), -1.02)
        if m.detail:
            face.panel(s, 4.15, w, .28, BAR, -1.36)
            for q in (-.25, 0, .25):
                face.panel(s+q*w, 0, .1, 8.3, BAR, -1.34)
                face.panel(s+q*w, 10.3, .09, 2.7, BAR, -.96)
            for q in range(6):
                face.panel(s, 14.35+q*.45, w, .13, PLANT, -.84)
    m.light(*face.xy(n/2, 2), 3.5, 11, "ffd09a")


def crown(m):
    for j, face in enumerate(m.walls(OUTLINE)):
        n = face.length
        if j % 2:
            face.panel(n/2, LAST, n-2*CORNER, BAND-LAST, CONCRETE, 0)
            shelf(m, face, bay(n), LAST, LEDGE, .7)
            continue
        # Deep covered gallery on each broad face.
        shelf(m, face, [(PIER, -.1), (n-PIER, -.1)], LAST, LEDGE, 2.4)
        face.panel(n/2, LAST, n-2*PIER, BAND-LAST, "5b5851", -2.4)
        parts = 6 if j in (2, 6) else 2
        for k in range(1, parts):
            face.box(PIER+(n-2*PIER)*k/parts, LAST, .7, 2.2, BAND-LAST, CONCRETE, -1.2, False)
    inner = [(x*.936, y*.952) for x, y in OUTLINE]
    m.sides(OUTLINE, BAND, OUTLINE, TOP, CONCRETE)
    m.cap(OUTLINE, TOP, LEDGE, [inner[::-1]])
    for (a, b) in edges(inner):
        m.quad((*b, ROOF), (*a, ROOF), (*a, TOP), (*b, TOP), SHADE)
    m.cap(inner, ROOF, GRAVEL)


def rooftop(m):
    # Penthouse and cooling plant follow the surveyed roof returns.
    m.box(-2.1, -7.6, ROOF, 12.9, 17.2, 7.3, "b9ad9a", top=GRAVEL, bottom=False)
    m.box(13.1, -13, ROOF, 10.1, 9, 1.9, SHADE, top="8c877d", bottom=False)
    m.box(12.4, -13, ROOF+1.9, 7.6, 7.6, 3.3, PLANT, top=metal("a7aaa7"), bottom=False)
    # Bank of floodlights aimed toward the civic buildings.
    if m.detail:
        for y in (-3.2, 0, 3.2):
            m.beam((17.1, y, ROOF), (17.1, y, 129.4), .1, BAR, 4)
            m.beam((14.9, y, ROOF), (17.1, y, 128.2), .08, BAR, 4)
        for z in (127.5, 129):
            m.box(17.1, 0, z-.07, .14, 9, .14, BAR)
            for k in range(7):
                m.box(17.35, -3.9+k*1.3, z-.35, .4, .85, .72, metal("505d70"))
        m.box(-2.1, -7.6, ROOF+7.3, 11.9, 16.2, .12, "989080", bottom=False)
        for y in (-14.9, -11.1):
            m.column(12.4, y, ROOF+5.2, 1.45, .45, metal("777c7c"), 14, cap="34383a")
        m.box(6.4, -12.7, ROOF, 1.6, 7, 1.9, PLANT, bottom=False)
        m.box(4.9, -2, ROOF, 1.1, 6, 3.3, "a69d8c", bottom=False)
        m.box(2.6, -18.8, ROOF, 2.6, 2, 1.7, PLANT, bottom=False)
        for x in (-4, -1.6):
            m.box(x, -21.4, ROOF, .28, 8.8, .4, PLANT, bottom=False)
        m.box(-13.4, 16.2, ROOF, .9, .9, 1.4, PLANT, bottom=False)
    else:
        for z in (127.5, 129):
            m.box(17.3, 0, z-.35, .4, 8.7, .72, metal("505d70"), bottom=False)
        for y in (-3.2, 3.2):
            m.beam((17.1, y, ROOF), (17.1, y, 129.2), .12, BAR, 3)


def build(m):
    corner_piers(m)
    for j, face in enumerate(m.walls(OUTLINE)):
        base(m, j, face)
        ribbons(m, j, face)
    crown(m)
    rooftop(m)
