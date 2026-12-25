"""All Saints' Church, Malabar Hill. Metres, +X east toward the chancel."""

from math import cos, sin, pi, radians, sqrt

from art import ashlar, clay, glass, leaf, metal, pavers, warm

PLACE = dict(
    name="All Saints' Church",
    at=[72.8031292, 18.9558432],
    angle=0,
    group="attraction",
    view=[0, 0, 4.2, 20.45, 61, 38],
    detail=52,
    replace=[[-12.6, -6.3, 12.6, 7.9]],
    lot=dict(ground=[-19, -12.5, 17.5, 13]),
)

STONE = ashlar("6e716a")  # grey-green Coorla rubble
CREAM = "e0d3b8"  # Porbandar limestone dressings
SHADE = "c4b596"
TILE = clay("9b5a47")
APSE_TILE = clay("aa675b")
TRIM = "935a49"
WOOD = "4b3027"
DARK = glass("2c302f")
AMBER = "bd9244"

WEST, EAST, HALF, EAVE, RIDGE = -9.5, 7.5, 4.5, 6.6, 11.6
BAYS = (-7.35, -4.25, -1.15, 1.95)
CHANCEL, RADIUS = 8.6, 3.5


def gothic(width, z, height, n=5):
    """Counterclockwise outline of an equilateral pointed arch, (offset, z)."""
    h = width / 2
    spring = z + height - width * sqrt(3) / 2
    right = [(-h + width * cos(pi / 3 * i / n), spring + width * sin(pi / 3 * i / n))
             for i in range(n + 1)]
    return [(-h, z), (h, z)] + right + [(-s, t) for s, t in right[-2::-1]]


def relief(wall, s, outline, tint, out, base=None):
    """A flat shape on a wall, with a raised edge if base is set."""
    m = wall.model
    pts = [wall.pt(s + a, z, out) for a, z in outline]
    for i in range(1, len(pts) - 1):
        m.tri(pts[0], pts[i], pts[i + 1], tint)
    if base is not None:
        low = [wall.pt(s + a, z, base) for a, z in outline]
        for i in range(len(pts)):
            j = (i + 1) % len(pts)
            m.quad(low[i], low[j], pts[j], pts[i], tint)


def disc(r, z, n=12):
    return [(r * cos(2 * pi * i / n), z + r * sin(2 * pi * i / n)) for i in range(n)]


def half_disc(r, z, n=8):
    return [(r * cos(pi * i / n), z + r * sin(pi * i / n)) for i in range(n + 1)]


def lancets(m, wall, s, sill, lit=(), out=0.0, blind=False):
    """Paired lancets under one pointed limestone arch."""
    n = 5 if m.detail else 3
    relief(wall, s, gothic(2.02, sill - 0.12, 3.35, n), CREAM, out + 0.13, out)
    if blind:
        relief(wall, s, gothic(1.3, sill + 0.08, 2.72, n), SHADE, out + 0.16)
        return
    for i, a in enumerate((-0.4, 0.4)):
        if m.detail:
            wall.panel(s + a, sill + 0.05, 0.57, 2.1, WOOD, out + 0.155)
        wall.panel(s + a, sill + 0.12, 0.43, 1.96,
                   warm(AMBER) if i in lit else glass("5a5038"), out + 0.18)
        if m.detail:
            for k in range(1, 4):
                wall.panel(s + a, sill + 0.12 + k * 0.49, 0.43, 0.035, WOOD, out + 0.2)
            relief(wall, s + a, half_disc(0.25, sill + 2.24, 6), SHADE, out + 0.16)
    relief(wall, s, disc(0.21, sill + 2.72, 8), DARK, out + 0.165)
    if m.detail:
        for a in (-0.91, 0.91):
            wall.box(s + a, sill - 0.05, 0.15, 0.17, 1.98, CREAM, out + 0.17)
            wall.box(s + a, sill + 1.93, 0.3, 0.28, 0.16, CREAM, out + 0.18)


