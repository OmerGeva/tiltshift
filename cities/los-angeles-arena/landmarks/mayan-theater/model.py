"""The Mayan Theater, 1927, on South Hill Street in Downtown Los Angeles.

The origin is the middle of the outline. Hill Street is on the negative Y side
and the alley is on the positive Y side. Extents, roof levels and the rooftop
equipment follow the 2023 federal lidar. Zero is the Hill Street sidewalk.
Every sign is a blank panel.
"""
from math import cos, pi, sin

from art import ashlar, brass, ceramic, glass, lit, metal, warm, washed

W, E = -15.35, 15.35              # side walls
FRONT, BREAK = -22.25, -6.9       # Hill Street face, back of the front block
RIDGE = -14.95                    # crest of the front roof
STAGE, REAR = 5.0, 22.2           # splayed stage walls, alley wall
AW, AE = -12.65, 12.5             # auditorium between the exit courts
FLAT = 16.17                      # auditorium roof
FLY, FLYTOP = 21.39, 22.55        # stage roof and its parapet
TOWER, TOWERTOP = 27.38, 27.95    # fan tower roof and its parapet

PLACE = dict(
    name="Mayan Theater",
    at=[-118.259040648, 34.040461963],
    angle=-127.5,
    group="attraction",
    view=[0, -8, 9.5, 19.6, 58, 145],
    detail=60,
    # The canopy over the sidewalk is part of the building, so it has its own mask.
    replace=[[W, FRONT, E, REAR], [-6.1, -25.75, 6.1, FRONT]],
)

PINK = ashlar("cfab99")
PINK_EDGE = ashlar("d9bcab")
CREAM = ceramic("e3dfc9")
PALE = ceramic("cdd5c4")
TEAL = ceramic("8fb3a6")
BLUE = ceramic("87a6b4")
OLIVE = ceramic("a9a56a")
RUST = ceramic("a8664b")
INK = "35383a"
SOOT = "2b2d2f"
CONCRETE = "d5cbb8"
SEAM = "bfb4a0"
ROOF = "c9c8c1"
TAR = "8d8983"
SHEET = "c6c9c6"
STEEL = metal("5b5d5e")
RED = metal("9c4438")
PANE = glass("37434a")
GLOW = warm("8c7a58")
BRONZE = brass("8d7146")
NEON = lit("ff9d6e")

BAY = 2.15                        # spacing of the seven tall windows
WINDOWS = [(i - 3) * BAY for i in range(7)]
PIERS = [(i - 3.5) * BAY for i in range(8)]
BACK = FRONT + .5                 # plane of the glass
OCCUPIED = {0: (6.5, 1.5), 2: (6.2, 1.3), 3: (6.9, 1.6), 6: (6.4, 1.4)}


def plate(m, y, points, tint):
    """A convex sheet facing Hill Street, given as x, z pairs."""
    p = [(x, y, z) for x, z in points]
    for i in range(1, len(p) - 1):
        m.tri(p[0], p[i], p[i + 1], tint)


def half_disc(m, x, y, z, r0, r1, depth, n, tints):
    """A headdress. A fan of plumes with a visible thickness."""
    def at(a, r, out):
        return (x - r * cos(a), y - out, z + r * sin(a))
    for i in range(n):
        a, b = pi * i / n, pi * (i + 1) / n
        tint = tints[i % len(tints)]
        m.quad(at(b, r0, depth), at(a, r0, depth), at(a, r1, depth), at(b, r1, depth), tint)
        m.quad(at(b, r1, depth), at(a, r1, depth), at(a, r1, 0), at(b, r1, 0), tint)


def gable(m, x, side, tops, tint):
    """A side wall that follows the front roof. side is -1 on the north."""
    ys = [FRONT, -21.1, RIDGE, BREAK]
    inner = x - side * .32
    for (a, za), (b, zb) in zip(zip(ys, tops), zip(ys[1:], tops[1:])):
        out = [(x, a, -.4), (x, b, -.4), (x, b, zb), (x, a, za)]
        back = [(inner, b, 15.6), (inner, a, 15.6), (inner, a, za), (inner, b, zb)]
        cap = [(inner, a, za), (x, a, za), (x, b, zb), (inner, b, zb)]
        if side < 0:
            out, back, cap = out[::-1], back[::-1], cap[::-1]
        m.quad(*out, tint)
        m.quad(*back, tint)
        m.quad(*cap, SEAM)


