"""Hollywood High School Auditorium, 1924, refronted in 1956.

Highland Avenue is on the negative Y side and Hawthorn Avenue on the positive
X side. Extents and heights follow the federal lidar. Zero is an average of the
sloping grade, 111.7 m above sea level.
"""
from art import ashlar, brick, glass, metal, warm

PLACE = dict(
    name="Hollywood High School Auditorium",
    at=[-118.33926648, 34.10002145],
    angle=90.5,
    group="attraction",
    view=[0, -3, 9, 18.75, 60, -58],
    detail=60,
    replace=[[[-21.6, -25.6], [21.85, -25.6], [21.85, -16], [22.6, -16], [22.6, 14.6],
              [21, 14.6], [21, 23.9], [16.3, 23.9], [16.3, 29.4], [-21.3, 29.4], [-21.3, 23.9],
              [-20.7, 23.9], [-20.7, 14.6], [-21.6, 14.6]]],
    lot=dict(ground=[-25.2, -38.7, 26.8, 30.4], surface="plaza"),
)

STUCCO = "e3d8c8"
SHADE = "d2c6b4"
COLUMN = "f2eee5"
PEBBLE = ashlar("b3a591")
BRICK = brick("b87f63")
COPING = "d9cfbf"
ROOF = "e6e5e0"
DECK = "8a8f94"
PAVING = "bdb8ae"
CONCRETE = "c9c3b8"
DOOR = "752c2a"
IRON = metal("d5d2ca")
VENT = metal("b5b9ba")
HATCH = "a9654a"
PANE = glass("46545c")
LAMP = warm("46545c")
FIXTURE = warm("f2dfb8")

FRONT = -25.55                    # wall face above the entrance
BACK = 14.6                       # hall, where it meets the wings
FLOOR = 3.75                      # entrance landing
FORE = 2.2                        # paved forecourt
RIDGE = .2
COLUMNS = [.17 + 3.97 * (i - 3.5) for i in range(8)]


def rect(a, b, c, d):
    return [(a, b), (c, b), (c, d), (a, d)]


def block(m, a, b, c, d, z, top, tint, cap=None):
    m.box((a + c) / 2, (b + d) / 2, z, c - a, d - b, top - z, tint, top=cap, bottom=False)


def parapet(m, a, b, c, d, z, roof, top, tint, t=.35, cap=ROOF):
    """Walls that rise past a flat roof."""
    outer, inner = rect(a, b, c, d), rect(a + t, b + t, c - t, d - t)
    m.sides(outer, z, outer, top, tint)
    m.cap(outer, top, COPING, [inner[::-1]])
    m.sides(inner[::-1], roof, inner[::-1], top, tint)
    if cap:
        m.cap(inner, roof, cap)


def slope(m, a, c, v0, z0, v1, z1, thick, tint, across=False):
    """A slab from v0 to v1 along Y, or along X with across, v0 below v1."""
    def p(s, v, z):
        return (v, s, z) if across else (s, v, z)
    top = [p(a, v0, z0), p(c, v0, z0), p(c, v1, z1), p(a, v1, z1)]
    low = [(x, y, max(0, z - thick)) for x, y, z in top]
    if across:
        top, low = top[::-1], low[::-1]
    m.quad(*top, tint)
    m.quad(*low[::-1], tint)
    for i in range(4):
        j = (i + 1) % 4
        m.quad(low[i], low[j], top[j], top[i], tint)


def flight(m, a, c, v0, z0, v1, z1, tint=CONCRETE):
    """A stair slab between two solid, sloping balustrades."""
    slope(m, a, c, v0, z0, v1, z1, .35, tint)
    for s in (a, c - .14):
        slope(m, s, s + .14, v0, z0 + .95, v1, z1 + .95, 1.35, STUCCO)


