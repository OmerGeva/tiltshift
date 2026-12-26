"""The Ritz-Carlton and JW Marriott tower at L.A. LIVE.

Local +Y runs along the tower, 28.1 degrees east of north. Zero height is the
median lidar ground level. Wall planes, the curved section, the setbacks, decks
and helipad are measured from USGS returns. Glass colours, run lengths, rooms
and the street frontage are original approximations. Every sign is a blank band.
"""
from math import cos, sin, tau
from zlib import crc32
from art import circle, glass, metal, pavers, warm, water

OUTLINE = [(-10.7, -44.1), (39.6, -44.1), (39.6, -30.6), (75.6, -30.6), (77, 26.4),
           (10.7, 26.4), (10.7, 36.6), (-5.4, 37.5), (-12.5, 37.5), (-12.5, 21.8), (-10.7, 21.8)]

PLACE = dict(name="The Ritz-Carlton, Los Angeles", at=[-118.266943, 34.045317],
             group="building", angle=-28.1, view=[18, -4, 92, 16.75, 60, -48],
             detail=80, replace=[OUTLINE])

# Half width of the curved slabs at each height, averaged over both faces.
SECTION = [(0, 11), (14.5, 11.4), (35, 12), (50, 12.4), (65, 12.75), (80, 13.15), (95, 13.55),
           (110, 13.86), (125, 14.25), (140, 14.6), (155, 14.92), (162, 14.75), (170, 14),
           (180, 12.4), (188, 10.8), (194, 9.5), (200, 8.1)]
# North frame of the hotel wing. It bows out in the middle and in at the top.
BOW = [(0, 24.7), (20, 25), (35, 25.4), (50, 25.8), (65, 26.15), (75, 25.9), (82, 25.4), (88.5, 24.3)]

LOW = [14.5+(69.3-14.5)*i/18 for i in range(19)]     # 3.04 m hotel floors
MID = [69.3+3.05*i for i in range(1, 5)]
HIGH = [81.5+3.84*i for i in range(1, 31)]           # 3.84 m upper floors
FLOORS = LOW+MID+HIGH
ROOF, TOP, DECK, RIM = 196.6, 200, 187.6, 189.1

PANES = [glass(c) for c in ("6fa6c6", "8dbbd0", "4c82b4", "a6c8d4", "5f98bf", "35639c", "7fa9ba")]
SPANDREL = [metal(c) for c in ("e3ebee", "c3d6e0", "86b0cd", "3b68a2", "d5e2e8", "a9bcc6")]
CORE, CORE_BAND, CORE_FAR = glass("6c9dbb"), metal("9dbccd"), glass("7ba8c1")
DARK, SLOT = glass("2c4358"), "33404d"
SILVER, FRAME, DECKING = metal("c9d3d9"), metal("aab6be"), "c4c4bd"
MEMBRANE, PLANT, STONE = "dcdedb", metal("a7afb3"), "cdc7ba"
HAZE = glass("a9c4d2")
ROOMS = [warm(c) for c in ("93aab4", "a0b1b5", "8ba3b2")]


def at(table, z):
    for (a, p), (b, q) in zip(table, table[1:]):
        if z <= b:
            return p+(q-p)*(z-a)/(b-a)
    return table[-1][1]


def pick(*key):
    return crc32("/".join(map(str, key)).encode())


def runs(name, k, length, unit):
    """Long bars of one colour. The same seed serves both levels of detail."""
    out, u, i = [], 0, 0
    while u < length-.01:
        h = pick(name, k, i)
        v = u+unit*(3+h % 8)
        if length-v < unit*3:
            v = length
        out.append((u, v, h >> 8))
        u, i = v, i+1
    return out


def banded(m, name, P, length, floors, clip=None):
    """Coloured floor bars on any ruled face. P(u, z) returns a point."""
    for k, (z, top) in enumerate(zip(floors, floors[1:])):
        sill = z+(top-z)*.3
        full = clip(z) if clip else length
        for u, v, h in runs(name, k, length, 1.52):
            v = min(v, full)
            if u >= v:
                continue
            pane = PANES[h % len(PANES)]
            if m.detail:
                m.quad(P(u, sill), P(v, sill), P(v, top), P(u, top), pane)
            else:
                mix = pane if h % 3 else HAZE   # sills and panes blend at a distance
                m.quad(P(u, z), P(v, z), P(v, top), P(u, top), mix)
        if m.detail:
            for u, v, h in runs(name+"s", k, length, 3.04):
                v = min(v, full)
                if u < v:
                    m.quad(P(u, z), P(v, z), P(v, sill), P(u, sill), SPANDREL[h % 6])


