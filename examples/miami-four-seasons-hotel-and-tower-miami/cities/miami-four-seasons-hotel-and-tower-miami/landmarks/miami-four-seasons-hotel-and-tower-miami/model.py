"""Four Seasons Hotel & Tower Miami, 1435 Brickell Avenue.

X runs along the side streets toward the bay, Y toward the north side street.
Outlines, floor levels, the fold in the south wall and the crown come from
USGS laser returns. Heights are above the pavement, 1.0 m NAVD88.
"""
from art import circle, glass, leaf, metal, rectangle, warm, water, window

BODY = [(-43, -27.8), (-9.6, -27.8), (-9.6, -10), (23.8, -10), (23.8, 25.8), (-23.6, 25.8),
        (-23.6, 21.7), (-43.6, 22.8), (-45.7, -6), (-43.4, -29.3)]
DRIVE = "868d90"
DECK = [(23.8, -12), (33, -12), (33, -52.7), (90, -52.9), (101, -49.6), (106.1, -46), (112.7, -38),
        (117.8, -30), (119.6, -22), (120.6, -14), (119.7, -5), (117.9, 2), (114.1, 10),
        (107.9, 18), (100.5, 24.4), (39, 24.4), (39, 14), (23.8, 14)]
HALL = [(-1, -52.7), (33, -52.7), (33, -12), (-1, -12)]
ANNEX = [(-42.6, -52.7), (-21.5, -52.7), (-21.5, -29.4), (-42.6, -29.4)]
SITE = [(-48, -53.9), (90, -54.1), (101.5, -50.8), (107, -47), (113.6, -38.7), (118.9, -30.4),
        (120.8, -22), (121.8, -14), (120.9, -4.8), (119.1, 2.4), (115.1, 10.6), (108.7, 18.9),
        (101, 25.6), (27, 25.6), (27, 30.6), (-47.6, 30.6)]

PLACE = dict(name="Four Seasons Hotel & Tower Miami", at=[-80.19187, 25.75895], angle=-13.3,
             group="tower", view=[14, -10, 101, 17.2, 62, -46], detail=60,
             anchor=[0, 0, 239.5],
             replace=[BODY, HALL, ANNEX, DECK],
             lot=dict(ground=SITE, surface="plaza"))

GLASS = glass("557b94")
DEEP = glass("3d5f78")
PALE = glass("7b9fb1")
SPANDREL = glass("a6c3c9")
SILL = glass("8fb5b0")
SCREEN = glass("83a9ac")
DARK = glass("26343f")
LITBAY = window("5b7688")      # daytime glass tint, warm room at night
DIMBAY = warm("48677f")
WHITE = "cbd1d5"
SILVER = metal("bcc6cd")
PANEL = "bac1c7"
ROOF = "b9b6ae"
PIT = "7c8083"
TAN = "d3c3a7"
STONE = "b8b4ab"
SLATE = "59615f"
PAVING = "cbb598"
HEDGE = leaf("55793f")
CANVAS = "eeece4"
POOL = water("4fb6c8")

# Pavement, garage and office floors, then 18 hotel and 31 residential floors.
OFFICE = [12.7, 18.2, 23.7, 28.7, 32.7, 36.8, 40.8, 44.7, 48.6, 52.6, 56.7]
HOTEL = [64.2+i*3.083 for i in range(18)]
FOLD = 119.7
HOMES = [FOLD+i*3.377 for i in range(31)]
ROOFLINE = 224.4
FLOORS = OFFICE+[60.6]+HOTEL+HOMES
BASE = 9.2


def south(z):
    """The south wall is plumb to the first residence, then leans back."""
    return -10+max(0, z-FOLD)*.0231


def occupied(face, floor, bay):
    n = (face*37+floor*floor*7+bay*bay*11+floor*bay*5+floor*3) % 97
    z = FLOORS[floor]
    return n < (27 if z < 57 else 9 if z < FOLD-1 else 7)


class Lean:
    """The inclined south wall, with the same panel call as art.Wall."""
    def __init__(self, m, left, right):
        self.m, self.left, self.length = m, left, right-left

    def panel(self, s, z, w, h, tint, out=.1):
        a, b = self.left+s-w/2, self.left+s+w/2
        lo, hi = south(z)-out, south(z+h)-out
        self.m.quad((a, lo, z), (b, lo, z), (b, hi, z+h), (a, hi, z+h), tint)


