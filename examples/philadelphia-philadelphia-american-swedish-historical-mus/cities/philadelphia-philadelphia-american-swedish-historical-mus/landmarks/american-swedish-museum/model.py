"""American Swedish Historical Museum, 1926, in FDR Park.

The origin is under the cupola. The park front and its terrace are on the
negative Y side, Pattison Avenue is on the positive Y side. Roof planes,
wings and terrace follow the 2024 federal lidar.
"""
from math import cos, hypot, pi, sin

from art import ashlar, circle, glass, metal, rectangle, standing_seam, warm

# Middle of the west and east arcades, measured from the center line.
ARC = [(25.3, -.08), (26.1, -.12), (27.74, -.45), (29.3, -1.05), (30.8, -1.82), (32.2, -2.82),
       (33.36, -4.07), (34.43, -5.44), (35.2, -7.0), (35.85, -8.65), (36.18, -10.3)]


def offset(path, d):
    """Shift a path to its left, away from the terrace."""
    out = []
    for i, (x, y) in enumerate(path):
        a, b = path[max(0, i - 1)], path[min(len(path) - 1, i + 1)]
        n = hypot(b[0] - a[0], b[1] - a[1])
        out.append((x - d * (b[1] - a[1]) / n, y + d * (b[0] - a[0]) / n))
    return out


def outline(side):
    ring = offset(ARC, -1.7) + offset(ARC, 1.7)[::-1]
    return [[round(side * x, 2), round(y, 2)] for x, y in ring][::side]


PLACE = dict(
    name="American Swedish Historical Museum",
    at=[-75.18101115, 39.90598688],
    angle=-9.5,
    group="attraction",
    view=[0, -4, 6, 19.25, 60, -14],
    detail=60,
    replace=[[-22.9, -7.4, 22.9, 6.95], [-4.75, 6.95, 8.15, 12.25],
             [-39.65, -16.25, -33.45, -10.4], [33.45, -16.25, 39.65, -10.4],
             outline(1), outline(-1)],
    lot=dict(
        ground=[-42, -20.6, 42, 19.5],
        driveway=dict(path=[[0, -11.2], [0, -20.5]], width=8.4, color="c6bba8"),
    ),
)

STUCCO = "f3ead9"
SHADE = "cfc6b6"
STONE = ashlar("cbb9a1")
CARVED = "bda98f"
COPPER = standing_seam("8fbbaa")
VERDE = metal("76ac9a")
DARK = "3d4a44"
MEMBRANE = "57504b"
CURB = "dccfb8"
FRAME = "bfae96"
PANE = glass("3e4a50")
LAMP = warm("4a5254")
IRON = metal("23272a")
WALK = "c6bba8"

X, S, N = 22.8, -6.8, 6.9          # stucco walls of the main block
EX, ES, EN, EAVE = 23.5, -7.5, 7.6, 9.6
BAYS = [8.8, 12.4, 16.0, 19.6]
# Rooms left on at night, by facade, floor and bay.
ON = {("s", 0, 2), ("s", 0, 7), ("s", 1, 1), ("s", 1, 5), ("s", 1, 6), ("p", 1, 1), ("p", 0, 0),
      ("n", 0, 1), ("n", 1, 4), ("n", 1, 5), ("w", 1, 0), ("w", 0, 2), ("e", 1, 2), ("e", 0, 0), ("a", 1, 1)}


def sided(m, side, a, b, c, d, paint):
    """A face on the east half, or its mirror on the west half."""
    p = [(side * x, y, z) for x, y, z in (a, b, c, d)]
    m.quad(*p[::side], paint)


def casement(m, w, s, z, on, h=2.25, width=1.4, apron=False):
    """Stone cross window with small leaded panes."""
    w.panel(s, z - .08, width + .26, h + .2, FRAME, .04)
    w.panel(s, z, width, h, LAMP if on else PANE, .08)
    if apron:
        w.panel(s, .7, width + .3, z - .75, STONE, .05)
    w.panel(s, z, .13, h, FRAME, .12)
    if m.detail:
        w.panel(s, z + h * .64, width, .13, FRAME, .12)
        w.box(s, z - .16, width + .42, .32, .13, STONE)
        for d in (-width / 4 - .03, width / 4 + .03):
            w.panel(s + d, z, .03, h, "9c9484", .1)
        for i in (1, 2, 3, 5):
            w.panel(s, z + h * i / 6.2, width, .03, "9c9484", .1)