def rooms(m, name, P, length, floors, out, clip=None, share=9):
    """Occupied rooms, one bay each. Both levels keep the same ones."""
    bays = round(length/3.6)
    for k, (z, top) in enumerate(zip(floors, floors[1:])):
        for i in range(bays):
            h = pick(name, "room", k, i)
            a, b = (i+.14)*length/bays, (i+.86)*length/bays
            if h % 100 >= share or (clip and b > clip(z)):
                continue
            lo, hi = z+(top-z)*.36, z+(top-z)*.86
            q = [P(a, lo), P(b, lo), P(b, hi), P(a, hi)]
            m.quad(*[(x+out[0], y+out[1], t) for x, y, t in q], ROOMS[(h >> 9) % 3])


def grid(m, name, a, b, floors, share=7, lines=5):
    """The plain curtain wall in the recesses and at the tower ends."""
    w = m.wall(a, b)
    L, s = w.length, w.length/2
    w.panel(s, floors[0], L, floors[-1]-floors[0], CORE if m.detail else CORE_FAR, 0)
    if m.detail:
        for z in floors[1:-1]:
            w.panel(s, z-.24, L, .48, CORE_BAND, .05)
        for i in range(1, lines):
            w.panel(L*i/lines, floors[0], .14, floors[-1]-floors[0], SILVER, .09)
    rooms(m, name, lambda u, z: w.pt(u, z), L, floors, (w.sn*.14, -w.cs*.14), share=share)


def slab(m, s, y0, y1, knee, base, clip=None):
    """One curved glass slab. s=-1 turns it half round for the other side."""
    def P(u, z):
        return (-s*at(SECTION, z), s*(y1-u), z)

    def inner(y, z, x=10.4):
        return (-s*x, s*y, z)
    name, length, leg = "west" if s > 0 else "east", y1-y0, y1-knee
    low = [z for z in LOW if z >= base]
    high = [LOW[-1]]+MID+HIGH
    banded(m, name+"leg", P, leg, low)
    rooms(m, name+"leg", P, leg, low, (-s*.14, 0))
    banded(m, name, P, length, high, clip)
    rooms(m, name, P, length, high, (-s*.14, 0), clip)
    # Parapet crest above the roof, with a real back.
    a, b = HIGH[-1], TOP
    m.quad(P(0, a), P(length, a), P(length, b), P(0, b), SPANDREL[1])
    n0, n1 = (-s*7.6, s*y1), (-s*7.6, s*y0)
    m.quad((*n1, ROOF), (*n0, ROOF), (*n0, b), (*n1, b), FRAME)
    m.quad(P(0, b), P(length, b), (*n1, b), (*n0, b), SILVER)
    # Shaped ends, soffit and the return beside the recess.
    zs = [z for z, _ in SECTION if LOW[-1] < z]
    for y, side, lo in ((y1, 1, base), (y0, -1, LOW[-1])):
        heights = [lo]+[z for z in ([35, 50, 65] if lo < 60 else [])]+zs
        for z, t in zip(heights, heights[1:]):
            u = 0 if side > 0 else length
            xi = 10.4 if t <= DECK+1 else 5.5 if side > 0 else 7.6
            q = [inner(y, z, xi), P(u, z), P(u, t), inner(y, t, xi)]
            m.quad(*(q if side > 0 else q[::-1]), CORE)
        if m.detail:                        # bright edge line up the full curve
            for z, t in zip(heights, heights[1:]):
                m.beam(P(0 if side > 0 else length, z), P(0 if side > 0 else length, t), .16, SILVER, 4)
    z = LOW[-1]
    m.quad(P(leg, z), inner(knee, z), inner(y0, z), P(length, z), SLOT)
    m.quad(P(leg, base), inner(knee, base), inner(knee, z), P(leg, z), CORE)
    # The slab stands clear as a thick blade beside the lower deck.
    end = 24.5 if s > 0 else 30
    m.quad((-s*5.5, s*end, DECK), (-s*5.5, s*y1, DECK), (-s*5.5, s*y1, ROOF), (-s*5.5, s*end, ROOF), PLANT)
    m.quad((-s*5.5, s*end, ROOF), (-s*5.5, s*y1, ROOF), (-s*7.6, s*y1, ROOF), (-s*7.6, s*end, ROOF), MEMBRANE)


