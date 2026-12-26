"""The 1896 clubhouse and chambers of the Royal Bombay Yacht Club, Apollo Bunder.

The long garden front faces southeast, on the negative Y side. Heights, bay
widths and room layout are original estimates from floor and bay counts.
"""
from math import cos, hypot, pi, sin
from art import ashlar, clay, glass, shingle, warm

# About a metre of paving around the walls, including the small rear court.
GROUND = [[-33.5, -19], [-25.6, -23.2], [25.6, -23.2], [33.5, -19], [35.8, -5.7],
          [35.8, 7.5], [29, 15], [-17, 19], [-31, 19], [-33.5, -8]]

PLACE = dict(name="Royal Bombay Yacht Club", at=[72.8333, 18.9234], angle=37.4,
             group="attraction", view=[0, -3, 12.5, 19.1, 58, -14], detail=62,
             replace=[[-24.4, -22.2, 24.4, -18.1], [-32.4, -18.1, 32.4, -10.3],
                      [-30, -10.3, 30, 7], [30, -4.6, 34.8, 6.4],
                      [6, 7, 28, 14], [-30, 7, -18, 18]],
             lot=dict(ground=GROUND, surface="plaza"))

STONE = ashlar("b28b5e")
STONE_DARK = ashlar("957450")
TRIM = "ece3d0"
STUCCO = "e4dac4"
TIMBER = "4d322c"
TILE = shingle("9c5744")
CONE = "a9604c"
TERRACE = "a99d8b"
GLASS = glass("38434a")
LIT = warm("8f8474")

EAVE = 22.9
ROWS = {0: (.7, 3.3), 1: (5.9, 3.5), 2: (11.55, 2.7), 3: (15.2, 2.75), 4: (18.95, 2.95)}


def occupied(side, bay, floor):
    return (side * 7 + bay * 11 + floor * 5 + bay * floor) % 17 < 3


def opening(m, wall, s, z, w, h, on=False, out=.05, square=False, hood=True):
    """A dark timber casement under a white semicircular hood."""
    n = 6 if m.detail else 3
    tint = LIT if on else GLASS
    if square:
        wall.panel(s, z, w, h, tint, out + .04)
        if m.detail:
            wall.panel(s, z + h, w + .5, .22, TRIM, out + .03)
    else:
        r, c = w / 2, z + h - w / 2
        wall.arch(s, z, w, h, tint, out + .04, n)
        k = r + (.34 if w < 2 else .42)
        for i in range(n if hood or m.detail else 0):
            a, b = pi * i / n, pi * (i + 1) / n
            m.quad(*[wall.pt(s + q * cos(t), c + q * sin(t), out + .06)
                     for q, t in ((r, a), (k, a), (k, b), (r, b))], TRIM)
    if m.detail:
        wall.panel(s, z, .11, h - .1, TIMBER, out + .09)
        wall.panel(s, z + h * .6, w, .13, TIMBER, out + .09)


def band(m, wall, z, h=.26, out=.09):
    wall.panel(wall.length / 2, z, wall.length, h, TRIM, out)


def strip(m, a, b, w, tint, y):
    """A flat timber on a front-facing gable, running from A to B in XZ."""
    dx, dz = b[0] - a[0], b[1] - a[1]
    k = w / 2 / hypot(dx, dz)
    u, v = -dz * k, dx * k
    m.quad((a[0] - u, y, a[1] - v), (b[0] - u, y, b[1] - v),
           (b[0] + u, y, b[1] + v), (a[0] + u, y, a[1] + v), tint)


def finial(m, x, y, z, h=1.5):
    m.column(x, y, z - .5, .13, h, TIMBER, 5, .09)
    if m.detail:
        m.ellipsoid(x, y, z + h - .75, .22, .22, .5, TIMBER, 6, 4)


