"""Town Hall Seattle, the former Fourth Church of Christ, Scientist, 1916 to 1922.

The origin is under the dome. 8th Avenue is on the negative Y side and Seneca
Street on the positive X side. Zero is the 8th Avenue sidewalk by the entrance.
Extents and roof heights follow the 2021 federal lidar.
"""
from math import cos, hypot, pi, sin

from art import ashlar, glass, leaf, metal, rectangle, shingle, standing_seam, warm, washed

PLACE = dict(
    name="Town Hall Seattle",
    at=[-122.32994148, 47.60900838],
    angle=122.25,
    group="attraction",
    view=[0, -2, 8, 19.2, 60, -152],
    detail=60,
    replace=[[[-16.3, -9.7], [-15.4, -9.7], [-15.4, -17.9], [-9, -17.9], [-9, -21.2], [9, -21.2],
              [9, -17.9], [15.4, -17.9], [15.4, -9.7], [17.5, -9.7], [17.5, 9.7], [15.4, 9.7],
              [15.4, 14.6], [-16.3, 14.6]]],
    lot=dict(ground=[[-17.1, -18.9], [-9.8, -18.9], [-9.8, -23.6], [9.8, -23.6], [9.8, -18.9],
                     [16.4, -18.9], [16.4, -10.7], [18.9, -10.7], [18.9, 10.7], [16.4, 10.7],
                     [16.4, 14.8], [-17.1, 14.8]], surface="plaza"),
)

TILE = ashlar("e9e5db")               # glazed white terra cotta
TRIM = "f2efe6"
SHADE = "cfcabd"
JOINT = "bdb8ab"
GRANITE = "a9a69f"
FLAT = "8f9190"
SLOPE = shingle("a9a69b")
COPPER = standing_seam("a6aa9c")
SEAM = "8b9083"
IRON = metal("26292b")
DOOR = "5a2a28"
PANE = glass("3d454c")
LAMP = warm("4a4640")
STAINED = warm("5c5148")
GLOBE = washed("fbf4df")

FLOOR = 1.3
FRONT, PORCH, GABLE = -17.9, -20.95, -18.3
SIDE, NORTH, SOUTH, BACK = 15.4, 17.2, -16.3, 14.6
BAY = 9.7                             # half width of the Seneca Street centre
ARM = 8.4                             # half width of each gable
EAVE, RIDGE = 11.45, 14.9
LEDGE = 8.7                           # top of the main cornice
COLUMNS = [-8.3 + 3.32 * i for i in range(6)]


def sweep(m, path, profile, tint):
    """Run a moulding along an open path. The outside is on the right."""
    normals = []
    for (a, b), (c, d) in zip(path, path[1:]):
        n = hypot(c - a, d - b)
        normals.append(((d - b) / n, (a - c) / n))
    points = []
    for i, p in enumerate(path):
        u = normals[max(i - 1, 0)]
        v = normals[min(i, len(normals) - 1)]
        k = 1 + u[0] * v[0] + u[1] * v[1]
        points.append((p, ((u[0] + v[0]) / k, (u[1] + v[1]) / k)))

    def at(i, o, z):
        (x, y), (a, b) = points[i]
        return x + a * o, y + b * o, z
    for i in range(len(path) - 1):
        for (o, z), (q, w) in zip(profile, profile[1:]):
            m.quad(at(i, o, z), at(i + 1, o, z), at(i + 1, q, w), at(i, q, w), tint)
    for i, flip in ((0, 1), (len(path) - 1, -1)):
        ring = [at(i, o, z) for o, z in profile][::flip]
        for p, q in zip(ring[1:], ring[2:]):
            m.tri(ring[0], q, p, tint)


def walled(m, x0, y0, x1, y1, roof, top, t=.35):
    """A flat roof behind a parapet."""
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    inner = [(x0 + t, y0 + t), (x1 - t, y0 + t), (x1 - t, y1 - t), (x0 + t, y1 - t)]
    m.sides(ring, 0, ring, top, TILE)
    m.sides(ring, top, inner, top, TRIM)
    m.sides(inner, top, inner, roof, SHADE)
    m.cap(inner, roof, FLAT)


