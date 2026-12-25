"""One South Broad, the stepped Wanamaker annex facing Philadelphia City Hall."""
from art import ashlar, brass, glass, metal, rectangle, warm


PLACE = dict(name="One South Broad", at=[-75.163485, 39.95117], angle=-9.5,
             group="attraction", view=[0, 0, 70, 17.7, 60, 52], detail=62,
             replace=[[-15.45, -30.35, 15.4, 30.35]],
             lot=dict(ground=[-16.5, -31.4, 15.6, 31.4], surface="plaza"))

STONE = ashlar("cfc6b5")
PALE = ashlar("ddd5c5")
SHADE = ashlar("b7ad9c")
GRANITE = ashlar("b3a59a")
DECK = "77746f"
WHITE = "e9ebe8"
PANES = [glass("3c4854"), glass("465361"), glass("56626c"), glass("323c47")]
BLIND = glass("8f938f")
HAZE = glass("666f75")
SHOP = glass("2c363e")
LAMP = [warm("8d8572"), warm("7b7668")]
STEEL = metal("9aa3a7")
DARK = metal("34383b")
RUST = metal("8a6a55")
VERDIGRIS = metal("6fa596")
BRONZE = brass("7a6549")

E, W, N, S = 15.4, -15.45, 30.35, -30.35
OFFICE = [46.1+3.78*i for i in range(14)]
STORE = [17.1+5.3*i for i in range(5)]


def noise(*key):
    n = 17
    for k in key:
        n = (n*131+int(k)*71+29) % 10007
        n = (n*n+7*n+3) % 10007
    return n % 100


def room(face, s, z, w, h, key, out=.13):
    """One sash window. The same rooms are lit at both levels of detail."""
    n = noise(*key)
    tint = LAMP[n % 2] if n < 13 else BLIND if n > 86 else PANES[n % 4]
    face.panel(s, z, w, h, tint, out)
    if face.model.detail:
        face.panel(s, z-.17, w+.22, .17, PALE, out+.05)
        if n >= 13:
            face.panel(s, z+h*.48, w, .08, DARK, out+.03)


def group(face, s, z, w, h, pitch, count, side, column, f):
    """Adjoining sashes. From afar the dark ones merge and each lit room stays."""
    at = [s+(i-(count-1)/2)*pitch for i in range(count)]
    if face.model.detail:
        for i, x in enumerate(at):
            room(face, x, z, w, h, (side, column, f, i))
        return
    face.panel(s, z, (count-1)*pitch+w, h, HAZE, .13)
    for i, x in enumerate(at):
        n = noise(side, column, f, i)
        if n < 13:
            face.panel(x, z, w, h, LAMP[n % 2], .2)


def bay(face, side, column, s, floors, count=2, top=1.95):
    """A vertical strip of paired or triple windows with quiet spandrels."""
    w, pitch = 1.22, 1.8
    if len(floors) > 2:
        face.panel(s, floors[0]-.7, count*pitch+.1, floors[-1]-floors[0]+3.2, SHADE, .06)
    for f, z in enumerate(floors):
        group(face, s, z, w, top, pitch, count, side, column, f)


def rib(face, s, z, w, depth, h, tint, out=0, top=None):
    """Masonry against a wall. The concealed back and base carry no triangles."""
    a, b, back, front = s-w/2, s+w/2, out-depth/2, out+depth/2
    p = face.pt
    for (i, u), (j, v) in (((a, back), (a, front)), ((a, front), (b, front)), ((b, front), (b, back))):
        face.model.quad(p(i, z, u), p(j, z, v), p(j, z+h, v), p(i, z+h, u), tint)
    face.model.quad(p(a, z+h, front), p(b, z+h, front), p(b, z+h, back), p(a, z+h, back), top or tint)


def pier(face, s, z, top, w=1.3, out=.45, cap=PALE):
    rib(face, s, z, w, out+.05, top-z, STONE, (out-.05)/2, top=cap)


def octagon(x, y, hx, hy, cx, cy):
    return [(x+a, y+b) for a, b in ((-hx+cx, -hy), (hx-cx, -hy), (hx, -hy+cy), (hx, hy-cy),
                                   (hx-cx, hy), (-hx+cx, hy), (-hx, hy-cy), (-hx, -hy+cy))]


