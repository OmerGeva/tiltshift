"""First United Methodist Church, 180 Denny Way, Seattle. Completed in 2010.

Denny Way is on the negative Y side and 2nd Avenue North on the positive X
side. Zero height is the Denny Way sidewalk at the middle of the front. The
real ground climbs almost five metres to the entrance court at the back, so
the court stands here on retaining walls above the flat lot.
"""
from math import cos, hypot, pi

from art import ashlar, brick, glass, leaf, metal, pavers, warm, washed

PLACE = dict(
    name="First United Methodist Church",
    at=[-122.35321, 47.61874],
    angle=0,
    group="attraction",
    view=[0, 5, 7, 19.3, 60, -31],
    detail=60,
    replace=[[[-18, -4.9], [-8.45, -4.9], [-8.45, -6.05], [13.35, -6.05], [13.35, -3.1],
              [17.55, -3.1], [17.55, 12.95], [13.35, 12.95], [13.35, 17.95], [8.6, 17.95],
              [8.6, 22.95], [-18, 22.95]]],
)

BRICK = brick("a2543f")
BRICK_EAST = brick("a85a43")
COPING = metal("4a3a36")
CONCRETE = ashlar("b9b4a9")
FRAME = ashlar("a9a08f")
TITANIUM = [metal(c) for c in ("c5bca8", "bfb6a1", "cac2af", "c1b8a4")]
SEAM = metal("958d7d")
MEMBRANE = "dedcd5"
EQUIPMENT = metal("a4a8a8")
DUCT = metal("c0c4c4")
IRON = metal("2b2d2f")
STEEL = metal("d3d6d6")
FASCIA = metal("33363a")
WOOD = washed("b77c45")
DOOR = "9b6237"
PANE = glass("42515a")
LAMP = warm("56605f")
HALL = warm("7a4a34")
TINTED = glass("4d8583")
TINTED_LIT = warm("5d9690")
GOLD = washed("e6b968")
PAVING = pavers("a7a097")
SOIL = "5d5140"
SHRUB = leaf("64783f")

W, WX, EX, E = -18.0, -8.45, 13.35, 17.55     # west wall, metal volume, east wall
S, FRONT, SB = -4.9, -6.05, -3.1              # brick front, metal front, east brick
NB, NX, N, BUMP = 12.95, 17.95, 22.95, 23.6
ROOF, CAP = 12.47, 13.07                      # brick wings
EROOF, ECAP = 11.6, 12.0                      # low wing on 2nd Avenue
MROOF, MCAP, WELL = 14.35, 15.1, 12.5         # metal volume
SOFFIT, PORCH = 3.9, 7.9
COURT = 4.9
DX0, DX1, DY0, DY1 = -3.4, 8.25, -5.45, 14.0  # dished roof


def scoop(n):
    """The front is flat at each end and bows inward around the cross."""
    a, b = -3.2, 6.9
    path = [(a + (b - a) * i / n, FRONT + .45 * (1 - cos(2 * pi * i / n))) for i in range(n + 1)]
    return [(WX, FRONT)] + path + [(EX, FRONT)]


def dish(x):
    return 16.12 + .78 * ((x - 2.43) / 5.83) ** 2


def parapet(m, path, roof, top, tint, cope, t=.3):
    """The inner face and coping of a parapet along an open, left-hand path."""
    inner = []
    for i, (x, y) in enumerate(path):
        nx = ny = 0
        for j in (i - 1, i):
            if 0 <= j < len(path) - 1:
                (a, b), (c, d) = path[j], path[j + 1]
                k = hypot(c - a, d - b)
                u, v = -(d - b) / k, (c - a) / k
                if (nx, ny) == (0, 0):
                    nx, ny = u, v
                else:
                    q = 1 + nx * u + ny * v
                    nx, ny = (nx + u) / q, (ny + v) / q
        inner.append((x + nx * t, y + ny * t))
    for a, b, c, d in zip(path, path[1:], inner, inner[1:]):
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), cope)
        m.quad((*d, roof), (*c, roof), (*c, top), (*d, top), tint)