def gable_roof(m, x, half, y0, y1, eave, peak, tint=TILE):
    """Ridge along Y with thin dark barges at both ends."""
    m.quad((x + half, y0, eave), (x + half, y1, eave), (x, y1, peak), (x, y0, peak), tint)
    m.quad((x - half, y1, eave), (x - half, y0, eave), (x, y0, peak), (x, y1, peak), tint)
    # Timber soffit below, seen from the street.
    d = .28
    m.quad((x + half, y1, eave - d), (x + half, y0, eave - d), (x, y0, peak - d), (x, y1, peak - d), TIMBER)
    m.quad((x - half, y0, eave - d), (x - half, y1, eave - d), (x, y1, peak - d), (x, y0, peak - d), TIMBER)
    for y, flip in ((y0, False), (y1, True)):
        for s in (-1, 1):
            q = [(x + s * half, y, eave - d), (x, y, peak - d), (x, y, peak), (x + s * half, y, eave)]
            m.quad(*(q if (s < 0) != flip else q[::-1]), TIMBER)
    for s in (-1, 1):
        q = [(x + s * half, y0, eave - d), (x + s * half, y1, eave - d),
             (x + s * half, y1, eave), (x + s * half, y0, eave)]
        m.quad(*(q if s > 0 else q[::-1]), TIMBER)


def body(m):
    ring = [(-26, -16.6), (26, -16.6), (26, -11.5), (30, -11.5), (30, 7), (-18, 7),
            (-18, 18), (-30, 18), (-30, -11.5), (-26, -11.5)]
    m.prism(ring, 0, EAVE, STONE, TERRACE)
    walls = m.walls(ring)
    front, ne, rear, inner, back, sw = walls[0], walls[3], walls[4], walls[5], walls[6], walls[7]
    for wall in (ne, rear, inner, back, sw):
        for z in ((5.0, 10.6, 14.35, 18.2) if m.detail else (10.6, 18.2)):
            band(m, wall, z)

    # The two arcaded ranges between the gables and the middle stair bay.
    for j, x0 in enumerate((-14.0, 3.0)):
        for i in range(4):
            s = 26 + x0 + 1.4 + i * 2.75
            for f in (2, 3):
                opening(m, front, s, ROWS[f][0], 1.95, ROWS[f][1], occupied(j, i, f))
            front.panel(s, 18.75, 2.3, 2.1, LIT if occupied(j + 3, i, 4) else GLASS, .09)
            if m.detail:
                front.panel(s, 18.75, 2.3, .75, TIMBER, .13)
        front.panel(26 + x0 + 5.5, 14.35, 11.2, .26, TRIM, .09)
        front.panel(26 + x0 + 5.5, 18.2, 11.2, .3, TRIM, .09)

    for f, (z, h) in ROWS.items():
        for i, s in enumerate((3.4, 6.4, 9.7, 11.5, 15.4)):
            if f > 1 or i == 0:
                opening(m, ne, s, z, 1.3, h, occupied(1, i, f))
        for i, s in enumerate((13.1, 16.1, 19.4, 21.2, 25)):
            opening(m, sw, s, z, 1.3, h, occupied(2, i, f))
        for i, s in enumerate((1.9, 4.3, 6.7, 9.1)):
            opening(m, sw, s, z, 1.15, h * .86, occupied(3, i, f))
        for i in range(3):
            opening(m, back, 2.2 + i * 3.8, z, 1.25, h, occupied(4, i, f))
            opening(m, inner, 2 + i * 3.5, z, 1.2, h * .9, occupied(5, i, f), hood=False)
        for i in range(11):
            s = 2.6 + i * 4.25
            if f > 1 or s > 24.5:
                opening(m, rear, s, z, 1.35, h, occupied(6, i, f), hood=False)
    # Lean-to sunshades on the southwest rooms.
    for z in (17.9, 21.7):
        a, b = [sw.pt(s, z, .06) for s in (1, 10.2)]
        c, d = [sw.pt(s, z - .75, 1.35) for s in (10.2, 1)]
        m.quad(d, c, b, a, TILE)
        m.quad(a, b, c, d, TIMBER)
        if m.detail:
            for s in (1.1, 4, 7, 10.1):
                m.beam(sw.pt(s, z - 1.7, .1), sw.pt(s, z - .72, 1.25), .06, TIMBER, 4)