def parapet(m, ring, z, h, thick=.45):
    """A low wall around a roof deck."""
    for face in m.walls(ring):
        face.box(face.length/2, z, face.length, thick, h, STONE, -thick/2, top=PALE)


def store_floors(m):
    ring = rectangle((E+W)/2, 0, E-W, N-S)
    m.prism(ring, -.6, 44.1, STONE, DECK)
    south, east, north, west = m.walls(ring)
    streets = [(0, south, [4.85, 10.15, 15.43, 20.7, 26.0]),
               (1, north, [4.85, 10.15, 15.43, 20.7, 26.0]),
               (2, west, [30.35-y for y in (25.4, 19., 12.2, 6.1, 0, -6.1, -12.2, -19., -25.4)])]
    for side, face, bays in streets:
        mid, L = side == 2, face.length
        face.panel(L/2, 0, L, 1.0, GRANITE, .1)
        for c, s in enumerate(bays):
            door = mid and c == 4
            # Three-storey shop glazing, with a few lit panes behind a dark grid.
            face.panel(s, .9 if not door else .05, 4.1, 12.6 if not door else 13.4, SHOP, .1)
            for i in range(3):
                for j in range(3):
                    if noise(side, c, i, j, 5) < (74 if door else 31):
                        face.panel(s+(i-1)*1.35, 1.1+j*4.2, 1.16, 3.55, LAMP[(i+j) % 2], .16)
            if m.detail:
                for t in (-.68, .68):
                    face.panel(s+t, .9, .13, 12.6, BRONZE, .21)
                for z in (4.75, 8.95):
                    face.panel(s, z, 4.1, .34, BRONZE, .23)
            # Broad windows of the former store
            face.panel(s, 16.6, 4.0, 26.4, SHADE, .06)
            for f, z in enumerate(STORE):
                group(face, s, z, 1.12, 3.3, 1.24, 3, side+7, c, f)
        edges = [0]+[(a+b)/2 for a, b in zip(bays, bays[1:])]+[L]
        for i, s in enumerate(edges):
            end = i in (0, len(edges)-1)
            w = .8 if end else 1.15
            pier(face, s+(w/2 if i == 0 else -w/2 if end else 0), 0, 43.2, w, .4)
        rib(face, L/2, 14.05, L+.5, .7, 1.9, PALE, .2)
        rib(face, L/2, 43.2, L+.5, .7, 1.7, STONE, .2, top=PALE)
        if m.detail:
            rib(face, L/2, 13.8, L+.7, .8, .25, SHADE, .27)
            for i in range(int(L/2.05)):
                face.panel((i+.5)*L/int(L/2.05), 14.45, 1.25, 1.1, SHADE, .6)
        for s in bays[::2]:
            m.light(*face.xy(s, 1.6), 3.8, 7, "ffd9a0")


def wings(m):
    """End pavilions hold the street corners around a recessed Broad Street front."""
    for sign in (-1, 1):
        lo, hi = sorted((sign*14.85, sign*30.35))
        ring = rectangle((E+W)/2, (lo+hi)/2, E-W, hi-lo)
        m.prism(ring, 44.1, 98.9, STONE, DECK)
        a, b = -13.6, sign*28.2
        cut = [(a, sign*14.85), (a, b-sign*4.2), (a+4.1, b), (11.3, b), (15.1, b-sign*4.)]+[(15.1, sign*14.85)]
        cut = cut if sign < 0 else cut[::-1]
        m.prism(cut, 98.9, 102.3, STONE, DECK)
        for face in m.walls(cut):
            if abs((face.a[1]+face.b[1])/2) > 15:
                face.box(face.length/2, 102.3, face.length, .45, .95, STONE, -.225, top=PALE)
        for i, face in enumerate(m.walls(ring)):
            if (i == 2) == (sign < 0) and i in (0, 2):
                continue
            L = face.length
            if i in (0, 2):
                bays = [4.85, 10.15, 15.43, 20.7, 26.0]
                floors = OFFICE
            elif i == 3:
                bays = [sorted((lo, hi))[1]-sign*y for y in (19., 25.4)]
                floors = OFFICE
            else:
                bays = [y*sign-lo for y in (19., 25.4)]
                floors = OFFICE[11:]
            for c, s in enumerate(bays):
                bay(face, 20+i+sign, c, s, floors)
            ends = [0]+sorted((p+q)/2 for p, q in zip(sorted(bays), sorted(bays)[1:]))+[L]
            base = 85.8 if i == 1 else 44.9
            for k, s in enumerate(ends):
                if 0 < k < len(ends)-1:
                    pier(face, s, base, 100.2 if i != 1 else 99.4)
                else:
                    w = 1.7
                    pier(face, w/2 if k == 0 else L-w/2, base, 86.4 if i != 1 else 98, w, .22)
            face.box(L/2, 98.5, L, .5, .85, STONE, -.2, top=PALE)
            if m.detail and i != 1:
                for s in bays:
                    face.panel(s, 86.2, 3.7, 1.0, PALE, .11)
        # Attic windows behind the corner chamfers
        for face in m.walls(cut):
            mid = (face.a[1]+face.b[1])/2
            if abs(mid-b) < .1:
                for c, t in enumerate((-7.9, -2.65, 2.65, 7.9)):
                    bay(face, 31+sign, c, face.length/2+t, [99.75])
            elif face.length > 6 and abs(face.a[0]+13.6) < .1 and abs(face.b[0]+13.6) < .1:
                bay(face, 34+sign, 0, face.length/2, [99.75])


