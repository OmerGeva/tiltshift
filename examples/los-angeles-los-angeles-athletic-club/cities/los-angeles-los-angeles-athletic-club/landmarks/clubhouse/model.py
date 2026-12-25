"""Los Angeles Athletic Club, 7th and Olive.

The frame follows the building. 7th Street is on the negative Y side and
Olive Street on the negative X side. Heights start at the 7th Street sidewalk.
"""
from math import cos, pi, sin

from art import ashlar, brick, glass, metal, standing_seam, warm, washed

W, E, S, N = -21.3, 26.1, -16.4, 27.5
CW, CE, CN = -4.2, 8.6, -5.3   # light court over the 7th Street entrance
AX, AY = -3.6, 9.0             # inner corner of the lower rear annex
ROOF, LINK = 45.1, 27.0

PLACE = dict(
    name="Los Angeles Athletic Club",
    at=[-118.25504579, 34.04662813],
    angle=-37.6,
    group="attraction",
    view=[0, 0, 22, 18.5, 58, 78],
    detail=54,
    replace=[[W, S, E, N]],
    lot=dict(ground=[-23.1, -18.1, 26.15, 27.9], surface="plaza"),
)

BUFF = brick("d4c5a7")
PIER = brick("dccfb3")
STONE = ashlar("e9dfc8")
STUCCO = "ddd3bf"
TRIM = "efe5cf"
SHADE = "a8987c"
LOWER = ashlar("eadfc6")
PLINTH = ashlar("9c9484")
FRAME = metal("3b3f3f")
PANE = glass("3d4a53")
SHOP = glass("36434a")
ROOM = warm("6d6a5e")
DECK = "a3a19d"
PAD = "d5cfc2"
WHITE = "dcdcd6"
IRON = metal("77746c")


def occupied(face, bay, row):
    """A fixed scatter of lit rooms, the same at both detail levels."""
    return (face*37 + bay*53 + row*71 + bay*row*29) % 100 < 19


def offset(path, d):
    """Move an axis-aligned path out by d, to the right of its direction."""
    normals = []
    for (a, b), (c, e) in zip(path, path[1:]):
        size = abs(c-a) + abs(e-b)
        normals.append(((e-b)/size, (a-c)/size))
    result = []
    for i, (x, y) in enumerate(path):
        near = [normals[j] for j in (i-1, i) if 0 <= j < len(normals)]
        result.append((x + d*sum(n[0] for n in near), y + d*sum(n[1] for n in near)))
    return result


def band(m, path, z, top, d, tint, back=.25):
    m.prism(offset(path, d) + offset(path, -back)[::-1], z, top, tint, bottom=d > .5)


def pair(face, s, z, h, light=False, width=1.12, gap=.82, transom=False, trim=TRIM):
    """Two sashes in one opening, as on most of the upper floors."""
    m = face.model
    for i, t in enumerate((-gap, gap)):
        face.panel(s+t, z, width, h, ROOM if light and i == 0 else PANE, .05)
        if m.detail:
            face.panel(s+t, z+h*(.72 if transom else .49), width, .11, trim, .075)
    if m.detail:
        face.box(s, z-.24, 2*gap+width+.3, .26, .22, trim, .05)


def arch(face, s, z, w, h, rise, tint, out, n):
    """A flat-sided opening under a shallow segmental head."""
    ring = [(s-w/2, z), (s+w/2, z)]
    ring += [(s+w/2-w*i/n, z+h-rise+rise*sin(pi*i/n)**.75) for i in range(n+1)]
    centre = face.pt(s, z+h/2, out)
    for a, b in zip(ring, ring[1:]+ring[:1]):
        face.model.tri(centre, face.pt(*a, out), face.pt(*b, out), tint)


def tall_arch(face, s, light):
    m = face.model
    n = 8 if m.detail else 3
    if m.detail:
        arch(face, s, 7.4, 3.55, 7.05, .82, TRIM, .3, n)
    arch(face, s, 7.4, 3.05, 6.75, .75, FRAME, .34, n)
    if not (m.detail or light):
        face.panel(s, 7.65, 2.62, 3.35, PANE, .38)
        face.panel(s, 11.85, 2.62, 1.6, PANE, .38)
        return
    for i, t in enumerate((-.93, 0, .93)):
        face.panel(s+t, 7.65, .76, 3.35, ROOM if light and i != 1 else PANE, .38)
        face.panel(s+t, 11.85, .76, 1.52 if i != 1 else 1.95, ROOM if light and i == 1 else PANE, .38)
    if m.detail:
        face.box(s, 11.05, 3.05, .3, .22, FRAME, .42)
        face.box(s, 11.58, 3.05, .2, .14, FRAME, .4)
        face.panel(s, 10.0, 3.0, .1, FRAME, .41)