def main_roof(m):
    ridge, y0, y1, peak, x = -8, -16.95, .95, 28.1, 26.5
    m.quad((-x, y0, EAVE), (x, y0, EAVE), (x, ridge, peak), (-x, ridge, peak), TILE)
    m.quad((x, y1, EAVE), (-x, y1, EAVE), (-x, ridge, peak), (x, ridge, peak), TILE)
    for s in (-1, 1):
        q = [(s * 26, y0 + .3, EAVE), (s * 26, y1 - .3, EAVE), (s * 26, ridge, peak - .15)]
        m.tri(*(q if s > 0 else q[::-1]), STONE_DARK)
        for y in (y0, y1):
            m.beam((s * x, y, EAVE), (s * x, ridge, peak), .17, TIMBER, 4)
        finial(m, s * x, ridge, peak)
    # Skirt roofs shade the top veranda.
    for x0, x1 in ((-14.2, -2.8), (2.8, 14.2)):
        m.quad((x0, -18.6, 20.65), (x1, -18.6, 20.65), (x1, -16.6, 22.5), (x0, -16.6, 22.5), TILE)
        m.quad((x0, -16.6, 22.4), (x1, -16.6, 22.4), (x1, -18.6, 20.5), (x0, -18.6, 20.5), TIMBER)
        m.quad((x0, -18.6, 20.5), (x1, -18.6, 20.5), (x1, -18.6, 20.65), (x0, -18.6, 20.65), TIMBER)
        if m.detail:
            for i in range(5):
                x2 = x0 + .3 + i * (x1 - x0 - .6) / 4
                m.beam((x2, -16.65, 19.3), (x2, -18.4, 20.6), .075, TIMBER, 4)
    # Small half-timbered dormers on the tiled slope.
    for x0 in (-8.4, 8.4):
        y, z = -16.2, 24.9
        m.quad((x0 - 1.2, y, EAVE), (x0 + 1.2, y, EAVE), (x0 + 1.2, y, z), (x0 - 1.2, y, z), TIMBER)
        m.quad((x0 - .8, y - .04, 23.6), (x0 + .8, y - .04, 23.6),
               (x0 + .8, y - .04, 24.7), (x0 - .8, y - .04, 24.7), GLASS)
        m.tri((x0 - 1.2, y, z), (x0 + 1.2, y, z), (x0, y, 26.4), STUCCO)
        for s in (-1, 1):
            q = [(x0 + s * 1.65, y - .6, 24.45), (x0 + s * 1.65, -14.2, 24.45),
                 (x0, -11, 26.5), (x0, y - .6, 26.5)]
            m.quad(*(q if s > 0 else q[::-1]), TILE)
            q = [(x0 + s * 1.2, y, EAVE), (x0 + s * 1.2, -13.6, z), (x0 + s * 1.2, y, z)]
            m.tri(*(q if s > 0 else q[::-1]), TIMBER)
            strip(m, (x0 + s * 1.65, 24.4), (x0, 26.45), .22, TIMBER, y - .62)


def pavilion(m, x, side):
    """Three-bay stone front, jettied timber storey and steep street gable."""
    y = -17.3
    ring = [(x - 5.9, -16.6), (x - 5.9, y), (x + 5.9, y), (x + 5.9, -16.6)]
    m.prism(ring, 0, EAVE, STONE)
    wall = m.wall(ring[1], ring[2])
    for z in (14.35, 18.2):
        band(m, wall, z)
    for i in range(3):
        for f in (2, 3, 4):
            opening(m, wall, 2.25 + i * 3.45, ROWS[f][0], 2.2, ROWS[f][1],
                    occupied(side + 8, i, f))
            if m.detail:
                wall.panel(2.25 + i * 3.45, ROWS[f][0], 2.15, .8, TRIM, .17)
    # Attic storey runs back through the main roof.
    face, z0, z1 = -18.35, EAVE, 25.3
    m.box(x, (face + .4) / 2, z0, 11.6, .4 - face, z1 - z0, STONE, top=False)
    m.quad((x - 5.82, face - .03, z0), (x + 5.82, face - .03, z0),
           (x + 5.82, face - .03, z1), (x - 5.82, face - .03, z1), TIMBER)
    attic = m.wall((x - 5.8, face), (x + 5.8, face))
    for i in range(6 if m.detail else 3):
        n = 6 if m.detail else 3
        on = i == (1 if side else n - 2)
        attic.panel(1.1 + (i + .5) * 9.4 / n, 24, 9.4 / n - .32, 1.15, LIT if on else GLASS, .08)
    if m.detail:
        for i in range(12):
            attic.panel(.55 + i * .955, 23.12, .5, .7, STUCCO, .08)
    else:
        attic.panel(5.8, 23.2, 10.8, .5, STUCCO, .08)
    # Gable, its chevron timbers and tie beam.
    peak = 31.15
    m.tri((x - 5.8, face, z1), (x + 5.8, face, z1), (x, face, peak), STUCCO)
    m.tri((x + 5.8, .4, z1), (x - 5.8, .4, z1), (x, .4, peak), STONE_DARK)
    f = face - .05
    strip(m, (x - 5.8, z1 + .12), (x + 5.8, z1 + .12), .3, TIMBER, f)
    strip(m, (x - 3.0, 28), (x + 3.0, 28), .26, TIMBER, f)
    strip(m, (x, z1), (x, peak - .2), .26, TIMBER, f)
    for s in (-1, 1):
        for d in ((.9, 1.75, 2.6, 3.45, 4.3) if m.detail else (1.3, 3.1)):
            run = min(2.5, (5.8 - d) / 2 - .05)
            strip(m, (x + s * d, z1 + .25), (x + s * (d + run), z1 + .25 + run), .24, TIMBER, f)
        for d in ((.75, 1.5, 2.2) if m.detail else (1.2,)):
            strip(m, (x + s * d, 28), (x + s * d, peak - d - .25), .22, TIMBER, f)
    gable_roof(m, x, 6.75, face - .95, .9, 24.45, 31.4)
    for y2 in (face - .95, .9):
        finial(m, x, y2, 31.4, 1.7)
    # Curved brackets are reduced to angled struts over a white cove.
    m.quad((x - 5.8, -17.33, 21.95), (x + 5.8, -17.33, 21.95),
           (x + 5.8, face, z0), (x - 5.8, face, z0), STUCCO)
    if m.detail:
        for i in range(8):
            u = x - 5.55 + i * 11.1 / 7
            m.beam((u, -17.38, 21.65), (u, face + .02, 22.8), .14, TIMBER, 4)


