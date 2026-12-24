"""UCSB Library (Davidson Library). Original geometry, massing from USGS lidar.

X and Y below are metres in the ucsb survey frame, shifted once by `at()`.
Z is above the surveyed grade beside the paseo (16.5 m survey elevation).
"""
from zlib import crc32
from art import glass, window, curtain, metal, clay, brick

PLACE = dict(name='Davidson Library', at=[-119.84547788737682, 34.4137746324192],
             angle=0, group="attraction", view=[0, -4, 9, 18.0, 58, 128],
             anchor=[0, -27.3, 40], detail=52, replace=[])

OX, OY = 48, -25
WHITE, STUCCO = "f2eee5", "ece7dc"
CREAM, SHADE = "e9dcc4", "cdbda3"
BLOCK = brick("a08375")
CONCRETE, ROOF, GRAVEL = "918d84", "d9d3c3", "aaa396"
TILE = clay("b9694b")
FRAME = metal("6d7473")
PANE, ROOM = glass("2f434b"), window("56625f")
HALL = curtain("5f8488")
SOLAR = "26324a"
FOOT = -2.4          # walls run below grade, the south side is about 1.2 m lower
DEEP = -6.5          # the survey terrain dips falsely under the south wing


def at(x, y): return x-OX, y-OY
def ring(points): return [at(*p) for p in points]
def rect(x0, x1, y0, y1): return ring([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])


def busy(*key, share=22):
    """Same occupied rooms on every build and at both detail levels."""
    return crc32(repr(key).encode()) % 100 < share


def block(m, x0, x1, y0, y1, z0, z1, paint, cap=None):
    m.prism(rect(x0, x1, y0, y1), z0, z1, paint, cap)


def parapet(m, x0, x1, y0, y1, z, h, paint, t=.35):
    """Low upstand on a flat roof."""
    for a, b, c, d in ((x0, x1, y0, y0+t), (x0, x1, y1-t, y1),
                       (x0, x0+t, y0+t, y1-t), (x1-t, x1, y0+t, y1-t)):
        block(m, a, b, c, d, z, z+h, paint)


def side(m, a, b): return m.wall(at(*a), at(*b))


def opening(m, w, s, z, wide, high, key, share=22, out=.05):
    w.panel(s, z, wide, high, ROOM if busy(*key, share=share) else PANE, out)
    if m.detail:
        n = max(1, round(wide/1.15))
        for i in range(1, n):
            w.panel(s-wide/2+wide*i/n, z, .09, high, FRAME, out+.03)
        w.panel(s, z+high*.24, wide, .09, FRAME, out+.04)


def glazing(m, w, z, h, step, level=2.6, margin=0):
    """Tall glass hall. Rooms inside are lit by the renderer in small cells."""
    L = w.length-2*margin
    w.panel(w.length/2, z, L, h, HALL, .05)
    if m.detail:
        n = max(1, round(L/step))
        for i in range(n+1):
            w.panel(margin+.06+(L-.12)*i/n, z, .1, h, FRAME, .1)
        k = 1
        while k*level < h-.4:
            w.panel(w.length/2, z+k*level, L, .1, FRAME, .11)
            k += 1