def shopfront(face, s, width, light, entrance=False):
    """Two glazed levels between stone piers. All sign panels stay blank."""
    m = face.model
    face.panel(s, .12, width, 6.8, FRAME, .3)
    if entrance:
        face.panel(s, .2, width-.5, 6.3, washed("ded6c4"), .34)
        face.panel(s, .2, 1.9, 2.7, SHOP, .39)
        face.box(s, 3.25, width, 1.0, .22, FRAME, .75)
        return
    third = (width-.5)/3
    for i in range(3):
        t = s+(i-1)*(third+.08)
        if m.detail:
            face.panel(t, .55, third-.08, 2.85, SHOP, .34)
        face.panel(t, 4.15, third-.08, 2.3, ROOM if light and i != 2 else SHOP, .34)
    if m.detail:
        face.box(s, 3.45, width, .3, .5, FRAME, .42)
    else:
        face.panel(s, .55, width-.42, 2.85, SHOP, .34)


def base(m):
    m.box((W+E)/2, (S+N)/2, 0, E-W, N-S, .3, PLINTH, top=False, bottom=False)
    street = [(W, N), (W, S), (E, S)]
    band(m, street, 0, 14.75, .25, LOWER)
    band(m, street, 7.0, 7.34, 1.45, FRAME)
    # Frieze, belt and the plain floor between them.
    band(m, street, 14.75, 16.0, .32, STONE)
    band(m, street, 16.0, 16.4, .6, TRIM)
    band(m, street, 20.35, 21.35, .2, STONE)
    west, south = m.wall(*street[:2]), m.wall(*street[1:])
    olive = [1.0+6.05*(i+.5) for i in range(7)]
    seventh = ([2.85, 8.55, 14.25] + [17.1+4.267*(i+.5) for i in range(3)]
               + [29.9+5.6*(i+.5) for i in range(3)])
    for f, (face, bays) in enumerate(((west, olive), (south, seventh))):
        for i, s in enumerate(bays):
            narrow = f == 1 and 3 <= i <= 5
            tall_arch(face, s, occupied(f, i, 1))
            shopfront(face, s, 3.3 if narrow else 4.3, (i*3+f) % 5 in (0, 2), f == 1 and i == 4)
            if narrow:
                pair(face, s, 17.35, 2.1, occupied(f, i, 2), .8, .6)
            else:
                pair(face, s, 17.35, 2.1, occupied(f, i, 2), .95)
        edges = [0] + [(a+b)/2 for a, b in zip(bays, bays[1:])] + [face.length]
        for s in edges:
            s = min(max(s, .5), face.length-.5)
            if m.detail:
                face.box(s, .1, .82, .3, 6.85, STONE, .38)
            else:
                face.panel(s, .1, .82, 6.85, STONE, .4)
            # Small wall lights graze the stone between the arches.
            m.light(*face.xy(s, 1.0), 7.9, 3.1, "ffc987")
        if m.detail:
            count = int(face.length/1.12)
            for i in range(count):
                s = face.length*(i+.5)/count
                r = .3
                if i % 2:
                    face.panel(s, 15.0, .2, .72, SHADE, .35)
                    face.panel(s+.32, 15.0, .1, .72, SHADE, .35)
                else:
                    ring = [face.pt(s+r*cos(k*pi/3), 15.37+r*sin(k*pi/3), .35) for k in range(6)]
                    for k in range(1, 5):
                        m.tri(ring[0], ring[k], ring[k+1], SHADE)
    rail = offset(street, 1.36)
    for a, b in zip(rail, rail[1:]):
        m.beam((*a, 8.3), (*b, 8.3), .045, IRON, 3)
        if m.detail:
            count = round((abs(b[0]-a[0])+abs(b[1]-a[1]))/.85)
            for i in range(count+1):
                x, y = a[0]+(b[0]-a[0])*i/count, a[1]+(b[1]-a[1])*i/count
                m.wire((x, y, 7.34), (x, y, 8.3), .025, IRON)


