"""Esplanade Mansion, the iron-framed former Watson's Hotel, Mumbai."""
from art import brick, clear_glass, glass, metal, pavers, warm, washed

E, N = 28.8, 13.0             # half length and half depth of the frame
W, C = 20.8, 6.0              # inner edge of the end wings, half centre block
MID, NOTCH, BACK = N, 8.0, 5.8
DECK = 1.6                    # cantilever of the iron balconies
Z = [0, 6.10, 11.28, 15.85, 20.12, 24.38]
S0, S1 = -5.8, 3.2            # south and north sides of the light court
WELL = [(-15, S0), (15, S0), (15, S1), (-15, S1)]

PLACE = dict(name="Esplanade Mansion (Watson's Hotel)", at=[72.8310017, 18.9282783],
             group="attraction", angle=0, view=[3, 2, 11, 18.55, 58, 218],
             detail=70, replace=[[-E, -N, E, N]],
             lot=dict(ground=[-E-1, -N-1, E+DECK+1, N+DECK+1], surface="plaza"))

WALL = brick("b5a58c")
PLAIN = washed("bdb29d")
IRON = metal("5d4a40")
PALE = metal("9b968b")
RUST = metal("7c4b38")
STONE = washed("8f594a")
DARK = glass("2b3135")
SHOP = glass("22282b")
LIT = warm("d9a868")
DOOR = washed("6d5a4b")
FRAME = washed("d1cabb")
ROOF = washed("9a9284")
SKY = glass("71848a")


def plan(notch):
    return [(-E, -N), (E, -N), (E, N), (W, N), (W, notch), (C, notch), (C, MID),
            (-C, MID), (-C, notch), (-W, notch), (-W, N), (-E, N)]


def front(d, notch=NOTCH):
    """Street side from the south-east corner around to the north-west one."""
    return [(E+d, -N), (E+d, N+d), (W-d, N+d), (W-d, notch+d), (C+d, notch+d),
            (C+d, MID+d), (-C-d, MID+d), (-C-d, notch+d), (-W+d, notch+d),
            (-W+d, N+d), (-E, N+d)]


def bays(length):
    # The street front has eight narrow bays. The long fronts use wider ones.
    return 8 if 25 < length < 28 else max(1, round(length / 3.75))


def hue(side, floor, i):
    """Old limewash differs from tenancy to tenancy."""
    if side in (0, 11):
        return None
    if side == 1 and floor == 3 and i >= 5:
        return brick("b57a66")
    if side == 1 and floor == 2 and i >= 5:
        return brick("99a18c")
    if side == 1 and floor == 3 and i > 1 or (side*5+floor*3+i*7) % 11 == 0:
        return brick("cbc5b8")
    return None


def bay(m, face, side, floor, i, n):
    step = face.length / n
    s, z, h = (i+.5)*step, Z[floor], Z[floor+1]-Z[floor]
    tint = hue(side, floor, i)
    if tint:
        face.panel(s, z+.1, step-.1, h-.75, tint, .03)
    plain = side in (0, 11)
    lit = (side*31 + floor*47 + i*i*13 + i*19) % 37 in (3, 21)
    high = 1.9 if plain else min(3.35, h-1.35)
    base = z + (1.0 if plain else .22)
    wide = 1.2 if plain else 1.4
    if m.detail and not plain:
        face.panel(s, base, wide+.34, high+.2, FRAME, .06)
    face.panel(s, base, wide, high, LIT if lit else DARK, .1)
    if m.detail:
        if plain:
            face.panel(s, base-.14, wide+.3, .14, FRAME, .09)
        else:
            face.panel(s, base+high-.83, wide, .1, FRAME, .13)
            leaf = .34
            for t in (-1, 1):
                if (i+floor+t) % 3:
                    face.panel(s+t*(wide/2+leaf/2+.14), base, leaf, high-.85, DOOR, .12)
            face.panel(s, z+h-.95, step-.3, .1, IRON, .06)


def facade(m, ring, floors):
    for side, face in enumerate(m.walls(ring)):
        n = bays(face.length)
        for floor in floors:
            if floor == 0 and side not in (0, 11):
                continue
            for i in range(n):
                bay(m, face, side, floor, i, n)
        lo, hi = Z[floors[0]], Z[floors[-1]+1]
        if side in (0, 11) and floors[0] == 1:
            lo = 0
        paint = RUST if side in (1, 6) else IRON
        for i in range(n+1):
            s = min(max(i*face.length/n, .14), face.length-.14)
            if m.detail:
                face.box(s, lo, .26, .22, hi-lo, paint, .06, top=False)
            else:
                face.panel(s, lo, .28, hi-lo, paint, .13)