def parapet(m, ring, z, top, tint, t=.3):
    """Wall tops around a flat roof. The outer faces belong to the volume."""
    for (a, b) in zip(ring, ring[1:] + ring[:1]):
        w = m.wall(a, b)
        m.quad(w.pt(w.length, z, -t), w.pt(0, z, -t), w.pt(0, top, -t), w.pt(w.length, top, -t), tint)
        m.quad(w.pt(0, top, 0), w.pt(w.length, top, 0), w.pt(w.length, top, -t), w.pt(0, top, -t), SEAM)


def front_block(m):
    gable(m, W, -1, [16.3, 16.55, 18.1, 16.6], CONCRETE)
    gable(m, E, 1, [16.3, 16.55, 18.1, 16.6], CONCRETE)
    # Taller party wall beside the neighboring theater.
    m.box(E - .28, -17.6, 15.7, .5, 7.4, 3.2, CONCRETE, bottom=False)
    x0, x1 = W + .3, E - .3
    for (a, za), (b, zb) in (((BACK, 15.85), (RIDGE, 17.72)), ((RIDGE, 17.72), (BREAK, FLAT))):
        m.quad((x0, a, za), (x1, a, za), (x1, b, zb), (x0, b, zb), ROOF)
    drop = (17.72 - FLAT) / (BREAK - RIDGE)
    for a, b in ((-12.3, -.7), (.5, 11.2)):
        y0, y1 = -14.3, -7.9
        z0, z1 = (17.76 - drop * (y - RIDGE) for y in (y0, y1))
        m.quad((a, y0, z0), (b, y0, z0), (b, y1, z1), (a, y1, z1), TAR)
    # Wall over the exit courts at the back of the block.
    for a, b in ((W, AW), (AE, E)):
        m.wall((b, BREAK), (a, BREAK)).panel((b - a) / 2, -.4, b - a, 17, CONCRETE, 0)

    north = m.wall((W, BREAK), (W, FRONT))      # s runs toward Hill Street
    at = lambda y: BREAK - y
    north.panel(at((BREAK + FRONT) / 2), -.4, BREAK - FRONT, 3.8, SOOT, .03)
    # The blank painted sign field under the slope.
    m.quad((W - .04, -12.4, 12.3), (W - .04, -21.0, 12.3), (W - .04, -21.0, 16.5), (W - .04, RIDGE, 18.0), SOOT)
    m.tri((W - .04, -12.4, 12.3), (W - .04, RIDGE, 18.0), (W - .04, -12.4, 17.55), SOOT)
    for y, z in ((-8.7, 10.3), (-12.2, 10.3), (-15.7, 10.3), (-19.6, 10.3), (-14.6, 7.2)):
        north.panel(at(y), z, 1.25, 1.65, PANE, .07)
        if m.detail:
            north.panel(at(y), z - .16, 1.5, .14, SEAM, .1)
            for d in (-.21, .21):
                north.panel(at(y) + d, z, .06, 1.65, STEEL, .1)
            for d in (.55, 1.1):
                north.panel(at(y), z + d, 1.25, .06, STEEL, .11)
    if m.detail:
        for z in (6.2, 9.4):
            north.panel(at((BREAK + FRONT) / 2), z, BREAK - FRONT, .07, SEAM, .02)