# ---------------------------------------------------------------- 1967 tower
def tower(m):
    x0, x1, y0, y1 = 16.2, 79.8, -64, -40.7
    base, storey, rows = 3.9, 3.1, 6
    crown, fascia, top = base+storey*rows, 25.7, 28.15
    a0, a1, b0, b1 = x0+1.25, x1-1.25, y0+1.25, y1-1.25
    block(m, a0, a1, b0, b1, FOOT, base, CONCRETE, False)
    block(m, a0, a1, b0, b1, base, crown, CREAM)
    block(m, a0+1.5, a1-1.5, b0+1.5, b1-1.5, crown, fascia, PANE, False)
    m.prism(rect(x0, x1, y0, y1), fascia, top, CREAM, GRAVEL, bottom=True)
    parapet(m, x0, x1, y0, y1, top, .25, CREAM, .5)

    # Nine bays long, three wide, with block piers up to the fascia.
    px = [x0+.7+(x1-x0-1.4)*i/9 for i in range(10)]
    py = [y0+.7+(y1-y0-1.4)*i/3 for i in range(4)]
    for i, x in enumerate(px):
        w = .7 if i in (0, 9) else .5
        for lo, hi in ((y0+.02, b0+.4), (b1-.4, y1-.02)):
            block(m, x-w, x+w, lo, hi, FOOT, fascia, BLOCK, False)
    for i, y in enumerate(py):
        w = .7 if i in (0, 3) else .5
        for lo, hi in ((x0+.02, a0+.4), (a1-.4, x1-.02)):
            block(m, lo, hi, y-w, y+w, FOOT, fascia, BLOCK, False)

    def bay(w, s0, s1, first, slots, key):
        """Dark slots behind cream floor bands. Lit rooms sit between them."""
        low, wide = base+first*storey, s1-s0
        pitch = wide/slots
        for i in range(slots):
            s = s0+pitch*(i+.5)
            w.panel(s, low+.4, pitch*.6, crown-low-.8, PANE, .04)
            for k in range(first, rows):
                if busy(key, i//2, k, share=17):
                    w.panel(s, base+k*storey+.62, pitch*.6, storey-1.0, ROOM, .06)
                if m.detail:
                    w.panel(s, base+k*storey+.32, pitch*.6, .5, SHADE, .07)
        for k in range(first+1, rows):
            w.panel((s0+s1)/2, base+k*storey-.34, wide, .68, CREAM, .1)
        if m.detail:
            for i in range(slots+1):
                w.box(s0+pitch*i, low, pitch*.2, .34, crown-low, CREAM, .1)

    def blank(w, s0, s1, key):
        """Mostly solid precast bay with one narrow slot beside the pier."""
        s = s1-.75
        w.panel(s, base+.4, .7, crown-base-.8, PANE, .04)
        for k in range(rows):
            if busy(key, k, share=17):
                w.panel(s, base+k*storey+.62, .7, storey-1.0, ROOM, .06)
            if k:
                w.panel((s0+s1)/2, base+k*storey-.3, s1-s0, .6, CREAM, .1)
        if m.detail:
            for i in range(4):
                w.box(s0+(s1-s0-1.3)*i/3+.1, base, .2, .34, crown-base, CREAM, .1)

    south, north = side(m, (a0, b0), (a1, b0)), side(m, (a1, b1), (a0, b1))
    for i in range(9):
        l, r = px[i]+(.7 if i == 0 else .5), px[i+1]-(.7 if i == 8 else .5)
        bay(south, l-a0, r-a0, 0 if i in (0, 1, 8) else 3, 5, ('s', i))
        bay(north, a1-r, a1-l, 0 if i == 8 else 2, 5, ('n', i))
    for name, w, flip in (('w', side(m, (a0, b1), (a0, b0)), True),
                          ('e', side(m, (a1, b0), (a1, b1)), False)):
        for i in range(3):
            l, r = py[i]+(.7 if i == 0 else .5), py[i+1]-(.7 if i == 2 else .5)
            s = (b1-r, b1-l) if flip else (l-b0, r-b0)
            if i == 1: bay(w, *s, 0, 5, name)
            else: blank(w, *s, (name, i))
    # Bracket line under the fascia.
    if m.detail:
        for w in (side(m, (x0, y0), (x1, y0)), side(m, (x1, y1), (x0, y1)),
                  side(m, (x0, y1), (x0, y0)), side(m, (x1, y0), (x1, y1))):
            n = round(w.length/.95)
            for i in range(n):
                w.panel(w.length*(i+.5)/n, fascia+.05, .42, .32, SHADE, .04)

    # Screened penthouse, plant and the surveyed antenna group.
    block(m, 22.4, 73.5, -57, -47.6, top, 33.85, CREAM, GRAVEL)
    for w in (side(m, (23.4, -57), (72.5, -57)), side(m, (72.5, -47.6), (23.4, -47.6))):
        w.panel(w.length/2, top+2.3, w.length, 3.1, metal("4d4b48"), .05)
        if m.detail:
            for i in range(17):
                w.panel(w.length*i/16, top+2.3, .14, 3.1, metal("77736c"), .09)
    block(m, 40, 52, -51.4, -48.6, 33.85, 34.5, metal("b9b7ae"))
    for x, y, z in ((27.2, -49.9, 37.65), (44.4, -49.2, 37.35), (25.7, -49.4, 37.0),
                    (37.1, -53.6, 36.95), (31.6, -50.1, 36.8), (33.7, -53.7, 36.85)):
        m.beam((*at(x, y), 33.8), (*at(x, y), z), .09, metal("c9cccb"), 3)
        if m.detail:
            m.beam((*at(x-.6, y), z-.8), (*at(x+.6, y), z-.8), .05, metal("c9cccb"), 3)


# --------------------------------------------------------- paseo entrance hall
def paseo(m):
    block(m, 14.5, 74, -42, -27.4, FOOT, 10.7, STUCCO, False)
    m.prism(rect(6.5, 79.5, -40.2, -27.3), 10.55, 11.2, "e4dfd3", ROOF, bottom=True)
    glazing(m, side(m, (14.5, -27.6), (14.5, -39.5)), 0, 10.4, 1.5)
    glazing(m, side(m, (74, -40.2), (74, -27.4)), 0, 10.4, 1.5)
    glazing(m, side(m, (73.4, -27.4), (68.2, -27.4)), 8.3, 2.1, 1.5)
    # The tall freestanding blade and the lower one holding the west canopy.
    block(m, 12, 13.5, -43, -32.6, FOOT, 12.65, WHITE)
    block(m, 8.2, 13.8, -28.6, -27.6, FOOT, 10.55, WHITE, False)
    for x0, x1, y0, y1, posts in ((7.6, 14.4, -32.5, -28.7, ()),
                                  (74.1, 81.4, -39.6, -28.6, ((80.9, -39), (80.9, -29.2)))):
        z = 4.3
        for y in (y0, y1-.25):
            block(m, x0, x1, y, y+.25, z, z+.3, metal("dcdcd4"))
        n = 9 if m.detail else 4
        for i in range(n):
            x = x0+(x1-x0-.25)*i/(n-1)
            block(m, x, x+.25, y0+.25, y1-.25, z+.02, z+.24, metal("dcdcd4"))
        for x, y in posts:
            block(m, x-.12, x+.12, y-.12, y+.12, FOOT, z, metal("dcdcd4"), False)
    for a, b in (((14.5, -28.8), (14.5, -32.4)), ((74, -38.6), (74, -31))):
        w = side(m, a, b)
        w.panel(w.length/2, 0, w.length, 2.7, glass("577175"), .13)
        if m.detail:
            for i in range(5):
                w.panel(w.length*i/4, 0, .12, 2.7, metal("aeb3af"), .16)
            w.panel(w.length/2, 2.6, w.length, .25, metal("aeb3af"), .16)
        m.light(*w.xy(w.length/2, 2.5), 3.4, 7, "ffcf94")


# ------------------------------------------------- original two-story library
def original(m):
    eave, ridge, flat = 7.95, 9.95, 8.15
    block(m, 15.4, 72.9, -27.5, 36.9, FOOT, eave-.3, STUCCO, False)
    block(m, 72.9, 75.9, 26, 36.9, FOOT, eave-.3, STUCCO, False)
    o = ring([(14.7, -27.4), (73.5, -27.4), (73.5, 25.4), (76.5, 25.4), (76.5, 37.5), (14.7, 37.5)])
    # Clay tile hips on four sides of a sunken flat roof.
    a, b, c, d = rect(24.4, 64.6, -19, 27.6)
    lo = [(*p, eave) for p in o]
    A, B, C, D = [(*p, ridge) for p in (a, b, c, d)]
    j = (*at(64.6, 25.4), ridge)
    m.quad(lo[0], lo[1], B, A, TILE)
    m.quad(lo[1], lo[2], j, B, TILE)
    m.tri(j, lo[2], lo[3], STUCCO)
    m.quad(lo[3], lo[4], C, j, TILE)
    m.quad(lo[4], lo[5], D, C, TILE)
    m.quad(lo[5], lo[0], A, D, TILE)
    m.sides(o, eave-.32, o, eave, WHITE)
    m.cap(o[::-1], eave-.32, WHITE)
    m.sides([d, c, b, a], flat, [d, c, b, a], ridge, STUCCO)
    m.cap([a, b, c, d], flat, ROOF)
    # Raised roof, its south leg and the short duct run beside it.
    m.prism(ring([(30, -20.4), (43.5, -20.4), (43.5, -27.4), (52.2, -27.4), (52.2, 8.4), (30, 8.4)]),
            flat, 12.15, STUCCO, ROOF)
    block(m, 52.2, 64, -15.4, -13.1, flat, 9.6, metal("c2c1b8"))
    block(m, 61.6, 64, -13.1, -5, flat, 9.4, metal("c2c1b8"))
    for i in range(7):
        block(m, 27, 50, 10.4+2.3*i, 11.9+2.3*i, 8.55, 8.68, SOLAR)
    for i in range(5):
        block(m, 54.5, 60.5, -8+2.6*i, -6.4+2.6*i, 8.55, 8.68, SOLAR)

    # West: four white study-room frames between board-marked concrete walls.
    w = side(m, (15.4, 36.9), (15.4, -27.3))
    w.panel(w.length/2, 0, w.length, eave-.4, CONCRETE, .03)
    if m.detail:
        for k in range(1, 7):
            w.panel(w.length/2, k*1.08, w.length, .06, "7d7a73", .06)
    for i, (y0, y1) in enumerate(((20.7, 30), (7, 16.2), (-6.9, 2.4), (-20.6, -11.2))):
        block(m, 11.2, 15.5, y0+.15, y1-.15, FOOT, 7.25, WHITE, ROOF)
        block(m, 10, 11.2, y0, y1, FOOT, 8.7, WHITE)
        f = side(m, (10, y1), (10, y0))
        L = f.length
        opening(m, f, L*.36, 2.6, L*.46, 3.9, ('pav', i, 0), 40)
        opening(m, f, L*.72, .2, L*.22, 6.3, ('pav', i, 1), 40)
        for q, e in enumerate((side(m, (11.2, y0+.15), (15.4, y0+.15)),
                               side(m, (15.4, y1-.15), (11.2, y1-.15)))):
            opening(m, e, 2.1, 3, 2.2, 3.6, ('pave', i, q), 25)
        block(m, 7.6, 10, y0+.8, y1-.8, FOOT, .35, "cfc9bc")

    # East: white wall, paired windows, one glazed and one solid ground-floor room.
    block(m, 72.9, 79.4, 7, 29, FOOT, 4.1, WHITE, ROOF)
    parapet(m, 72.9, 79.4, 7, 29, 4.1, .85, WHITE)
    block(m, 72.9, 79, -14.2, 7, FOOT, 3.7, STUCCO, False)
    m.prism(rect(72.9, 79.5, -14.5, 7), 3.7, 4.1, "e4dfd3", ROOF, bottom=True)
    glazing(m, side(m, (79, -14.2), (79, 6.9)), 0, 3.7, 1.5, 2.6)
    glazing(m, side(m, (73, -14.2), (79, -14.2)), 0, 3.7, 1.5, 2.6)
    e = side(m, (79.4, 7), (79.4, 29))
    for i in range(8):
        opening(m, e, 1.9+2.6*i, 1, 1.1, 2.2, ('er', i))
    e = side(m, (72.9, -27.3), (72.9, 26))
    for i in range(20):
        s = 1.9+2.62*i
        opening(m, e, s, 5, 1.6, 2.1, ('e2', i//2), 28)
        if s < 12:
            opening(m, e, s, 1, 1.6, 2.3, ('e1', i//2), 28)
    e = side(m, (75.9, 26), (75.9, 36.9))
    for i in range(4):
        opening(m, e, 1.7+2.5*i, 5, 1.5, 2.1, ('j2', i))
        if i > 1: opening(m, e, 1.7+2.5*i, 1, 1.5, 2.3, ('j1', i))


# ------------------------------------------------------- north addition, 2016
def addition(m):
    # Link between the original block and the addition.
    block(m, 39.6, 68, 37.4, 46.6, FOOT, 9.4, STUCCO, ROOF)
    block(m, 39.6, 68, 27.7, 37.4, 8.2, 10, STUCCO, ROOF)
    block(m, 68, 72.4, 37.4, 46.6, FOOT, 4.4, STUCCO, ROOF)
    glazing(m, side(m, (39.6, 46.4), (39.6, 37.6)), 0, 8.6, 1.5)
    glazing(m, side(m, (68, 37.6), (68, 46.4)), 4.7, 3.7, 1.5)
    for i in range(6):
        block(m, 43, 64, 29+1.4*i, 29.9+1.4*i, 10.3, 10.43, SOLAR)

    # White two-story podium, long concrete east block, recessed upper floor.
    m.prism(ring([(14, 48.3), (37, 48.3), (37, 60), (61.5, 60), (61.5, 71.4), (14, 71.4)]),
            FOOT, 9.6, WHITE, ROOF)
    block(m, 61.5, 85.8, 46.6, 69.4, FOOT, 13.65, CONCRETE, ROOF)
    block(m, 26.2, 61.5, 46.6, 69.4, FOOT, 13.65, WHITE, ROOF)
    parapet(m, 61.5, 85.8, 46.6, 69.4, 13.65, .65, CONCRETE)
    parapet(m, 37, 61.5, 46.6, 69.4, 13.65, .55, WHITE)
    block(m, 77.5, 87.4, 44.6, 54.4, FOOT, 9.4, STUCCO, ROOF)
    block(m, 39.6, 64, 48.1, 63.7, 13.65, 18.1, WHITE, ROOF)
    block(m, 39.3, 64.3, 47.8, 64, 17.75, 18.15, WHITE, ROOF)
    for i in range(6):
        block(m, 67, 82, 50+2.6*i, 51.6+2.6*i, 14.25, 14.38, SOLAR)

    # Glass reading room below its broad floating roof.
    block(m, 16.2, 36.8, 51, 69.4, 9.6, 14.5, STUCCO, False)
    glazing(m, side(m, (16.2, 69.4), (16.2, 51)), 9.7, 4.7, 1.55, 2.4)
    glazing(m, side(m, (36.8, 69.4), (16.2, 69.4)), 9.7, 4.7, 1.55, 2.4)
    glazing(m, side(m, (16.2, 51), (26.2, 51)), 9.7, 4.7, 1.55, 2.4)
    slab, under = rect(12, 37, 49.4, 72.5), rect(13.4, 36.9, 50.6, 71)
    m.cap(under[::-1], 14.35, "d8cdb8")
    m.sides(under, 14.35, slab, 14.85, "d8cdb8")
    m.prism(slab, 14.85, 15.3, "e4dfd3", ROOF)
    for i in range(5):
        block(m, 17, 32, 54+3*i, 55.8+3*i, 15.45, 15.58, SOLAR)

    # North rhythm: broad and narrow openings trade places between floors.
    w = side(m, (61.5, 71.4), (14, 71.4))
    step = w.length/9
    for i in range(9):
        s = step*(i+.5)
        for k, z in enumerate((.4, 5.2)):
            wide = 3.2 if (i+k) % 2 == 0 else 1.15
            opening(m, w, s, z, wide, 3.8, ('north', i, k), 32)
            if m.detail and wide > 2:
                w.panel(s, z+3.8, wide, .8, "aaa89f", .05)
    if m.detail:
        w.panel(w.length/2, 4.65, w.length, .07, SHADE, .06)
    top = side(m, (61.5, 69.4), (37, 69.4))
    for i in range(12):
        opening(m, top, 1.05+2.036*i, 9.75, 1.85, 1.35, ('strip', i), 25)
    # West: open ground-floor bays with slim windows above.
    w = side(m, (14, 71.4), (14, 48.3))
    for i in range(6):
        s = w.length*(i+.5)/6
        opening(m, w, s, .1, 2.6, 3.8, ('west', i, 0), 32)
        opening(m, w, s, 5.2, .95, 3.8, ('west', i, 1), 32)
    w = side(m, (14, 48.3), (37, 48.3))
    for i in range(5):
        opening(m, w, 2.6+4.3*i, .1, 3.1, 3.8, ('court', i, 0), 32)
        opening(m, w, 2.6+4.3*i, 5.2, 1.1, 3.8, ('court', i, 1), 32)
    # Board-marked concrete is nearly blind.
    w = side(m, (85.8, 54.6), (85.8, 69.4))
    for i in range(3):
        opening(m, w, 3+4.4*i, 10.2, 1.2, 2.2, ('east', i))
    if m.detail:
        for w in (side(m, (85.8, 69.4), (61.5, 69.4)), w):
            for k in range(1, 7):
                w.panel(w.length/2, k*1.95, w.length, .07, "7d7a73", .04)


# -------------------------------------------- 1978 four-story octagonal wing
def octagon(m):
    o = ring([(33.5, -75.8), (16, -93.2), (16, -107.8), (28.5, -120.3), (39.5, -120.3),
              (42.8, -123.7), (53.3, -123.7), (56.6, -120.3), (67.4, -120.3),
              (79.3, -107.8), (79.3, -93.2), (72.5, -86.8), (72.5, -75.8)])
    block(m, 33.6, 69, -76, -62.8, DEEP, 14.3, BLOCK, ROOF)
    block(m, 30, 33.6, -78, -62.8, DEEP, 10.8, CREAM, ROOF)
    block(m, 69, 72.4, -78, -62.8, DEEP, 10.8, CREAM, ROOF)
    m.prism(o, DEEP, 15.05, BLOCK, GRAVEL)
    for k, w in enumerate(m.walls(o)):
        # Cream edge upstand, spandrels, and recessed-looking panes between piers.
        w.box(w.length/2, 13.1, w.length, .36, 2.55, CREAM, 0)
        if k == len(o)-1:          # against the connector
            continue
        covered = k in (0, 11)     # tile lean-to hides the lower floors
        n = max(1, round((w.length-1.6)/4.6))
        inner = w.length-1.8
        for f, z in enumerate((-.6, 3.2, 7.1, 10.7)):
            if covered and f < 2: continue
            if f: w.box(w.length/2, z-1.15, inner, .3, 1.15, CREAM, .1)
            for i in range(n):
                p = inner/n
                opening(m, w, .9+p*(i+.5), z, p-.75, 2.35, ('oct', k, i, f), 24)
    for x in (30, 72.4):
        w = side(m, (x, -63.9), (x, -77)) if x == 30 else side(m, (x, -77), (x, -63.9))
        for i in range(3):
            opening(m, w, 2.3+4.2*i, 7.2, 3, 2.3, ('conn', x, i))
    # Low clay-tile skirts wrapping the joint with the tower.
    lo, hi = 4.4, 6.6
    for outer, inner in ((((24, -62.9), (24, -77.5), (16, -85.4)), ((30, -62.9), (30, -79.2), (16, -93.1))),
                         (((72.9, -83.2), (79, -77.5), (79, -62.9)), ((72.5, -83.2), (72.5, -80), (72.5, -62.9)))):
        p, q = ring(outer), ring(inner)
        for i in range(2):
            m.quad((*p[i], lo), (*p[i+1], lo), (*q[i+1], hi), (*q[i], hi), TILE)
            w = m.wall(p[i], p[i+1])
            w.panel(w.length/2, DEEP, w.length, lo-DEEP, CREAM, 0)
            n = max(1, round(w.length/4))
            for a in range(n):
                opening(m, w, w.length*(a+.5)/n, -.4, 2.3, 3, ('skirt', outer[0][0], i, a), 28)
        for a, b in ((p[0], q[0]), (p[-1], q[-1])):
            for r, s in ((a, b), (b, a)):
                zr, zs = (lo if r in p else hi), (lo if s in p else hi)
                m.quad((*r, DEEP), (*s, DEEP), (*s, zs), (*r, zr), CREAM)
    # Long eight-sided tile lantern with the central skylight.
    a = ring([(28.5, -111.5), (68.5, -111.5), (73.3, -107), (73.3, -94.5),
              (68.5, -90), (28.5, -90), (23.3, -94.5), (23.3, -107)])
    b = ring([(30.3, -108), (66.6, -108), (69, -105.6), (69, -95.9),
              (66.6, -93.5), (30.3, -93.5), (27.8, -95.9), (27.8, -105.6)])
    m.prism(a, 15.05, 18.0, TILE, "94796c", b)
    block(m, 44.3, 51.5, -104, -97, 18, 18.9, CREAM)
    block(m, 44.7, 51.1, -103.6, -97.4, 18.9, 19.2, glass("34454c"))
    if m.detail:
        for i in range(1, 4):
            block(m, 44.6+1.63*i, 44.75+1.63*i, -103.6, -97.4, 19.2, 19.28, FRAME)
        block(m, 57.6, 61.2, -83.8, -76.4, 15.05, 15.75, metal("b9b7ae"))


def build(m):
    tower(m)
    paseo(m)
    original(m)
    addition(m)
    octagon(m)