def opening(m, w, s, z, width, h, lit=False, across=2, transom=.28, pane=None):
    """A dark metal window. The transom sits low, as on the brick wings."""
    w.panel(s, z, width, h, pane or (LAMP if lit else PANE), .05)
    if not m.detail:
        return
    t = .08
    for i in range(across + 1):
        w.panel(s - width / 2 + width * i / across, z, t, h, IRON, .09)
    for q in (0, transom, 1):
        w.panel(s, z + (h - t) * q, width + t, t, IRON, .1)


def tiles(m, w, z0, z1, seed=0):
    """Hammered titanium shingles, laid in staggered courses."""
    if w.length < .05:
        return
    if not m.detail:
        w.panel(w.length / 2, z0, w.length, z1 - z0, TITANIUM[0], 0)
        return
    rows = max(1, round((z1 - z0) / .93))
    n = max(1, round(w.length / 1.4))
    h = (z1 - z0) / rows
    for r in range(rows):
        shift = .5 if r % 2 and n > 1 else 0
        cuts = [0] + [w.length * (i + shift) / n for i in range(n + 1)
                      if 0 < i + shift < n] + [w.length]
        for i, (a, b) in enumerate(zip(cuts, cuts[1:])):
            tone = TITANIUM[(i * 5 + r * 3 + seed * 7 + i * r) % 4]
            w.panel((a + b) / 2, z0 + r * h, b - a, h, tone, 0)
        if r:
            w.panel(w.length / 2, z0 + r * h - .02, w.length, .04, SEAM, .018)


def brick_wings(m):
    ring = [(W, S), (WX, S), (WX, NX), (8.6, NX), (8.6, N), (-.9, N), (-.9, BUMP),
            (-8.5, BUMP), (-8.5, N), (W, N)]
    m.cap(ring, ROOF, MEMBRANE)
    south = m.wall((W, S), (WX, S))
    east = m.wall((8.6, NX), (8.6, N))
    west = m.wall((W, N), (W, S))
    outer = [(8.6, NX), (8.6, N), (-.9, N), (-.9, BUMP), (-8.5, BUMP), (-8.5, N), (W, N),
             (W, S), (WX, S)]
    for a, b in zip(outer, outer[1:]):
        w = m.wall(a, b)
        w.panel(w.length / 2, 0, w.length, CAP, BRICK, 0)
    parapet(m, outer, ROOF, CAP, BRICK, COPING)

    # Three storeys toward Denny Way.
    for i, s in enumerate((2.95, 6.95)):
        for f, (z, h) in enumerate(((.45, 2.95), (5.45, 2.2), (9.35, 2.2))):
            opening(m, south, s, z, 2.05, h, (i, f) in ((0, 0), (1, 1), (0, 2)))
    # The alley side has narrower openings. Their number is an estimate.
    for i in range(6):
        for f, (z, h) in enumerate(((5.45, 2.2), (9.35, 2.2))):
            opening(m, west, 3 + i * 4.35, z, 1.35, h, (i * 3 + f * 5) % 7 == 1)
    # The rear faces the entrance court, one storey up.
    for s, z, wd, h, lit in ((2.5, 9.0, 2.1, 2.1, True), (2.5, 5.5, 2.4, 2.4, False)):
        opening(m, east, s, z, wd, h, lit)
    north = m.wall((8.6, N), (-.9, N))
    for i, s in enumerate((1.9, 4.75, 7.6)):
        opening(m, north, s, 9.0, 1.2, 2.2, i == 1)
        opening(m, north, s, 5.5, 1.2, 2.4, i == 0)
    north = m.wall((-8.5, N), (W, N))
    for i, s in enumerate((2.2, 6.6)):
        opening(m, north, s, 9.0, 1.2, 2.2, i == 0)