def arched(m, w, s, z, width, h):
    """The tall auditorium window. A small arch and side lights within a large one."""
    n = 16 if m.detail else 8
    out = .06
    w.arch(s, z - .3, width + .9, h + .75, TRIM, out, n)
    w.arch(s, z, width, h, STAINED, out + .05, n)
    r = width / 2
    spring = z + h - r
    w.panel(s, spring - .16, width, .32, TRIM, out + .09)
    if spring - z > 1:
        for q in (-r * .47, r * .47):
            w.panel(s + q, z, .26, spring - z, TRIM, out + .09)

    def at(a, d):
        return w.pt(s + d * cos(a), spring + d * sin(a), out + .1)
    for i in range(n):
        a, b = pi * i / n, pi * (i + 1) / n
        m.quad(at(a, r * .42), at(a, r * .54), at(b, r * .54), at(b, r * .42), TRIM)
    for i in range(1, 5):
        a = pi * i / 5
        m.quad(at(a - .07, r * .52), at(a - .035, r), at(a + .035, r), at(a + .07, r * .52), TRIM)
    if m.detail and spring - z > 1:
        for i in range(-4, 5):
            if i % 2:
                w.panel(s + i * r / 5, z, .05, spring - z, IRON, out + .075)
        for i in range(1, 5):
            w.panel(s, z + (spring - z) * i / 5, width, .05, IRON, out + .075)


def vent(m, w, s, z, r=.55):
    n = 14 if m.detail else 8
    for k, tint, out in ((r + .2, TRIM, .06), (r, IRON, .1)):
        ring = [w.pt(s + k * cos(2 * pi * i / n), z + k * sin(2 * pi * i / n), out) for i in range(n)]
        for p, q in zip(ring[1:], ring[2:]):
            m.tri(ring[0], p, q, tint)


def window(m, w, s, z, width, h, lights=1, lit=False):
    w.panel(s, z - .1, width + .26, h + .22, TRIM, .05)
    w.panel(s, z, width, h, LAMP if lit else PANE, .09)
    if m.detail:
        for i in range(1, lights):
            w.panel(s - width / 2 + width * i / lights, z, .12, h, TRIM, .12)
        w.box(s, z - .2, width + .4, .22, .12, TRIM)


def sash(m, w, s, z, width, h, lights=1, lit=False):
    window(m, w, s, z, width, h, lights, lit)
    if m.detail:
        w.panel(s, z + h * .5 - .03, width, .06, TRIM, .12)


def corner(m, w, lit=False):
    """The rusticated outer bay: quoins, a raised panel and a band of five lights."""
    c = w.length / 2
    window(m, w, c, 5.15, min(3.5, w.length - 2.4), 1.15, 5, lit)
    if not m.detail:
        return
    for s in (.42, w.length - .42):
        for i in range(12):
            w.panel(s, 1.45 + i * .44, .84, .05, JOINT, .03)
    for i in range(3):
        w.panel(c, .3 + i * .38, w.length, .05, JOINT, .03)
    a = min(3.5, w.length - 2.4) / 2 + .1
    for z in (1.75, 4.55):
        w.panel(c, z, 2 * a, .06, JOINT, .03)
    for s in (c - a, c + a):
        w.panel(s, 1.75, .06, 2.86, JOINT, .03)
        for z in (2.0, 4.36):
            r = .26
            d = .42 if s < c else -.42
            ring = [w.pt(s + d + r * cos(pi * i / 5), z + r * sin(pi * i / 5), .035) for i in range(10)]
            for p, q in zip(ring[1:], ring[2:]):
                m.tri(ring[0], p, q, SHADE)


def balusters(m, w, a, b, z, out=0, h=.95):
    """A stone balustrade with solid ends."""
    mid, long = (a + b) / 2, b - a
    w.box(mid, z, long, .3, .16, TRIM, out)
    w.box(mid, z + h - .16, long, .34, .16, TRIM, out)
    if m.detail:
        n = max(2, round(long / .32))
        for i in range(n):
            x, y = w.xy(a + long * (i + .5) / n, out)
            m.lathe(x, y, [(.06, z + .16), (.11, z + .36), (.05, z + .62), (.08, z + h - .16)], TRIM, 5)
    else:
        w.box(mid, z + .16, long, .12, h - .32, SHADE, out)