def auditorium(m):
    ring = [(AW, BREAK), (AE, BREAK), (AE, 5), (7.3, 9.8), (-6.9, 9.8), (AW, 5)]
    m.cap(ring, FLAT, ROOF)
    for x, side in ((AW, -1), (AE, 1)):
        a, b = ((x, STAGE), (x, BREAK)) if side < 0 else ((x, BREAK), (x, STAGE))
        w = m.wall(a, b)
        w.panel(w.length / 2, -.4, w.length, FLAT + .85, CONCRETE, 0)
        w.box(w.length / 2, FLAT, w.length, .3, .45, CONCRETE, -.15)
        for z in (5.6, 10.6):
            w.panel(5.9, z, 1.3, 2.2, INK, .05)
    # Exit stairs in the open north court, behind a low yard wall.
    m.box(W + .15, -.95, -.4, .3, 11.9, 3.8, SOOT, bottom=False)
    for z in (5.5, 9.0):
        m.box(-14.0, -1.0, z, 2.3, 5.2, .16, STEEL)
        if m.detail:
            for h in (.55, 1.05):
                m.wire((-15.1, -3.6, z + h), (-15.1, 1.6, z + h), .03, STEEL)
            for y in (-3.6, -1.9, -.2, 1.6):
                m.wire((-15.1, y, z), (-15.1, y, z + 1.05), .03, STEEL)
    for a, b in (((-14.3, 4.4, 0), (-14.3, 1.6, 5.5)), ((-13.4, -3.6, 5.5), (-13.4, 1.2, 9.0))):
        m.beam(a, b, .2, STEEL, 4)
    m.box((AE + E) / 2, -.95, -.4, E - AE, 11.9, 6.6, CONCRETE, top=ROOF, bottom=False)


def stage(m):
    ring = [(-15.3, STAGE), (-11.4, STAGE), (-6.9, 9.8), (7.3, 9.8), (11.1, STAGE),
            (15.4, STAGE), (15.4, REAR), (-15.3, REAR)]
    m.prism(ring, -.4, FLYTOP, CONCRETE, cap=False)
    m.cap(ring, FLY, ROOF)
    parapet(m, ring, FLY, FLYTOP, CONCRETE)
    # Fan tower in the north corner.
    tower = [(-15.32, 9.8), (-6.6, 9.8), (-6.6, REAR + .02), (-15.32, REAR + .02)]
    m.prism(tower, FLY, TOWERTOP, CONCRETE, cap=False)
    m.cap(tower, TOWER, ROOF)
    parapet(m, tower, TOWER, TOWERTOP, CONCRETE)
    m.box(-4.65, 19.9, FLY, 3.9, 4.55, 25.35 - FLY, CONCRETE, top=ROOF, bottom=False)

    north = m.wall((-15.32, REAR), (-15.32, STAGE))
    north.panel(6.2, 22.95, 12.36, 5.0, SOOT, .04)
    north.panel(8.6, -.4, 17.2, 3.8, SOOT, .04)
    rear = m.wall((15.4, REAR), (-15.3, REAR))
    rear.panel(4.9, 17.3, 9.4, 4.9, "3d4447", .05)
    rear.panel(11.4, -.3, 3.6, 4.6, INK, .06)
    for s, z, w, h in ((3.2, 0, 1.3, 2.3), (3.2, 5.2, 1.1, 1.6), (18.5, 0, 1.3, 2.3), (22.5, 5.2, 1.1, 1.6)):
        rear.panel(s, z, w, h, PANE if z else INK, .06)
    if m.detail:
        for z in range(4, 22, 3):
            north.panel(8.6, z, 17.2, .07, SEAM, .02)
            rear.panel(15.35, z, 30.7, .07, SEAM, .02)
        rear.panel(11.4, 4.3, 4.0, .2, SEAM, .1)
        face = m.wall((-15.32, 9.8), (-6.6, 9.8))
        face.panel(2.4, 24.2, 1.0, 1.7, PANE, .05)
        for s in (.75, 1.25):
            face.panel(s, 21.6, .06, 6.6, STEEL, .16)
        for i in range(12):
            face.panel(1.0, 21.9 + .52 * i, .5, .05, STEEL, .17)

    # The large supply duct turns across the stage roof and drops over the wall.
    n = 8 if m.detail else 4
    arc = [(2.85 * cos(pi * i / n), 1.25 * sin(pi * i / n)) for i in range(n + 1)]
    hood = [(13.65 + a, 22.85 + b) for a, b in arc]
    x0, x1 = -6.6, 2.4
    for (ya, za), (yb, zb) in zip(hood, hood[1:]):
        m.quad((x0, ya, za), (x1, ya, za), (x1, yb, zb), (x0, yb, zb), SHEET)
    section = [(16.5, FLY)] + hood + [(10.8, FLY)]
    for i in range(1, len(section) - 1):
        m.tri((x1, *section[0]), (x1, *section[i]), (x1, *section[i + 1]), SHEET)
    m.quad((x0, 10.8, FLY), (x1, 10.8, FLY), (x1, 10.8, 22.85), (x0, 10.8, 22.85), SHEET)
    m.quad((x1, 16.5, FLY), (x0, 16.5, FLY), (x0, 16.5, 22.85), (x1, 16.5, 22.85), SHEET)
    m.box(.1, 9.55, FLAT, 4.5, 2.5, 24.0 - FLAT, SHEET, bottom=False)
    if m.detail:
        for x in (-5, -3.2, -1.4, .4, 2.2):
            m.rail([(x, y, z + .03) for y, z in hood], .06, STEEL, 3)
        for z in (17.8, 19.4, 21, 22.6):
            m.box(.1, 9.55, z, 4.62, 2.62, .1, STEEL)
    path = [(-4.5, 17.0), (-2.6, 19.0), (.6, 20.0), (7.0, 20.0), (10.2, 18.8), (13.6, 15.9)]
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        w.box(w.length / 2, FLY + .35, w.length + .35, 1.5, 1.66, SHEET)
    m.column(6.2, 16.4, FLY, .55, 3.1, SHEET, 10)
    m.column(6.2, 16.4, FLY + 3.1, 1.05, .62, metal("8a6350"), 12, .15)
    m.column(-14.65, 10.7, TOWER, .34, 30.5 - TOWER, metal("6d3f35"), 10, cap=INK)
    for x, y in ((-10.6, 10.0), (-15.1, 15.6), (-10.9, 14.6)):
        m.wire((-14.65, 10.7, 29.9), (x, y, TOWERTOP), .03, STEEL)