def lancet(m, wall, s, z, height, width=0.92, lit=False):
    relief(wall, s, gothic(width, z, height, 4 if m.detail else 3), CREAM, 0.11, 0)
    relief(wall, s, gothic(width * 0.52, z + 0.2, height - 0.42, 3),
           warm(AMBER) if lit else DARK, 0.14)


def scallops(m, a, b, z, size=0.3):
    """The cut timber fringe below the eaves."""
    wall = m.wall(a, b)
    n = int(wall.length / size)
    step = wall.length / n
    for i in range(n):
        s = i * step
        m.tri(wall.pt(s, z, 0.015), wall.pt(s + step / 2, z - 0.16, 0.015),
              wall.pt(s + step, z, 0.015), TRIM)


def coping(m, points, width=0.36, depth=0.24):
    """Continuous limestone cap along a gable at constant X or Y."""
    (x0, y0, _), (x1, y1, _) = points[0], points[-1]
    w = width / 2
    across = (w, 0) if abs(x1 - x0) < 0.01 else (0, w)

    def at(p, side, dz):
        return (p[0] + across[0] * side, p[1] + across[1] * side, p[2] + dz)

    flip = -1 if abs(x1 - x0) < 0.01 else 1
    if (y1 - y0) + (x1 - x0) < 0:
        flip = -flip
    for a, b in zip(points, points[1:]):
        m.quad(at(a, -flip, depth), at(b, -flip, depth), at(b, flip, depth), at(a, flip, depth), CREAM)
        m.quad(at(a, -flip, 0), at(b, -flip, 0), at(b, -flip, depth), at(a, -flip, depth), CREAM)
        m.quad(at(b, flip, 0), at(a, flip, 0), at(a, flip, depth), at(b, flip, depth), CREAM)


def finial(m, x, y, z, height, tint=CREAM):
    n = 8 if m.detail else 5
    m.lathe(x, y, [(0.17, z), (0.1, z + height * 0.35), (0.2, z + height * 0.5),
                   (0.1, z + height * 0.65), (0, z + height)], tint, n)


def quoins(m, wall, z, top):
    """Alternating dressed blocks at both ends of a wall."""
    i = 0
    while z + 0.4 <= top:
        w = 0.62 if i % 2 else 0.38
        for s in (w / 2, wall.length - w / 2):
            wall.panel(s, z, w, 0.41, CREAM, 0.03)
        z += 0.41
        i += 1