def east_wing(m):
    ring = [(EX, SB), (E, SB), (E, NB), (EX, NB)]
    m.cap(ring, EROOF, MEMBRANE)
    for w in (m.wall(a, b) for a, b in zip(ring, ring[1:])):
        w.panel(w.length / 2, 0, w.length, ECAP, BRICK_EAST, 0)
    parapet(m, ring, EROOF, ECAP, BRICK_EAST, COPING)

    # Plain tinted panes stand in for the art glass, in the deep concrete frame.
    w = m.wall((E, SB), (E, NB))
    s, z, wd, h = 6.2, 5.1, 6.2, 4.6
    for q, r, a, b in ((s, z, wd, .32), (s, z + h - .32, wd, .32),
                       (s - wd / 2 + .16, z, .32, h), (s + wd / 2 - .16, z, .32, h)):
        w.box(q, r, a, .42, b, FRAME, .12)
    cols = 6
    for i in range(cols):
        for j in range(3):
            lit = (i, j) in ((1, 1), (2, 1), (4, 0), (3, 2))
            w.panel(s - 2.78 + 5.56 * (i + .5) / cols, z + .32 + 3.96 * j / 3, 5.56 / cols,
                    3.96 / 3, TINTED_LIT if lit else TINTED, .05)
    if m.detail:
        for i in range(1, cols):
            w.panel(s - 2.78 + 5.56 * i / cols, z + .32, .09, 3.96, IRON, .1)
        for j in range(1, 3):
            w.panel(s, z + .32 + 3.96 * j / 3 - .045, 5.56, .09, IRON, .11)
    w.box(12.7, 8.9, 1.85, .34, 2.0, FRAME, .08)
    w.panel(12.7, 9.35, .95, 1.1, LAMP, .29)

    # Blank banners hang at the north and south ends of the wing.
    for wall in (m.wall((EX, SB), (E, SB)), m.wall((E, NB), (EX, NB))):
        for s, tint in ((1.35, "3f979c"), (2.75, "a9b93f")):
            wall.panel(s, 5.0, 1.0, 5.7, tint, .3)
            wall.box(s, 10.7, 1.15, .32, .09, IRON, .16)
            if m.detail:
                wall.box(s, 4.93, 1.1, .09, .07, IRON, .3)