def roof_sign(m):
    """Readerboard frame on steel legs. Both lettered fields stay blank."""
    x, y, c, s, h = -11.94, -18.63, .56, -.83, 3.95
    w = m.wall((x - h * c, y - h * s), (x + h * c, y + h * s))
    if w.xy(0, 1)[0] > w.xy(0, 0)[0]:          # face the north approach
        w = m.wall(w.b, w.a)
    mid = w.length / 2
    w.box(mid, 18.9, 2 * h, .34, 5.1, RED)
    w.panel(mid, 19.25, 2 * h - .5, 3.1, washed("d9d6c8"), .2)
    w.panel(mid, 22.55, 2 * h - .5, 1.2, "4f4a40", .2)
    w.panel(mid, 22.46, 2 * h, .07, NEON, .23)
    for t in (.7, 2.9, 5.0, 7.2):
        px, py = w.xy(t, -.1)
        m.beam((px, py, 15.9), (px, py, 18.95), .09, STEEL, 4)
        if m.detail:
            bx, by = w.xy(t, -2.3)
            m.beam((bx, by, 16.6), (px, py, 22.6), .06, STEEL, 4)
            m.beam((bx, by, 16.6), (px, py, 19.0), .05, STEEL, 4)
    if m.detail:
        for z in (19.8, 20.35, 20.9, 21.45, 22):
            w.panel(mid, z, 2 * h - .5, .045, "8d8a80", .23)
        w.box(mid, 18.55, 2 * h, .7, .09, STEEL, .45)


def blade(m):
    """The projecting vertical, with its stepped crown and tapered foot."""
    x = -13.55
    green, rib = metal("6d8a7c"), metal("b3b59b")
    m.box(x, FRONT - .82, 7.4, .62, 1.24, 8.9, green)
    for dz, d, h in ((16.3, .92, .42), (16.72, .6, .36), (17.08, .3, .34)):
        m.box(x, FRONT - .82, dz, .62, d, h, rib)
    for z, d in ((6.95, .95), (6.5, .62), (6.05, .3)):
        m.box(x, FRONT - .82, z, .62, d, .45, rib)
    for side in (-1, 1):
        a, b = ((x - .31, FRONT - .2), (x - .31, FRONT - 1.44))
        w = m.wall(a, b) if side < 0 else m.wall((x + .31, b[1]), (x + .31, a[1]))
        for s in (.1, 1.14):
            w.panel(s, 7.5, .06, 8.7, NEON, .05)
        w.panel(.62, 7.8, .56, 8.1, "46574f", .04)     # blank letter field
        if m.detail:
            for s in (.24, 1.0):
                w.panel(s, 7.5, .05, 8.7, rib, .06)