def shaft(m):
    """Stepped central mass, with its light court open to the lower annex."""
    x0, x1 = -9.75, 9.15
    m.box((x1+E)/2, 0, 44.1, E-x1, 29.7, 15.6, STONE, top=DECK, bottom=False)
    m.box((x0+x1)/2, 0, 44.1, x1-x0, 29.7, 66, STONE, top=False, bottom=False)
    west = m.wall((x0, 23.25), (x0, -23.25))
    # Roof terraces, one storey apart
    for half, z, top in ((23.25, 98.9, 110.2), (16., 110.2, 117.9), (11.1, 117.9, 121.)):
        m.box((x0+5.4)/2 if half > 12 else (x0+x1)/2, 0, z, (5.4 if half > 12 else x1)-x0,
              half*2, top-z, STONE, top=DECK, bottom=False)
        right = 5.4 if half > 12 else x1
        for sign in (-1, 1):
            m.box((x0+right)/2, sign*(half-.22), top, right-x0, .45, .9, STONE, top=PALE, bottom=False)
        m.box(x0+.22, 0, top, .45, half*2, .8, STONE, top=PALE, bottom=False)
    m.box((5.4+x1)/2, 0, 110.1, x1-5.4, 21.9, 7.9, STONE, top=DECK, bottom=False)
    for c, (y, n) in enumerate(((12.1, 2), (6.15, 2), (0, 3), (-6.15, 2), (-12.1, 2))):
        s = 23.25-y
        bay(west, 40, c, s, OFFICE+[99.0, 102.8, 106.6]+([110.4] if abs(y) < 12 else []), n)
        if abs(y) < 9:
            room(west, s, 114.3, 2.1, 1.8, (41, c, 0, 0))
            for t in ((-1.5, 0, 1.5) if y == 0 else (-.8, .8)):
                room(west, s+t, 118.4, .95, 1.6, (42, c, int(t*2), 0))
    for y in (-19.4, 19.4):
        room(west, 23.25-y, 104.6, 1.4, 2., (43, y > 0, 0, 0))
    for y in (-13.6, 13.6):
        room(west, 23.25-y, 112.6, 1.0, 1.9, (44, y > 0, 0, 0))
    for y, top in ((3.3, 123.6), (9.1, 121.9), (14.2, 117.4)):
        for sign in (-1, 1):
            s = 23.25-sign*y
            pier(west, s, 44.1, top-7, 1.55, .72)
            pier(west, s, top-7, top, 1.35, .42)
    # Broad terraces above City Hall and Chestnut Street
    for side, half in ((0, 23.25), (1, 16.), (2, 11.1)):
        for sign in (-1, 1):
            a, b = (x0, -half), (5.4, -half)
            face = m.wall(a, b) if sign < 0 else m.wall((5.4, half), (x0, half))
            mirror = (lambda x: x-x0) if sign < 0 else (lambda x: 5.4-x)
            if side == 0:
                for c, x in enumerate((-7.6, -2.65, 2.65)):
                    bay(face, 50+sign, c, mirror(x), [102.95, 106.6])
                for x in (-5.1, .1):
                    pier(face, mirror(x), 102.3, 111.7, 1.5, .5)
            elif side == 1:
                for x in (-6.6, -.4, 3.1):
                    pier(face, mirror(x), 110.2, 118.7, 1.4, .35)
                room(face, mirror(1.7), 111.4, 1.2, 2.7, (52+sign, 1, 0, 0))
            else:
                for x in (-4.6, -.3, 3.3):
                    room(face, mirror(x), 118.8, 1.7, 1.2, (54+sign, int(x), 0, 0))
    # East court and its few office windows
    court = m.wall((x1, -7.8), (x1, 7.8))
    for c, y in enumerate((-4.9, 0, 4.9)):
        bay(court, 60, c, y+7.8, OFFICE[4:]+[99.0, 102.8, 106.6, 110.4])