def bays(m, w, face, levels, n, margin=.5, band=SPANDREL, white=False):
    """Continuous sill bands with individual rooms between them."""
    step = (w.length-2*margin)/n
    for z in levels:
        f = FLOORS.index(z)
        top = (FLOORS+[ROOFLINE])[f+1]
        tall = min(top-z-1.35, 2.6)
        if white:
            w.panel(w.length/2, z-.42, w.length, .72, WHITE, .16)
            if m.detail:
                w.panel(w.length/2, z+.22, w.length, .66, SILL, .09)
        else:
            w.panel(w.length/2, z-.42, w.length, 1.08, band, .14)
        for i in range(n):
            s = margin+(i+.5)*step
            if occupied(face, f, i):
                w.panel(s, z+.92, step*.78, tall*.86, LITBAY if (f+i) % 3 else DIMBAY, .2)
            elif m.detail and (f*5+i*7+face+f*i) % 9 == 0:
                w.panel(s, z+.86, step*.92, tall, PALE if (f+i) % 2 else DEEP, .11)


def mullions(m, w, z, top, n, tint=DEEP):
    if m.detail:
        for i in range(1, n):
            w.panel(w.length*i/n, z, .13, top-z, tint, .09)


def balconies(m, side):
    """A narrow open recess between the north tower and the south blade."""
    x = side*23.05+.1
    for f, z in enumerate(FLOORS):
        if z < 28:
            continue
        if m.detail:
            m.box(x, 3.7, z-.28, 1.25, 4.36, .3, WHITE)
        a, b = (1.55, 5.85) if side > 0 else (5.85, 1.55)
        o = x+side*.64
        m.quad((o, a, z-.28), (o, b, z-.28), (o, b, z+.92), (o, a, z+.92), "aebcc4")


def tower(m):
    # North block, a slim recess and the inclined south blade.
    m.prism(rectangle(.1, 15.85, 47.4, 19.9), BASE, ROOFLINE, GLASS, cap=PIT, bottom=True)
    m.box(.1, 3.7, BASE, 44.6, 4.42, 227.4-BASE, DEEP, top=ROOF)
    lower = [(-23.5, -10), (23.7, -10), (23.7, 1.5), (-23.5, 1.5)]
    m.prism(lower, BASE, FOLD, GLASS, cap=False)
    r = south(227)
    m.prism([(-23.5, -8.55), (23.7, -8.55), (23.7, 1.5), (-23.5, 1.5)], FOLD, 227, GLASS, cap=ROOF,
            roof=[(-23.5, r+1.45), (23.7, r+1.45), (23.7, 1.5), (-23.5, 1.5)])
    for a, b in ((-23.5, -12.9), (-10.3, 10.4), (13, 23.7)):
        m.prism([(a, -10), (b, -10), (b, -8.5), (a, -8.5)], FOLD, 227, GLASS, cap=ROOF,
                roof=[(a, r), (b, r), (b, r+1.5), (a, r+1.5)])
    # The parapet closes the two balcony slots at the roof.
    m.box(.1, r+.72, 226.65, 47.3, 1.52, .75, WHITE)

    for a, b in ((-12.9, -10.3), (10.4, 13)):
        for z in HOMES:
            y = south(z)
            if m.detail:
                m.box((a+b)/2, y+.78, z-.28, b-a, 1.4, .3, WHITE)
            m.quad((a, y+.05, z-.28), (b, y+.05, z-.28), (b, y+.05, z+.9), (a, y+.05, z+.9), "b4c0c6")

    ring = rectangle(.1, 15.85, 47.4, 19.9)
    east, north, west = m.walls(ring)[1:]
    for k, (w, n) in enumerate(((east, 6), (north, 15), (west, 6))):
        mullions(m, w, BASE, ROOFLINE, n*2)
        bays(m, w, k, FLOORS, n)
    high = [z for z in FLOORS if z >= FOLD-.01]
    low = [z for z in FLOORS if 28 < z < FOLD-.01]
    bays(m, Lean(m, -23.5, 23.7), 4, [z for z in low if z > 57], 15, white=True)
    bays(m, Lean(m, -9.4, 23.7), 5, [z for z in low if z < 57], 11, white=True)
    for k, (a, b, n) in enumerate(((-23.5, -12.9, 3), (-10.3, 10.4, 7), (13, 23.7, 3))):
        bays(m, Lean(m, a, b), 6+k, high, n, white=True)

    # Blade ends: glazing wraps the corner, then a solid metal pier.
    for side in (-1, 1):
        x = 23.7 if side > 0 else -23.5
        def end(z, h, a, b, tint, out):
            p, q = x+side*out, z+h
            lo = [(p, a if a is not None else south(z), z), (p, b, z), (p, b, q),
                  (p, a if a is not None else south(q), q)]
            m.quad(*(lo if side > 0 else (lo[1], lo[0], lo[3], lo[2])), tint)
        end(BASE, FOLD-BASE, -3.4, 1.5, PANEL, .2)
        end(FOLD, 235.2-FOLD, -3.1, -2.1, PANEL, .2)
        end(FOLD, 235.2-FOLD, -.1, 1.5, PANEL, .2)
        for f, z in enumerate(FLOORS):
            if z < 28:
                continue
            end(z-.42, .75, None, -3.1, WHITE, .16)
            if z >= FOLD-.01:
                end(z-.55, 1.35, -2.1, -.1, PANEL, .17)
            if occupied(9+side, f, 2):
                end(z+.92, 1.72, -7.3, -4.4, LITBAY, .2)
            if m.detail and z >= FOLD-.01 and occupied(12+side, f, 1):
                end(z+.95, 1.7, -1.95, -.25, DIMBAY, .2)
    balconies(m, 1)
    balconies(m, -1)
    if m.detail:
        # Louvres at the plant floor above the offices.
        for i in range(12):
            north.panel(15+i*1.6, 61.4, .8, 2.2, DARK, .22)