def frieze(m, w, start=0, end=0):
    """Stone band and the row of dark recesses under the eaves."""
    n, mid = w.length - start - end, start + (w.length - start - end) / 2
    w.box(mid, 8.28, n + .1, .2, .42, STONE)
    if m.detail:
        w.panel(mid, 8.7, n, .62, CARVED, .03)
        k = round(n / .92)
        for i in range(k):
            w.panel(start + (i + .5) * n / k, 8.72, .4, .58, DARK, .07)
    else:
        w.panel(mid, 8.7, n, .62, "86796a", .03)


def eaves(m, ring, z=EAVE, h=.28):
    m.prism(ring, z - h, z, DARK, cap=False, bottom=True)


def main_block(m):
    ring = [(-X, S), (X, S), (X, N), (-X, N)]
    m.prism(ring, 0, 9.4, STUCCO, cap=False)
    m.prism([(-X - .07, S - .07), (X + .07, S - .07), (X + .07, N + .07), (-X - .07, N + .07)], 0, .72, STONE)
    south, east, north, west = m.walls(ring)
    for w in (south, east, north, west):
        frieze(m, w)
    for floor, z in enumerate((1.25, 5.5)):
        for i, b in enumerate([-b for b in BAYS[::-1]] + BAYS):
            casement(m, south, X + b, z, ("s", floor, i) in ON, apron=not floor)
            if not -4.8 < -b < 0 and not 0 < b < 8.7:
                casement(m, north, X - b, z, ("n", floor, i) in ON, apron=not floor)
        for key, w in (("e", east), ("w", west)):
            for i, s in enumerate((2.5, w.length / 2, w.length - 2.5)):
                if floor or i != 1:
                    casement(m, w, s, z, (key, floor, i) in ON, apron=not floor)
    if m.detail:
        for x in (-5.75, 5.75, -22.3, 22.3):
            m.beam((x, S - .1, .1), (x, S - .1, 9.3), .06, VERDE, 5)
        for x in (-22.3, -5.3, 22.3):
            m.beam((x, N + .1, .1), (x, N + .1, 9.3), .06, VERDE, 5)


def main_roof(m):
    low = [(-EX, ES), (EX, ES), (EX, EN), (-EX, EN)]
    top = [(-20.1, -4.0), (20.1, -4.0), (20.1, 4.0), (-20.1, 4.0)]
    eaves(m, low)
    m.sides(low, EAVE, top, 12.3, COPPER)
    m.sides(top, 12.3, top, 12.74, CURB)
    e, r, a, b = [(x * 1.004, y * 1.02) for x, y in top], 16.3, 12.74, 13.7
    m.quad((*e[0], a), (*e[1], a), (r, 0, b), (-r, 0, b), COPPER)
    m.quad((*e[2], a), (*e[3], a), (-r, 0, b), (r, 0, b), COPPER)
    m.tri((*e[1], a), (*e[2], a), (r, 0, b), COPPER)
    m.tri((*e[3], a), (*e[0], a), (-r, 0, b), COPPER)
    # A dark patch of newer roofing, east of the cupola on the street side.
    def slope(x, y):
        return (x, y, b - (b - a) * y / 4.08 + .035)
    m.quad(slope(17.2, 3.7), slope(2.6, 3.7), slope(2.6, .35), slope(15.6, .35), MEMBRANE)
    m.beam((-r, 0, b), (r, 0, b), .08, VERDE, 4)
    m.box(-13.6, -.1, 13.4, 1.05, 1.1, 1.0, VERDE)
    m.box(-13.6, -.1, 14.4, 1.35, 1.4, .25, VERDE)


