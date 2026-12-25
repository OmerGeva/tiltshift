"""Christ Church, Byculla. The west portico is on the negative Y side."""

from math import cos, sin, tau
from art import circle, clay, glass, metal, pavers, rectangle, warm

PLACE = dict(
    name="Christ Church, Byculla",
    at=[72.8316273, 18.9692997],
    angle=-90.36,
    group="attraction",
    view=[0, -4, 10, 20.05, 63, 50],
    detail=60,
    replace=[
        [
            (-10.05, -16.7), (-5.25, -16.7), (-5.25, -19.6), (5.25, -19.6),
            (5.25, -16.7), (10.05, -16.7), (10.05, 15.5), (5.25, 15.5),
            (5.25, 19.6), (-5.25, 19.6), (-5.25, 15.5), (-10.05, 15.5),
        ]
    ],
    lot=dict(ground=[-15.6, -23.2, 15.6, 20.8], surface="plaza"),
)

WALL = "eeece5"
TRIM = "faf8f1"
SHADE = "d9d8d2"
LOUVRE = "c9cecb"
SLAT = "aab2b0"
DARK = glass("39444a")
LAMP = warm("77817f")
TILE = clay("a0604b")
RIDGE = "8c5140"
STEP = "bab6ad"

HALF, FRONT, BACK = 10.05, -16.7, 15.5
EAVE, PARAPET = 7.95, 9.5
BAYS = [-14.1 + 4.5 * i for i in range(7)]  # bay 1 holds the side porch
TOWER = -12.9


def face(m, points, out, tint):
    """A flat polygon wound to look toward `out`."""
    a, b, c = points[:3]
    u = [q - p for p, q in zip(a, b)]
    v = [q - p for p, q in zip(a, c)]
    n = (u[1]*v[2] - u[2]*v[1], u[2]*v[0] - u[0]*v[2], u[0]*v[1] - u[1]*v[0])
    if sum(p * q for p, q in zip(n, out)) < 0:
        points = points[::-1]
    for i in range(1, len(points) - 1):
        m.tri(points[0], points[i], points[i + 1], tint)


def band(m, half, front, back, z, h, out, tint=TRIM):
    m.box(0, (front + back) / 2, z, 2 * (half + out), back - front + 2 * out, h, tint)


def window(m, wall, s, z, lit=None, w=1.85, h=4.1):
    """A tall teak casement: three tiers of paired louvred leaves."""
    wall.box(s, z - .14, w + .5, .26, .16, TRIM, .1)
    wall.box(s, z, w + .3, .12, h + .15, TRIM, .04)
    cw, ch = w / 2, h / 3
    for i in range(2):
        for j in range(3):
            cx, cz = s + (i - .5) * cw, z + j * ch
            pane = LAMP if lit == (i, j) else DARK if (i, j) == (1, 0) else LOUVRE
            wall.panel(cx, cz + .07, cw - .12, ch - .1, pane, .13)
            if m.detail and pane is LOUVRE:
                for k in range(4):
                    wall.panel(cx, cz + .2 + k * .29, cw - .24, .1, SLAT, .16)


def gable(m, y, half, z, rise, tint, side=-1):
    face(m, [(-half, y, z), (half, y, z), (0, y, z + rise)], (0, side, 0), tint)


def doric(m, x, y, z, h, r):
    n = 24 if m.detail else 8
    def ring(k):
        return [(x + k * (1 if i % 2 or not m.detail else .91) * cos(tau * i / n),
                 y + k * (1 if i % 2 or not m.detail else .91) * sin(tau * i / n))
                for i in range(n)]
    m.sides(ring(r), z, ring(r * .82), z + h - .42, WALL)
    m.column(x, y, z + h - .42, r * .82, .2, TRIM, 12 if m.detail else 8, r * 1.1, cap=False)
    m.box(x, y, z + h - .22, r * 2.4, r * 2.4, .22, TRIM)