def crown(m):
    # Glass parapet around the north roof. It stands clear of the plant.
    for x, y, w, d in ((.1, 25.25, 47.4, 1.1), (.1, 6.35, 47.4, .9),
                       (-23.05, 15.75, 1.1, 17.9), (23.25, 15.75, 1.1, 17.9)):
        m.box(x, y, ROOFLINE, w, d, 6.55, SCREEN, bottom=False)
        m.box(x, y, 230.95, w+.1, d+.1, .38, SILVER)
    m.box(.1, 23.4, ROOFLINE, 45, 2.6, 3.4, ROOF, bottom=False)
    for x in (-19, 19.2):
        m.box(x, 15, ROOFLINE, 6.9, 14.2, 3.2, ROOF, bottom=False)
    m.box(1.7, 9.9, ROOFLINE, 22.6, 7.6, 7.4, "a9aca8", bottom=False)
    for x in (-5.4, 5.8):
        m.box(x, 17.6, ROOFLINE, 8.6, 3, 7.2, "969d9f", bottom=False)
        if m.detail:
            for t in (-2.7, 0, 2.7):
                m.column(x+t, 17.6, 231.6, 1.1, .24, "50595d", 10)
    # A high wall crosses the south blade, with a metal fin at either end.
    m.box(.1, -2.1, 227, 47.3, 1, 8.6, PANEL, bottom=False)
    for side in (-1, 1):
        x = .1+side*19.55
        ring = rectangle(x, -.55, 8.1, 4.1)
        m.prism(ring, 227, 235.2, PANEL, cap=False)
        a, b, c, d = ring
        m.quad((*a, 236.6), (*b, 236.6), (*c, 235.2), (*d, 235.2), SILVER)
        m.quad((*a, 235.2), (*b, 235.2), (*b, 236.6), (*a, 236.6), PANEL)
        m.tri((*b, 235.2), (*c, 235.2), (*b, 236.6), PANEL)
        m.tri((*d, 235.2), (*a, 235.2), (*a, 236.6), PANEL)
    m.box(.1, 1.1, 232.9, 31.2, .45, .7, SILVER)
    if m.detail:
        for i in range(5):
            x = -15.5+i*7.8
            m.beam((x, 1.1, 227.3), (x, 1.1, 233), .17, SILVER, 4)
            m.beam((x, -1.7, 233.2), (x+(3.9 if i < 4 else 0), 1.1, 233.2), .16, SILVER, 4)
    m.box(9.4, 1.4, 233.5, 1.9, 1.5, 5.3, "8e979b")
    for x, y in ((.1, 1.4), (20.7, 0)):
        m.beam((x, y, 233.5), (x, y, 239.1), .1, SILVER, 4)