def towers(m):
    """Higher service blocks on the east edge, cut diagonally at the court."""
    for sign in (-1, 1):
        ring = [(5.4, sign*7.8), (9.15, sign*7.8), (E, sign*10.9), (E, sign*24.1), (5.4, sign*24.1)]
        ring = ring if sign > 0 else ring[::-1]
        lower = [(9.15, sign*7.8), (E, sign*10.9), (E, sign*14.9), (9.15, sign*14.9)]
        m.prism(lower if sign > 0 else lower[::-1], 59.7, 98.9, STONE, False)
        m.prism(ring, 98.9, 118.1, STONE, DECK)
        parapet(m, ring, 118.1, .9)
        for face in m.walls(ring):
            a, b, L = face.a, face.b, face.length
            if a[0] == E and b[0] == E:
                for c, y in enumerate((3.6, 9.3)):
                    bay(face, 70+sign, c, y, [99.7, 103.5, 107.3, 111.1])
            elif a[1] == b[1] and abs(a[1]) == 24.1:
                bay(face, 72+sign, 0, L/2, [102.95, 106.7, 110.5, 114.3])
                for t in (-2.6, 2.6):
                    pier(face, L/2+t, 102.3, 118.8, 1.3, .35)


def bell(m, x, y):
    n = 14 if m.detail else 8
    m.lathe(x, y, [(1.48, 130.3), (1.2, 130.9), (.95, 131.9), (.8, 132.5), (.25, 132.75)], BRONZE, n)
    for a in (-2.3, 2.3):
        for b in (-2.6, 2.6):
            m.box(x+a, y+b, 125, .3, .3, 10.4, DARK, top=False, bottom=False)
        m.box(x+a, y, 129.2, .3, 5.5, .35, DARK)
        m.box(x+a, y, 133.2, .3, 5.5, .35, DARK)
    m.box(x, y, 132.9, 4.6, .4, .45, DARK)
    if m.detail:
        for a in (-2.3, 2.3):
            for z in (125.2, 129.5):
                for t in (-1, 1):
                    m.beam((x+a, y-2.6*t, z), (x+a, y+2.6*t, z+3.8), .09, DARK, 4)