def body(m):
    m.box(0, (FRONT + BACK) / 2, 0, 20.35, 32.5, .75, SHADE)
    walls = [
        m.wall((HALF, FRONT), (HALF, BACK)),
        m.wall((-HALF, BACK), (-HALF, FRONT)),
        m.wall((-HALF, FRONT), (HALF, FRONT)),
        m.wall((HALF, BACK), (-HALF, BACK)),
    ]
    m.box(0, (FRONT + BACK) / 2, .75, 20.1, 32.2, EAVE - .75, WALL, top=False, bottom=False)
    band(m, HALF, FRONT, BACK, EAVE, .22, .16)
    band(m, HALF, FRONT, BACK, EAVE + .22, .26, .42)
    # Parapet, with a real well behind it for the tiled roofs.
    for x in (-HALF + .15, HALF - .15):
        m.box(x, (FRONT + BACK) / 2, EAVE + .48, .4, 32.3, PARAPET - EAVE - .48, WALL)
    for y in (FRONT + .15, BACK - .15):
        m.box(0, y, EAVE + .48, 19.6, .4, PARAPET - EAVE - .48, WALL)
    if m.detail:
        for x in (-HALF + .15, HALF - .15):
            m.box(x, (FRONT + BACK) / 2, PARAPET, .56, 32.5, .1, TRIM)
        for y in (FRONT + .15, BACK - .15):
            m.box(0, y, PARAPET, 19.5, .56, .1, TRIM)

    for k, wall in enumerate(walls[:2]):
        for i, y in enumerate(BAYS):
            s = y - FRONT if k == 0 else BACK - y
            if i != 1:
                lit = {(0, 2): (0, 1), (0, 5): (1, 1), (1, 0): (0, 1),
                       (1, 3): (1, 1), (1, 4): (0, 2)}.get((k, i))
                window(m, wall, s, 1.75, lit)
            else:
                # The small louvred light above the porch roof.
                wall.box(s, 6.05, 1.2, .1, .7, TRIM, .04)
                wall.panel(s, 6.13, .95, .54, LOUVRE, .11)
        for y in [FRONT + .5] + [y + 2.25 for y in BAYS[:-1]] + [BACK - .5]:
            s = y - FRONT if k == 0 else BACK - y
            edge = y < FRONT + 1 or y > BACK - 1
            wall.box(s, .75, 1 if edge else .5, .16, 5.95, WALL, .07)
            wall.box(s, 6.7, 1.2 if edge else .75, .26, .22, TRIM, .11)
        if m.detail:
            wall.box(wall.length / 2, 6.92, wall.length, .1, .09, TRIM, .04)
            for i in range(5):
                x, y = wall.xy(4 + i * 6, .3)
                a, b = wall.pt(4 + i * 6, 8.62, .1), wall.pt(4 + i * 6, 8.55, .75)
                m.beam(a, b, .06, "9b9a94", 4)
    front = walls[2]
    for x, lit in ((-7.35, None), (7.35, (0, 1))):
        window(m, front, x + HALF, 1.75, lit)
    for x in (-9.55, 9.55):
        front.box(x + HALF, .75, 1, .16, 5.95, WALL, .07)
        front.box(x + HALF, 6.7, 1.2, .26, .22, TRIM, .11)
    for x in (-7.7, 7.7):
        window(m, walls[3], HALF - x, 1.75)


def roof(m):
    base = EAVE + .5
    m.box(0, (FRONT + BACK) / 2, base - .04, 19.5, 31.6, .04, "a7a59e", bottom=False)
    for left, right, peak, near in ((-9.65, -4.75, 9.3, -15.9), (-4.45, 4.45, 10.15, -10.4),
                                    (4.75, 9.65, 9.3, -15.9)):
        mid, far, z = (left + right) / 2, 15, base + .06
        hip = far - (right - left) / 2
        a, b = (mid, near, peak), (mid, hip, peak)
        face(m, [(left, near, z), a, b, (left, far, z)], (-.3, 0, 1), TILE)
        face(m, [(right, near, z), a, b, (right, far, z)], (.3, 0, 1), TILE)
        face(m, [(left, far, z), b, (right, far, z)], (0, .3, 1), TILE)
        face(m, [(left, near, z), a, (right, near, z)], (0, -1, 0), WALL)
        if m.detail:
            m.beam(a, b, .13, RIDGE, 5)
            for x in (left, right):
                m.beam(b, (x, far, z + .04), .11, RIDGE, 4)