def ground(m):
    a = 4.1
    ring = [(-E, -N), (E-a, -N), (E-a, N-a), (W, N-a), (W, NOTCH), (C, NOTCH),
            (C, MID-a), (-C, MID-a), (-C, NOTCH), (-W, NOTCH), (-W, N-a), (-E, N-a)]
    m.sides(ring, 0, ring, Z[1], WALL)
    for side, face in enumerate(m.walls(ring)):
        if side in (0, 11) or face.length < 5:
            continue
        n = bays(face.length)
        for i in range(n):
            s = (i+.5)*face.length/n
            face.panel(s, .25, 2.2, 3.9, LIT if (i*5+side) % 9 == 2 else SHOP, .06)
            if m.detail:
                face.panel(s, 4.3, 2.4, .75, DOOR, .09)
    # Shadowed soffits close the open arcade beneath the upper rooms.
    for x0, y0, x1, y1 in ((E-a, -N, E, N), (W, N-a, E-a, N), (-E, N-a, -W, N),
                           (-C, MID-a, C, MID)):
        m.quad((x0, y0, Z[1]-.03), (x0, y1, Z[1]-.03), (x1, y1, Z[1]-.03),
               (x1, y0, Z[1]-.03), washed("756b5f"))
    for side, (p, q, n) in enumerate([((E, -N), (E, N), 8), ((E, N), (W, N), 2),
                                     ((C, MID), (-C, MID), 3), ((-W, N), (-E, N), 2)]):
        face = m.wall(p, q)
        for i in range(n+1):
            if side == 1 and i == 0:
                continue
            x, y = face.xy(min(max(i*face.length/n, .3), face.length-.3), -.3)
            m.box(x, y, .06, .82, .82, .75, STONE, bottom=False)
            m.column(x, y, .81, .25, 4.44, PALE, 8 if m.detail else 5, .2, cap=False)
            if m.detail:
                m.box(x, y, 4.95, .62, .62, .3, PALE)
        face.box(face.length/2, 5.92, face.length, .24, .18, PALE, -.12)
        face.box(face.length/2, 5.17, face.length, .2, .14, PALE, -.12)
        if m.detail:
            k = n*4
            for i in range(k):
                u, v = i*face.length/k, (i+1)*face.length/k
                m.wire(face.pt(u, 5.3, -.12), face.pt(v, 5.92, -.12), .045, PALE)
                m.wire(face.pt(v, 5.3, -.12), face.pt(u, 5.92, -.12), .045, PALE)
        else:
            face.panel(face.length/2, 5.3, face.length, .62, washed("7d776c"), -.13)


def balconies(m):
    outer, inner = front(DECK), front(0)
    for floor in range(1, 5):
        z = Z[floor]
        m.prism(outer+inner[::-1], z-.2, z+.03, IRON, cap=ROOF, bottom=True)
        for a, b in zip(outer, outer[1:]):
            face = m.wall(a, b)
            n = bays(face.length)
            step = face.length / n
            m.wire(face.pt(0, z+1.08, -.06), face.pt(face.length, z+1.08, -.06), .055, PALE)
            m.wire(face.pt(0, z+.2, -.06), face.pt(face.length, z+.2, -.06), .035, PALE)
            if not m.detail:
                m.wire(face.pt(0, z+.64, -.06), face.pt(face.length, z+.64, -.06), .05, IRON)
            for i in range(n+1):
                m.wire(face.pt(i*step, z, -.06), face.pt(i*step, z+1.2, -.06), .055, IRON)
            if m.detail:
                for i in range(n*3):
                    u, v = i*step/3, (i+1)*step/3
                    m.wire(face.pt(u, z+.2, -.06), face.pt(v, z+1.08, -.06), .024, PALE)
                    m.wire(face.pt(v, z+.2, -.06), face.pt(u, z+1.08, -.06), .024, PALE)
        if m.detail and floor > 1:
            for a, b in zip(inner, inner[1:]):
                face = m.wall(a, b)
                n = bays(face.length)
                if face.length < 7.6 or a[0] == b[0] and abs(a[0]) < E:
                    continue
                for i in range(n+1):
                    s = min(max(i*face.length/n, .15), face.length-.15)
                    m.beam(face.pt(s, z-1.35, .1), face.pt(s, z-.62, .42), .09, IRON, 3)
                    m.beam(face.pt(s, z-.62, .42), face.pt(s, z-.2, 1.35), .09, IRON, 3)