def tower(m):
    """The twelve-floor block, U-shaped around the court."""
    upper = [(W, N), (W, S), (CW, S), (CW, CN), (CE, CN), (CE, S), (E, S), (E, AY), (AX, AY), (AX, N)]
    paints = [BUFF]*6 + [STUCCO]*4
    lows = [0, 0, LINK, LINK, LINK, 0, 0, 29, 29, 0]
    for a, b, tint, low in zip(upper, upper[1:]+upper[:1], paints, lows):
        m.quad((*a, low), (*b, low), (*b, ROOF), (*a, ROOF), tint)
    m.cap(upper, ROOF, DECK)
    # A deep bracketed cornice on the streets and court, with short returns.
    crown = [(W+3.5, N), (W, N), (W, S), (CW, S), (CW, CN), (CE, CN), (CE, S), (E, S), (E, S+3.8)]
    band(m, crown, 43.95, 44.45, .22, STONE)
    band(m, crown, 45.0, 45.55, 1.2, TRIM)
    band(m, crown, 45.55, 46.1, .85, STONE)
    if m.detail:
        for a, b in zip(crown[1:], crown[2:]):
            face = m.wall(a, b)
            for i in range(count := int(face.length/1.15)):
                face.box(face.length*(i+.5)/count, 44.45, .42, .95, .56, TRIM, .45, top=False)
    olive = m.wall((W, N), (W, S))
    bays = [1.0+6.05*(i+.5) for i in range(7)]
    for i in range(8):
        s = min(max(1.0+6.05*i, .65), olive.length-.65)
        olive.box(s, 21.35, 1.3, .32, 22.6, PIER, 0, top=False)
    for i, s in enumerate(bays):
        rows = [(21.95, 2.25), (25.1, 3.0), (32.9, 3.0), (36.9, 2.1), (41.55, 2.2)]
        if 2 <= i <= 4:
            rows.append((29.35, 2.15))
        for j, (z, h) in enumerate(rows):
            pair(olive, s, z, h, occupied(3, i, j+3), transom=j == 4)
    balcony(olive, olive.length/2, olive.length-1.6, 7)
    for f, x in enumerate((W, CE)):
        width = CW-W if f == 0 else E-CE
        face = m.wall((x, S), (x+width, S))
        step = (width-1.6)/3
        for i in range(4):
            face.box(min(max(.8+step*i, .65), width-.65), 21.35, 1.3, .32, 22.6, PIER, 0, top=False)
        for i in range(3):
            # The tall blank wall hides the gymnasium floors.
            for j, (z, h) in enumerate(((21.95, 2.25), (25.1, 3.0), (36.9, 2.1), (41.55, 2.2))):
                pair(face, .8+step*(i+.5), z, h, occupied(5+f, i, j+2), transom=j == 3)
        balcony(face, width/2, width-2.2, 3)
    court = [((CW, S), (CW, CN), 2), ((CW, CN), (CE, CN), 3), ((CE, CN), (CE, S), 2)]
    for f, (a, b, count) in enumerate(court):
        face = m.wall(a, b)
        for i in range(count):
            for j, (z, h) in enumerate(((29.5, 2.2), (33.2, 2.2), (37.0, 2.1), (41.3, 2.4))):
                pair(face, face.length*(i+.5)/count, z, h, occupied(8+f, i, j), transom=j == 3)
    rear = [((E, S+1.6), (E, AY), 5, (21.9, 25.6, 29.4, 33.2, 37.0, 41.3)),
            ((E, AY), (AX, AY), 6, (36.9, 41.3)),
            ((AX, AY), (AX, N), 3, (34.2, 37.6, 41.3)),
            ((AX, N), (W, N), 1, (29.4, 33.2, 37.0, 41.3))]
    for f, (a, b, count, rows) in enumerate(rear):
        face = m.wall(a, b)
        for i in range(count):
            for j, z in enumerate(rows):
                pair(face, face.length*(i+.5)/count, z, 2.1, occupied(12+f, i, j))


def balcony(face, s, width, bays):
    m = face.model
    face.box(s, 39.5, width, 1.5, .32, TRIM, .6)
    face.box(s, 39.82, width, .24, 1.15, STONE, 1.2)
    for t in (-width/2+.12, width/2-.12):
        face.box(s+t, 39.82, .24, 1.2, 1.15, STONE, .6)
    for i in range(bays+1):
        t = s-width/2+.7+(width-1.4)*i/bays
        face.box(t, 38.75, .62, 1.05, .75, STONE, .5, top=False)
    if m.detail:
        count = int(width/1.05)
        for i in range(count):
            t = s-width/2+width*(i+.5)/count
            face.panel(t, 40.12, .62, .5, SHADE, 1.345)