def tower(m, x, side):
    y, r = -14.2, 3.9
    n = 24 if m.detail else 14
    m.column(x, y, 0, r, 23.4, STONE, n, cap=False)
    for z in (5.0, 10.6, 14.35, 18.2):
        m.column(x, y, z, r + .1, .3, TRIM, n, cap=False)
    m.column(x, y, 23.1, r + .22, .5, TRIM, n)
    m.column(x, y, 23.6, r + .08, 2.3, TIMBER, n, cap=False)
    m.column(x, y, 25.7, r + .1, .3, TRIM, n, r + .62, cap=False)
    m.column(x, y, 26.0, r + .62, .42, TRIM, n)
    m.column(x, y, 26.42, r + .1, 4.85, CONE, n, 0)
    finial(m, x, y, 31.2, 1.7)
    centre = -pi / 4 if side else -3 * pi / 4

    def facet(a, half, out=0):
        k = r + out
        d = half / k
        return m.wall((x + k * cos(a - d), y + k * sin(a - d)), (x + k * cos(a + d), y + k * sin(a + d)))
    for i in range(5):
        a = centre + (i - 2) * .66
        for f, (z, h) in ROWS.items():
            opening(m, facet(a, .53, .06), .53, z, 1.05, h, occupied(side + 11, i, f), square=f != 4)
    count = 16 if m.detail else 9
    for i in range(count):
        a = centre + (i - (count - 1) / 2) * 5.2 / count
        w = .52 if m.detail else .8
        facet(a, w, .13).panel(w, 24.05, 2 * w - .12, 1.35, LIT if i in (3, 8) else GLASS, .08)


def balustrade(m, a, b, z, h=1.05, pierced=True):
    wall = m.wall(a, b)
    wall.box(wall.length / 2, z, wall.length, .32, h, TRIM)
    if m.detail and pierced:
        n = int(wall.length / 1.15)
        for i in range(n):
            s = (i + .5) * wall.length / n
            points = [wall.pt(s + .33 * cos(t), z + .52 + .33 * sin(t), .19)
                      for t in (j * pi / 3 for j in range(6))]
            for j in range(1, 5):
                m.tri(points[0], points[j], points[j + 1], STONE_DARK)
    if m.detail:
        for i in range(int(wall.length / .8)):
            wall.panel(.4 + i * .8, z - .42, .36, .3, TRIM, .14)


def terraces(m):
    balustrade(m, (29.9, -10.6), (29.9, 7), EAVE)
    balustrade(m, (-29.9, 7), (-29.9, -10.6), EAVE)
    balustrade(m, (30, 6.9), (-18, 6.9), EAVE, .8, False)
    # Plain plant room visible above the southwest terrace.
    m.box(-22.5, 4.2, EAVE, 4.6, 3, 2.4, "b9a08d", top=TERRACE)
    m.box(12, 4.1, EAVE, 3.4, 2.6, 2.1, STUCCO, top=TERRACE)
    if m.detail:
        for x in (2, 5):
            m.column(x, 4.4, EAVE, .85, 1.7, "7a7d79", 10)