def entrance(m):
    """Three-bay stone frontispiece with a low pediment."""
    y = -7.35
    ring = [(-5.1, y), (5.1, y), (5.1, S), (-5.1, S)]
    m.prism(ring, 0, 9.7, STUCCO, cap=False)
    w = m.wall((-5.1, y), (5.1, y))
    m.box(0, y, 0, 10.3, .2, .72, STONE)
    frieze(m, w)
    for x in (-4.55, -1.5, 1.5, 4.55):
        w.box(5.1 + x, .7, 1.05 if abs(x) > 4 else .82, .24, 7.6, STONE)
        if m.detail:
            w.box(5.1 + x, 7.82, 1.2 if abs(x) > 4 else .96, .34, .42, CARVED)
    for i, x in enumerate((-2.95, 0, 2.95)):
        casement(m, w, 5.1 + x, 5.5, ("p", 1, i) in ON)
        if x:
            casement(m, w, 5.1 + x, 1.25, ("p", 0, i) in ON, apron=True)
            # The carved panels are left plain.
            w.box(5.1 + x, 4.0, 1.5, .16, 1.15, CARVED)
    # Portal, with a blank lintel where the inscription is.
    for x in (-1.15, 1.15):
        w.box(5.1 + x, .56, .62, .7, 3.2, STONE)
    w.box(5.1, 3.76, 2.95, .74, .62, STONE)
    w.box(5.1, 4.38, 3.3, .95, .22, CARVED)
    w.box(5.1, 4.6, 2.0, .5, .62, STONE)
    w.panel(5.1, .56, 1.7, 3.2, "2f2622", .14)
    if m.detail:
        w.panel(5.1, .56, .05, 3.2, "141110", .16)
        for x in (-.42, .42):
            for i in range(4):
                w.panel(5.1 + x, .74 + i * .76, .56, .56, "4a3b31", .16)
    # Eave returns and the pediment roof, down to its valleys.
    m.box(0, -7.38, 9.68, 11.4, 1.14, .36, DARK, top=COPPER)
    f, z, p = -7.95, 10.02, 11.87
    m.quad((-4.5, f, z), (0, f, p), (0, -4.55, p), (-4.5, -6.9, z), COPPER)
    m.quad((0, f, p), (4.5, f, z), (4.5, -6.9, z), (0, -4.55, p), COPPER)
    m.tri((-4.3, y - .1, z), (4.3, y - .1, z), (0, y - .1, p - .05), STUCCO)
    for s in (-1, 1):
        m.beam((s * 4.6, f, z), (0, f, p), .13, VERDE, 4)
    ring = [(.42 * cos(2 * pi * i / 10), 10.78 + .46 * sin(2 * pi * i / 10)) for i in range(10)]
    for (a, b), (c, d) in zip(ring, ring[1:] + ring[:1]):
        m.tri((0, y - .17, 10.78), (a, y - .17, b), (c, y - .17, d), CARVED)
    # Landing, steps, and the pair of iron torch lamps.
    m.box(0, -8.6, 0, 6.6, 2.5, .57, STONE, bottom=False)
    for i in range(2):
        m.box(0, -9.85 - .2 * (i + 1), 0, 6.6, .4 * (i + 1), .38 - .19 * i, STONE, bottom=False)
    for s in (-1, 1):
        x, q = s * 3.75, -9.35
        m.box(x, q, 0, 1.0, 1.3, .8, STONE)
        m.column(x, q, .8, .34, .3, IRON, 8)
        m.column(x, q, 1.1, .13, 1.5, IRON, 6, .27)
        m.column(x, q, 2.6, .36, .16, IRON, 8)
        m.dome(x, q, 2.76, .25, .42, warm("efe3c4"), 8, 3)
        m.light(x, q, 3.0, 4.5, "ffcf92", True)
        if m.detail:
            for a in range(4):
                dx, dy = .26 * cos(pi * a / 2 + pi / 4), .26 * sin(pi * a / 2 + pi / 4)
                m.beam((x + dx, q + dy, 1.0), (x + dx * 1.1, q + dy * 1.1, 2.65), .035, IRON, 4)
            m.beam((s * 1.7, -8.3, 1.45), (s * 1.7, -10.7, .95), .03, IRON, 4)
            for u, v in ((-8.3, .57), (-10.7, 0)):
                m.beam((s * 1.7, u, v), (s * 1.7, u, v + .92), .03, IRON, 4)
    flags(m, y)