def lobby(m):
    """Deep, lit ground floor on the north drive and the avenue."""
    m.box(.1, 7.2, 0, 43.4, 30.8, BASE, DARK, top=False, bottom=False)
    for i in range(6):
        x = -20.4+i*8.2
        m.box(x, 24.6, 0, 1.35, 1.35, BASE, STONE, top=False, bottom=False)
        if i < 5:
            for t in (-1.45, 1.45):
                m.quad((x+4.1+t+1.2, 22.75, .5), (x+4.1+t-1.2, 22.75, .5), (x+4.1+t-1.2, 22.75, 5.8),
                       (x+4.1+t+1.2, 22.75, 5.8), LITBAY)
            m.light(x+4.1, 24, 2.6, 6, "ffc986")
    # The entrance drive passes beneath the offices from the north to the south.
    m.box(-18, 26.6, 0, 5.6, 7.8, .14, DRIVE, bottom=False)
    m.box(-15.6, -41.6, 0, 11.6, 24.4, .14, DRIVE, bottom=False)
    m.box(-2, 27.2, 8.15, 9.6, 5.8, .75, SILVER)
    if m.detail:
        for x in (-6, 2):
            m.column(x, 29.5, 0, .2, 8.2, SILVER, 8, cap=False)
        for x, w in ((-11, 5), (13, 14)):
            m.box(x, 28.5, 0, w, 1.6, .75, SLATE, top=HEDGE, bottom=False)
        for x in (-12.5, -9.5, 8, 13, 18):
            m.tree(x, 28.5, .7, 7, "palm")


def offices(m):
    low, soffit, roof = 0, 8.4, 56.7
    inset = [(-40.4, -25.8), (-10.6, -25.8), (-10.6, -10), (-21.5, -10), (-21.5, 19.8), (-40.4, 19.8)]
    m.prism(inset, low, soffit, DARK, cap=False)
    body = [(-43.2, -27.8), (-9.6, -27.8), (-9.6, -9.9), (-23.5, -9.9), (-23.5, 21.7), (-43.2, 21.7)]
    m.prism(body, soffit, roof, GLASS, cap=ROOF, bottom=True)
    pent = [(-39, -17), (-17.4, -17), (-17.4, -9.9), (-23.5, -9.9), (-23.5, 16.5), (-39, 16.5)]
    m.prism(pent, roof, 61.2, STONE, cap="9d9a93")
    walls = m.walls(body)
    levels = [z for z in OFFICE if z < 56]
    for k, w in ((0, walls[0]), (1, walls[1]), (4, walls[4])):
        n = round(w.length/3)
        w.panel(w.length/2, soffit, w.length, 1.7, TAN, .16)
        w.panel(w.length/2, 56.1, w.length, 1.1, WHITE, .16)
        for j, z in enumerate(levels):
            w.panel(w.length/2, z-.62, w.length, 1.35, WHITE, .16)
            for i in range(n):
                s = w.length*(i+.5)/n
                if occupied(20+k, j, i):
                    w.panel(s, z+.86, 2.35, 2, LITBAY, .2)
                elif m.detail and (i+j*3) % 5 == 0:
                    w.panel(s, z+.8, 2.7, 2.3, DEEP, .1)
        if m.detail:
            for i in range(1, n):
                w.panel(w.length*i/n, soffit+1.7, .11, 46, DEEP, .12)
        if k != 1:
            s = .7 if k == 0 else w.length-.7
            w.panel(s, soffit, 1.4, 48.8, WHITE, .19)
    # A freestanding glass screen folds along the avenue. No sign is shown.
    front = [(-43.6, 22.8), (-45.7, -6), (-43.4, -29.3)]
    back = [(-42.9, -29.3), (-45.15, -6), (-43.1, 22.8)]
    m.prism(front+back, soffit, 61.5, PALE, cap=SILVER, bottom=True)
    for k, (a, b) in enumerate(zip(front, front[1:])):
        w = m.wall(a, b)
        n = round(w.length/3.2)
        for j, z in enumerate(levels+[56.7]):
            w.panel(w.length/2, z+.75, w.length, 2.55, DEEP, .08)
            if m.detail:
                w.box(w.length/2, z-.05, w.length, .5, .2, SILVER, .3)
            else:
                w.panel(w.length/2, z-.05, w.length, .3, SILVER, .3)
            for i in range(n):
                if z < 56 and occupied(24+k, j, i):
                    w.panel(w.length*(i+.5)/n, z+.9, w.length/n*.8, 2.05, LITBAY, .15)
        if m.detail:
            for i in range(1, n):
                w.panel(w.length*i/n, soffit, .1, 53, "6d8797", .12)
        for i in range(4):
            s = w.length*(i+.5)/4
            m.column(*w.xy(s, -1.4), 0, .62, soffit, STONE, 10 if m.detail else 6, cap=False)
            m.light(*w.xy(s, -.4), 2.6, 5.6, "ffcb84")
        inner = m.wall((-40.4, w.a[1]-2.5), (-40.4, w.b[1]+2.5))
        for i in range(5):
            inner.panel(inner.length*(i+.5)/5, .7, 2.9, 4.6, LITBAY if (i+k) % 2 else DARK, .1)
    if m.detail:
        for x, y in ((-46.5, -22), (-47, -14), (-47, 4), (-46.7, 12)):
            m.box(x, y, 0, 1.3, 5, .6, SLATE, top=HEDGE, bottom=False)