def tower(m):
    low = LOW+MID
    core = low+HIGH[:-2]
    core[-1] = RIM
    grid(m, "north", (10.45, 36.4), (-10.4, 36.4), core, lines=8)
    grid(m, "south", (-10.4, -41.6), (10.45, -41.6), core, lines=8)
    grid(m, "northeast", (10.45, 25.7), (10.45, 36.4), core, lines=5)
    grid(m, "southwest", (-10.4, -30.7), (-10.4, -41.6), core, lines=5)
    grid(m, "westrecess", (-10.4, 22), (-10.4, -30.7), LOW, lines=18)
    grid(m, "eastrecess", (10.45, -27), (10.45, 2.8), LOW, lines=10)
    slab(m, 1, -30.7, 37.3, 22, 0+LOW[0])
    slab(m, -1, -25.7, 42.7, 27, LOW[0], lambda z: 44.1 if z < 83 else 99)


def equipment(m):
    """Main roof, two lower decks, plant, helipad and flagpoles."""
    m.cap([(-7.6, -30), (7.6, -30), (7.6, 24.5), (-7.6, 24.5)], ROOF, MEMBRANE)
    m.quad((7.6, 24.5, DECK), (-5.5, 24.5, DECK), (-5.5, 24.5, ROOF), (7.6, 24.5, ROOF), PLANT)
    m.quad((-7.6, -30, DECK), (5.5, -30, DECK), (5.5, -30, ROOF), (-7.6, -30, ROOF), PLANT)
    m.quad((10.2, 24.5, DECK), (7.6, 24.5, DECK), (7.6, 24.5, TOP), (8.3, 24.5, TOP), CORE)
    m.quad((-10.2, -30, DECK), (-7.6, -30, DECK), (-7.6, -30, TOP), (-8.3, -30, TOP), CORE)
    for s, y0, y1 in ((1, 24.5, 36.4), (-1, 30, 41.6)):
        m.cap([(s*x, s*y) for x, y in ((-5.5, y0), (10.45, y0), (10.45, y1), (-5.5, y1))], DECK, DECKING)
        for a, b in (((-5.5, y1-.35), (10.1, y1-.35)), ((10.1, y1-.35), (10.1, y0))):
            m.quad((s*a[0], s*a[1], DECK), (s*b[0], s*b[1], DECK), (s*b[0], s*b[1], RIM), (s*a[0], s*a[1], RIM), PLANT)
        for a, b, c, d in ((-5.5, y1-.35, 10.45, y1), (10.1, y0, 10.45, y1-.35)):
            m.cap([(s*a, s*b), (s*c, s*b), (s*c, s*d), (s*a, s*d)], RIM, SILVER)
        m.box(s*-2.4, s*(y0+7.5), DECK, 3.2, 5.2, 1.9, PLANT, bottom=False)
        m.box(s*7, s*(y0+6), DECK, 2.6, 7.4, 1.6, PLANT, bottom=False)
        if m.detail:
            m.box(s*2.3, s*(y0+3), DECK, 5.5, 1.5, 1.2, FRAME, bottom=False)
    # Lift overruns and the ramps up to the pad.
    for y, d in ((10.6, 5.8), (-15, 6.6)):
        m.box(-1.3, y, ROOF, 4.6, d, 1.2, PLANT, bottom=False)
        m.box(2.7, y, ROOF, 3, d+1.2, 3.2, FRAME, bottom=False)
    # Folded roof crane north of the helipad.
    hub = (-.8, 18.4)
    m.box(*hub, ROOF, 2, 2, 3, PLANT, bottom=False)
    for x, y in ((-6, 23), (1.8, 24), (-5, 11.5), (5.2, 13.6)):
        m.beam((*hub, 200.2), (x, y, 200.2), .28 if m.detail else .4, SILVER, 4)
    # Round helipad with a sloping rim.
    n = 36 if m.detail else 18
    pad, rim, under = circle(0, -2.5, 9.3, n), circle(0, -2.5, 10.1, n), circle(0, -2.5, 8.4, n)
    m.cap(pad, 202.3, "d9d6d0")
    m.sides(rim, 202.45, pad, 202.3, SILVER)
    m.sides(under, 200.9, rim, 202.45, FRAME)
    m.cap(under[::-1], 200.9, SLOT)
    for i in range(6):
        x, y = 5.6*cos(tau*(i+.5)/6), -2.5+5.6*sin(tau*(i+.5)/6)
        m.column(x, y, ROOF, .32, 4.4, FRAME, 6 if m.detail else 4, cap=False)
    if m.detail:
        mark = circle(0, -2.5, 6.6, n), circle(0, -2.5, 6.1, n)
        for (a, b), (c, d) in zip(zip(mark[0], mark[0][1:]+mark[0][:1]), zip(mark[1], mark[1][1:]+mark[1][:1])):
            m.quad((*a, 202.36), (*b, 202.36), (*d, 202.36), (*c, 202.36), "b86f62")
    # Plain flags. Lidar returns reach 216 and 214 m at these two points.
    for x, y, top, tint in ((8, -23.6, 216, "b9474c"), (-7.8, 30, 214, "e9edf0")):
        m.column(x, y, 199.8, .16, top-199.8, SILVER, 5, .1)
        a, b = (x, y, top-.4), (x+4.6, y+.9, top-.7)
        c, d = (x+4.6, y+.9, top-3.3), (x, y, top-3)
        m.quad(a, d, c, b, tint)
        m.quad(b, c, d, a, tint)