def nave(m):
    x, length = (WEST + EAST) / 2, EAST - WEST
    m.box(x, 0, 0, length + 0.3, 2 * HALF + 0.3, 0.62, SHADE, bottom=False)
    m.box(x, 0, 0.62, length, 2 * HALF, EAVE - 0.62, STONE, top=False, bottom=False)
    m.tri((WEST, HALF, EAVE), (WEST, -HALF, EAVE), (WEST, 0, RIDGE), STONE)
    m.tri((EAST, -HALF, EAVE), (EAST, HALF, EAVE), (EAST, 0, RIDGE), STONE)

    slope = (RIDGE - EAVE) / HALF
    edge = HALF + 0.4
    low = EAVE - 0.4 * slope
    for side in (-1, 1):
        a, b = (WEST + 0.12, EAST - 0.12) if side < 0 else (EAST - 0.12, WEST + 0.12)
        m.quad((a, side * edge, low + 0.08), (b, side * edge, low + 0.08),
               (b, 0, RIDGE + 0.08), (a, 0, RIDGE + 0.08), TILE)
        m.quad((a, side * edge, low - 0.1), (b, side * edge, low - 0.1),
               (b, side * edge, low + 0.08), (a, side * edge, low + 0.08), TRIM)
        m.quad((b, side * edge, low - 0.1), (a, side * edge, low - 0.1),
               (a, side * HALF, low + 0.25), (b, side * HALF, low + 0.25), WOOD)
        if m.detail:
            scallops(m, (a, side * edge), (b, side * edge), low - 0.1)
    m.box(x, 0, RIDGE + 0.05, length - 0.5, 0.26, 0.14, TRIM, bottom=False)
    for gx in (WEST, EAST):
        coping(m, [(gx, -edge, low - 0.1), (gx, 0, RIDGE - 0.08), (gx, edge, low - 0.1)], 0.36, 0.46)
        finial(m, gx, 0, RIDGE + 0.35, 1.05)
        for y in (-edge + 0.18, edge - 0.18):
            m.box(gx, y, low - 0.32, 0.42, 0.5, 0.5, CREAM)

    # The two long fronts share their paired openings, but not their lit rooms.
    for side in (-1, 1):
        wall = m.wall((WEST, -HALF), (EAST, -HALF)) if side < 0 else m.wall((EAST, HALF), (WEST, HALF))
        occupied = {0: (0, 1), 2: (1,)} if side < 0 else {1: (0,), 3: (0, 1)}
        for i, bx in enumerate(BAYS):
            s = bx - WEST if side < 0 else EAST - bx
            lancets(m, wall, s, 1.45, occupied.get(i, ()))
            relief(wall, s, half_disc(0.72, 5.02, 8 if m.detail else 5), CREAM, 0.1, 0)
            relief(wall, s, half_disc(0.5, 5.08, 6 if m.detail else 4), DARK, 0.13)
            if m.detail:
                for a in (-0.4, 0.4):
                    wall.panel(s + a, 0.78, 0.45, 0.42, WOOD, 0.04)
                    for k in range(3):
                        wall.panel(s + a, 0.85 + k * 0.12, 0.41, 0.045, "7c4e3d", 0.06)
                for k in range(1, 4):
                    q = k * pi / 4
                    m.beam(wall.pt(s, 5.08, 0.15), wall.pt(s + 0.48 * cos(q), 5.08 + 0.48 * sin(q), 0.15),
                           0.03, SHADE, 3)
        wall.box(length / 2, 1.22, length, 0.14, 0.12, CREAM, 0.04)
        canopy(m, wall, side)
        if m.detail:
            quoins(m, wall, 1.4, 4.0)


def canopy(m, wall, side):
    """Tiled weather hood across the lancet heads, below the lunettes."""
    a, b = (WEST + 0.5, 3.45) if side < 0 else (3.45, WEST + 0.5)
    y0, y1 = side * HALF, side * (HALF + 1.2)
    m.quad((a, y1, 4.12), (b, y1, 4.12), (b, y0, 4.92), (a, y0, 4.92), TILE)
    m.quad((a, y1, 3.98), (b, y1, 3.98), (b, y1, 4.12), (a, y1, 4.12), TRIM)
    m.quad((b, y1, 3.98), (a, y1, 3.98), (a, y0, 4.78), (b, y0, 4.78), WOOD)
    for x in (a, b):
        pts = [(x, y0, 4.78), (x, y1, 3.98), (x, y1, 4.12), (x, y0, 4.92)]
        m.quad(*(pts if x < 0 else pts[::-1]) if side > 0 else (pts[::-1] if x > 0 else pts), TRIM)
    if m.detail:
        scallops(m, (a, y1), (b, y1), 3.98)
        for x in (-8.85, -5.8, -2.7, 0.4, 3.3):
            m.box(x, side * (HALF + 0.12), 3.1, 0.26, 0.26, 0.24, CREAM)
            m.beam((x, side * (HALF + 0.12), 3.34), (x, side * (HALF + 1.08), 4.02), 0.06, WOOD, 4)