def rear_wing(m):
    # Extra low storey and tiled gable over the southwest chambers.
    ring = [(-30, 7), (-18, 7), (-18, 18), (-30, 18)]
    m.prism(ring, EAVE, 25.7, STONE, cap=False)
    m.tri((-30, 7, 25.7), (-18, 7, 25.7), (-24, 7, 29.5), STONE_DARK)
    m.tri((-18, 18, 25.7), (-30, 18, 25.7), (-24, 18, 29.5), STONE_DARK)
    gable_roof(m, -24, 6.9, 5.9, 18.7, 25.35, 29.75)
    finial(m, -24, 5.9, 29.75)
    walls = m.walls(ring)
    band(m, walls[3], 22.65)
    for i, s in enumerate((1.9, 4.3, 6.7, 9.1)):
        opening(m, walls[3], s, 23.35, .95, 1.75, i == 2)
    for i in range(3):
        opening(m, walls[2], 2.2 + i * 3.8, 23.35, .95, 1.75)
    m.box(-28.2, 16.6, 26, .95, .95, 3.4, clay("a9795c"))


def stair_bay(m):
    ring = [(-2.8, -15), (-2.8, -17.9), (-1.6, -19.3), (1.6, -19.3), (2.8, -17.9), (2.8, -15)]
    m.prism(ring, 0, 24.7, STONE)
    cap = [(-3.1, -14.6), (-3.1, -18.05), (-1.75, -19.65), (1.75, -19.65), (3.1, -18.05), (3.1, -14.6)]
    m.prism(cap, 24.7, 25.15, TRIM, TERRACE, bottom=True)
    for i, wall in enumerate(m.walls(ring)[1:4]):
        n = 2 if i == 1 else 1
        for f, z in enumerate((11.7, 15.3, 18.9, 22.1)):
            wall.panel(wall.length / 2, z - .45, wall.length, .32, TRIM, .06)
            for j in range(n):
                w = wall.length / n
                wall.panel(w * (j + .5), z, w - .42, 2.25, LIT if f == 1 or (f + i + j) % 5 == 0 else GLASS, .07)
                if m.detail:
                    wall.panel(w * (j + .5), z, .12, 2.25, TRIM, .11)
                    wall.panel(w * (j + .5), z + 1.4, w - .42, .12, TRIM, .11)


def annexes(m):
    # Two-storey garden rooms, entrance porch and rear service range.
    parts = [
        ((-24.4, -22.2, 24.4, -16.6), 10.4, (0, 1, 3)),
        ((30, -4.6, 34.8, 6.4), 10.4, (0, 1, 2)),
        ((6, 7, 28, 14), 9.8, (1, 2, 3)),
    ]
    for k, ((x0, y0, x1, y1), top, faces) in enumerate(parts):
        ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        m.prism(ring, 0, top, STONE_DARK if k == 1 else STONE, TERRACE)
        walls = m.walls(ring)
        for j in faces:
            wall = walls[j]
            band(m, wall, 4.95, .34, .12)
            band(m, wall, top - .45, .4, .14)
            pitch = 4.4 if k == 0 else 3.55
            n = max(1, round(wall.length / pitch))
            for i in range(n):
                s = (i + .5) * wall.length / n
                w = min(2.75 if k < 2 else 1.6, wall.length / n - .7)
                opening(m, wall, s, .15 if k == 1 else .7, w, 4 if k == 1 else 3.5, k == 1 and (i + j) % 2 == 0)
                opening(m, wall, s, 5.8, w, 3.5, occupied(k + 13, i, j))
            a, b = [wall.xy(s, -.17) for s in (0, wall.length)]
            balustrade(m, a, b, top, 1.0, k < 2)
    # Porch and garden lamps make a soft arrival pool.
    m.light(35.6, 1, 3.2, 8, "ffc987")
    m.light(0, -22.9, 3, 9, "ffc987")


def build(m):
    m.prism([tuple(p) for p in GROUND], 0, .08, "b7ab98")
    body(m)
    main_roof(m)
    for side, s in enumerate((-1, 1)):
        pavilion(m, s * 20.1, side)
        tower(m, s * 28.5, side)
    stair_bay(m)
    rear_wing(m)
    terraces(m)
    annexes(m)