def flags(m, y):
    """American and Swedish flags in simplified colors, on angled staffs."""
    for s in (-1, 1):
        a, b = (s * 1.55, y - .3, 2.3), (s * 2.55, y - 1.25, 3.55)
        m.beam(a, b, .03, "d9d2c0", 4)
        top, foot = b, tuple(q + .62 * (p - q) for p, q in zip(a, b))

        def cloth(u0, u1, v0, v1, paint, lift=0):
            def p(u, v):
                return (top[0] + (foot[0] - top[0]) * v + lift, top[1] + (foot[1] - top[1]) * v,
                        top[2] + (foot[2] - top[2]) * v - 1.15 * u)
            q = [p(u0, v0), p(u1, v0), p(u1, v1), p(u0, v1)]
            m.quad(*q, paint)
            m.quad(*q[::-1], paint)
        if s < 0:
            for i in range(5):
                cloth(0, 1, i / 5, (i + 1) / 5, ("b23a42", "eee8dc")[i % 2])
            for d in (-.02, .02):
                cloth(0, .42, 0, .55, "33456f", d)
        else:
            cloth(0, 1, 0, 1, "2f6ca3")
            for d in (-.02, .02):
                cloth(.3, .46, 0, 1, "f0c63c", d)
                cloth(0, 1, .4, .6, "f0c63c", d)


def street_wing(m):
    """North projection between the chimneys, with its lower east side."""
    a = [(-4.7, N), (4.7, N), (4.7, 12.2), (-4.7, 12.2)]
    b = [(4.7, N), (8.1, N), (8.1, 11.8), (4.7, 11.8)]
    for ring in (b, a):
        m.prism(ring, 0, 9.5, STUCCO, cap=False)
        _, east, north, west = m.walls(ring)
        for w in (north, east) if ring is b else (north, west, east):
            frieze(m, w)
            w.box(w.length / 2, 0, w.length + .1, .16, .72, STONE)
    w = m.wall((4.7, 12.2), (-4.7, 12.2))
    for x in (-4.3, -1.45, 1.45, 4.3):
        w.box(4.7 + x, .7, .8, .26, 7.6, STONE)
        if m.detail:
            w.box(4.7 + x, 7.82, .94, .36, .42, CARVED)
    for i, x in enumerate((-2.88, 0, 2.88)):
        casement(m, w, 4.7 + x, 1.25, ("a", 0, i) in ON, apron=True)
        casement(m, w, 4.7 + x, 5.5, ("a", 1, i) in ON)
        w.box(4.7 + x, 4.8, 1.5, .3, .5, CARVED)
        if m.detail:
            w.panel(4.7 + x, 3.7, .5, .9, CARVED, .06)
    # Side door on the ramp, in the angle with the main block.
    w = m.wall((8.1, N), (8.1, 11.8))
    w.panel(1.0, .4, 1.5, 2.6, FRAME, .04)
    w.panel(1.0, .4, 1.2, 2.45, LAMP, .08)
    # Roof of the taller block, then the low hip beside it.
    z, r = 9.65, 11.85
    eaves(m, [(-5.35, 7.4), (5.35, 7.4), (5.35, 12.9), (-5.35, 12.9)], z)
    m.quad((-5.35, 12.9, z), (-5.35, 7.55, z), (0, 4.7, r), (0, 7.95, r), COPPER)
    m.quad((5.35, 7.55, z), (5.35, 12.9, z), (0, 7.95, r), (0, 4.7, r), COPPER)
    m.tri((5.35, 12.9, z), (-5.35, 12.9, z), (0, 7.95, r), COPPER)
    eaves(m, [(4.2, 7.4), (8.75, 7.4), (8.75, 12.5), (4.2, 12.5)], z)
    m.quad((8.75, 7.5, z), (8.75, 12.5, z), (5.7, 10.4, 10.6), (5.7, 6.2, 10.6), COPPER)
    m.quad((3.8, 12.5, z), (3.8, 6.2, 10.0), (5.7, 6.2, 10.6), (5.7, 10.4, 10.6), COPPER)
    m.tri((8.75, 12.5, z), (3.8, 12.5, z), (5.7, 10.4, 10.6), COPPER)
    for x in (-4.93, 4.93):
        m.box(x, 6.83, 9.6, 1.6, 1.55, 4.75, STONE)
        m.box(x, 6.83, 14.3, 1.85, 1.8, .32, CARVED)
        m.box(x, 6.83, 14.62, .9, .9, .26, DARK)
    # Small stone vestibule and the fenced plant beside it.
    m.box(-6.25, 9.95, 0, 2.95, 4.1, 2.85, STONE)
    m.box(-6.25, 10.1, 2.85, 3.2, 4.4, .25, CARVED)
    m.box(-10.8, 9.55, 0, 2.1, 2.1, 2.35, metal("8d938f"))