def west_front(m):
    wall = m.wall((WEST, HALF), (WEST, -HALF))
    for s in (1.25, 7.75):
        lancet(m, wall, s, 1.35, 3.1, lit=s > 5)
    wall.box(HALF, 1.22, 2 * HALF, 0.14, 0.12, CREAM, 0.04)
    wall.box(HALF, 5.95, 2 * HALF, 0.12, 0.2, CREAM, 0.03)
    n = 20 if m.detail else 10
    relief(wall, HALF, disc(1.3, 7.75, n), CREAM, 0.14, 0)
    relief(wall, HALF, disc(0.98, 7.75, n), DARK, 0.17)
    # Wheel window. Eight plain glass circles keep it recognisable.
    if m.detail:
        relief(wall, HALF, disc(0.3, 7.75, 10), CREAM, 0.19)
        relief(wall, HALF, disc(0.18, 7.75, 8), warm(AMBER), 0.21)
        for i in range(8):
            q = 2 * pi * i / 8
            m.beam(wall.pt(HALF + 0.25 * cos(q), 7.75 + 0.25 * sin(q), 0.19),
                   wall.pt(HALF + 1.0 * cos(q), 7.75 + 1.0 * sin(q), 0.19), 0.055, CREAM, 4)
        quoins(m, wall, 1.4, 5.8)
        wall.box(HALF, 9.65, 2.6, 0.1, 0.16, CREAM, 0.02)
    porch(m)


def porch(m):
    x0, x1, y, floor, eave, ridge = -12.3, WEST, 1.75, 0.64, 3.55, 5.75
    mid = (x0 + x1) / 2
    m.box(mid, 0, 0, x1 - x0 + 0.16, 2 * y + 0.2, floor, SHADE, bottom=False)
    m.box(mid, 0, floor, x1 - x0, 2 * y, eave - floor, STONE, top=False, bottom=False)
    m.tri((x0, y, eave), (x0, -y, eave), (x0, 0, ridge), STONE)
    slope, edge = (ridge - eave) / y, y + 0.32
    low = eave - 0.32 * slope
    for side in (-1, 1):
        a, b = (x0 + 0.1, x1) if side < 0 else (x1, x0 + 0.1)
        m.quad((a, side * edge, low + 0.06), (b, side * edge, low + 0.06),
               (b, 0, ridge + 0.06), (a, 0, ridge + 0.06), TILE)
        m.quad((a, side * edge, low - 0.08), (b, side * edge, low - 0.08),
               (b, side * edge, low + 0.06), (a, side * edge, low + 0.06), TRIM)
    coping(m, [(x0, -edge, low - 0.1), (x0, 0, ridge - 0.08), (x0, edge, low - 0.1)], 0.3, 0.36)
    finial(m, x0, 0, ridge + 0.25, 0.8, metal("33383a"))

    front = m.wall((x0, y), (x0, -y))
    n = 6 if m.detail else 3
    relief(front, y, gothic(2.3, floor, 3.15, n), CREAM, 0.14, 0)
    relief(front, y, gothic(1.45, floor, 2.4, n), DARK, 0.17)
    relief(front, y, disc(0.42, 4.45, 12 if m.detail else 7), CREAM, 0.1, 0)
    relief(front, y, disc(0.26, 4.45, 8), DARK, 0.13)
    if m.detail:
        # A lit inner door, with the lantern over the opening.
        front.panel(y, floor + 0.1, 0.62, 1.5, warm("c78d4b"), 0.19)
        for a in (-0.88, 0.88):
            m.column(*front.xy(y + a, 0.22), floor, 0.1, 1.55, CREAM, 8)
            front.box(y + a, floor + 1.55, 0.36, 0.34, 0.17, CREAM, 0.18)
        quoins(m, front, floor + 0.05, eave)
        m.box(x0 - 0.42, 0, 3.02, 0.24, 0.24, 0.4, metal("292d2e"))
        m.beam((x0 - 0.1, 0, 3.52), (x0 - 0.42, 0, 3.5), 0.03, metal("292d2e"), 4)
    m.light(x0 - 0.42, 0, 2.95, 3.0, "ffc27c", True)
    for side in (-1, 1):
        flank = m.wall((x0, -y), (x1, -y)) if side < 0 else m.wall((x1, y), (x0, y))
        flank.panel(1.4, 1.35, 2.0, 1.75, CREAM, 0.05)
        for i in range(4):
            relief(flank, 0.68 + i * 0.48, gothic(0.33, 1.45, 1.5, 3 if m.detail else 1), DARK, 0.08)
    for i in range(4):
        m.box(x0 - 0.23 - i * 0.32, 0, 0, 0.33, 2.3, floor - 0.02 - i * 0.155, "9b958a", bottom=False)
    for side in (-1, 1):
        m.quad(*[p for p in ((x0 - 1.35, side * 1.28, 0.42), (x0, side * 1.28, 0.95),
                             (x0, side * 1.28, 0), (x0 - 1.35, side * 1.28, 0))][::1 if side > 0 else -1], CREAM)
        m.beam((x0 - 1.35, side * 1.3, 0.3), (x0, side * 1.3, 0.8), 0.17, CREAM, 4)
        m.box(x0 - 1.45, side * 1.3, 0, 0.42, 0.42, 0.62, CREAM, bottom=False)
        if m.detail:
            m.rail([(x0 - 1.4, side * 1.15, 0.6), (x0 - 1.4, side * 1.15, 1.2),
                    (x0 - 0.05, side * 1.15, 1.65)], 0.03, metal("292d2e"), 4)