def hall(m):
    # Front block, with a brick base and plain stucco above.
    block(m, -21.6, FRONT, 21.85, -15.9, 0, 3.2, BRICK, False)
    a, c, t = -21.6, 21.85, .35
    outer = rect(a, FRONT, c, -15.9)
    m.sides(outer, 3.2, outer, 19.25, STUCCO)
    inner = rect(a + t, FRONT + t, c - t, -15.9 - t)
    m.cap(outer, 19.25, COPING, [inner[::-1]])
    m.sides(inner[::-1], 18.2, inner[::-1], 19.25, STUCCO)
    # Auditorium behind it, under a low gable. The two roofs share an edge.
    w, e = -18.6, 18.95
    lap, y1 = -17.7, -15.9 - t

    def fall(x):
        side = a + t if x < RIDGE else c - t
        return 18.95 - .75 * (x - RIDGE) / (side - RIDGE)
    for lo, hi, far in ((a + t, w, y1), (w, RIDGE, lap), (RIDGE, e, lap), (e, c - t, y1)):
        m.quad((lo, FRONT + t, fall(lo)), (hi, FRONT + t, fall(hi)), (hi, far, fall(hi)), (lo, far, fall(lo)), ROOF)
    block(m, w, -15.9, e, BACK, 0, 18.1, STUCCO, False)
    for s in (w + .18, e - .18):
        m.box(s, (BACK - 15.9) / 2, 18.1, .36, BACK + 15.9, 1.15, STUCCO, top=COPING, bottom=False)
    y = -16.4
    m.quad((w, y, 18.1), (RIDGE, y, 20.7), (RIDGE, BACK, 20.7), (w, BACK, 18.1), ROOF)
    m.quad((RIDGE, y, 20.7), (e, y, 18.1), (e, BACK, 18.1), (RIDGE, BACK, 20.7), ROOF)
    m.tri((w, lap, fall(w)), (RIDGE, lap, 18.95), (RIDGE, y, 20.7), ROOF)
    m.tri((w, lap, fall(w)), (RIDGE, y, 20.7), (w, y, 18.1), ROOF)
    m.tri((RIDGE, lap, 18.95), (e, lap, fall(e)), (RIDGE, y, 20.7), ROOF)
    m.tri((e, lap, fall(e)), (e, y, 18.1), (RIDGE, y, 20.7), ROOF)
    m.tri((e, BACK, 18.1), (w, BACK, 18.1), (RIDGE, BACK, 20.7), STUCCO)
    if m.detail:
        for y in (-7.6, -1.5, 4.6, 10.7):
            for s, d in ((w, -.12), (e, .12)):
                m.box(s + d, y, 3.1, .3, .55, 15.3, SHADE, bottom=False)


def stage(m):
    parapet(m, -11.85, 12.4, 12.2, 25.45, 11, 22.7, 23.8, STUCCO)
    for x in (-4.8, .2, 5.1):
        m.box(x, 19.1, 22.7, 3.5, 1.9, .5, SHADE, top=HATCH, bottom=False)
    for a, c in ((-20.7, -11.85), (12.2, 21.0)):
        parapet(m, a, BACK, c, 23.9, 0, 15.0, 15.8, STUCCO, cap=ROOF)
        n = 1 if c > 0 else -1
        side = c if n > 0 else a
        wall = m.wall((side, BACK), (side, 23.9)) if n > 0 else m.wall((side, 23.9), (side, BACK))
        # Three floors of dressing rooms and classrooms.
        for floor, z in enumerate((5.1, 8.7, 12.2)):
            for group, s in enumerate((2.5, 6.4)):
                on = (floor * 2 + group + (n > 0)) % 5 == 1
                wall.panel(s, z, 2.7, 1.5, PANE, .04)
                if on:
                    wall.panel(s - .68, z + .1, 1.15, 1.3, LAMP, .07)
                if m.detail:
                    for i in range(1, 4):
                        wall.panel(s - 1.35 + .675 * i, z, .07, 1.5, COLUMN, .09)
                    wall.panel(s, z + .72, 2.7, .06, COLUMN, .1)
                    wall.box(s, z - .15, 3, .22, .15, COPING)
        if m.detail:
            for x, y in ((a + 2.6, 17.6), (a + 5.6, 19.8), (a + 3.0, 21.6)):
                m.column(x, y, 15.0, .32, .9, VENT, 8)
    parapet(m, -11.85, 25.45, 12.2, 29.35, 0, 11.15, 11.75, STUCCO)
    rear = m.wall((12.2, 29.35), (-11.85, 29.35))
    for i, s in enumerate((2.6, 6.4, 10.2, 14, 17.8, 21.4)):
        rear.panel(s, 1.1, 1.5, 1.1, LAMP if i == 4 else PANE, .04)


def vents(m):
    """Turbine and mushroom vents, in two rows over the seats."""
    n = 10 if m.detail else 6
    for y in (-20.6, -10.9, -1.8, 7.4):
        for x in (-9.35, 9.3):
            z = 18.5 if y < -18 else 19.2
            m.column(x, y, z, .38, .55, VENT, n, cap=False)
            m.dome(x, y, z + .5, .72, .42, VENT, n, 3 if m.detail else 2)
    for x, y in ((.7, -24), (-.6, -22.2)):
        m.box(x, y, 18.7, 1.3, 1.2, 1.0, VENT, bottom=False)


