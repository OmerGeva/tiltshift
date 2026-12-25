"""Sri Veeramakaliamman Temple, 141 Serangoon Road, Singapore.

The origin is the pinned position under the entrance tower. Serangoon Road is
on the negative Y side and Belilios Road on the negative X side. The figures
are plain pegs in bright colors, not copies of the temple's sculpture.
"""
from math import cos, pi, sin

from art import clear_glass, glass, metal, pavers, warm

PLACE = dict(
    name="Sri Veeramakaliamman Temple",
    at=[103.85248889, 1.30786667],
    angle=50,
    group="attraction",
    view=[0, 8, 5, 20.1, 58, -72],
    detail=60,
    replace=[[[-12.5, 4.2], [-10.1, 1.8], [-4.1, 1.8], [-4.1, -1.6], [4.1, -1.6], [4.1, 1.8],
              [13.4, 1.8], [13.4, 29.2], [-12.5, 29.2]]],
    lot=dict(surface="plaza", ground=[[-11.6, -8.8], [14.2, -8.8], [14.2, 30.1], [-13.1, 30.1], [-13.1, 3.6], [-11.6, 2.1]]),
)

GREY, DARK, PALE = "8f8d8b", "6d6c6c", "b3b0ab"
WHITE, RED = "eee9e1", "a92831"
GOLD = metal("d9a437")
TEAL, BLUE, PINK, ROSE = "5f9f9c", "6f9cc0", "d79a9b", "b9656f"
CREAM, GREEN, PLUM = "e2cfaa", "6aa47c", "77628f"
SHADE = glass("292c33")
LAMP = warm("ffc983")
CLOTH = ["c65f62", "5e9abf", "dcb25c", "6aa886", "dc9ba1", "ece2cb", "7ab8b2", "9a83b0"]
SKIN = ["d9a883", "7fb0c4", "c98f6c", "e6c79f"]
WALL = 5.7
CX, CY = 0, 1.3


def face(m, points, out, tint):
    """Draw a flat face so that its front looks along `out`."""
    (ax, ay, az), (bx, by, bz), (cx, cy, cz) = points[:3]
    u, v = (bx - ax, by - ay, bz - az), (cx - ax, cy - ay, cz - az)
    n = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    if sum(a * b for a, b in zip(n, out)) < 0:
        points = points[::-1]
    for i in range(1, len(points) - 1):
        m.tri(points[0], points[i], points[i + 1], tint)


def vault(m, x, y, z, length, width, height, tint, across=False, n=8, ends=None, ribs=None):
    """Barrel roof. Its ridge follows X, or Y with `across`."""
    def at(s, t):
        a, b = s * length / 2, width / 2 * cos(t)
        return (x + b, y + a, z + height * sin(t)) if across else (x + a, y + b, z + height * sin(t))
    for i in range(n):
        t, u = pi * i / n, pi * (i + 1) / n
        mid = (t + u) / 2
        out = (cos(mid), 0, sin(mid)) if across else (0, cos(mid), sin(mid))
        face(m, [at(-1, t), at(1, t), at(1, u), at(-1, u)], out, ribs[i % len(ribs)] if ribs else tint)
    if ends:
        for s in (-1, 1):
            face(m, [at(s, pi * i / n) for i in range(n + 1)], (0, s, 0) if across else (s, 0, 0), ends)


def finial(m, x, y, z, h):
    r = h * .24
    if m.detail:
        m.lathe(x, y, [(r * .5, z), (r, z + h * .3), (r * .4, z + h * .55), (r * .55, z + h * .68), (0, z + h)], GOLD, 6)
    else:
        m.column(x, y, z, r, h, GOLD, 4, upper=0)