def portico(m):
    m.box(0, -18.15, 0, 10.9, 3.1, .85, SHADE)
    for i in range(5):
        m.box(0, -19.7 - .17 - i * .34, 0, 10.2, .34, .7 - i * .14, STEP)
    for x in (-4.65, -2.3, 2.3, 4.65):
        doric(m, x, -19.05, .85, 5.6, .52)
    z = 6.45
    m.box(0, -18.15, z, 10.7, 2.9, .5, WALL)
    m.box(0, -18.15, z + .5, 10.9, 3.1, .1, TRIM)
    m.box(0, -18.15, z + .6, 10.6, 2.85, .72, WALL)
    if m.detail:
        for x in (-5.05, -4.25, -2.7, -1.9, 1.9, 2.7, 4.25, 5.05):
            m.box(x, -19.6, z + .62, .34, .09, .68, TRIM)
    m.box(0, -18.2, z + 1.32, 11.5, 3.5, .28, TRIM)
    e, half, rise = z + 1.6, 5.75, 1.75
    gable(m, -19.62, half - .5, e, rise - .15, SHADE)
    for s in (-1, 1):
        face(m, [(s*half, -19.95, e), (0, -19.95, e + rise), (0, -16.3, e + rise),
                 (s*half, -16.3, e)], (s*.3, 0, 1), WALL)
        a, b = (s*half, -19.95, e), (0, -19.95, e + rise)
        low = [(s*(half - 1.2), -19.95, e), (0, -19.95, e + rise - .37)]
        face(m, [a, b, low[1], low[0]], (0, -1, 0), TRIM)
        face(m, [low[0], low[1], (0, -19.62, e + rise - .37), (s*(half - 1.2), -19.62, e)],
             (-s*.3, 0, -1), SHADE)
    # The blocking course carries the pediment up to the tower.
    m.box(0, -15.35, EAVE + .4, 10.9, 2.7, 10.35 - EAVE - .4, WALL)
    m.box(0, -15.35, 10.35, 11.1, 2.9, .12, TRIM)

    wall = m.wall((-5.3, FRONT), (5.3, FRONT))
    wall.box(5.3, .85, 3, .2, 4.75, TRIM, .06)
    wall.panel(5.3, .9, 2.5, 4.4, "e3e3dc", .18)
    wall.panel(5.3, .9, .6, 4.3, warm("5e5b52"), .2)
    if m.detail:
        for s in (4.52, 6.08):
            for z0, h in ((1.15, .8), (2.15, 1.3), (3.65, 1.3)):
                wall.panel(s, z0, .62, h, "c9cac4", .21)
    for s in (1.95, 8.65):
        wall.arch(s, 1.55, 1.05, 2.75, "b9b9b4", .04, 8 if m.detail else 4)
        if m.detail:
            wall.panel(s, 4.8, 1.05, .7, SHADE, .04)
    m.light(0, -18.1, 5.7, 4.2, "ffd09a")


def porch(m, side):
    """A pedimented carriage porch with a tiled roof, on each long side."""
    y, near, far = BAYS[1], HALF, 14.2
    mid = side * (near + far) / 2
    for v in (-2.75, -.95, .95, 2.75):
        for x in (far - .35,) if abs(v) < 1 else (far - .35, near + .3):
            m.box(side * x, y + v, 0, .52, .52, 3.25, WALL)
            m.box(side * x, y + v, 3.25, .68, .68, .18, TRIM)
    m.box(mid, y, 3.43, far - near, 6.15, .85, WALL)
    m.box(side * (near + far + .2) / 2, y, 4.28, far - near + .2, 6.7, .2, TRIM)
    x0, x1, top = side * near, side * (far + .2), 5.75
    for s in (-1, 1):
        face(m, [(x0, y + s*3.35, 4.48), (x1, y + s*3.35, 4.48), (x1, y, top), (x0, y, top)],
             (0, s*.4, 1), TILE)
        if m.detail:
            m.beam((x1, y + s*3.35, 4.53), (x1, y, top + .03), .12, TRIM, 4)
    face(m, [(x1 - side*.02, y - 3.3, 4.48), (x1 - side*.02, y + 3.3, 4.48),
             (x1 - side*.02, y, top - .03)], (side, 0, 0), WALL)
    wall = m.wall((HALF, FRONT), (HALF, BACK)) if side > 0 else m.wall((-HALF, BACK), (-HALF, FRONT))
    s = y - FRONT if side > 0 else BACK - y
    wall.panel(s, .3, 1.8, 2.9, warm("55534b") if side > 0 else DARK, .03)
    m.light(mid, y, 3.1, 3, "ffd09a")