def medallions(m):
    """The black and cream lattice below the cornice."""
    for row in range(5):
        z = 15.72 - row * .48
        shift = .5 * (row % 2)
        for i in range(30):
            x = (i - 14.5 + shift) * 1.02
            if abs(x) > 14.95 or row > 2 and abs(x) < 7.9:
                continue
            y = FRONT - .13
            if not m.detail:
                plate(m, y, [(x, z - .3), (x + .36, z), (x, z + .3), (x - .36, z)], CREAM)
                continue
            r, q = .31, .13
            plate(m, y, [(x - q, z - r * .74), (x + q, z - r * .74), (x + r, z - q * .74), (x + r, z + q * .74),
                         (x + q, z + r * .74), (x - q, z + r * .74), (x - r, z + q * .74), (x - r, z - q * .74)], CREAM)
            plate(m, y - .035, [(x, z - .17), (x + .22, z), (x, z + .17), (x - .22, z)], INK)
            plate(m, y - .07, [(x, z - .075), (x + .09, z), (x, z + .075), (x - .09, z)], CREAM)
            u = x + .51
            if u < 15.1:
                plate(m, y, [(u - .14, z - .14), (u + .14, z - .14), (u + .14, z + .14), (u - .14, z + .14)], PALE)
                plate(m, y - .035, [(u - .075, z - .075), (u + .075, z - .075), (u + .075, z + .075), (u - .075, z + .075)], INK)


def warrior(m, x, i):
    """A simplified crowned figure over each window, after the 1927 design."""
    y = FRONT - .2
    robe, cape = ((BLUE, OLIVE), (TEAL, BLUE), (OLIVE, TEAL))[i % 3]
    m.box(x, y - .12, 11.35, 1.3, .3, .68, TEAL, bottom=False)
    m.box(x, y - .1, 12.03, 1.0, .3, .62, PALE, bottom=False)
    plumes = (washed("d9d3b4"), robe, washed("c3cdb4"), cape)
    if not m.detail:
        half_disc(m, x, y, 13.2, .3, .8, .16, 6, (washed("c3cdb4"), robe))
        m.box(x, y - .2, 12.65, .5, .34, .75, RUST, bottom=False)
        return
    half_disc(m, x, y, 13.2, .5, .8, .16, 11, plumes)
    half_disc(m, x, y, 13.24, .16, .48, .3, 7, plumes[::-1])
    m.ellipsoid(x, y - .24, 12.98, .22, .2, .3, ceramic("b98a72"), 8, 4)
    m.box(x, y - .3, 13.17, .62, .22, .11, CREAM)
    for side in (-1, 1):
        m.box(x + side * .36, y - .14, 12.86, .17, .22, .3, OLIVE)
        m.ellipsoid(x + side * .43, y - .33, 12.32, .12, .12, .13, CREAM, 6, 3)
        plate(m, y - .27, [(x + side * .3 - .2, 12.48), (x + side * .3 + .2, 12.48),
                           (x + side * .16 + .1, 12.8), (x + side * .16 - .1, 12.8)], cape)
        m.box(x + side * .45, y - .3, 11.5, .3, .1, .4, CREAM)
        m.box(x + side * .45, y - .36, 11.6, .14, .06, .17, INK)
    plate(m, y - .29, [(x - .15, 12.1), (x + .15, 12.1), (x + .2, 12.42), (x - .2, 12.42)], RUST)
    m.box(x, y - .32, 11.5, .36, .14, .46, robe)
    m.box(x, y - .27, 12.0, 1.12, .12, .1, INK)