def facade(m):
    wall = m.wall((0, FRONT), (1, FRONT))
    for i, (a, c) in enumerate(zip(COLUMNS, COLUMNS[1:])):
        s, doors = (a + c) / 2, 0 < i < 6
        z = 7.0 if doors else FLOOR
        wall.panel(s, z, c - a, 13.85 - z, PEBBLE, .05)
        if m.detail and not doors:
            wall.panel(s, 7.0, c - a - .5, .06, SHADE, .08)
        if doors:
            wall.panel(s, FLOOR, c - a, 2.85, "9d988f", .05)
            wall.panel(s, FLOOR, 2.1, 2.4, DOOR, .09)
            if m.detail:
                wall.panel(s, FLOOR, .05, 2.4, "3c1c1b", .12)
                for d in (-.52, .52):
                    wall.panel(s + d, FLOOR + 1.35, .42, .55, LAMP, .12)
                m.box(s, -26.35, 6.52, .5, .3, .08, FIXTURE)
            else:
                m.quad((s - .3, -26.5, 6.55), (s - .3, -26.2, 6.55), (s + .3, -26.2, 6.55), (s + .3, -26.5, 6.55), FIXTURE)
            m.light(s, -26.9, 5.2, 3.0, "ffca8c")
    for s in COLUMNS:
        block(m, s - .28, -26.35, s + .28, FRONT, FLOOR, 13.95, COLUMN)
    m.box(.5, -26.27, 6.6, 23.3, 1.42, .4, COLUMN)


def forecourt(m):
    # Entrance landing and the wide steps, between two flat-topped brick piers.
    a, c = -9.9, 10.2
    block(m, a, -27.6, c, FRONT, 0, FLOOR, CONCRETE)
    n = 8 if m.detail else 4
    for i in range(1, n):
        y = -27.6 - 2.8 * i / n
        z = FLOOR - (FLOOR - FORE) * i / n
        block(m, a, y, c, y + 2.8 / n, FORE, z, CONCRETE)
    for l, r, top in ((-14.1, a, 4.1), (c, 14.3, 4.1)):
        block(m, l, -33, r, FRONT, 0, top - .16, BRICK, False)
        block(m, l, -33, r, FRONT, top - .16, top, COPING)
    # Paved forecourt behind a brick wall on the avenue.
    block(m, -10.2, -37.65, 10.2, -30.4, 0, FORE, BRICK, DECK)
    block(m, -10.2, -37.95, 10.2, -37.65, 0, FORE + .25, BRICK, COPING)
    n = 11 if m.detail else 5
    for sign in (-1, 1):
        for i in range(n):
            w = 4.0 / n
            x0 = 10.2 + w * i
            z = FORE * (1 - (i + 1) / (n + 1))
            p, q = sorted((sign * x0, sign * (x0 + w)))
            block(m, p, -37.7, q, -33, 0, z, CONCRETE)
    if m.detail:
        for x in (-6, -2, 2, 6):
            m.rail([(x, -30.3, FORE + .9), (x, -27.6, FLOOR + .9), (x, -27.0, FLOOR + .9)], .035, IRON, 4)
            for y, z in ((-30.3, FORE), (-28.9, 3.0), (-27.1, FLOOR)):
                m.beam((x, y, z), (x, y, z + .9), .03, IRON, 4)
        for sign in (-1, 1):
            for y in (-37.6, -33.1):
                m.beam((sign * 10.2, y, FORE + .9), (sign * 14.2, y, .95), .035, IRON, 4)
                for x, z in ((10.3, FORE), (12.2, 1.1), (14.1, 0)):
                    m.beam((sign * x, y, z), (sign * x, y, z + .92), .03, IRON, 4)
        m.beam((-10.1, -37.8, 3.2), (10.1, -37.8, 3.2), .035, IRON, 4)
        for i in range(8):
            x = -10.1 + 20.2 * i / 7
            m.beam((x, -37.8, FORE + .2), (x, -37.8, 3.2), .03, IRON, 4)
    # South service entrance under its low canopy.
    m.box(-17.6, -29.25, 2.55, 7, 7.4, .45, COLUMN, top=ROOF)
    block(m, -20.9, -32.7, -20.1, -31.5, 0, 2.55, BRICK, False)
    block(m, -18.7, -32.5, -14.1, -32.15, 0, 1.05, BRICK, COPING)
    base = m.wall((-21.6, FRONT), (-14.1, FRONT))
    base.panel(2.3, 0, 2.2, 2.2, DOOR, .05)
    base.panel(5.4, .9, 2.4, 1.3, PANE, .05)
    m.box(-17.4, -29.2, 2.47, 1.0, .35, .08, FIXTURE)
    m.light(-17.4, -30.2, 1.2, 2.6, "ffca8c")
    for x, y in ((-19.3, -28.8), (-16.6, -28.4)):
        m.box(x, y, 3.0, 1.5, 1.5, 1.1, VENT, bottom=False)
    south = m.wall((-21.6, -15.9), (-21.6, FRONT))
    south.panel(4.3, 0, 1.9, 2.2, DOOR, .05)
    south.box(4.3, 2.3, 2.3, .6, .14, COPING, .2)
    # North terrace, level with the upper sidewalk.
    block(m, 14.3, -32.95, 23.6, FRONT, 0, 3.42, BRICK, PAVING)
    if m.detail:
        path = [(14.4, -32.8), (23.45, -32.8), (23.45, -25.7)]
        m.rail([(x, y, 4.35) for x, y in path], .035, IRON, 4)
        for x, y in path + [(17.4, -32.8), (20.4, -32.8), (23.45, -29.2)]:
            m.beam((x, y, 3.42), (x, y, 4.35), .03, IRON, 4)