def annex(m):
    m.prism(ANNEX, 0, 27.4, TAN, cap=ROOF)
    m.box(-31.8, -40, 27.4, 15, 20.4, 4.9, STONE, bottom=False, top="a5a49e")
    for y in (-47, -42, -36, -32):
        m.column(-31.8, y, 32.3, 1.25, .22, "545c5e", 10 if m.detail else 5)
    walls = m.walls(ANNEX)
    for k, s, width in ((0, 6.2, 8.4), (3, 12.5, 14)):
        w = walls[k]
        w.panel(s, 6.6, width, 17.2, DEEP, .12)
        for j in range(4):
            w.panel(s, 6.5+j*4.3, width, .5, SILVER, .18)
            for i in range(3):
                if (i*2+j+k) % 4 == 0:
                    w.panel(s+(i-1)*width/3, 7.3+j*4.3, width/3-.6, 2.6, LITBAY, .2)
        w.panel(w.length/2, 0, w.length, 5.4, SLATE, .1)
    # Upper bridge over the entrance court, and the dark stone water wall.
    m.box(-11.2, -49.6, 13.5, 20.6, 6.2, 11.7, STONE)
    w = m.wall((-21.4, -52.7), (-1, -52.7))
    for j in range(2):
        w.panel(10.2, 15.2+j*4.6, 19, 2.7, DEEP, .1)
        for i in (1, 4):
            w.panel(2.7+i*3.1+j, 15.4+j*4.6, 2.4, 2.2, LITBAY, .15)
    m.box(-5.3, -29.5, 0, 8.4, 34, 22, SLATE, top=HEDGE, bottom=False)
    m.light(-14.5, -44, 3, 7.5, "ffc98c")