def arcade(m):
    """Seven tall pointed windows between pink piers, with the figures above."""
    y = FRONT - .3
    for i, x in enumerate(WINDOWS):
        plate(m, BACK - .02, [(x - .62, 5.3), (x + .62, 5.3), (x + .62, 10.9), (x - .62, 10.9)], PANE)
        if i in OCCUPIED:
            z, h = OCCUPIED[i]
            plate(m, BACK - .05, [(x - .26, z), (x + .26, z), (x + .26, z + h), (x - .26, z + h)], GLOW)
        if m.detail:
            for t in (-.3, 0, .3):
                plate(m, BACK - .08, [(x + t - .022, 5.4), (x + t + .022, 5.4), (x + t + .022, 10.6), (x + t - .022, 10.6)], STEEL)
            for k in range(8):
                z = 5.95 + .58 * k
                plate(m, BACK - .09, [(x - .6, z), (x + .6, z), (x + .6, z + .045), (x - .6, z + .045)], STEEL)
        half = BAY / 2
        for d in (-1, 1):
            shape = [(x - half, 9.6), (x - .6, 9.6), (x, 10.85), (x, 11.4), (x - half, 11.4)]
            step = [(x - .72, 9.75), (x - .6, 9.75), (x, 10.98), (x, 11.12), (x - .72, 11.12)]
            slope = [(x - .6, BACK, 9.6), (x - .6, y, 9.6), (x, y, 10.85), (x, BACK, 10.85)]
            if d > 0:
                shape, step = ([(2 * x - a, z) for a, z in s][::-1] for s in (shape, step))
                slope = [(2 * x - a, b, z) for a, b, z in slope][::-1]
            plate(m, y, shape, TEAL)
            plate(m, y - .03, step, INK)
            m.quad(*slope[::-1], INK)
        plate(m, FRONT - .15, [(x - half, 11.4), (x + half, 11.4), (x + half, 13.9), (x - half, 13.9)], INK)
        warrior(m, x, i)
    for i, x in enumerate(PIERS):
        m.box(x, FRONT + .15, 5.2, .92, .9, 4.4, PINK_EDGE, bottom=False)
        tints = (PALE, OLIVE, BLUE)
        m.box(x, FRONT - .28, 9.95, .52, .42, 3.9, tints[i % 3], bottom=True)
        if m.detail:
            plate(m, FRONT - .32, [(x - .025, 5.6), (x + .025, 5.6), (x + .025, 9.6), (x - .025, 9.6)], PINK)
            for k in range(7):
                z = 11.45 + .34 * k
                plate(m, FRONT - .56, [(x - .25, z + .1), (x, z), (x + .25, z + .1), (x + .25, z + .25), (x, z + .15),
                                       (x - .25, z + .25)][:3] + [(x + .25, z + .25), (x - .25, z + .25)], (CREAM, TEAL)[k % 2])
            m.box(x, FRONT - .53, 10.5, .44, .1, .66, CREAM)
            m.box(x, FRONT - .59, 10.68, .22, .05, .26, INK)
            for d in (-.24, .24):
                m.box(x + d, FRONT - .32, 9.68, .34, .1, .34, PALE)
                m.column(x + d, FRONT - .3, 13.95, .13, .4, CREAM, 5, .02)
        m.column(x, FRONT - .3, 13.85, .24, .78, CREAM, 6, .03)