def chancel(m):
    y, z = 17.5, 7.4
    m.box(0, y, 0, 10.5, 4.2, z, WALL, bottom=False)
    m.box(0, y, z, 11, 4.7, .3, TRIM)
    gable(m, 19.62, 5.25, z + .3, 1.6, WALL, 1)
    for s in (-1, 1):
        face(m, [(s*5.4, 15.5, z + .3), (0, 15.5, z + 1.95), (0, 19.8, z + 1.95),
                 (s*5.4, 19.8, z + .3)], (s*.3, 0, 1), TILE)
        if m.detail:
            m.beam((s*5.4, 19.75, z + .3), (0, 19.75, z + 1.95), .13, TRIM, 4)
    # Published opening, 14 by 9 feet. Plain tinted lights stand in for the glass.
    wall = m.wall((5.25, 19.6), (-5.25, 19.6))
    wall.arch(5.25, 2.1, 3.15, 4.75, TRIM, .05, 12 if m.detail else 6)
    for i, (dx, h) in enumerate(((-.92, 3.85), (0, 4.27), (.92, 3.85))):
        wall.arch(5.25 + dx, 2.3, .76, h, warm("8a7f56") if i == 1 else glass("536a62"),
                  .1, 6 if m.detail else 4)


def stage(m, w, z, top, cornice):
    """One square tier with paired corner pilasters and a heavy cornice."""
    m.box(0, TOWER, z, w + .35, w + .35, .4, TRIM)
    m.box(0, TOWER, z + .4, w, w, top - z - .4, WALL, top=False, bottom=False)
    for wall in m.walls(rectangle(0, TOWER, w, w)):
        for s in (.42, w - .42):
            wall.box(s, z + .4, .56, .12, top - z - .75, TRIM, .04)
            if m.detail:
                wall.panel(s, z + .75, .26, top - z - 1.6, SHADE, .115)
        wall.box(w / 2, top - .42, w + .16, .16, .12, TRIM, .05)
    m.box(0, TOWER, top, w + .45, w + .45, .17, TRIM)
    m.box(0, TOWER, top + .17, w + 2 * cornice, w + 2 * cornice, .25, TRIM)
    if m.detail:
        for x in (-1, 1):
            for y in (-1, 1):
                m.box(x * w * .5, TOWER + y * w * .5, top + .42, .42, .42, .3, TRIM)


def roundel(m, wall, s, z, r, tint, out=.1):
    n = 20 if m.detail else 10
    def ring(k, d):
        return [wall.pt(s + k * cos(tau*i/n), z + k * sin(tau*i/n), d) for i in range(n)]
    for k, d, c in ((r * 1.28, out - .05, SHADE), (r, out, tint)):
        points = ring(k, d)
        for i in range(n):
            m.tri(wall.pt(s, z, d), points[i], points[(i + 1) % n], c)