def wing(m):
    """The 22-storey hotel wing. Coloured frames fold round plain recesses."""
    x0, x1, z0, z1 = 10.45, 75.1, 14.5, 86
    band = LOW[-1:]+[72.6, 75.9, 79.2, 82.5, z1]
    grid(m, "wingsouth", (x0, 2.8), (61, 2.8), LOW, lines=20)
    grid(m, "wingnorth", (60.7, 23.8), (x0, 23.8), LOW, lines=20)
    grid(m, "wingeast", (x1, 1.4), (x1, 23.8), LOW+band[1:], lines=9)

    def S(u, z): return (12.9+u, 1.4, z)
    def SL(u, z): return (61+u, 1.4, z)
    def N(u, z): return (77-u, at(BOW, z), z)
    for name, P, length, floors, dy in (("ws", S, 62.2, band, -.14), ("wsl", SL, 14.1, LOW, -.14),
                                        ("wn", N, 63.4, band, .14), ("wnl", N, 16.3, LOW, .14)):
        banded(m, name, P, length, floors)
        rooms(m, name, P, length, floors, (0, dy), share=11)
    z = LOW[-1]
    m.quad((12.7, 2.8, z), (61, 2.8, z), (61, 1.4, z), (12.7, 1.4, z), SLOT)
    m.quad((61, 2.8, z0), (61, 1.4, z0), (61, 1.4, z), (61, 2.8, z), CORE)
    m.quad((60.7, 23.8, z), (13.6, 23.8, z), (13.6, at(BOW, z), z), (60.7, at(BOW, z), z), SLOT)
    heights = [0, 20, 35, 50, 65, 75, 82, 88.5]
    for a, b in zip(heights, heights[1:]):
        p, q = at(BOW, a), at(BOW, b)
        m.quad((77, 23.6, a), (77, p, a), (77, q, b), (77, 23.6, b), CORE)
        m.quad((x1, 23.6, a), (77, 23.6, a), (77, 23.6, b), (x1, 23.6, b), CORE)
        if b <= 65 and a >= 20:
            m.quad((60.7, p, a), (60.7, 23.8, a), (60.7, 23.8, b), (60.7, q, b), CORE)
        if m.detail:
            m.beam((77, p, a), (77, q, b), .16, SILVER, 4)
    m.quad((60.7, 25, 14.5), (60.7, 23.8, 14.5), (60.7, 23.8, 20), (60.7, 25, 20), CORE)
    p, q = at(BOW, z1), at(BOW, 88.5)
    m.quad((77, p, z1), (13, p, z1), (13, q, 88.5), (77, q, 88.5), SPANDREL[1])
    m.quad((13, 23.6, 83), (77, 23.6, 83), (77, 23.6, 88.5), (13, 23.6, 88.5), FRAME)
    m.quad((13, 23.6, 88.5), (77, 23.6, 88.5), (77, q, 88.5), (13, q, 88.5), SILVER)
    # Roof terrace: parapet, pool, planted edge and the plant screens.
    m.cap([(13, 1.8), (74.7, 1.8), (74.7, 23.6), (13, 23.6)], 83, pavers("cbc8bf"))
    for a, b in (((74.7, 1.8), (13, 1.8)), ((74.7, 23.6), (74.7, 1.8))):
        m.quad((*a, 83), (*b, 83), (*b, z1), (*a, z1), FRAME)
    m.cap([(13, 1.4), (x1, 1.4), (x1, 1.8), (13, 1.8)], z1, SILVER)
    m.cap([(74.7, 1.8), (x1, 1.8), (x1, 23.6), (74.7, 23.6)], z1, SILVER)
    m.box(53.8, 6.6, 83, 14.6, 4.3, .22, "e9e7df", bottom=False)
    m.box(53.8, 6.6, 83.05, 13.8, 3.5, .24, water("49b3c4"), bottom=False)
    m.box(20, 13, 83, 14, 21, 3.4, FRAME, top=MEMBRANE, bottom=False)
    m.box(18.2, 12.5, 86.4, 3, 17, 1.6, PLANT, bottom=False)
    m.box(41, 22, 83, 26, 3, 2.4, PLANT, bottom=False)
    m.box(59.5, 18.6, 83, 13, 9.8, 3.7, FRAME, top=MEMBRANE, bottom=False)
    m.box(59, 22.4, 86.7, 11, 1.5, 1.5, PLANT, bottom=False)
    m.box(59, 14.4, 86.7, 11, 1.2, 1.7, PLANT, bottom=False)
    for i in range(5):
        if m.detail:
            m.box(34+i*3.4, 3.4, 83, 2.6, 1, .8, "7d9a68", bottom=False)
            m.box(48.4+i*2.7, 10.4, 83, .8, 1.9, .5, "f1efe8", bottom=False)
    m.light(53.8, 6.6, 84, 9, "8fdcea")
    m.light(36, 12, 85, 9, "ffd3a0")