def base(m):
    """Patterned tile, the carved belt above it and the street doors."""
    for a, b in ((W, -4.9), (4.9, E)):
        mid, width = (a + b) / 2, b - a
        m.box(mid, FRONT + .2, -.3, width, .5, 3.6, ceramic("8f897b"), bottom=False)
        door, poster = (-13.0, -8.7) if a < 0 else (13.0, 8.7)
        y = FRONT - .05
        for x, w, h, z in ((door, 1.35, 2.5, 0), (poster, 1.45, 1.9, .75)):
            plate(m, y - .05, [(x - w / 2, z), (x + w / 2, z), (x + w / 2, z + h), (x - w / 2, z + h)],
                  SOOT if z == 0 else washed("6f7f8c"))
        cols = 16
        for i in range(cols if m.detail else 0):
            x = a + width * (i + .5) / cols
            for j in range(5):
                z = .5 + .62 * j
                if abs(x - door) < .98 and j < 4 or abs(x - poster) < 1.02 and j < 4:
                    continue
                plate(m, y - .03, [(x - .26, z - .25), (x + .26, z - .25), (x + .26, z + .25), (x - .26, z + .25)], CREAM)
                plate(m, y - .05, [(x - .2, z - .19), (x + .2, z - .19), (x + .2, z + .19), (x - .2, z + .19)], INK)
                plate(m, y - .07, [(x, z - .12), (x + .12, z), (x, z + .12), (x - .12, z)], (CREAM, RUST)[(i + j) % 2])
        if not m.detail:
            for z in (2.75, 3.05):
                plate(m, y - .04, [(a, z), (b, z), (b, z + .14), (a, z + .14)], INK)
    # Ticket lobby, set under the marquee.
    plate(m, BACK - .04, [(-4.9, -.2), (4.9, -.2), (4.9, 3.6), (-4.9, 3.6)], INK)
    for i in range(8):
        x = (i - 3.5) * 1.12
        tint = GLOW if i in (3, 4) else PANE
        plate(m, BACK - .08, [(x - .49, .05), (x + .49, .05), (x + .49, 2.35), (x - .49, 2.35)], tint)
        if m.detail:
            plate(m, BACK - .1, [(x - .49, 1.05), (x + .49, 1.05), (x + .49, 1.12), (x - .49, 1.12)], STEEL)
            plate(m, BACK - .08, [(x - .49, 2.5), (x + .49, 2.5), (x + .49, 3.1), (x - .49, 3.1)], PANE)

    # The carved belt runs the full width.
    m.box(0, FRONT + .1, 3.3, E - W, .7, 1.75, TEAL, bottom=True)
    for z, h in ((3.3, .16), (4.9, .2)):
        m.box(0, FRONT - .27, z, E - W, .12, h, CREAM)
    for side in (-1, 1):
        for i in range(7):
            x = side * (6.95 + 1.27 * i)
            if m.detail:
                m.box(x, FRONT - .3, 3.62, .82, .12, 1.08, (RUST, BLUE)[i % 2], bottom=False)
                m.box(x, FRONT - .37, 3.8, .5, .1, .68, CREAM)
                for d in (-.12, .12):
                    m.box(x + d, FRONT - .43, 4.2, .11, .04, .12, INK)
                m.box(x, FRONT - .43, 3.92, .26, .04, .09, INK)
                m.box(x + side * .63, FRONT - .3, 3.62, .2, .1, 1.08, OLIVE)
            m.column(x, FRONT - .15, 5.05, .3, .42, PALE, 5, .06)


def marquee(m):
    """The scalloped canopy. Its reader boards are blank."""
    half, out, back = 6.05, -25.72, FRONT - .3
    m.box(0, (out + back) / 2 + .05, 4.3, 2 * half - .3, back - out - .3, .62, BRONZE, top=TAR)
    if m.detail:
        for x in (-4.6, -2.3, 0, 2.3, 4.6):
            m.box(x, -24.0, 4.2, .9, 1.6, .1, warm("e6cf9a"))
    else:
        for x in (-4.6, -2.3, 0, 2.3, 4.6):
            m.quad((x - .45, -23.2, 4.27), (x + .45, -23.2, 4.27), (x + .45, -24.8, 4.27), (x - .45, -24.8, 4.27), warm("e6cf9a"))
    n = 8 if m.detail else 4
    span = 2 * half / 5
    front = m.wall((-half, out), (half, out))
    sides = [m.wall((-half, back), (-half, out)), m.wall((half, out), (half, back))]

    def scallop(w, s, width):
        """One bay with an arched lower edge and a raised crest."""
        def low(t):
            return 3.55 + .72 * max(0, 1 - (2 * abs(t) / width) ** 2.2)
        ts = [width * (k / n - .5) for k in range(n + 1)]
        for a, b in zip(ts, ts[1:]):
            m.quad(w.pt(s + a, low(a), 0), w.pt(s + b, low(b), 0), w.pt(s + b, 5.3, 0), w.pt(s + a, 5.3, 0), PALE)
            m.quad(w.pt(s + b, low(b), -.16), w.pt(s + a, low(a), -.16), w.pt(s + a, 5.3, -.16), w.pt(s + b, 5.3, -.16), TEAL)
            if m.detail:
                m.quad(w.pt(s + a, low(a) + .06, .05), w.pt(s + b, low(b) + .06, .05),
                       w.pt(s + b, low(b) + .2, .05), w.pt(s + a, low(a) + .2, .05), TEAL)
        w.box(s, 5.24, width, .26, .14, CREAM)
        w.box(s, 5.38, .5, .2, .28, PALE)

    for i in range(5):
        s = span * (i + .5)
        scallop(front, s, span)
        if m.detail:
            for d in (-.62, .62):
                front.box(s + d, 4.52, .5, .1, .5, BLUE, .05)
                front.box(s + d, 4.64, .22, .06, .24, CREAM, .12)
            front.box(s, 4.5, .42, .12, .56, OLIVE, .06)
    for i in range(6):
        s = span * i
        front.box(s, 3.45, .4, .4, 2.05, (TEAL, CREAM)[i % 2], .05)
        x, y = front.xy(s, .05)
        m.column(x, y, 5.5, .22, .5, CREAM, 6, .06)
        m.column(x, y, 3.05, .05, .4, PALE, 6, .22, cap=False)
        if m.detail:
            for z in (3.75, 4.3, 4.85):
                front.box(s, z, .46, .46, .14, (OLIVE, RUST, BLUE)[i % 3], .05)
    for w in sides:
        scallop(w, w.length / 2, w.length)
        w.box(w.length / 2, 4.05, w.length - .5, .16, 1.1, RED, .1)
        w.panel(w.length / 2, 4.17, w.length - .8, .86, washed("ded9c6"), .2)
    for x in (-4.3, -2.15, 0, 2.15, 4.3):
        m.wire((x, -25.1, 5.0), (x, FRONT - .3, 7.2), .035, STEEL)