def column(m, x, y, z, top, r=.44):
    if not m.detail:
        m.column(x, y, z, r, top - z - .3, TILE, 6, r * .84, False)
        m.box(x, y, top - .3, r * 2.6, r * 2.6, .3, TRIM, top=False)
        return
    n = 14
    m.box(x, y, z, r * 2.5, r * 2.5, .16, TRIM, bottom=False)
    if n:
        m.column(x, y, z + .16, r * 1.18, .16, TRIM, n, r * 1.05)
    m.column(x, y, z + .16, r, top - z - .56, TILE, n, r * .82, False)
    m.column(x, y, top - .4, r * .84, .22, TRIM, n, r * 1.25, False)
    m.box(x, y, top - .18, r * 2.65, r * 2.65, .18, TRIM)
    if m.detail:                       # shadow lines of the fluting
        for i in range(n):
            a = 2 * pi * (i + .5) / n
            c, s, k = cos(a), sin(a), .035
            p = [(x + q * c - e * s, y + q * s + e * c, h) for q, e, h in
                 ((r * 1.0, -k, z + .4), (r * 1.0, k, z + .4),
                  (r * .825, k, top - .45), (r * .825, -k, top - .45))]
            m.quad(*p, JOINT)


def gable(m, axis, face, half, eave, ridge, coping):
    """End wall of one roof arm, with a raised coping and a thin raking cornice."""
    s = 1 if face > 0 else -1

    def at(t, d, z):
        return (d, s * t, z) if axis == "x" else (-s * t, d, z)
    back = face - s * .5
    m.quad(at(-half, face, 0), at(half, face, 0), at(half, face, eave), at(-half, face, eave), TILE)
    m.tri(at(-half, face, eave), at(half, face, eave), at(0, face, ridge), TILE)
    for sign in (-1, 1):
        a = [(sign * half, eave), (0, ridge)]
        e = face + s * coping
        low = [at(t, e, z - .42) for t, z in a]
        top = [at(t, e, z + .08) for t, z in a]
        far = [at(t, back, z + .08) for t, z in a]
        wall = [at(t, face, z - .55) for t, z in a]
        base = [at(t, back, z - .6) for t, z in a]
        for q in ((low[0], low[1], top[1], top[0]), (top[0], top[1], far[1], far[0]),
                  (wall[0], wall[1], low[1], low[0]), (far[0], far[1], base[1], base[0])):
            m.quad(*(q if sign < 0 else q[::-1]), TRIM)
        m.quad(low[0], top[0], far[0], base[0], TRIM)
        m.quad(base[0], far[0], top[0], low[0], TRIM)


def roofs(m):
    for x0, x1 in ((-SIDE, -8), (8, SIDE)):
        walled(m, x0, FRONT, x1, -8.4, 9.7, 10.2)
    walled(m, 8, 8.4, SIDE, BACK, 9.7, 10.2)
    walled(m, SOUTH, 8.2, -8, BACK, 9.7, 11.4)
    # raised roofs over the stairs and the lift
    m.box(-12, 10.7, 9.7, 7.3, 4.6, 1.6, SHADE, top=FLAT, bottom=False)
    m.box(11.8, 12.6, 9.7, 4.4, 2.9, 1.75, SHADE, top=FLAT, bottom=False)
    m.box(-10.1, -12.2, 9.7, 3, 6.5, 1.3, SHADE, top=FLAT, bottom=False)
    # shoulders of the Seneca Street centre
    for y in (-1, 1):
        m.box(12.6, y * 9.05, 0, 9.4, 1.3, 10.4, TILE, top=TRIM)
    # four arms of the cross
    for x, e in ((SOUTH, 15.4), (NORTH, 15.0)):
        a, b = sorted((x, 7 if x > 0 else -7))
        for y in (-ARM, ARM):
            q = [(a, y, EAVE), (b, y, EAVE), (b, 0, RIDGE), (a, 0, RIDGE)]
            m.quad(*(q if y < 0 else q[::-1]), SLOPE)
            w = m.wall((a, y), (b, y)) if y < 0 else m.wall((b, y), (a, y))
            w.panel(w.length / 2, 0, w.length, EAVE, TILE, 0)
    for y in (GABLE, BACK):
        a, b = sorted((y, 7 if y > 0 else -7))
        for x in (-ARM, ARM):
            q = [(x, a, EAVE), (x, b, EAVE), (0, b, RIDGE), (0, a, RIDGE)]
            m.quad(*(q if x > 0 else q[::-1]), SLOPE)
            w = m.wall((x, a), (x, b)) if x > 0 else m.wall((x, b), (x, a))
            w.panel(w.length / 2, 0, w.length, EAVE, TILE, 0)
    gable(m, "x", NORTH, ARM, EAVE, 14.95, .6)
    gable(m, "x", SOUTH, ARM, EAVE + .35, 15.35, .1)
    gable(m, "y", GABLE, ARM, EAVE, 14.95, .45)
    gable(m, "y", BACK, ARM, EAVE + .35, 15.35, .1)