def link(m):
    """The entrance bays end at the sixth floor, below a glazed roof."""
    face = m.wall((CW, S), (CE, S))
    face.panel(face.length/2, 0, face.length, LINK, STONE, 0)
    m.cap([(CW, S), (CE, S), (CE, CN), (CW, CN)], LINK, "8b8a85")
    face.box(face.length/2, 26.45, face.length, .75, .5, TRIM, .3)
    face.box(face.length/2, 26.95, face.length, .5, .3, STONE, .18)
    for i in range(3):
        s = face.length*(i+.5)/3
        light = occupied(20, i, 1)
        face.panel(s, 21.6, 3.1, 4.75, SHADE, .06)
        for k, t in enumerate((-1.0, 0, 1.0)):
            face.panel(s+t, 21.7, .84, 1.7, PANE, .1)
            face.panel(s+t, 24.15, .84, 2.0, ROOM if light and k else PANE, .1)
        face.panel(s, 23.5, 3.1, .5, TRIM, .11)
        if m.detail:
            for t in (-1.0, 0, 1.0):
                face.panel(s+t, 23.58, .5, .34, SHADE, .13)
    if m.detail:
        for i in range(10):
            face.box(face.length*(i+.5)/10, 25.95, .24, .5, .5, TRIM, .28, top=False)
    # Hipped skylight in the court.
    x1, x2, y1, y2, z = -2.6, 7.4, -14.6, -7.0, 27.35
    m.box((x1+x2)/2, (y1+y2)/2, LINK, x2-x1, y2-y1, .35, WHITE, top=False, bottom=False)
    hip(m, x1, x2, y1, y2, z, 28.75, 3.2, metal("87908f"))
    # The stone balcony over the door, and two flagpoles without emblems.
    s = face.length/2
    face.box(s, 16.3, 13.0, 1.9, .4, TRIM, .95)
    face.box(s, 16.7, 13.0, .3, 1.25, STONE, 1.75)
    for t in (-6.35, 6.35):
        face.box(s+t, 16.7, .3, 1.7, 1.25, STONE, .95)
    for t in (-5.7, -2.0, 2.0, 5.7):
        face.box(s+t, 15.2, .75, 1.35, 1.1, STONE, .8, top=False)
    if m.detail:
        for i in range(12):
            face.panel(s-5.8+11.6*i/11, 17.03, .68, .55, SHADE, 1.93)
    for t, flag in ((-4.2, 0), (4.2, 1)):
        root, tip = face.pt(s+t, 17.9, 1.6), face.pt(s+t, 23.4, 6.4)
        m.beam(root, tip, .07, IRON, 4)

        def cloth(u, v):
            # Hangs from the outer half of the pole.
            z, out = 23.2-2.5*u-2.3*v, 6.2-2.2*u-.12*v
            return face.pt(s+t+.12*sin(5*u+2*v), z, out)

        def patch(u1, v1, u2, v2, tint):
            a, b, c, d = cloth(u1, v1), cloth(u2, v1), cloth(u2, v2), cloth(u1, v2)
            m.quad(a, b, c, d, tint)
            m.quad(d, c, b, a, tint)

        if flag:
            patch(0, 0, 1, .82, "f0ece2")
            patch(0, .82, 1, 1, "b8433c")
        else:
            for k in range(7):
                fly = .42 if k < 4 else 0
                if fly:
                    patch(k/7, 0, (k+1)/7, fly, "3d4f78")
                patch(k/7, fly, (k+1)/7, 1, "f0ece2" if k % 2 else "b8433c")


def hip(m, x1, x2, y1, y2, z, top, inset, tint):
    y = (y1+y2)/2
    a, b = (x1+inset, y, top), (x2-inset, y, top)
    m.quad((x1, y1, z), (x2, y1, z), b, a, tint)
    m.quad((x2, y2, z), (x1, y2, z), a, b, tint)
    m.tri((x1, y2, z), (x1, y1, z), a, tint)
    m.tri((x2, y1, z), (x2, y2, z), b, tint)