def facade(m):
    # Pink stone outside the arcade, and the core behind the glass.
    m.quad((W, BACK, -.3), (E, BACK, -.3), (E, BACK, 16.0), (W, BACK, 16.0), SOOT)
    for a, b in ((W, -7.9), (7.9, E)):
        m.box((a + b) / 2, FRONT + .25, 5.0, b - a, .5, 8.3, PINK, top=False, bottom=False)
        x = -11.05 if a < 0 else 11.05
        plate(m, FRONT - .03, [(x - .6, 5.1), (x + .6, 5.1), (x + .6, 8.7), (x - .6, 8.7)], PANE)
        m.box(x, FRONT - .12, 5.1, .34, .3, 3.7, PALE, bottom=False)
        m.column(x, FRONT - .12, 8.8, .36, .95, TEAL, 6, .08)
        if m.detail:
            for k in range(6):
                m.box(x, FRONT - .14, 5.35 + .58 * k, .44, .36, .2, (OLIVE, BLUE, RUST)[k % 3])
    m.box(0, FRONT + .2, 13.3, E - W, .6, 2.85, INK, top=False)
    m.box(0, FRONT - .05, 13.2, E - W, .3, .2, TEAL)
    medallions(m)
    # Wavy cornice with a small peak on each bay.
    m.box(0, FRONT + .15, 16.02, E - W, .8, .2, TEAL)
    for i in range(14):
        x = (i - 6.5) * 2.19
        a, b, t = (x - .5, FRONT - .25), (x + .5, FRONT - .25), 16.52
        m.tri((*a, 16.2), (*b, 16.2), (x, a[1], t), PALE)
        m.tri((b[0], FRONT + .5, 16.2), (a[0], FRONT + .5, 16.2), (x, FRONT + .5, t), PALE)
        m.quad((*b, 16.2), (b[0], FRONT + .5, 16.2), (x, FRONT + .5, t), (x, a[1], t), PALE)
        m.quad((a[0], FRONT + .5, 16.2), (*a, 16.2), (x, a[1], t), (x, FRONT + .5, t), PALE)
    if m.detail:
        for i in range(30):
            x = (i - 14.5) * 1.02
            m.box(x, FRONT - .19, 13.05, .3, .1, .2, PALE)


def build(m):
    front_block(m)
    auditorium(m)
    stage(m)
    facade(m)
    arcade(m)
    base(m)
    marquee(m)
    blade(m)
    roof_sign(m)
    for x in (-3.6, 0, 3.6):
        m.light(x, -24.0, 3.4, 4.4, "ffcb8a")
    for x in (-6.4, -2.15, 2.15, 6.4):
        m.light(x, FRONT - 1.3, 12.2, 5.6, "ffd79c")
        m.light(x, FRONT - 1.0, 7.4, 4.2, "ffd79c")