def dome(m):
    half = 8.45
    k = 1.0
    ring = [(-half + k, -half), (half - k, -half), (half, -half + k), (half, half - k),
            (half - k, half), (-half + k, half), (-half, half - k), (-half, -half + k)]
    small = [(x * .955, y * .955) for x, y in ring]
    m.prism(small, 9.6, 15.0, TILE, cap=False)
    m.sides(small, 14.75, ring, 15.05, TRIM)
    m.prism(ring, 15.05, 15.5, TRIM, cap=FLAT)
    n = 32 if m.detail else 16
    m.column(0, 0, 15.5, 7.2, .3, TRIM, n)
    shape = [(6.95, 15.8), (6.5, 16.35), (6, 16.8), (5, 17.5), (4, 18.25), (3, 18.9), (2, 19.4), (1.5, 19.55)]
    if not m.detail:
        shape = [shape[i] for i in (0, 2, 4, 7)]
    m.lathe(0, 0, shape, COPPER, n)
    if m.detail:
        for i in range(16):
            a = 2 * pi * i / 16
            m.rail([((r + .02) * cos(a), (r + .02) * sin(a), z + .03) for r, z in shape[::2] + shape[-1:]],
                   .055, SEAM, 3)
        for i in range(0, 32):
            a = 2 * pi * (i + .5) / 32
            m.box(1.42 * cos(a), 1.42 * sin(a), 19.72, .06, .09, .3, SEAM, a, bottom=False)
    m.column(0, 0, 19.5, 1.35, .55, IRON if m.detail else SEAM, 16 if m.detail else 8, cap=False)
    m.column(0, 0, 20.05, 1.55, .14, SEAM, 16 if m.detail else 8)
    m.column(0, 0, 20.19, 1.35, .26, glass("8fa3a5"), 16 if m.detail else 8, .5)


def cornices(m):
    if m.detail:
        profile = [(0, 7.9), (.18, 7.95), (.18, 8.2), (.62, 8.3), (.62, 8.48), (.76, 8.7), (0, 8.76)]
    else:
        profile = [(0, 8.0), (.72, 8.35), (.76, 8.7), (0, 8.76)]
    front = [(-SIDE, -9.7), (-SIDE, FRONT), (-9, FRONT), (-9, PORCH), (9, PORCH), (9, FRONT),
             (SIDE, FRONT), (SIDE, -BAY), (NORTH + .3, -BAY), (NORTH + .3, -4.5)]
    rear = [(NORTH + .3, 4.5), (NORTH + .3, BAY), (SIDE, BAY), (SIDE, BACK), (9, BACK)]
    for path in (front, rear):
        sweep(m, path, profile, TRIM)
        if not m.detail:
            continue
        sweep(m, path, [(0, 6.95), (.1, 7.0), (.1, 7.1), (0, 7.14)], SHADE)
        for a, b in zip(path, path[1:]):            # dentils
            w = m.wall(a, b)
            n = int(w.length / .62)
            for i in range(n):
                w.panel(w.length * (i + .5) / n, 7.98, .26, .2, SHADE, .2)