def metal_hall(m):
    front = scoop(10 if m.detail else 6)
    # Main walls and porch roofs. Lower parts behind brick are left out.
    for i, (a, b) in enumerate(zip(front, front[1:])):
        w = m.wall(a, b)
        tiles(m, w, SOFFIT, MCAP, i)
    for a, b, z, k in (((EX, FRONT), (EX, SB), SOFFIT, 2), ((EX, SB), (EX, NB), EROOF, 3),
                       ((EX, NB), (EX, NX), PORCH, 1), ((EX, NX), (8.6, NX), PORCH, 2),
                       ((8.6, NX), (WX, NX), ROOF, 3), ((WX, NX), (WX, S), ROOF, 1),
                       ((WX, S), (WX, FRONT), SOFFIT, 2)):
        tiles(m, m.wall(a, b), z, MCAP, k)
    m.cap(front + [(EX, 13.9), (WX, 13.9)], MROOF, MEMBRANE)
    m.quad((WX, 13.9, WELL), (EX, 13.9, WELL), (EX, NX, WELL), (WX, NX, WELL), MEMBRANE)
    m.quad((EX, 13.9, WELL), (WX, 13.9, WELL), (WX, 13.9, MROOF), (EX, 13.9, MROOF), TITANIUM[1])
    parapet(m, front, MROOF, MCAP, MEMBRANE, SEAM)
    parapet(m, [(EX, FRONT), (EX, NX), (WX, NX), (WX, FRONT)], WELL, MCAP, TITANIUM[1], SEAM)

    # Glazed lobby set back below the front.
    under = front + [(EX, SB), (WX, SB)]
    m.cap(under[::-1], SOFFIT, WOOD)
    w = m.wall((WX, SB), (EX, SB))
    bays = 14
    step = w.length / bays
    for i in range(bays):
        tint = HALL if i in (1, 4, 5, 8, 9, 12) else PANE
        w.panel(step * (i + .5), .1, step, SOFFIT - .1, tint, .02)
    if m.detail:
        for i in range(bays + 1):
            w.box(step * i, 0, .1, .14, SOFFIT, IRON, .06)
        for z in (.05, 2.65):
            w.panel(w.length / 2, z, w.length, .1, IRON, .1)
        for i in (7, 8):
            w.box(step * i + .1, .95, .05, .06, .9, STEEL, .2)
    m.wall((WX, S), (WX, SB)).panel(.9, 0, 1.8, SOFFIT, BRICK, 0)
    for x in (-8.05, -1.7, 5.9, 12.9):
        m.column(x, FRONT + .5, 0, .27, SOFFIT, CONCRETE, 12 if m.detail else 6, cap=False)

    # Ribbon of glass above the east wing.
    w = m.wall((EX, SB), (EX, NB))
    for i in range(12):
        w.panel(.75 + 1.05 * (i + .5), 12.35, 1.05, 1.4, LAMP if i in (1, 2, 6, 10) else PANE, .05)
        if m.detail:
            w.panel(.75 + 1.05 * i, 12.35, .16 if i % 3 == 0 else .07, 1.4, IRON, .09)
    if m.detail:
        for z in (12.3, 13.72):
            w.panel(7.05, z, 12.7, .08, IRON, .1)

    # Entrance porch at the rear corner, reached from the court.
    m.quad((8.6, NX, PORCH), (EX, NX, PORCH), (EX, NB, PORCH), (8.6, NB, PORCH), WOOD)
    door = m.wall((12.5, 16.2), (8.6, 16.2))
    side = m.wall((12.5, NB), (12.5, 16.2))
    door.panel(1.95, COURT, 3.9, PORCH - COURT, IRON, 0)
    for i in range(4):
        door.panel(.55 + .93 * i, COURT + .08, .86, 2.62, DOOR, .05)
        if m.detail:
            door.box(.55 + .93 * i + (.28 if i in (0, 1) else -.28), COURT + .9, .06, .08, 1.15, IRON, .1)
    for i in range(3):
        side.panel(3.25 * (i + .5) / 3, COURT, 3.25 / 3, PORCH - COURT, HALL if i == 1 else PANE, 0)
        if m.detail:
            side.panel(3.25 * i / 3 + .05, COURT, .09, PORCH - COURT, IRON, .05)
    m.column(12.95, 17.55, COURT, .25, PORCH - COURT, CONCRETE, 12 if m.detail else 6, cap=False)
    opening(m, m.wall((EX, NB), (EX, NX)), 2.5, 9.0, 1.1, 1.1, True, 1, 0)
    opening(m, m.wall((EX, NX), (8.6, NX)), 2.0, 9.6, 1.0, 1.8, False, 1)


def cross(m):
    """Stainless steel, held clear of the wall with warm light behind."""
    x, y = 1.95, FRONT + .72
    m.box(x - .1, y - .06, 6.95, .62, .05, 6.1, GOLD)
    m.box(x - .1, y - .08, 10.75, 2.9, .05, .55, GOLD)
    m.box(x, y - .95, 6.8, .2, .3, 6.4, STEEL)
    m.box(x, y - .97, 11.0, 3.1, .3, .2, STEEL)
    if m.detail:
        for z in (7.5, 12.4):
            m.box(x, y - .45, z, .12, .9, .14, STEEL)
    m.light(x, y - 1.2, 10, 4.5, "ffca78")