def signs(m):
    """Blank panels where the hotel names stand."""
    w = [(-38, 186.6), (-10, 186.6)]
    p = [(at(SECTION, z)+.3) for z in (185.4, 189.2)]
    m.quad((p[0], w[0][0], 185.4), (p[0], w[1][0], 185.4), (p[1], w[1][0], 189.2), (p[1], w[0][0], 189.2), DARK)
    m.wall((42, 1.4), (70, 1.4)).panel(14, 78.6, 26, 3.4, DARK, .3)
    m.quad((74, at(BOW, 78.6)+.3, 78.6), (50, at(BOW, 78.6)+.3, 78.6),
           (50, at(BOW, 82)+.3, 82), (74, at(BOW, 82)+.3, 82), DARK)


def frontage(m, name, a, b, top, stone=False):
    """Street wall: tall lobby glass, a dark transom and a pale fascia."""
    w = m.wall(a, b)
    L, s = w.length, w.length/2
    head = 9.6
    w.panel(s, 0, L, head, DARK if not stone else STONE, 0)
    w.panel(s, head, L, top-head, STONE if stone else SILVER, 0)
    n = max(2, round(L/6))
    for i in range(n):
        h = pick(name, i)
        u = (i+.5)*L/n
        if stone:
            w.panel(u, .4, L/n*.7, 4.2, DARK, .08)
        if h % 5 < 2:
            w.panel(u, .4, L/n*.5, 2.7, ROOMS[h % 3], .14)
        elif h % 5 == 2 and not stone:
            w.panel(u, 5.6, L/n*.5, 2.6, ROOMS[h % 3], .14)
        if m.detail:
            w.box(i*L/n+.3, 0, .5, .5, head, SILVER, .12)
            if not stone:
                w.panel(u, .3, .12, head-.3, FRAME, .1)
    if m.detail:
        w.panel(s, 4.7, L, .5, FRAME, .16)
        for z in (11.2, 12.8):
            w.panel(s, z, L, .1, FRAME, .05)
        for i in range(1, n, 2):
            m.light(*w.xy(i*L/n, 1.2), 3.6, 7, "ffd3a0")