def portico(m):
    w = m.wall((-9, PORCH), (9, PORCH))
    # deck, entablature and the blank parapet in front of the pediment
    m.box(0, (PORCH + GABLE) / 2, 6.7, 18, GABLE - PORCH, 1.35, TILE, top=FLAT)
    m.box(0, PORCH + .22, 8.05, 18, .44, 2.1, TILE, top=TRIM)
    for x in (-8.78, 8.78):
        m.box(x, (PORCH + GABLE) / 2 + .2, 8.05, .44, GABLE - PORCH - .4, 2.1, TILE, top=TRIM)
    w.panel(9, 10.0, 18.05, .16, TRIM, .04)
    if m.detail:
        n = 16
        for i in range(n):
            s = 18 * (i + .5) / n
            for d in (-.2, 0, .2):
                w.panel(s + d, 7.18, .1, .62, JOINT, .03)
            if i < n - 1:
                q = s + 18 / n / 2
                ring = [w.pt(q + .26 * cos(pi * j / 5), 7.5 + .26 * sin(pi * j / 5), .03) for j in range(10)]
                for a, b in zip(ring[1:], ring[2:]):
                    m.tri(ring[0], a, b, SHADE)
        for z in (9.0, 9.85):                      # an empty frame where the old name was cut
            w.panel(9, z, 15.5, .05, JOINT, .03)
        for s in (1.25, 16.75):
            w.panel(s, 9.0, .05, .9, JOINT, .03)
    for x in COLUMNS:
        column(m, x, PORCH + .5, FLOOR, 6.7)
    # raised landing and steps between the end balustrades
    m.box(0, (PORCH - .1 + GABLE) / 2, 0, 18, GABLE - PORCH + .1, FLOOR, GRANITE, top="c3c0b8", bottom=False)
    y = PORCH - .1
    for i in range(6):
        h = FLOOR * (6 - i) / 7
        m.box(0, y - .15 - .3 * i, 0, 9.7, .3, h, "cfccc4", bottom=False)
    for s in (-1, 1):
        m.box(s * 5.35, y - .55, 0, .95, 1.1, 1.15, GRANITE, bottom=False)
        m.box(s * 7.45, y - .04, 0, 3.1, .1, FLOOR + .02, TILE, bottom=False)
        lamp(m, s * 5.35, y - .55, 1.15)
        a, b = sorted((9 + s * 5.55, 9 + s * 7.75))
        balusters(m, w, a, b, FLOOR, -.45)
        side = m.wall((9, PORCH), (9, FRONT)) if s > 0 else m.wall((-9, FRONT), (-9, PORCH))
        balusters(m, side, .75, 2.55, FLOOR, -.3) if s > 0 else balusters(m, side, .5, 2.3, FLOOR, -.3)
        if m.detail:
            x = s * 1.66
            m.beam((x, y, FLOOR + .92), (x, y - 1.75, .95), .03, IRON, 4)
            for q, z in ((0, FLOOR), (-1.75, .05)):
                m.beam((x, y + q, z), (x, y + q, z + .9), .03, IRON, 4)
    # the wall behind the columns
    back = m.wall((-9, GABLE), (9, GABLE))
    for i, s in enumerate((-3.32, 0, 3.32)):
        c = 9 + s
        back.panel(c, FLOOR, 2.05, 2.75, TRIM, .05)
        back.panel(c, FLOOR, 1.65, 2.5, DOOR, .08)
        back.box(c, FLOOR + 2.75, 2.35, .4, .2, TRIM)
        for d in (-.41, .41):
            back.panel(c + d, FLOOR + .3, .58, 1.6, LAMP, .11)
        back.panel(c, FLOOR + 2.05, 1.5, .34, LAMP, .11)
    for c in (9 - 6.6, 9 + 6.6):
        back.panel(c, FLOOR, 1.35, 2.3, TRIM, .05)
        back.panel(c, FLOOR, 1.05, 2.15, PANE, .08)
    for i in range(5):
        window(m, back, 9 + 3.32 * (i - 2), 4.95, 1.3, 1.15, 2, i in (1, 3))
    if m.detail:
        for s in (.45, 17.55):                     # pilasters behind the end columns
            back.box(s, FLOOR, .7, .2, 5.4, TILE, .08)
    for x in (-3.32, 3.32):
        m.light(x, PORCH + 1.5, 6.4, 3, "b98a55")
    # lunette over the portico deck and the attic vent
    arched(m, back, 9, 8.3, 5.2, 2.75)
    vent(m, back, 9, 12.85)


def lamp(m, x, y, z):
    n = 8 if m.detail else 5
    m.column(x, y, z, .24, .22, IRON, n, .12)
    m.column(x, y, z + .2, .085, 1.75, IRON, n, .07)
    m.column(x, y, z + 1.9, .1, .18, IRON, n, .32)
    m.ellipsoid(x, y, z + 2.32, .33, .33, .3, GLOBE, n, 5 if m.detail else 3)
    m.light(x, y, z + 2.32, 4, "d9ab70", True)