def dished_roof(m):
    n = 14 if m.detail else 8
    xs = [DX0 + (DX1 - DX0) * i / n for i in range(n + 1)]
    t = .4
    for a, b in zip(xs, xs[1:]):
        p, q = dish(a), dish(b)
        m.quad((a, DY0, p), (b, DY0, q), (b, DY1, q), (a, DY1, p), MEMBRANE)
        m.quad((a, DY1, p - t), (b, DY1, q - t), (b, DY0, q - t), (a, DY0, p - t), WOOD)
        m.quad((a, DY0, p - t), (b, DY0, q - t), (b, DY0, q), (a, DY0, p), FASCIA)
        m.quad((b, DY1, q - t), (a, DY1, p - t), (a, DY1, p), (b, DY1, q), FASCIA)
    for x, a, b in ((DX0, DY1, DY0), (DX1, DY0, DY1)):
        z = dish(x)
        m.quad((x, a, z - t), (x, b, z - t), (x, b, z), (x, a, z), FASCIA)

    # Clerestory on all four sides of the raised roof.
    x0, x1, y0, y1 = -2.55, 7.4, -4.25, 13.1
    m.box((x0 + x1) / 2, (y0 + y1) / 2, MROOF, x1 - x0, y1 - y0, .5, TITANIUM[1], top=False, bottom=False)
    sill = MROOF + .5
    for x, a, b, k in ((x0, y1, y0, 0), (x1, y0, y1, 2)):
        w = m.wall((x, a), (x, b))
        h = dish(x) - t - sill
        for i in range(10):
            w.panel(w.length * (i + .5) / 10, sill, w.length / 10, h,
                    LAMP if (i * 3 + k) % 7 < 2 else PANE, 0)
            if m.detail and i:
                w.box(w.length * i / 10, sill, .1, .12, h, IRON, .03)
    ends = [x0 + (x1 - x0) * i / 6 for i in range(7)]
    for i, (a, b) in enumerate(zip(ends, ends[1:])):
        p, q = dish(a) - t, dish(b) - t
        m.quad((a, y0, sill), (b, y0, sill), (b, y0, q), (a, y0, p), LAMP if i in (1, 4) else PANE)
        m.quad((b, y1, sill), (a, y1, sill), (a, y1, p), (b, y1, q), PANE)
    if m.detail:
        for x in (-2.7, -.9, .9, 2.7, 4.5, 6.3, 7.7):
            z = dish(x) - t - .22
            m.box(x, -4.75, z, .2, 1.1, .24, WOOD)
            m.box(x, 13.5, z, .2, .8, .24, WOOD)
        for i in range(9):
            y = -3.6 + 2.0 * i
            for x, xx in ((-2.95, DX0), (7.8, DX1)):
                m.box(x, y, dish(xx) - t - .3, .8, .2, .26, WOOD)


def rooftop(m):
    def unit(x0, x1, y0, y1, z, top, tint=EQUIPMENT, lid=None):
        m.box((x0 + x1) / 2, (y0 + y1) / 2, z, x1 - x0, y1 - y0, top - z, tint, top=lid, bottom=False)

    unit(-16.85, -11.25, 5.45, 7.5, ROOF, 15.03, TITANIUM[1], MEMBRANE)     # stair head
    unit(-16.7, -9.6, 13.4, 16.55, ROOF, 15.05)     # plant room
    unit(-15.6, -10.4, 8.6, 13.4, ROOF, 13.55, DUCT)                        # duct run
    unit(-7.95, -2.7, 14.75, 16.0, WELL, 15.02, EQUIPMENT)
    unit(8.8, 12.7, 13.95, 16.45, WELL, 14.85, EQUIPMENT)
    a, b = (-2.1, 14.95, 8.0, 16.55), (-1.6, 15.25, 7.0, 16.25)
    ring = [(a[0], a[1]), (a[2], a[1]), (a[2], a[3]), (a[0], a[3])]
    top = [(b[0], b[1]), (b[2], b[1]), (b[2], b[3]), (b[0], b[3])]
    m.prism(ring, WELL, 13.86, DUCT, roof=top)
    unit(-8.2, -7.2, 19.3, 20.3, ROOF, 13.45)
    unit(-4.6, -2.6, 20.2, 21.7, ROOF, 13.35, DUCT)
    if m.detail:
        for x in (9.8, 11.7):
            for y in (14.6, 15.8):
                m.column(x, y, 14.85, .5, .08, IRON, 10)
        for i in range(4):
            m.column(-7.25 + 1.25 * i, 15.38, 15.02, .47, .07, IRON, 10)
        for x, y in ((-5.8, -3.6), (10.2, -3.4)):
            m.box(x, y, MROOF, .8, .5, .1, EQUIPMENT)
        m.box(-13.4, .8, ROOF, 1.0, 1.4, .3, EQUIPMENT)
        m.column(-10.8, 21.0, ROOF, .35, .7, EQUIPMENT, 8)