def figure(m, x, y, z, h, i):
    """An anonymous peg: robe and head only."""
    m.column(x, y, z, h * .18, h * .74, CLOTH[(i * 5 + i // 3) % 8], 4, upper=h * .13, phase=pi / 4, cap=False)
    m.column(x, y, z + h * .72, h * .12, h * .28, SKIN[i % 4] if i % 3 else GOLD, 4, upper=h * .05, phase=pi / 4)


def crowd(m, a, b, z, h, n, seed, gap=0):
    """A line of pegs, with an optional space at its centre."""
    for i in range(n):
        t = (i + .5) / n
        x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
        if abs(t - .5) * max(abs(b[0] - a[0]), abs(b[1] - a[1])) >= gap:
            figure(m, x, y, z, h * (1 - .14 * ((i * 7 + seed) % 3)), i + seed)


def niche(m, x, y, z, w, h, tint, i, side=(0, -1)):
    """Small vaulted shrine on a parapet, with an arched recess."""
    dx, dy = side
    across = dx == 0
    d = .9
    m.box(x, y, z, w if across else d, d if across else w, h * .6, tint, bottom=False, top=False)
    vault(m, x, y, z + h * .6, d, w * 1.08, h * .4, tint, across=across, n=6 if m.detail else 4, ends=tint)
    if m.detail:
        a = (x + dx * d / 2, y + dy * d / 2)
        ends = ((a[0] - w / 2, a[1]), (a[0] + w / 2, a[1])) if dy < 0 else ((a[0], a[1] + w / 2), (a[0], a[1] - w / 2))
        if dx > 0:
            ends = ends[::-1]
        wall = m.wall(*ends)
        wall.arch(w / 2, z + .12, w * .62, h * .72, [PLUM, GREEN, ROSE][i % 3], .04, 6)
        figure(m, a[0] + dx * .14, a[1] + dy * .14, z + .08, h * .62, i * 3 + 1)
        m.column(x, y, z + h * .98, .12, .26, GOLD, 4, upper=0)


def stripes(m, wall, a, b, z, h):
    """Red and white tiled panel recessed in the grey wall."""
    wall.panel((a + b) / 2, z, b - a, h, WHITE, .03)
    n = max(2, round((b - a) / .84))
    step = (b - a) / n
    for i in range(n):
        wall.panel(a + step * (i + .5), z, step * .48, h, RED, .06)


def enclosure(m):
    ring = [(-10.1, 1.8), (13.3, 1.8), (13.3, 29), (-12.4, 29), (-12.4, 4.1)]
    inner = [(-10, 2.15), (12.95, 2.15), (12.95, 28.65), (-12.05, 28.65), (-12.05, 4.25)]
    m.prism(ring, 0, WALL, GREY, cap=False)
    m.sides(inner[::-1], 3.5, inner[::-1], WALL, PALE)
    for (a, b), (c, d) in zip(zip(ring, ring[1:] + ring[:1]), zip(inner, inner[1:] + inner[:1])):
        m.quad((*a, WALL), (*b, WALL), (*d, WALL), (*c, WALL), DARK)
    walls = m.walls(ring)
    front, _, _, side, corner = walls
    for a, b in ((.5, 3.2), (3.55, 6.1), (14.6, 18.4), (18.8, 22.8)):
        stripes(m, front, a, b, .75, 3.7)
    stripes(m, corner, .55, corner.length - .55, .75, 3.7)
    for i in range(5):
        stripes(m, side, .5 + i * 4.9, 5 + i * 4.9, .6, 4)
    for w in (front, side, corner):
        w.box(w.length / 2, WALL - .28, w.length + .1, .3, .3, DARK)
        if m.detail:
            w.panel(w.length / 2, 0, w.length, .5, DARK, .05)


def parapet(m):
    z = WALL + .02
    tints = [BLUE, PINK, TEAL, ROSE]
    for k, x in enumerate((-9, -6.9, -4.9, 5.4, 7.6, 9.8, 12)):
        niche(m, x, 2.35, z, 1.45, 1.75, tints[k % 4], k)
        if m.detail and k not in (2, 6):
            figure(m, x + 1.05, 2.2, z, 1.25, k + 2)
    for k in range(3):
        niche(m, -11.85, 6.2 + k * 2.6, z, 1.45, 1.75, tints[(k + 1) % 4], k + 3, (-1, 0))
        if m.detail:
            figure(m, -12, 7.5 + k * 2.6, z, 1.25, k + 5)
    figure(m, -11, 3.3, z, 2.1, 6)


def gopuram(m):
    """Four tiers over the gateway, below a barrel roof."""
    front = CY - 2.7
    for s in (-1, 1):
        m.box(CX + s * 2.55, CY, 0, 1.9, 5.2, 5.1, TEAL, bottom=False, top=False)
        if m.detail:
            for x in (1.75, 2.55, 3.35):
                m.box(CX + s * x, front + .06, 0, .32, .3, 4.9, BLUE, bottom=False, top=False)
            for z in (.6, 2.4, 4.2):
                m.box(CX + s * 2.55, front + .04, z, 2.05, .36, .22, PALE)
    m.box(CX, CY, 4.35, 3.4, 5.1, .75, TEAL)
    m.box(CX, CY + .8, 0, 3.3, .2, 4.4, SHADE, bottom=False)
    w = m.wall((CX - 1.6, CY + .7), (CX + 1.6, CY + .7))
    w.panel(1.6, .1, 1.5, 2.9, LAMP, .03)
    if m.detail:
        for i in range(7):
            w.box(.25 + i * .45, .1, .07, .08, 4.1, GOLD, out=.12)
        for z in (1.2, 2.5, 3.8):
            w.box(1.6, z, 3.1, .08, .08, GOLD, out=.12)
    m.box(CX, CY, 5.1, 7.9, 5.8, .28, PALE)
    m.box(CX, CY, 5.38, 8.3, 6.2, .3, BLUE)
    tiers = [(5.68, 1.85, 7.4, 5.2), (7.53, 1.6, 6.35, 4.5), (9.13, 1.4, 5.4, 3.8), (10.53, 1.25, 4.55, 3.15)]
    tint = [ROSE, TEAL, PINK, BLUE]
    for k, (z, h, a, b) in enumerate(tiers):
        m.prism([(CX + x * (a / 2 - .32), CY + y * (b / 2 - .32)) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))],
                z, z + h - .3, tint[k], cap=False)
        m.box(CX, CY, z + h - .42, a - .1, b - .1, .2, CREAM if k % 2 else GREEN)
        m.box(CX, CY, z + h - .22, a + .1, b + .1, .22, [BLUE, PINK, TEAL, ROSE][k])
        for s in (-1, 1):
            y = CY + s * (b / 2 - .28)
            if k:
                # The openings stay dark, apart from one lamp above the door.
                m.box(CX, y, z, .98, .3, h - .42, CREAM)
                g = m.wall((CX + s * .3, y + s * .17), (CX - s * .3, y + s * .17))
                g.panel(.3, z + .08, .58, h - .72, LAMP if k == 1 else SHADE, .02)
            n = (10, 9, 8, 6)[k]
            if m.detail:
                gap = .55 if k else 0
                crowd(m, (CX - a / 2 + .1, CY + s * (b / 2 - .14)), (CX + a / 2 - .1, CY + s * (b / 2 - .14)),
                      z, h * .88, n, k * 5 + s, gap)
                crowd(m, (CX + s * (a / 2 - .14), CY - b / 2 + .4), (CX + s * (a / 2 - .14), CY + b / 2 - .4),
                      z, h * .84, (6, 5, 4, 4)[k], k * 3 + s)
            else:
                crowd(m, (CX - a / 2, CY + s * (b / 2 - .12)), (CX + a / 2, CY + s * (b / 2 - .12)),
                      z, h * .88, 5, k * 5 + s, .55 if k else 0)
                crowd(m, (CX + s * (a / 2 - .12), CY - b / 2 + .3), (CX + s * (a / 2 - .12), CY + b / 2 - .3),
                      z, h * .84, 3, k * 3 + s)
    z = 11.78
    m.box(CX, CY, z, 3.9, 2.4, .3, GREEN)
    ribs = [PINK, ROSE, BLUE, TEAL] if m.detail else [PINK, TEAL]
    vault(m, CX, CY, z + .3, 4.1, 2.7, 1.45, PINK, n=8, ends=BLUE, ribs=ribs)
    for s in (-1, 1):
        # Flared horseshoe gables close the two ends of the roof.
        vault(m, CX + s * 2.1, CY, z + .2, .34, 3.1, 1.95, BLUE, n=8, ends=TEAL)
        m.beam((CX + s * 2.1, CY, z + 1.9), (CX + s * 2.45, CY, z + 2.55), .26, BLUE, 4, .07)
        vault(m, CX, CY + s * 1.15, z + .3, .5, 1.1, 1.1, CREAM, across=True, n=6, ends=ROSE)
    for i in range(5):
        finial(m, CX + (i - 2) * .72, CY, z + 1.7, .8)
    # Blank panel on two posts. The real one carries a symbol.
    for s in (-1, 1):
        m.box(CX + s * .5, CY + .5, z + 1.3, .09, .09, 1.6, metal("555a60"))
    m.box(CX, CY + .5, 14.55, 1.5, .16, 1.6, GOLD)
    for y, n in ((.41, 1), (.59, -1)):
        w = m.wall((CX - .68 * n, CY + y), (CX + .68 * n, CY + y))
        w.panel(.68, 14.64, 1.36, 1.42, RED, .02)


def shrine(m, x, y, z, size, top, gold=False, seed=0):
    """Stepped roof tower with a ribbed dome and finial."""
    h = top - z
    steps = 3 if gold else 2
    base = h * .5
    for k in range(steps):
        a = size * (1 - .17 * k)
        zz = z + base * k / steps
        m.box(x, y, zz, a - .5, a - .5, base / steps - .2, [ROSE, BLUE, PLUM][k], bottom=False, top=False)
        m.box(x, y, zz + base / steps - .22, a, a, .22, [TEAL, PINK, GREEN][k])
        for s in (-1, 1):
            n = (4 if m.detail else 2) - (k > 1)
            e, r = a / 2 - .15, a / 2 - .3
            crowd(m, (x - r, y + s * e), (x + r, y + s * e), zz, base / steps * .86, n, seed + k * 3)
            if m.detail:
                crowd(m, (x + s * e, y - r), (x + s * e, y + r), zz, base / steps * .86, n, seed + k * 5 + 1)
    r = size * (.29 if gold else .37)
    zz = z + base
    n, rows = (16, 5) if m.detail else (8, 3)
    m.column(x, y, zz, r * .82, h * .08, PLUM if not gold else GOLD, n, cap=False)
    zz += h * .08
    rise = h * .29
    ring = [(r * (.92 + .16 * sin(pi * j / rows)) * cos(pi * j / rows / 2), zz + rise * sin(pi * j / rows / 2))
            for j in range(rows + 1)]
    band = [ROSE, GREEN, PLUM, CREAM]
    for (r1, z1), (r2, z2) in zip(ring, ring[1:]):
        for i in range(n):
            a, b = 2 * pi * i / n, 2 * pi * (i + 1) / n
            p = [(x + q * cos(t), y + q * sin(t), v) for q, t, v in ((r1, a, z1), (r1, b, z1), (r2, b, z2), (r2, a, z2))]
            m.quad(*p, GOLD if gold else band[i % 4])
    for i in range(4):
        dx, dy = ((1, 0), (0, 1), (-1, 0), (0, -1))[i]
        vault(m, x + dx * r, y + dy * r, zz - h * .06, r * .36, r * .72, h * .25, GOLD if gold else BLUE,
              across=dx == 0, n=6 if m.detail else 2, ends=GOLD if gold else PINK)
    finial(m, x, y, zz + rise - .06, h * .14)


def halls(m):
    """Main hall and shrines, with glazed roofs over the side courts."""
    roof = 5.5
    m.box(.6, 19.6, 0, 11.4, 15.6, roof, PALE, top="a7a39c", bottom=False)
    m.box(.6, 19.6, roof - .28, 12, 16.2, .3, ROSE, top="a7a39c")
    tints = [PINK, BLUE, GREEN, ROSE]
    for k in range(5):
        for s in (-1, 1):
            niche(m, .6 + s * 5.35, 18.2 + k * 2.15, roof + .02, 1.3, 1.45, tints[k % 4], k + s, (s, 0))
    # The three towers stand side by side above the front of the main temple.
    shrine(m, .6, 14.4, roof, 4.4, 11.6, True, 2)
    shrine(m, -3.6, 14.3, roof, 3.3, 9.4, seed=5)
    shrine(m, 4.8, 14.3, roof, 3.3, 9.4, seed=8)
    # Three lit openings face the glazed front court.
    w = m.wall((-5.1, 11.8), (6.3, 11.8))
    for x in (1.7, 5.7, 9.7):
        w.panel(x, 0, 2, 3.7, PLUM, .03)
        w.panel(x, .15, 1.3, 2.9, LAMP, .06)
    # Two smaller domed shrines by the outer walls.
    for x, y, seed in ((-10.1, 22, 3), (10.9, 7, 6)):
        m.box(x, y, 0, 3.3, 3.3, 5.2, PALE, bottom=False)
        shrine(m, x, y, 5.2, 3.2, 8.9, seed=seed)
    steel = metal("c9ced0")
    sheet = clear_glass("c8dadd")
    for x0, x1, y0, y1 in ((-11.9, -5.5, 5.4, 19.8), (6.8, 12.8, 9.4, 28.2), (-5.3, 6.6, 4.6, 11.4)):
        z0, z1 = 6.1, 7
        mid = (x0 + x1) / 2
        face(m, [(x0, y0, z0), (mid, y0, z1), (mid, y1, z1), (x0, y1, z0)], (0, 0, 1), sheet)
        face(m, [(mid, y0, z1), (x1, y0, z0), (x1, y1, z0), (mid, y1, z1)], (0, 0, 1), sheet)
        m.beam((mid, y0, z1), (mid, y1, z1), .07, steel, 4)
        n = 6 if m.detail else 2
        for i in range(n + 1):
            y = y0 + (y1 - y0) * i / n
            m.beam((x0, y, z0), (mid, y, z1), .06, steel, 3)
            m.beam((mid, y, z1), (x1, y, z0), .06, steel, 3)
        for y in (y0 + 3, (y0 + y1) / 2, y1 - 3):
            m.light(mid, y, 3.4, 4.5, "ffc27a")


def forecourt(m):
    m.box(0, -5.2, 0, 7.4, 7.2, .1, pavers("a8644f"), bottom=False)
    # Entrance canopy: white sheeting on steel hoops.
    y0, y1, wide, spring, rise = -8.3, -1.5, 7.6, 3.1, 2.1
    steel = metal("a9adae")
    n = 10 if m.detail else 6
    white = "dedbd3"

    def at(i, r=1):
        t = pi * i / n
        return -wide / 2 * r * cos(t), spring + rise * r * sin(t)
    for i in range(n):
        (a, za), (b, zb) = at(i), at(i + 1)
        up = (a + b, 0, zb + za - 2 * spring + .4)
        face(m, [(a, y0, za), (b, y0, zb), (b, y1, zb), (a, y1, za)], up, white)
        (a, za), (b, zb) = at(i, .985), at(i + 1, .985)
        face(m, [(a, y0, za), (b, y0, zb), (b, y1, zb), (a, y1, za)], tuple(-v for v in up), "bdbab2")
    for k in range(4 if m.detail else 2):
        y = y0 + (y1 - y0) * k / (3 if m.detail else 1)
        for s in (-1, 1):
            m.box(s * wide / 2, y, 0, .13, .13, spring, steel)
        if m.detail:
            for i in range(n):
                (a, za), (b, zb) = at(i), at(i + 1)
                m.beam((a, y, za), (b, y, zb), .07, steel, 4)
    m.light(0, -5, 3.8, 6, "ffc27a")
    # Railings, planting and a blank notice board.
    iron, leaf = "4b4238", "55753f"
    for a, b in ((-11.4, -3.9), (3.9, 13.8)):
        mid, w = (a + b) / 2, b - a
        m.box(mid, -7.5, 0, w - .4, 1.1, .75, leaf, bottom=False)
        for z in (.35, 1.45):
            m.box(mid, -8.55, z, w, .06, .07, iron)
        if m.detail:
            for i in range(int(w / .3) + 1):
                m.box(a + i * .3, -8.55, 0, .05, .05, 1.65, iron, bottom=False, top=False)
        m.box(mid, .9, 0, w - 1.2, .9, .6, leaf, bottom=False)
    for x in (5.5, 9.7):
        m.box(x, -8.1, 0, .12, .12, 3.7, steel)
    m.box(7.6, -8.1, 2.75, 4.6, .16, .95, GOLD)
    m.wall((5.4, -8.18), (9.8, -8.18)).panel(2.2, 2.84, 4.24, .77, "d6cdb2", .02)
    m.tree(6.6, -4.2, 0, 7.6)


def build(m):
    enclosure(m)
    parapet(m)
    halls(m)
    gopuram(m)
    forecourt(m)