def belfry(m):
    x, y = -.4, 0
    base = octagon(x, y, 7.3, 9.9, 3.9, 4.9)
    m.prism(base, 121, 123.3, STONE, PALE)
    m.prism(octagon(x, y, 6.75, 9.45, 3.7, 4.75), 123.3, 125.3, STONE, DECK)
    outer = octagon(x, y, 6.2, 8.95, 3.4, 4.5)
    inner = octagon(x, y, 4.9, 7.65, 2.85, 3.8)
    outs, ins = m.walls(outer), m.walls(inner)
    gaps = [4.3, 3.0, 5.6, 3.0]*2
    # Eight masonry piers leave the bell chamber genuinely open to the sky.
    for i in range(8):
        p, q = outs[i-1], outs[i]
        pg, qg = gaps[i-1]/2, gaps[i]/2
        u, v = ins[i-1], ins[i]
        ring = [p.xy(p.length/2+pg), outer[i], q.xy(q.length/2-qg),
                v.xy(v.length/2-qg), inner[i], u.xy(u.length/2+pg)]
        m.prism(ring, 125.3, 136.9, STONE, False)
    m.prism(outer, 136.9, 140.3, STONE, PALE, bottom=True)
    m.prism(octagon(x, y, 5.6, 8.35, 3.05, 4.1), 140.3, 141.9, STONE, WHITE)
    # The low white crown revealed after the old roof sign came down
    m.prism(octagon(x, y, 5.3, 8.05, 2.9, 4.), 141.9, 143.3, WHITE, roof=octagon(x, y, 3.5, 6.2, 2., 2.9))
    m.prism(octagon(x, y, 3.3, 6., 1.9, 2.8), 143.3, 143.9, WHITE, roof=octagon(x, y, 1.6, 4.2, .9, 1.9))
    for i, face in enumerate(outs):
        s = face.length/2
        if i % 2 == 0:
            gap = gaps[i]/2+.75
            for t in (-gap, gap):
                rib(face, s+t, 121, 1.65, 1.9, 4.9, STONE, .55, top=PALE)
                rib(face, s+t, 125.9, 1.45, 1.35, 9.4, STONE, .4, top=PALE)
                rib(face, s+t, 135.3, 1.3, .95, 5.9, STONE, .2, top=PALE)
            face.panel(s, 125.35, gaps[i], 1.05, VERDIGRIS, -.25)
            if m.detail:
                for j in range(4):
                    face.panel(s+(j-1.5)*gaps[i]/4, 125.5, gaps[i]/4-.35, .72, DARK, -.2)
                for t in (-1.35, 0, 1.35):
                    face.panel(s+t, 122., .4, 1.5, DARK, 1.02)
                    face.panel(s+t, 138., .85, .95, SHADE, .06)
        elif m.detail:
            rib(face, s, 125.3, 3.4, .7, .8, PALE, .1)
        m.light(*face.xy(s, .5), 127.2, 7.5, "ffd7a0")
    bell(m, x, y)


def rooftop(m):
    # Southeast cooling plant and its open steel cradle, installed after the 2015 survey
    x, y = 10.4, -16.6
    m.box(x, y, 119.9, 4.3, 13.2, 3.3, STEEL, top=metal("b7bdbf"))
    for dx in (-3.8, 3.8):
        for dy in (-6.9, 0, 6.9):
            m.box(x+dx, y+dy, 118.1, .32, .32, 3.6, STEEL, top=False, bottom=False)
        m.box(x+dx, y, 121.5, .34, 14.1, .34, STEEL)
    for dy in (-6.9, 6.9):
        m.box(x, y+dy, 121.5, 7.6, .34, .34, STEEL)
    for j in range(4):
        fy = y-4.7+j*3.13
        m.column(x, fy, 123.2, 1.35, .45, STEEL, 14 if m.detail else 8, cap=DARK)
        if m.detail:
            for a in (.4, 1.45, 2.5):
                m.box(x, fy, 123.67, 2.4, .3, .05, STEEL, a, bottom=False)
    # The weathered rack left on the opposite tower
    for dx in (-3.6, 0, 3.6):
        m.box(10.4+dx, 17., 119.5, .35, 12.8, .4, RUST)
    for j in range(8 if m.detail else 4):
        m.box(10.4, 11.2+j*(1.65 if m.detail else 3.85), 119.9, 8., .3, .35, RUST)
    # Smaller units sit behind the parapets
    for px, py, w, d, z, h in ((-13., 12.6, 3.4, 2.7, 44.1, 1.5), (-12.5, -2.8, 1.5, 7.2, 44.1, 1.5),
                               (-7.2, -13.6, 3.2, 1.9, 117.9, 1.4), (-1.5, -13.6, 2.5, 1.9, 117.9, 1.7),
                               (1.9, -13.6, 1.5, 1.5, 117.9, 1.2)):
        m.box(px, py, z, w, d, h, STEEL, bottom=False)
    for px, w in ((-7.2, 1.6), (-5., 1.6), (-.6, 3.2)):
        m.box(px, 13.5, 117.9, w, 2.3, .55, glass("8496a0"), bottom=False)


def build(m):
    store_floors(m)
    wings(m)
    shaft(m)
    towers(m)
    belfry(m)
    rooftop(m)