def annex(m):
    """The lower rear block, with a long hipped roof behind a parapet."""
    mid = (AX+E)/2
    m.box(mid, (AY+N)/2, 0, E-AX, N-AY, 26.3, STUCCO, top=PAD, bottom=False)
    m.box(mid, (AY+25.0)/2, 26.3, E-AX, 25.0-AY, 3.0, STUCCO, top=PAD, bottom=False)
    hip(m, AX+.7, E-1.0, 10.1, 24.4, 29.35, 32.9, 5.3, standing_seam("8a8270"))
    for x in (2.6, 15.6):
        m.column(x, 17.5, 32.3, .85, 1.7, WHITE, 8)
    face = m.wall((E, AY), (E, N))
    for i in range(3):
        for j, z in enumerate((21.6, 25.4) if i < 2 else (21.6,)):
            pair(face, face.length*(i+.5)/3, z, 2.3, occupied(17, i, j))
    if m.detail:
        for i in range(8):
            x = AX+1.4+(E-AX-2.8)*i/7
            m.box(x, 24.75, 29.3, 1.9, .5, .5, STUCCO, bottom=False)
            m.box(x, 25.5, 26.3, .6, 1.0, 2.4, STUCCO, bottom=False)


def roof(m):
    for y in (18.7, 9.2, -1.2):
        m.box(-14.2, y, ROOF, 5.4, 5.4, .12, PAD, bottom=False)
    for x, y, w, d, h, tint in ((-5.7, 1.0, 6.4, 5.4, 3.1, WHITE), (4.7, 6.7, 26.8, 4.2, 4.9, STUCCO),
                                (7.7, 3.4, 20.4, 2.4, 3.6, WHITE), (22.6, 7.0, 4.6, 3.2, 2.8, STUCCO)):
        m.box(x, y, ROOF, w, d, h, tint, bottom=False)
    m.column(8.5, 7.1, 50.0, 1.05, 2.5, IRON, 10)
    m.box(15.0, 6.8, 50.0, 3.0, 2.0, .9, IRON, bottom=False)
    m.box(-5.4, 6.8, 50.0, 2.4, 2.0, .7, IRON, bottom=False)
    m.beam((-15.5, -10, ROOF), (-15.5, -10, 52.4), .09, IRON, 4)
    # Flues and ladders on the alley wall read as one narrow shaft.
    m.box(E+.35, -1.4, 7.0, .7, 3.4, 34.4, "c9c1b0")
    if m.detail:
        for i in range(6):
            m.box(1.2+2.7*i, 3.2, ROOF+3.6, 1.5, 1.4, .8, metal("aeb2ae"), bottom=False)
        for x, y in ((-18.4, 13.8), (-18.1, 3.6), (-9.7, 14.0), (13.2, -10.8), (19.8, -4.1), (21.5, -11.7)):
            m.box(x, y, ROOF, .8, .8, .75, IRON, bottom=False)


def fire_escape(m):
    """Open landings on the third Olive Street bay from the north."""
    face = m.wall((W, N), (W, S))
    s = 1.0+6.05*2.5
    levels = [16.6, 21.0, 24.6, 28.8, 32.4, 36.4, 41.0]
    for i, z in enumerate(levels):
        face.box(s, z, 3.5, 1.25, .12, IRON, .85)
        rails = [((-1.75, 1.45), (1.75, 1.45))]
        if m.detail:
            rails += [((-1.75, .2), (-1.75, 1.45)), ((1.75, 1.45), (1.75, .2))]
        for a, b in rails:
            m.beam(face.pt(s+a[0], z+1.0, a[1]), face.pt(s+b[0], z+1.0, b[1]), .04, IRON, 3)
        if m.detail:
            for k in range(8):
                t = -1.75+.5*k
                m.wire(face.pt(s+t, z+.1, 1.45), face.pt(s+t, z+1.0, 1.45), .022, IRON)
        if i:
            sign = 1 if i % 2 else -1
            for out in (.65, 1.2) if m.detail else (.9,):
                m.beam(face.pt(s-sign*1.4, levels[i-1]+.1, out), face.pt(s+sign*1.4, z, out), .06, IRON, 3)
    m.beam(face.pt(s-1.4, 16.6, .9), face.pt(s+2.6, 7.4, .9), .08, IRON, 4)


def build(m):
    base(m)
    tower(m)
    link(m)
    annex(m)
    roof(m)
    fire_escape(m)