def grounds(m):
    # The court, broad steps down toward 2nd Avenue, and planters on each side.
    def bed(x0, x1, y0, y1, z, plants=3):
        x, y, w, d = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
        m.box(x, y, 0, w, d, z, CONCRETE, bottom=False)
        m.box(x, y, z, w - .5, d - .5, .05, SOIL, bottom=False)
        if m.detail:
            along_x = w > d
            for i in range(plants):
                q = (i + .5) / plants
                px, py = (x0 + .3 + (w - .6) * q, y) if along_x else (x, y0 + .3 + (d - .6) * q)
                m.ellipsoid(px, py, z + .22, .5 + .08 * (i % 3), .42, .34, SHRUB, 7, 4)

    m.box((8.6 + EX) / 2, (NB + 18.1) / 2, 0, EX - 8.6, 18.1 - NB, COURT, CONCRETE, top=PAVING, bottom=False)
    m.box(10.0, 21.0, 0, 2.8, 5.8, COURT, CONCRETE, top=PAVING, bottom=False)
    risers = 24 if m.detail else 8
    x0, x1, y = 11.4, 18.6, 19.55
    for i in range(risers - 1):
        a = x0 + (x1 - x0) * i / (risers - 1)
        b = x0 + (x1 - x0) * (i + 1) / (risers - 1)
        z, up = COURT * (risers - 1 - i) / risers, COURT * (risers - i) / risers
        m.quad((a, y - 1.45, z), (b, y - 1.45, z), (b, y + 1.45, z), (a, y + 1.45, z), CONCRETE)
        m.quad((a, y - 1.45, z), (a, y + 1.45, z), (a, y + 1.45, up), (a, y - 1.45, up), CONCRETE)
    m.quad((x1, y - 1.45, 0), (x1, y + 1.45, 0), (x1, y + 1.45, COURT / risers),
           (x1, y - 1.45, COURT / risers), CONCRETE)
    bed(EX, 16.0, NB, 18.1, 4.95)
    bed(16.0, 18.6, NB, 18.1, 3.6)
    bed(11.4, 15.0, 21.0, 23.9, 4.95)
    bed(15.0, 18.6, 21.0, 23.9, 3.0)
    m.tree(12.9, 22.4, 4.95, 5.2)
    if m.detail:
        for yy in (18.3, 20.8):
            m.rail([(11.5, yy, COURT + .95), (18.4, yy, 1.15)], .035, IRON, 4)
            for i in range(4):
                x = 11.6 + 2.25 * i
                z = COURT * (1 - (x - 11.4) / 7.2)
                m.beam((x, yy, max(z - .1, 0)), (x, yy, z + .98), .03, IRON, 4)

    # Low planters follow the rising sidewalk beside 2nd Avenue and Denny Way.
    for i, z in enumerate((.55, .8, 1.05, 1.3)):
        bed(E, 18.6, SB + 4.01 * i, SB + 4.01 * (i + 1), z)
    bed(W, WX - .1, FRONT - .15, S, .42, 7)
    bed(-5.4, -.6, FRONT - .55, FRONT + .05, .5, 4)
    bed(6.7, 11.6, FRONT - .55, FRONT + .05, .5, 4)
    m.light(2, -4.6, 2.6, 7, "ffc27e")
    m.light(11, 17.3, 6.6, 4.5, "ffc27e")


def build(m):
    brick_wings(m)
    east_wing(m)
    metal_hall(m)
    cross(m)
    dished_roof(m)
    rooftop(m)
    grounds(m)