def escapes(m):
    """Concrete exit stairs on the south side and their smaller twin."""
    m.box(-22.55, -12.65, 0, 3.0, 2.9, 13.75, STUCCO, top=COPING, bottom=False)
    for z in (9.4, 4.4):
        block_slab(m, -21.6, -15.9, -18.6, -8.9, z)
        if m.detail:
            m.beam((-21.5, -15.8, z + 1), (-21.5, -14.1, z + 1), .04, IRON, 4)
    flight(m, -24.0, -22.3, -11.2, 9.4, -2.8, 5.9)
    block_slab(m, -24.0, -2.8, -18.6, -.2, 5.9)
    m.box(-21.3, -.27, 5.9, 5.4, .14, .95, STUCCO)
    m.box(-23.93, -1.5, 5.9, .14, 2.6, .95, STUCCO)
    flight(m, -21.6, -19.9, -8.9, 4.4, -2.8, 5.9)
    flight(m, -24.0, -22.3, -11.2, 4.4, -1.2, .3)
    m.box(-21.95, -5.9, 9.4, .25, 6.4, 1.35, STUCCO)
    for y in (-8.7, -2.9):
        m.box(-21.95, y, 0, .3, .4, 9.5, STUCCO, bottom=False)
    # North side.
    block_slab(m, 18.95, -15.9, 21.85, -12.5, 9.4)
    flight(m, 20.4, 21.85, -12.5, 9.4, -10.2, 7.5)
    block_slab(m, 18.95, -10.2, 21.85, -8.4, 7.5)
    flight(m, 18.95, 20.3, -15.7, 3.0, -10.2, 7.5)
    m.box(21.78, -14.2, 9.4, .14, 3.4, .95, STUCCO)
    m.box(20.4, -8.47, 7.5, 2.9, .14, .95, STUCCO)
    m.box(21.7, -8.6, 3.0, .3, .4, 4.3, STUCCO, bottom=False)


def block_slab(m, a, b, c, d, z):
    m.box((a + c) / 2, (b + d) / 2, z - .3, c - a, d - b, .3, CONCRETE)


def annexes(m):
    block(m, -21.6, -.1, -18.6, BACK, 0, 2.9, STUCCO, ROOF)
    block(m, -23.9, 10, -21.6, 15, 0, 2.35, STUCCO, ROOF)
    block(m, 18.95, -15.9, 22.7, BACK, 0, 3.0, STUCCO, ROOF)
    parapet(m, 22.0, 17, 26.2, 25.9, 0, 3.4, 4.3, STUCCO, .25, "8f9496")
    block(m, -21.3, 23.9, -11.85, 26.0, 0, 6.65, STUCCO, ROOF)
    block(m, -21.3, 26.0, -11.85, 29.0, 0, 4.15, STUCCO, ROOF)
    block(m, 12.2, 23.9, 16.3, 29.35, 0, 4.15, STUCCO, ROOF)
    # Short stairs up to the stage doors.
    slope(m, 26.1, 28.9, 16.3, 3.3, 23, .5, 3.3, CONCRETE, True)
    slope(m, -23.0, -21.3, 23, 1.9, 28.4, 4.1, .4, CONCRETE)
    slope(m, -24.6, -23.0, 23, 1.9, 27.2, 0.05, .4, CONCRETE)
    block(m, -24.6, 21.9, -21.3, 23, 0, 1.9, CONCRETE)
    south = m.wall((-21.6, BACK), (-21.6, -.1))
    north = m.wall((22.7, -15.9), (22.7, BACK))
    for i in range(5):
        if i:
            south.panel(4.8 + 2.2 * i, .9, 1.4, 1.2, LAMP if i == 2 else PANE, .05)
        north.panel(4 + 5.4 * i, 1.0, 1.9, 1.2, LAMP if i in (1, 4) else PANE, .05)
    yard = m.wall((-11.85, 29.0), (-21.3, 29.0))
    yard.panel(2.2, 0, 1.8, 2.3, DOOR, .05)
    yard.panel(6.2, 1.1, 1.8, 1.2, PANE, .05)


def build(m):
    m.box(.8, -4.15, 0, 51.8, 68.9, .06, PAVING, bottom=False)
    hall(m)
    stage(m)
    vents(m)
    facade(m)
    forecourt(m)
    escapes(m)
    annexes(m)