def side_room(m, side, x0, x1, reach, eave, ridge):
    """A low cross gable beside the chancel. Its ridge runs into the nave."""
    y0, y1 = side * (HALF - 0.05), side * reach
    mid = (x0 + x1) / 2
    lo, hi = sorted((y0, y1))
    m.box(mid, (lo + hi) / 2, 0, x1 - x0, hi - lo, eave, STONE, top=False, bottom=False)
    ends = [(x0, y1, eave), (x1, y1, eave), (mid, y1, ridge)]
    m.tri(*(ends if side < 0 else ends[::-1]), STONE)
    for x in (x0, x1):
        out = 0.28 if x == x1 else -0.28
        low = eave - 0.28 * (ridge - eave) / (mid - x0)
        pts = [(x + out, lo, low + 0.06), (x + out, hi, low + 0.06), (mid, hi, ridge + 0.06), (mid, lo, ridge + 0.06)]
        m.quad(*(pts if x == x1 else pts[::-1]), TILE)
        rim = [(x + out, lo, low - 0.08), (x + out, hi, low - 0.08), (x + out, hi, low + 0.06), (x + out, lo, low + 0.06)]
        m.quad(*(rim if x == x1 else rim[::-1]), TRIM)
    coping(m, [(x0 - 0.28, y1, low - 0.1), (mid, y1, ridge - 0.08), (x1 + 0.28, y1, low - 0.1)], 0.3, 0.36)
    front = m.wall((x0, y1), (x1, y1)) if side < 0 else m.wall((x1, y1), (x0, y1))
    front.box((x1 - x0) / 2, 0, x1 - x0 + 0.1, 0.1, 0.62, SHADE, 0.03)
    if m.detail:
        quoins(m, front, 0.7, eave)
    return front