def tower(m):
    m.box(0, TOWER, EAVE + .4, 5.5, 5.5, 11 - EAVE - .4, WALL)
    stage(m, 4.7, 11, 16, .5)
    for i, wall in enumerate(m.walls(rectangle(0, TOWER, 4.7, 4.7))):
        if i == 0:
            roundel(m, wall, 2.35, 14.05, .56, "f7f4e8")
            for a, length in ((tau / 3, .28), (0, .42)):
                m.beam(wall.pt(2.35, 14.05, .13),
                       wall.pt(2.35 + length * sin(a), 14.05 + length * cos(a), .13),
                       .035, "343a3e", 3)
            if m.detail:
                for k in range(12):
                    a = tau * k / 12
                    m.beam(wall.pt(2.35 + .42*sin(a), 14.05 + .42*cos(a), .13),
                           wall.pt(2.35 + .5*sin(a), 14.05 + .5*cos(a), .13), .022, "343a3e", 3)
        else:
            roundel(m, wall, 2.35, 14.05, .56, "8d9797")
            if m.detail:
                for k in (-.3, -.1, .1, .3):
                    wall.panel(2.35, 14.05 + k - .03, 2 * (.3 - k * k) ** .5 * .9, .06, "c4c9c7", .13)
    stage(m, 3.55, 16.42, 19.75, .4)
    for wall in m.walls(rectangle(0, TOWER, 3.55, 3.55)):
        wall.box(1.775, 17.35, .98, .1, 1.75, TRIM, .03)
        wall.panel(1.775, 17.43, .8, 1.58, "b9c6c9", .1)
        wall.panel(1.775, 17.62, .13, 1.18, "4d4a48", .13)
        wall.panel(1.775, 18.3, .5, .13, "4d4a48", .13)
    # Octagonal drum, pierced square obelisk and lightning rod.
    n = 8
    m.column(0, TOWER, 20.17, 1.42, .85, WALL, n, phase=tau / 16)
    m.column(0, TOWER, 21.02, 1.66, .22, TRIM, n, phase=tau / 16)
    z, top = 21.24, 25.7
    m.prism(rectangle(0, TOWER, 1.72, 1.72), z, top, WALL, roof=rectangle(0, TOWER, .54, .54))
    for i in range(4):
        c, s = cos(tau * i / 4), sin(tau * i / 4)
        for low, high, w in ((.55, 1.45, .34), (2.05, 2.8, .27), (3.3, 3.95, .2)):
            def at(u, v):
                d = .86 + (.27 - .86) * v / (top - z) + .03
                return (d * c - u * s, TOWER + d * s + u * c, z + v)
            face(m, [at(-w/2, low), at(w/2, low), at(w/2, high), at(-w/2, high)],
                 (c, s, 0), "5a666d")
            if m.detail and low < 3:
                v, r = high + .27, w * .42
                ring = [at(r * cos(tau*k/8), v + r * sin(tau*k/8)) for k in range(8)]
                face(m, ring, (c, s, 0), "5a666d")
    m.column(0, TOWER, top, .32, .5, TRIM, 8, .12)
    m.beam((0, TOWER, top + .4), (0, TOWER, 27.4), .045, metal("8b9094"), 4)


def grounds(m):
    m.box(0, -1.2, 0, 31.2, 44, .07, pavers("b9ab98"), bottom=False)
    for s in (-1, 1):
        m.box(s * 8.1, -18.4, .07, 4.6, 2, .1, "7c6a55", bottom=False)
        for i in range(5 if m.detail else 0):
            m.dome(s * (6.4 + i * .85), -18.6 + .25 * sin(i * 2), .1, .55, .7 + .2 * cos(i * 3),
                   ("5d7b42", "6f8b4c", "4f6f40")[i % 3], 7, 3)
        if not m.detail:
            m.box(s * 8.1, -18.5, .1, 4.3, 1.1, .65, "5f7d45", bottom=False)
        m.tree(s * 8.9, -18.9, 0, 6.2 if s > 0 else 5.4, "palm")
        # Low iron fence round the front beds.
        if m.detail:
            for z in (.35, .95):
                m.beam((s * 5.8, -19.6, z), (s * 10.4, -19.6, z), .03, "3e4643", 4)
            for i in range(13):
                m.box(s * (5.8 + i * .383), -19.6, .07, .04, .04, 1.05, "3e4643")


def build(m):
    grounds(m)
    body(m)
    roof(m)
    chancel(m)
    portico(m)
    porch(m, 1)
    porch(m, -1)
    tower(m)