def cupola(m):
    n = 8
    m.box(0, 0, 13.0, 3.7, 3.7, 1.3, STUCCO)
    m.box(0, 0, 14.28, 3.95, 3.95, .14, VERDE)
    lower, upper = rectangle(0, 0, 3.8, 3.8), rectangle(0, 0, 2.3, 2.3)
    m.prism(lower, 14.42, 15.0, VERDE, roof=upper)
    p = pi / 8
    m.column(0, 0, 15.0, 1.22, .12, VERDE, n, 1.34, phase=p)
    m.column(0, 0, 15.12, 1.24, .88, VERDE, n, phase=p)
    m.column(0, 0, 16.0, 1.34, .1, VERDE, n, phase=p)
    if m.detail:
        for a, b in zip(circle(0, 0, 1.24, 8, p), circle(0, 0, 1.24, 8, p)[1:] + circle(0, 0, 1.24, 8, p)[:1]):
            m.wall(a, b).panel(hypot(b[0] - a[0], b[1] - a[1]) / 2, 15.27, .6, .56, "5b8f80", .03)
    m.column(0, 0, 16.1, .3, 1.6, DARK, 6)
    for x, y in circle(0, 0, .88, 8, p):
        m.column(x, y, 16.1, .1, 1.6, VERDE, 5 if m.detail else 3, cap=False)
    m.column(0, 0, 17.65, 1.0, .1, VERDE, 16 if m.detail else 8)
    m.column(0, 0, 17.75, 1.3, .22, VERDE, 16 if m.detail else 8)
    k = 12 if m.detail else 6
    m.lathe(0, 0, [(1.3, 17.97), (.62, 18.25), (.26, 18.75), (.2, 18.86), (.36, 19.05), (.36, 19.2), (.13, 19.42),
                   (.1, 20.2), (.02, 23.3)], VERDE, k)
    m.column(0, 0, 23.25, .07, .15, VERDE, 5)
    for x in (-1.68, 1.68):
        for y in (-1.68, 1.68):
            m.beam((x, y, 14.4), (x, y, 16.6), .06, VERDE, 4, .02)
            if m.detail:
                m.column(x, y, 15.4, .11, .2, VERDE, 5)