def chancel(m):
    def p(a, r):
        return CHANCEL + r * cos(radians(a)), r * sin(radians(a))

    steps = 20 if m.detail else 12
    turns = [-109 + 218 * i / steps for i in range(steps + 1)]
    top, low, apex = 4.95, 4.55, 9.75
    for a, b in zip(turns, turns[1:]):
        for r, z0, z1, tint in ((RADIUS + 0.12, 0, 0.62, SHADE), (RADIUS, 0.62, top, STONE),
                                (RADIUS + 0.07, 1.2, 1.36, CREAM), (RADIUS + 0.05, 4.05, 4.2, CREAM)):
            if r == RADIUS + 0.05 and not m.detail:
                continue
            (x, y), (u, v) = p(a, r), p(b, r)
            m.quad((x, y, z0), (u, v, z0), (u, v, z1), (x, y, z1), tint)
            if r > RADIUS:
                (s, t), (q, w) = p(a, RADIUS), p(b, RADIUS)
                m.quad((x, y, z1), (u, v, z1), (q, w, z1), (s, t, z1), tint)
        (x, y), (u, v) = p(a, 4.35), p(b, 4.35)
        (s, t), (q, w) = p(a, RADIUS), p(b, RADIUS)
        m.tri((x, y, low + 0.1), (u, v, low + 0.1), (CHANCEL, 0, apex), APSE_TILE)
        m.quad((x, y, low - 0.1), (u, v, low - 0.1), (u, v, low + 0.1), (x, y, low + 0.1), TRIM)
        m.quad((u, v, low - 0.1), (x, y, low - 0.1), (s, t, top - 0.05), (q, w, top - 0.05), WOOD)
        if m.detail:
            scallops(m, (x, y), (u, v), low - 0.1, 0.26)
    # Straight roof between the cone and the nave gable.
    x, y = p(109, 4.35)
    peak, back = (CHANCEL, 0, apex), (EAST - 0.05, 0, apex)
    m.tri(peak, (x, y, low + 0.1), back, APSE_TILE)
    m.tri(peak, back, (x, -y, low + 0.1), APSE_TILE)
    for angle, lit, blind in ((-52, (0,), False), (0, (), True), (52, (), False)):
        wall = m.wall(p(angle - 17, RADIUS), p(angle + 17, RADIUS))
        # Clear the curved wall behind the flat window face.
        lancets(m, wall, wall.length / 2, 1.42, lit, 0.17, blind)
    if m.detail:
        for a in (-80, -26, 26, 80):
            x, y = p(a, RADIUS)
            u, v = p(a, 4.2)
            m.beam((x, y, 3.7), (u, v, 4.5), 0.065, WOOD, 4)
    cross = metal("70463e")
    m.column(CHANCEL, 0, apex - 0.12, 0.14, 0.32, cross, 6)
    m.box(CHANCEL, 0, apex + 0.15, 0.1, 0.1, 0.95, cross)
    m.box(CHANCEL, 0, apex + 0.6, 0.1, 0.62, 0.11, cross)


def grounds(m):
    m.box(-15.75, 0, 0.02, 5.4, 9, 0.06, pavers("a38a78"), bottom=False)
    for side in (-1, 1):
        m.box(-3.05, side * 5.5, 0.02, 12, 1.2, 0.1, "6d5644", bottom=False)
        for i in range(9 if m.detail else 5):
            step = 1.35 if m.detail else 2.7
            m.dome(-8.5 + i * step, side * (5.55 + 0.1 * sin(i * 2.1)), 0.08, 0.62,
                   0.6 + 0.14 * cos(i * 1.7), leaf("4e7040" if i % 2 else "5d7d45"),
                   7 if m.detail else 5, 3 if m.detail else 2)
    for x, y, h, kind in ((-16.5, 8.5, 8.5, "oak"), (-8, 10.3, 9, "palm"), (11.6, 9.4, 8, "palm"),
                          (12.6, -9.2, 8, "palm"), (1, 10.6, 7.5, "oak")):
        m.tree(x, y, 0, h, kind)


def build(m):
    nave(m)
    west_front(m)
    chancel(m)
    organ = side_room(m, -1, 3.75, 6.75, 6.05, 4.5, 6.35)
    lancet(m, organ, 1.5, 1.4, 2.7)
    vestry = side_room(m, 1, 3.75, 6.95, 7.6, 3.2, 5.0)
    relief(vestry, 1.6, gothic(1.35, 0.1, 2.5, 4 if m.detail else 3), CREAM, 0.12, 0)
    relief(vestry, 1.6, gothic(0.9, 0.1, 2.15, 3), WOOD, 0.15)
    # The old turret bell now hangs over the vestry door.
    x, y = vestry.xy(1.6, 0.42)
    m.beam((x, 7.6, 3.62), (x, y + 0.1, 3.62), 0.05, metal("33383a"), 4)
    m.lathe(x, y, [(0.27, 3.08), (0.19, 3.28), (0.13, 3.5), (0, 3.6)], metal("8a7446"), 8 if m.detail else 5)
    grounds(m)