def seneca(m):
    """North front: engaged columns either side of the great window, over a balcony."""
    w = m.wall((NORTH, -BAY), (NORTH, BAY))
    c = BAY
    for a, b in ((0, 5.2), (2 * BAY - 5.2, 2 * BAY)):
        mid = (a + b) / 2
        w.box(mid, 6.7, b - a, .6, 2.05, TILE, 0)
        w.box(mid, 8.7, b - a - .2, .3, 1.7, TILE, 0, top=TRIM)
        w.box(mid, 0, b - a, .6, FLOOR, TILE, .15)
        for s in (mid - 1.75, mid + 1.75):
            column(m, *w.xy(s, .12), FLOOR, 6.7, .42)
        window(m, w, mid, 5.0, 1.1, 1.15)
        window(m, w, mid, FLOOR + .1, 1.05, 2.3)
    arched(m, w, c, 4.75, 6.2, 6.3)
    vent(m, w, c, 12.85)
    for i in range(4):
        window(m, w, c + 1.85 * (i - 1.5), FLOOR + .05, 1.25, 2.35, 2, i in (1, 2))
    w.box(c, 4.2, 8.4, .3, .22, TRIM)
    # balcony. Its brackets and the storey below are under the level datum
    w.box(c, .85, 8.8, 1.25, .45, TILE, .62)
    balusters(m, w, c - 4.2, c + 4.2, FLOOR, 1.05)
    for i in range(4):
        w.box(c + 8.6 * (i / 3 - .5), FLOOR, .4, .42, 1.02, TRIM, 1.05)
    if m.detail:
        for i in range(5):
            w.box(c + 8.0 * (i / 4 - .5), .4, .42, .95, .45, TRIM, .48)
        for a, b in ((0, 5.2), (2 * BAY - 5.2, 2 * BAY)):
            for i in range(3):
                w.panel((a + b) / 2, .25 + .36 * i, b - a, .05, JOINT, .48)


def plain(m):
    """The alley and south walls, in smaller tile with office windows."""
    south = m.wall((SOUTH, BACK), (SOUTH, -ARM))
    c = BACK
    arched(m, south, c, 4.75, 6.0, 6.2)
    vent(m, south, c, 13.0, .45)
    for i in range(4):
        sash(m, south, c + 2.1 * (i - 1.5), 1.5, 1.45, 1.45, 2, i == 2)
    for s in (-6.6, 6.6):
        sash(m, south, c + s, 1.5, .95, 1.45)
        sash(m, south, c + s, 5.1, .95, 1.3)
    for s in (2.6, 4.7):
        window(m, south, s, 5.7, 1.45, 1.25, 2, s > 3)
    back = m.wall((SIDE, BACK), (SOUTH, BACK))
    c = SIDE
    vent(m, back, c, 13.0, .45)
    for i in range(4):
        sash(m, back, c + 2.65 * (i - 1.5), 1.4, 1.75, 1.45, 2, i == 1)
        sash(m, back, c + 2.65 * (i - 1.5), 4.9, .95, 1.3, 1, i == 3)
    for s in (-7.0, 7.0):
        sash(m, back, c + s, 1.4, .95, 1.45)
        sash(m, back, c + s, 5.2, .55, .85)
        back.panel(c + s, 7.7, 1.25, 1.45, TRIM, .04)
        back.panel(c + s, 7.8, 1.05, 1.25, IRON, .08)
    if m.detail:
        for s in (-7.0, 7.0):
            for i in range(5):
                back.panel(c + s, 7.9 + i * .24, 1.05, .06, "777b7b", .1)
        for z in (4.0, 7.2):
            back.panel(c + 1, z, 27, .05, JOINT, .02)
            south.panel(south.length / 2, z, south.length, .05, JOINT, .02)
        # raised outline of a gable on the alley wall
        for s in (-1, 1):
            back.box(c + s * 3.4, 10.7, .3, .12, .8, TRIM)


def planting(m):
    if not m.detail:
        return
    for i, x in enumerate((9.9, 11.4, 12.9, 14.4, -10.3, -11.9, -13.5)):
        r = .55 + .12 * cos(i * 2)
        m.ellipsoid(x, FRONT - .55, .42, r * 1.15, .45, .5, leaf("4f6b3e"), 7, 4)


def build(m):
    roofs(m)
    cornices(m)
    dome(m)
    portico(m)
    corner(m, m.wall((-SIDE, FRONT), (-9, FRONT)))
    corner(m, m.wall((9, FRONT), (SIDE, FRONT)), True)
    corner(m, m.wall((SIDE, FRONT), (SIDE, -BAY)))
    corner(m, m.wall((SIDE, BAY), (SIDE, BACK)))
    corner(m, m.wall((-SIDE, -ARM), (-SIDE, FRONT)), True)
    seneca(m)
    plain(m)
    planting(m)