def garage(m):
    for ring, top in ((DECK, 21.4), (HALL, 27.4)):
        m.prism(ring, 0, top, TAN, cap=PAVING if ring is DECK else ROOF)
    m.box(31.4, 17.6, 0, 15.2, 7.2, 18.2, TAN, top=PAVING, bottom=False)
    south_side = m.wall((-1, -52.7), (33, -52.7)), m.wall((33, -52.7), (90, -52.9))
    for k, w in enumerate(south_side):
        n = round(w.length/8.4)
        step = w.length/n
        for j in range(5):
            for i in range(n):
                z = 2.8+j*3.45
                on = (i*3+j*5+k) % 11 == 0
                w.panel((i+.5)*step, z, step-.75, 1.62, DIMBAY if on else DARK, .09)
        if m.detail:
            for i in range(n+1):
                w.box(min(max(i*step, .3), w.length-.3), 0, .55, .5, 19.4, "c8cbc7", .1)
    walls = m.walls(DECK)
    for i, w in enumerate(walls):
        # Solid guard around the terrace, planted along the garden edges.
        if 1 < i < 15:
            w.box(w.length/2, 21.4, w.length+.2, .45, 1.2, TAN, -.24)
            if i > 3:
                w.box(w.length/2, 21.4, w.length-.4, 1.5, 2.1, HEDGE, -1.3)
        if 2 < i < 8:
            for j in range(3):
                w.panel(w.length/2, 2.8+j*3.45, w.length-.9, 1.62, DARK, .09)
        if i == 14 and m.detail:
            for j in range(8):
                w.box((j+.5)*w.length/8, 0, .9, .6, 21.4, TAN, .1)
    # Metal hall above the garage. Its roof garden is reduced to plain beds.
    for w in (m.wall((-1, -52.7), (33, -52.7)), m.wall((33, -52.7), (33, -12))):
        w.panel(w.length/2, 21.6, w.length, 5.8, PANEL, .14)
        if m.detail:
            w.panel(w.length/2, 22.2, w.length-6, 2.2, DEEP, .2)
    for x, y, w, d in ((2.5, -32.2, 3, 36.4), (28, -32.2, 4, 36.4), (15, -48.2, 22, 4.4), (15, -20, 22, 12)):
        m.box(x, y, 27.4, w, d, 1.1, "aeb0ab", bottom=False)
    m.box(15, -36, 27.4, 21.4, 19.4, .16, "bfa79b", bottom=False)
    if m.detail:
        for i in range(12):
            x, y = 7+(i % 4)*5.3, -42+(i//4)*6
            m.column(x, y, 27.5, 1.05, .5, HEDGE, 8, .75)
        for i in range(6):
            m.box(6+i*3.5, -14.9, 28.5, 1.9, 3.1, 1, CANVAS, bottom=False)


def terrace(m):
    z = 21.4
    pools = ([(58, -35), (91, -35), (91, -20.4), (58, -20.4)],
             [(58.4, 7.2), (75, 7.2), (75, 13.7), (58.4, 13.7)],
             [(98, -41), (105, -39), (111.4, -30), (113.8, -18), (113, -6), (109, 4), (101, 7.4),
              (103.4, -6), (103, -22), (99.4, -32)],
             circle(57.7, -26.7, 2.4, 14 if m.detail else 8))
    for i, ring in enumerate(pools):
        if m.detail:
            c = [sum(p[j] for p in ring)/len(ring) for j in (0, 1)]
            rim = [(x+(.45 if x > c[0] else -.45), y+(.45 if y > c[1] else -.45)) for x, y in ring]
            m.prism(rim, z, z+.12, "e4dcc9")
        m.prism(ring, z, z+(.3 if i == 3 else .19), POOL)
    # Planting between the two pools and the small terrace buildings.
    m.box(75, -5.5, z, 34, 9, 1.4, HEDGE, bottom=False)
    m.box(47, 17.5, z, 14, 6, 3.6, TAN, top=HEDGE, bottom=False)
    m.box(45, -41, z, 12, 9, 3.9, TAN, top=ROOF, bottom=False)
    m.box(50.5, -17.5, z, 7, 8, 1.5, HEDGE, bottom=False)
    for x, y, w, d in ((31, 6.5, 11.6, 10), (31, -5, 11.6, 8)):
        m.box(x, y, z+4.9, w, d, .35, CANVAS)
        if m.detail:
            for a in (-1, 1):
                for b in (-1, 1):
                    m.box(x+a*(w/2-.4), y+b*(d/2-.4), z, .22, .22, 4.95, WHITE, top=False, bottom=False)
    for i in range(9):
        x = 57+i*4
        if m.detail:
            for a in (-1.2, 1.2):
                m.box(x+a, -49.2, z, .12, 2.3, 2.3, CANVAS, bottom=False)
        base = rectangle(x, -49.2, 2.8, 2.8)
        m.prism(base, z+2.3, z+3.2, CANVAS, cap=False, roof=[(x, -49.2)]*4)
    for i in range(12):
        m.tree(60.5+i*2.7, -5.5+(i % 3-1)*2.4, z+.8, 7.8+(i % 3)*.6, "")
    for i in range(13):
        m.tree(59+i*2.6, -38.8-(i % 2)*4.4, z, 8.8+(i % 3)*.5, "palm")
    for i in range(20):
        x = 100.6+(i % 4)*3.3+(2 if i < 12 else .6)-(1.6 if i > 15 else 0)
        y = -35+(i//4)*8.6+(i % 2)*3.7
        if m.detail:
            m.column(x, y, z, 1.05, .55, "e4dcc9", 8, cap=HEDGE)
        m.tree(x, y, z+.4, 8.6+(i % 4)*.6, "palm")
    for x, y in ((60, -44), (75, -44), (90, -44), (67, 3), (82, 12), (95, -14), (53, -30), (44, 4)):
        m.light(x, y, z+2.2, 5.2, "ffd39a", True)
    for x, y in ((66, -27.7), (75, -27.7), (84, -27.7), (66.7, 10.4)):
        m.light(x, y, z+.5, 7, "64d6e2")


def build(m):
    lobby(m)
    tower(m)
    crown(m)
    offices(m)
    annex(m)
    garage(m)
    terrace(m)