def roof(m):
    z = Z[5]
    for side, face in enumerate(m.walls(plan(BACK))):
        length = face.length
        face.box(length/2, z-.32, length+.5, .5, .5, PLAIN, .12)
        n = bays(length)
        for i in range(n+1):
            s = min(max(i*length/n, .2), length-.2)
            face.box(s, z+.18, .38, .38, 1.18, STONE if side == 1 and i % 3 == 1 else IRON, -.05)
            if m.detail:
                x, y = face.xy(s, -.05)
                m.column(x, y, z+1.36, .23, .32, IRON, 6, .07)
        for h, r in ((1.18, .065), (.36, .045)):
            m.wire(face.pt(0, z+h, -.05), face.pt(length, z+h, -.05), r, IRON)
        k = n*(3 if m.detail else 1)
        for i in range(k):
            u, v = i*length/k, (i+1)*length/k
            m.wire(face.pt(u, z+.36, -.05), face.pt(v, z+1.18, -.05), .04, IRON)
            m.wire(face.pt(v, z+.36, -.05), face.pt(u, z+1.18, -.05), .04, IRON)
    # Low eaves over the northern half of the top balcony.
    a, b = -1.5, N+DECK+.2
    x0, x1 = E+.15, E+DECK+.25
    for flip in (0, 1):
        q = [(x0, a, 23.75), (x1, a, 23.2), (x1, b, 23.2), (x0, b, 23.75)]
        m.quad(*(q[::-1] if flip else q), DOOR)
    # Stair heads and water tanks.
    for x, y, w, d, h, tint in ((21.5, -8.6, 3.2, 2.6, 2.1, WALL), (-21.5, 0, 3.6, 3, 2.2, WALL),
                                (0, 7.2, 4.2, 2.6, 2, PLAIN), (26.4, -10.8, 1.4, 1.2, 1.7, PALE),
                                (-12, -9.6, 2.4, 1.6, 1.4, PALE), (10, -9.6, 2.4, 1.6, 1.4, PALE)):
        m.box(x, y, z, w, d, h, tint, top=ROOF, bottom=False)


def well(m):
    """Open light court above the glazed lid of the old dining hall."""
    m.sides(WELL[::-1], Z[1], WELL[::-1], Z[5]+.9, PLAIN)
    m.sides([(x*1.02, y+(.3 if y > 0 else -.3)) for x, y in WELL], Z[5],
            [(x*1.02, y+(.3 if y > 0 else -.3)) for x, y in WELL], Z[5]+.9, WALL)
    m.cap([(x*1.02, y+(.3 if y > 0 else -.3)) for x, y in WELL], Z[5]+.9, STONE, [WELL[::-1]])
    z, top = Z[1]+.5, Z[1]+2.4
    m.quad((-15, S0, z), (15, S0, z), (15, -1.3, top), (-15, -1.3, top), SKY)
    m.quad((-15, -1.3, top), (15, -1.3, top), (15, S1, z), (-15, S1, z), SKY)
    for i in range(1, 10 if m.detail else 4):
        x = -15+30*i/(10 if m.detail else 4)
        m.wire((x, S0, z+.05), (x, -1.3, top+.05), .06, PALE)
        m.wire((x, -1.3, top+.05), (x, S1, z+.05), .06, PALE)
    for face in m.walls(WELL[::-1]):
        n = bays(face.length)
        for floor in range(2, 5):
            for i in range(n):
                face.panel((i+.5)*face.length/n, Z[floor]+.8, 1.3, 2, DARK, .06)
            if m.detail:
                face.box(face.length/2, Z[floor]-.1, face.length, .5, .2, IRON, .25)


def build(m):
    m.box(0, 0, 0, 2*E+.4, 2*N+.4, .06, pavers("a89c8a"), bottom=False)
    ground(m)
    low, high = plan(NOTCH), plan(BACK)
    m.sides(low, Z[1], low, Z[4], WALL)
    m.sides(high, Z[4], high, Z[5], WALL)
    for s in (-1, 1):
        x0, x1 = sorted((s*C, s*W))
        m.quad((x0, BACK, Z[4]+.04), (x1, BACK, Z[4]+.04), (x1, NOTCH, Z[4]+.04),
               (x0, NOTCH, Z[4]+.04), ROOF)
    m.cap(high, Z[5]+.02, ROOF, [WELL[::-1]])
    facade(m, low, [1, 2, 3])
    facade(m, high, [4])
    for side in (0, 11):
        face = m.walls(low)[side]
        n = bays(face.length)
        for i in range(n):
            bay(m, face, side, 0, i, n)
    balconies(m)
    roof(m)
    well(m)
    for y in (-9, 0, 9):
        m.light(E-1.6, y, 4.6, 6.5, "ffc98a")
    m.light(0, MID-1.2, 4.6, 6.5, "ffc98a")