def arcade_wall(m, a, b, half, sill, spring, top, thick=.36, paint=STUCCO, square=False):
    """One bay of wall with a round or square-headed opening, seen from both sides."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    length = hypot(dx, dy)
    ux, uy = dx / length, dy / length
    mid, n = length / 2, 8 if m.detail else 3

    def at(s, z, d):
        return (a[0] + ux * s - uy * d, a[1] + uy * s + ux * d, z)
    curve = [(mid - half * cos(pi * i / n), spring + half * sin(pi * i / n)) for i in range(n + 1)]
    if square:
        curve = [(mid - half, spring + .7), (mid + half, spring + .7)]
    for d, flip in ((0, 1), (thick, -1)):
        def face(p, q, r, s):
            m.quad(*[at(*v, d) for v in (p, q, r, s)][::flip], paint)
        face((0, 0), (mid - half, 0), (mid - half, top), (0, top))
        face((mid + half, 0), (length, 0), (length, top), (mid + half, top))
        if sill > .1:
            face((mid - half, 0), (mid + half, 0), (mid + half, sill), (mid - half, sill))
        for p, q in zip(curve, curve[1:]):
            face(p, q, (q[0], top), (p[0], top))
    e = max(sill, .06)
    path = [(mid - half, e)] + curve + [(mid + half, e)]
    for p, q in zip(path, path[1:]):
        m.quad(at(*q, 0), at(*p, 0), at(*p, thick), at(*q, thick), SHADE)
    if sill > .1:
        m.quad(at(mid - half, sill, 0), at(mid + half, sill, 0), at(mid + half, sill, thick),
               at(mid - half, sill, thick), STONE)


def spans(path, count):
    """Even points along a path."""
    parts = [hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(path, path[1:])]
    out = []
    for i in range(count + 1):
        left = sum(parts) * i / count
        for (a, b), size in zip(zip(path, path[1:]), parts):
            if left <= size + 1e-6:
                out.append((a[0] + (b[0] - a[0]) * left / size, a[1] + (b[1] - a[1]) * left / size))
                break
            left -= size
    return out


def wing(m, side):
    """Curved arcade and its end pavilion."""
    def flip(a, b):
        return (a, b) if side > 0 else ((-b[0], b[1]), (-a[0], a[1]))
    mid = spans(ARC, 7)
    out, inn = offset(mid, 1.65), offset(mid, -1.65)
    for i in range(7):
        arcade_wall(m, *flip(out[i + 1], out[i]), .92, .75, 2.35, 4.5)
        arcade_wall(m, *flip(inn[i], inn[i + 1]), .68 if i > 4 else .75, 0, 2.5, 4.5)
    path = ARC if m.detail else mid
    o, c, n = offset(path, 2.05), path, offset(path, -2.05)
    for i in range(len(path) - 1):
        def z(p, h):
            return (*p, h)
        sided(m, side, z(o[i + 1], 4.62), z(o[i], 4.62), z(c[i], 5.2), z(c[i + 1], 5.2), COPPER)
        grey = .3 < i / (len(path) - 1) < .8
        sided(m, side, z(n[i], 4.62), z(n[i + 1], 4.62), z(c[i + 1], 5.2), z(c[i], 5.2), MEMBRANE if grey and side < 0
              else COPPER)
        sided(m, side, z(o[i + 1], 4.45), z(o[i], 4.45), z(o[i], 4.62), z(o[i + 1], 4.62), DARK)
        sided(m, side, z(n[i], 4.45), z(n[i + 1], 4.45), z(n[i + 1], 4.62), z(n[i], 4.62), DARK)
        sided(m, side, z(n[i + 1], 4.45), z(n[i], 4.45), z(o[i], 4.45), z(o[i + 1], 4.45), SHADE)
        q, r = offset(path, 1.5), offset(path, -1.5)
        sided(m, side, z(r[i], .09), z(r[i + 1], .09), z(q[i + 1], .09), z(q[i], .09), WALK)
    # Stone pier where the arcade meets the museum.
    m.box(side * 24.05, -.05, 0, 2.6, 4.0, 5.25, STONE)
    m.box(side * 24.1, -.05, 5.25, 2.8, 4.25, .28, CARVED)
    pavilion(m, side)


def pavilion(m, side):
    x, x0, x1, y0, y1 = side * 36.55, 33.5, 39.6, -16.2, -10.5
    ring = [(x - 3.05, y0), (x + 3.05, y0), (x + 3.05, y1), (x - 3.05, y1)]
    for i, w in enumerate(m.walls(ring)):
        arcade_wall(m, w.a, w.b, 1.05, 0, 2.35, 4.5, square=i == 0)
        for s in (.3, w.length - .3) if m.detail else ():
            w.box(s, 0, .6, .22, 4.4, STONE)
        w.box(w.length / 2, 4.02, w.length + .1, .16, .3, STONE)
    m.quad(*[(*p, .09) for p in ring], WALK)
    m.quad(*[(*p, 4.4) for p in ring[::-1]], SHADE)
    roof = [(x - 3.55, -16.75), (x + 3.55, -16.75), (x + 3.55, -9.95), (x - 3.55, -9.95)]
    eaves(m, roof, 4.64, .2)
    (a, b), (c, _), (_, d), _ = roof
    r = 5.24
    m.quad((a, d, 4.64), (a, b, 4.64), (x, b, r), (x, d, r), COPPER)
    m.quad((c, b, 4.64), (c, d, 4.64), (x, d, r), (x, b, r), COPPER)
    m.tri((a, b + .04, 4.64), (c, b + .04, 4.64), (x, b + .04, r), STUCCO)
    m.tri((c, d - .04, 4.64), (a, d - .04, 4.64), (x, d - .04, r), STUCCO)
    x, y = side * 36.2, -13.7
    m.box(x, y, 4.7, 3.2, 3.2, .86, STUCCO)
    m.prism(rectangle(x, y, 3.45, 3.45), 5.56, 5.64, VERDE, bottom=True)
    m.prism(rectangle(x, y, 3.45, 3.45), 5.64, 6.15, COPPER, roof=rectangle(x, y, 1.0, 1.0))
    m.box(x, y, 6.12, .95, .95, .25, VERDE)
    for u in (-.33, .33):
        for v in (-.33, .33):
            m.box(x + u, y + v, 6.37, .13, .13, .95, VERDE, bottom=False)
    m.box(x, y, 6.37, .3, .3, .95, DARK)
    m.column(x, y, 7.3, .62, .12, VERDE, 8)
    m.lathe(x, y, [(.62, 7.42), (.2, 7.85), (.08, 7.92), (.15, 8.1), (.05, 8.26), (.015, 9.0)], VERDE, 8 if m.detail else 5)


def terrace(m):
    """Parapet over the park, front walk, west patio and street path."""
    for side in (-1, 1):
        for a, b in ((5.0, 32.2), (39.9, 41.8)):
            x, w = side * (a + b) / 2, b - a
            m.box(x, -20.15, 0, w, .5, .34, STONE, bottom=False)
            m.box(x, -20.15, .34, w + .06, .62, .13, CARVED)
        for a in (5.3, 11.6, 18.4, 25.3, 31.8):
            m.box(side * a, -20.15, 0, 1.2, .72, .66, STONE, bottom=False)
    def flat(a, b, c, d, z, paint):
        m.quad((a, b, z), (c, b, z), (c, d, z), (a, d, z), paint)
    flat(-4.2, -20.5, 4.2, -10.6, .08, WALK)
    flat(-30.5, -19.3, -4.2, -9.4, .06, "bfae97")
    flat(4.2, -9.4, 30.5, -8.2, .06, WALK)
    for side in (-1, 1):
        flat(side * 36.2 - 3.4, -20.5, side * 36.2 + 3.4, -16.4, .07, WALK)
    if m.detail:
        for x in (-25.2, -19.9, -14.6, -9.3):
            flat(x - .3, -19.3, x + .3, -9.4, .09, "a68f78")
    m.quad((8.4, 7.3, .06), (10.2, 7.3, .06), (10.2, 13.6, .06), (8.4, 13.6, .06), WALK)
    m.quad((8.4, 13.6, .06), (10.2, 13.6, .06), (11.6, 19.4, .06), (9.6, 19.4, .06), WALK)
    if m.detail:
        for z in (.5, .95):
            m.beam((10.2, 7.4, z), (10.2, 13.4, z), .03, "e9e7df", 4)
        for i in range(9):
            m.beam((10.2, 7.4 + i * .75, .05), (10.2, 7.4 + i * .75, .95), .025, "e9e7df", 4)


def trees(m):
    for x, y, h in ((-23.5, 14.0, 20), (-31.5, 14.8, 19), (27.0, 13.2, 19), (33.0, 13.2, 18)):
        m.tree(x, y, 0, h)


def build(m):
    main_block(m)
    main_roof(m)
    entrance(m)
    street_wing(m)
    cupola(m)
    for side in (-1, 1):
        wing(m, side)
    terrace(m)
    trees(m)