def podium(m):
    ring = [(-10.7, -44), (39.5, -44), (39.5, -30.5), (75.3, -30.5), (75.3, 23.8), (-10.4, 23.8)]
    for i, (a, b) in enumerate(zip(ring[:4], ring[1:5])):
        frontage(m, f"podium{i}", a, b, 14.5, i == 3)
        w = m.wall(a, b)                    # upstand around the pool deck
        w.box(w.length/2, 14.5, w.length, .35, 1, SILVER, -.18)
    frontage(m, "north", (75.1, 23.8), (10.45, 23.8), 14.5)
    frontage(m, "drop", (10.45, 25.7), (10.45, 36.4), 14.5)
    frontage(m, "olympic", (10.45, 36.4), (-10.4, 36.4), 14.5)
    frontage(m, "georgia", (-10.4, 22), (-10.7, -44), 14.5, True)
    # Foot of the northwest leg, continuous with the slab above.
    foot = [(-10.4, 37.3), (-11.4, 37.3), (-11.4, 22), (-10.4, 22)]
    for a, b in ((foot[0], foot[1]), (foot[2], foot[3])):
        m.wall(a, b).panel(.5, 0, 1, 14.5, SILVER, 0)
    frontage(m, "northwest", foot[1], foot[2], 14.5)
    m.quad((61, 23.8, 14.5), (77, 23.8, 14.5), (77, 25, 14.5), (61, 25, 14.5), SLOT)
    deck = pavers("c9c4b8")
    m.cap([(-10.7, -44), (39.5, -44), (39.5, -30.5), (75.3, -30.5), (75.3, 2.8), (10.45, 2.8), (10.45, -41.6), (-10.7, -41.6)], 14.5, deck)
    # Deck pools sit where the laser found no return.
    for x, y, w, d in ((34.6, -14.5, 11, 5.8), (46.3, -15.5, 12.2, 5.8)):
        m.box(x, y, 14.5, w, d, .2, water("43a9ba"), bottom=False)
    m.light(41, -15, 15.5, 11, "7fd6e6")
    for x, y, w, d, h in ((25.5, -6, 16, 7.5, 3.6), (56.5, -4.5, 9, 7, 2.7), (67.5, -5, 11, 10, 3.9), (47.5, -25.3, 13, 1.8, 3.6)):
        if h == 3.6:                        # open trellis
            for i in range(4):
                sx, sy = (-1 if i % 2 else 1), (-1 if i > 1 else 1)
                m.box(x+sx*(w/2-.3), y+sy*(d/2-.3), 14.5, .3, .3, h-.3, FRAME, top=False, bottom=False)
            if m.detail:
                for i in range(9):
                    m.box(x-w/2+(i+.5)*w/9, y, 14.5+h-.3, .5, d, .3, "9b8a72")
            else:
                m.box(x, y, 14.5+h-.3, w, d, .3, "b3aa9a")
        else:
            m.box(x, y, 14.5, w, d, h, STONE, top=MEMBRANE, bottom=False)
    for x, y, w, d in ((25, -41.5, 24, 1.8), (57, -28.3, 26, 1.6), (72.8, -20, 1.8, 14), (23, -33, 9, 3)):
        m.box(x, y, 14.5, w, d, .8, "78945f", bottom=False)
    for i, (x, y) in enumerate(((16, -40.5), (27, -40.3), (35, -40.5), (50, -28), (62, -28), (71, -26), (58, -14), (22, -20))):
        m.tree(x, y, 14.9, 4.5+i % 3, "palm")
    # Curved entrance canopy on Olympic Boulevard, at 7 m.
    edge = [(17, 32.6), (40, 32.9), (52, 32), (62, 29.8), (68, 27)]
    ring = [(17, 23.9), (68, 23.9)]+edge[::-1]
    m.prism(ring, 6.6, 7.2, SILVER, cap=MEMBRANE, bottom=True)


def build(m):
    podium(m)
    tower(m)
    equipment(m)
    wing(m)
    signs(m)
