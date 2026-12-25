"""Pier 59 shed, the main Seattle Aquarium building. +X runs inland along the ridge."""
from math import atan2, sqrt
from art import ashlar, glass, metal, shingle, warm


def inland(v):
    """Alaskan Way front. The pier meets the shore at a skew."""
    return 61.8 - 1.02 * v


def bay(v):
    """False front at the Elliott Bay end."""
    return -60.5 - 1.095 * v


def porch(v):
    """Outer wall of the low addition on the bay side."""
    return -62.5 - 1.0683 * v


HALF = 11.0      # side walls
EAVE = 11.4      # lower roof edge
RAISED = 6.6     # monitor roof edge
STEP = 19.5      # the rebuilt east half sits a little higher
STREET_CORNER = 5.95


def roof_end(v):
    """The roof stops inside the false front. The arched part stands farther back."""
    return inland(v) - (1.25 if abs(v) < EAVE - .01 else .5)


PLACE = dict(
    name="Seattle Aquarium, Pier 59", at=[-122.34303338, 47.60740927], angle=0,
    group="attraction", view=[34, 0, 5, 18.6, 60, -104], detail=70,
    replace=[[(bay(-HALF), -HALF), (inland(-HALF), -HALF), (inland(HALF), HALF), (bay(HALF), HALF),
              (bay(6.9), 6.9), (porch(6.9), 6.9), (porch(-9.1), -9.1), (bay(-9.1), -9.1)]],
    lot=dict(surface="plaza", ground=[
        (-59, -15.9), (-55.5, -15.9), (-55.5, -20.1), (-48.4, -20.1), (-48.4, -15.9), (69, -15.9),
        (75.4, -12), (51, 12), (-44, 12), (-44, 15.4), (-94.2, 15.4)]),
)

SIDING = "34474a"
SEAM = "293a3d"
TRIM = "f0efe6"
LIME = "94a356"
ROOF = shingle("747a72")
DECK = ashlar("b5b1a6")
STEEL = metal("74797a")
VENT = metal("a9adab")
PANEL = glass("293c5c")
DARK = glass("34434b")


def level(v, e=0):
    """Top of the roof, in metres above the pier deck."""
    a = abs(v)
    return (15.21 if a <= RAISED else 13.66) - .5 * a + (.24 if e > STEP else 0)


def lamp_on(*key):
    n = 17
    for k in key:
        n = (n * 31 + int(k) * 7 + 5) % 997
    return n % 5 == 0


def window(m, wall, s, z, w, h, lights, key, out=.05):
    """White frame around a row of dark lights. The same rooms glow at both levels."""
    wall.panel(s, z, w, h, TRIM, out)
    pane = warm("b8a383") if lamp_on(*key) else DARK
    if not m.detail:
        wall.panel(s, z + .14, w - .3, h - .28, pane, out + .05)
        return
    each = (w - .16) / lights
    for i in range(lights):
        x = s - w / 2 + .08 + each * (i + .5)
        wall.panel(x, z + .14, each - .16, h - .28, pane, out + .04)
        wall.panel(x, z + h * .62, each - .16, .06, TRIM, out + .07)


def storefront(m, wall, s, w, key, h=3.55):
    """Tall three-part shop window with a transom."""
    wall.panel(s, .12, w, h, TRIM, .06)
    pane = warm("b8a07a") if lamp_on(*key) else DARK
    if not m.detail:
        wall.panel(s, .4, w - .3, h - .45, pane, .12)
        return
    each = (w - .16) / 3
    for i in range(3):
        x = s - w / 2 + .08 + each * (i + .5)
        wall.panel(x, .5, each - .16, h * .57, pane, .11)
        wall.panel(x, .66 + h * .57, each - .16, h * .24, pane, .11)


def barn_door(m, wall, s):
    for x in (s - 1.65, s + 1.65):
        wall.panel(x, .1, 3.1, 3.2, TRIM, .06)
        wall.panel(x, .32, 2.66, 2.76, SIDING, .1)
        if m.detail:
            for a, b in ((-1, 1), (1, -1)):
                m.beam(wall.pt(x + a * 1.3, .35, .13), wall.pt(x + b * 1.3, 3.05, .13), .1, TRIM, 4)


def door(m, wall, s, w=1.3):
    wall.panel(s, .06, w, 2.35, TRIM, .06)
    wall.panel(s, .12, w - .28, 2.08, "c9cec6", .1)


def front(m, wall, points, base, tint, out=0, thick=.35, coping=LIME):
    """Upright board front below a drawn outline, given as (distance, height) pairs."""
    for (s, z), (t, y) in zip(points, points[1:]):
        if t - s < .01:
            continue
        m.quad(wall.pt(s, base, out), wall.pt(t, base, out), wall.pt(t, y, out), wall.pt(s, z, out), tint)
        m.quad(wall.pt(t, base, out - thick), wall.pt(s, base, out - thick),
               wall.pt(s, z, out - thick), wall.pt(t, y, out - thick), tint)
        # Coping, a little wider than the boards.
        o, i = out + .2, out - thick - .1
        m.quad(wall.pt(s, z + .06, o), wall.pt(t, y + .06, o), wall.pt(t, y + .06, i), wall.pt(s, z + .06, i), coping)
        m.quad(wall.pt(s, z - .22, o), wall.pt(t, y - .22, o), wall.pt(t, y + .06, o), wall.pt(s, z + .06, o), coping)
        m.quad(wall.pt(t, y - .22, i), wall.pt(s, z - .22, i), wall.pt(s, z + .06, i), wall.pt(t, y + .06, i), coping)
    for (s, z), way in ((points[0], 1), (points[-1], -1)):
        a, b = wall.pt(s, base, out), wall.pt(s, base, out - thick)
        c, d = wall.pt(s, z, out - thick), wall.pt(s, z, out)
        m.quad(*((b, a, d, c) if way == 1 else (a, b, c, d)), TRIM)


def arch(m, wall, flat, shoulder, half, rise, span):
    """Segmental arch between two level shoulders. Local v becomes distance along the skewed wall."""
    k = wall.length / (2 * HALF)
    r = (half * half + rise * rise) / (2 * rise)
    n = 20 if m.detail else 8
    curve = [(-half + 2 * half * i / n) for i in range(n + 1)]
    line = [(-span, flat)] + [(v, shoulder + rise - r + sqrt(max(0, r * r - v * v))) for v in curve] + [(span, flat)]
    return [((v + HALF) * k, z) for v, z in line]


def roundel(m, wall, s, z, r, out):
    """Raised blank disc and rim."""
    from math import cos, sin, tau
    n = 28 if m.detail else 12
    def at(i, q, o):
        a = tau * i / n
        return wall.pt(s + q * cos(a), z + q * sin(a), o)
    for i in range(n):
        m.tri(wall.pt(s, z, out + .1), at(i, r - .16, out + .1), at(i + 1, r - .16, out + .1), "495a5c")
        m.quad(at(i, r - .16, out + .16), at(i, r, out + .16), at(i + 1, r, out + .16), at(i + 1, r - .16, out + .16), "b9b2a6")
        if m.detail:
            m.quad(at(i, r, out), at(i + 1, r, out), at(i + 1, r, out + .16), at(i, r, out + .16), "b9b2a6")


def boards(m, wall, low, high, step=.62, upto=None):
    """Shadow lines of the horizontal wood siding."""
    if m.detail:
        z = low
        while z < high:
            length = wall.length if z > 4.1 else (upto or wall.length)
            wall.panel(length / 2, z, length, .05, SEAM, .02)
            z += step


def arch_boards(m, wall, outline, low, high, out):
    """Siding lines cut to the arch."""
    if not m.detail:
        return
    z = low
    while z < high:
        hits = [s + (t - s) * (z - a) / (b - a) for (s, a), (t, b) in zip(outline, outline[1:])
                if (a - z) * (b - z) < 0]
        a, b = (hits[0], hits[-1]) if hits else (outline[0][0], outline[-1][0])
        if b - a > .8:
            wall.panel((a + b) / 2, z, b - a - .3, .05, SEAM, out + .02)
        z += .62


def roofs(m):
    def strip(v0, v1, e0, e1):
        lo, hi = level(v0 + 1e-6, e1), level(v1 - 1e-6, e1)
        a0, a1 = (bay(v0), bay(v1)) if e0 is None else (e0, e0)
        b0, b1 = (roof_end(v0), roof_end(v1)) if e1 > STEP else (e1, e1)
        m.quad((a0, v0, lo), (b0, v0, lo), (b1, v1, hi), (a1, v1, hi), ROOF)

    for e0, e1 in ((None, STEP), (STEP, STEP + 1)):
        for v0, v1 in ((-EAVE, -RAISED), (-RAISED, 0), (0, RAISED), (RAISED, EAVE)):
            strip(v0, v1, e0, e1)
    # Clerestory walls, monitor fascia and lower gutters.
    for side in (-1, 1):
        for w, half in ((bay, 0), (inland, 1)):
            v = side * RAISED
            x0, x1 = (bay(v), STEP) if not half else (STEP, roof_end(v))
            lift = .24 * half
            a, b = ((x0, v), (x1, v)) if side < 0 else ((x1, v), (x0, v))
            eave = m.wall(a, b)
            eave.box(eave.length / 2, 11.66 + lift, eave.length, .14, .25, LIME)
            q = side * (RAISED - .4)
            x0, x1 = (bay(q), STEP) if not half else (STEP, roof_end(q))
            a, b = ((x0, q), (x1, q)) if side < 0 else ((x1, q), (x0, q))
            wall = m.wall(a, b)
            wall.panel(wall.length / 2, 10.2, wall.length, 1.75 + lift, SIDING, 0)
            n = round(wall.length / 5.05)
            for i in range(n):
                window(m, wall, wall.length * (i + .5) / n, 10.62 + lift, 3.9, .98, 3, (side + 2, half, i, 3), .05)
            g = side * EAVE
            x0, x1 = (bay(g) + (.9 if g > 0 else .1), STEP) if not half else (STEP, inland(g) - (.9 if g < 0 else .1))
            m.box((x0 + x1) / 2, g, 7.72 + lift, x1 - x0, .16, .24, "58605e")
    # Hipped line where the rebuilt half steps up.
    for v0, v1 in ((-EAVE, -RAISED), (-RAISED, 0), (0, RAISED), (RAISED, EAVE)):
        lo, hi = level(v0 + 1e-6), level(v1 - 1e-6)
        m.quad((STEP, v1, hi), (STEP, v0, lo), (STEP, v0, lo + .24), (STEP, v1, hi + .24), "5f665f")
    if m.detail:
        # Battens that divide the lower slope.
        for v, w in ((-EAVE, -RAISED), (RAISED, EAVE)):
            for i in range(9):
                e = -50 + i * 7.6
                m.beam((e, v, level(v + 1e-6) + .02), (e, w, level(w - 1e-6) + .02), .06, "5f665f", 4)


def equipment(m):
    # Louvred ridge vents.
    for e, v, top in ((-22.9, .05, 16.15), (2.05, 0, 16.2), (23.35, 1.35, 16.35)):
        m.box(e, v, 14.3, 1.45, 1.35, top - 14.55, SIDING, bottom=False)
        m.box(e, v, top - .25, 1.85, 1.75, .25, "7c875f")
        if m.detail:
            for z in (.35, .65, .95):
                m.box(e, v, top - .35 - z, 1.55, 1.45, .06, VENT)
    # Exhaust stacks on the slopes.
    for e, v, r, top in ((19.6, -4.5, .5, 15.0), (12.5, -4.65, .3, 14.6), (-46, 9.1, .42, 11.4), (2.8, 7.6, .2, 11.0)):
        low = level(v, e) - .3
        m.column(e, v, low, r, top - low, VENT, 10 if m.detail else 6)
        m.column(e, v, top - .4, r * 1.35, .4, VENT, 10 if m.detail else 6)
    # Two solar arrays on the south slopes.
    for v0, v1, e0, e1 in ((-10.7, -7.9, 23, 66), (-6.1, -2.3, 30.4, 61)):
        a, b = level(v0, 30) + .28, level(v1, 30) + .28
        m.quad((e0, v0, a), (e1, v0, a), (e1, v1, b), (e0, v1, b), PANEL)
        m.quad((e0, v0, a - .28), (e1, v0, a - .28), (e1, v0, a), (e0, v0, a), STEEL)
        if m.detail:
            n = round((e1 - e0) / 1.7)
            for i in range(n + 1):
                e = e0 + (e1 - e0) * i / n
                m.quad((e - .04, v0, a + .03), (e + .04, v0, a + .03), (e + .04, v1, b + .03), (e - .04, v1, b + .03), "9fa9b4")
            for t in ((.5,) if v0 < -7 else (.333, .667)):
                v, z = v0 + (v1 - v0) * t, a + (b - a) * t + .03
                m.quad((e0, v - .04, z - .02), (e1, v - .04, z - .02), (e1, v + .04, z + .02), (e0, v + .04, z + .02), "9fa9b4")


def street_front(m):
    wall = m.wall((inland(-HALF), -HALF), (inland(HALF), HALF))
    size = wall.length
    open_to = (STREET_CORNER) * size / 22
    # Boards above the open corner, then the closed ground floor.
    front(m, wall, [(0, 10.32), (size, 10.32)], 4.1, SIDING, 0, .4)
    m.quad(wall.pt(open_to, 0), wall.pt(size, 0), wall.pt(size, 4.1), wall.pt(open_to, 4.1), SIDING)
    outline = arch(m, wall, 12.22, 12.22, 7.2, 3.62, 9.45)
    front(m, wall, outline, 10.0, SIDING, -.6, .4)
    arch_boards(m, wall, outline, 10.7, 15.2, -.6)
    roundel(m, wall, size / 2, 12.95, 1.75, -.6)
    # Cornice, sign field and string courses. The field stays blank.
    wall.box(size / 2, 9.98, size + .7, .85, .34, LIME, .3)
    wall.panel(size / 2, 9.62, size, .3, TRIM, .06)
    wall.panel(size / 2, 7.25, size, .42, LIME, .07)
    wall.panel(size / 2, 5.3, size, .1, TRIM, .06)
    wall.panel(size / 2, 4.02, size, .34, LIME, .07)
    boards(m, wall, 4.65, 9.5)
    if m.detail:
        for i in range(43):
            wall.box(size * (i + .5) / 43, 9.74, .16, .42, .24, LIME, .2)
        wall.box(size / 2, 7.92, size - 3, .1, .08, STEEL, .3)
    for i in range(6):
        window(m, wall, size * (i + .62) / 6.25, 5.42, 1.9, 1.62, 2, (9, i))
    for i in range(3):
        storefront(m, wall, open_to + 3.55 + i * 5.3, 4.65, (4, i))
    for s in (.12, size - .12):
        wall.panel(s, 0 if s > 1 else 4.1, .24, 9.7 if s > 1 else 5.6, TRIM, .08)

    # Recessed corner entrance under the upper floor.
    c, a = (inland(-HALF), -HALF), (inland(-HALF) - 6.5, -HALF)
    b = wall.xy(open_to)
    m.tri((*c, 4.1), (*a, 4.1), (*b, 4.1), "c9c6bb")
    m.box(c[0] - 1.15, c[1] + .5, 0, 1.0, .9, 4.1, SIDING)
    m.box(c[0] - 1.15, c[1] + .5, 0, 1.15, 1.05, .55, TRIM)
    lobby = m.wall(a, b)
    lobby.panel(lobby.length / 2, 0, lobby.length, 4.1, TRIM, 0)
    for i in range(3):
        w = lobby.length / 3
        lobby.panel(w * (i + .5), .15, w - .3, 2.35, warm("e0bd86") if i < 2 else DARK, .05)
        lobby.panel(w * (i + .5), 2.75, w - .3, 1.05, DARK, .05)
        if m.detail:
            lobby.panel(w * (i + .5), .15, .09, 2.35, TRIM, .08)
    m.light(c[0] - 2.8, c[1] + 2, 3.6, 6.5, "ffcf8c")


def south_side(m):
    v = -HALF
    x0, x1 = bay(v), inland(v)
    wall = m.wall((x0, v), (x1, v))
    size = wall.length
    shop = x1 - 6.5 - x0
    m.quad(wall.pt(0, 0), wall.pt(shop, 0), wall.pt(shop, 4.1), wall.pt(0, 4.1), SIDING)
    m.quad(wall.pt(0, 4.1), wall.pt(size, 4.1), wall.pt(size, 8.2), wall.pt(0, 8.2), SIDING)
    boards(m, wall, .6, 7.7, upto=shop)
    # Bayward half, with its strip of small transoms over the doors.
    for i, (s, w) in enumerate(((1.7, 1.0), (5.3, 1.0), (9.6, 3.0), (13.3, 3.0), (17.0, 3.0), (25, 2.5),
                                (31, 1.1), (34, 1.1), (49, 2.9), (58, 3.0), (72, 3.0), (76, 3.0))):
        window(m, wall, s, 5.15, w, 1.7, max(1, round(w / .8)), (1, i))
    wall.panel(29, 3.42, 50, .62, LIME, .05)
    if not m.detail:
        wall.panel(26.1, 3.5, 43.8, .46, TRIM, .09)
        wall.panel(26.1, 3.57, 43.6, .32, DARK, .12)
    for i in range(17 if m.detail else 0):
        s = 5.5 + i * 2.94
        if i in (15, 16):
            continue
        wall.panel(s, 3.5, 2.6, .46, TRIM, .09)
        n = 5
        for j in range(n):
            each = 2.5 / n
            wall.panel(s - 1.25 + each * (j + .5), 3.57, each - .1, .32, DARK, .12)
    barn_door(m, wall, 14.6)
    for s in (2.4, 25.3, 64):
        door(m, wall, s)
    for i, s in enumerate((35, 39.2, 50, 54.4)):
        storefront(m, wall, s, 3.7, (5, i, 2), 2.95 if i < 2 else 4.2)
    # Cafe half. Shop windows sit under the terrace.
    for i in range(6):
        storefront(m, wall, shop - 2.6 - i * 4.15, 3.6, (6, i), 3.6)
    for i in range(5):
        window(m, wall, size - 9.2 - i * 4.15, 4.95, 3.5, 2.1, 5, (2, i), .06)
    wall.panel(size - 4.2, 5.2, 3.6, 1.75, TRIM, .05)
    for i in range(5 if m.detail else 1):
        n = 5 if m.detail else 1
        wall.panel(size - 5.9 + 3.4 / n * (i + .5), 5.33, 3.4 / n - .13, 1.5, DARK, .1)
    wall.panel(size - 15, 4.02, 30, .16, LIME, .07)
    # Terrace.
    e0, e1, outer = 43.2, 61, -14.75
    mid, deep = (e0 + e1) / 2, -HALF - outer
    m.box(mid, (outer - HALF) / 2, 4.42, e1 - e0, deep, .42, STEEL)
    for z, h in ((5.85, .09), (5.1, .05)) if m.detail else ((5.55, .32),):
        m.box(mid, outer + .06, z, e1 - e0, .07, h, STEEL)
        for e in (e0, e1):
            m.box(e, (outer - HALF) / 2, z, .07, deep, h, STEEL)
    if m.detail:
        for i in range(37):
            m.box(e0 + (e1 - e0) * i / 36, outer + .06, 4.84, .05, .05, 1.0, STEEL, top=False, bottom=False)
        for e in (e0 + .3, e1 - .3):
            m.beam((e, outer + .5, 4.4), (e, -HALF, 2.9), .1, STEEL, 4)
        for i in range(6):
            m.box(e0 + 1.8 + i * 2.85, -12.6, 4.84, .8, .8, .72, "80868a", bottom=False)
    for i in range(6):
        e = e0 + 1.8 + i * 2.85
        m.column(e, -12.9, 6.85, 1.25, .5, "eee6d3", 8 if m.detail else 5, upper=.04)
        if m.detail:
            m.column(e, -12.9, 4.84, .035, 2.05, TRIM, 4, cap=False)


def north_side(m):
    v = HALF
    x0, x1 = bay(v), inland(v)
    wall = m.wall((x1, v), (x0, v))
    size = wall.length
    m.quad(wall.pt(0, 0), wall.pt(size, 0), wall.pt(size, 8.2), wall.pt(0, 8.2), SIDING)
    boards(m, wall, .6, 7.7)
    for i in range(3):
        storefront(m, wall, 3 + i * 4.8, 4.0, (7, i), 3.6)
        window(m, wall, 3 + i * 4.8, 5.05, 4.0, 1.75, 5, (3, i))
    wall.panel(7.6, 7.25, 15, .34, LIME, .06)
    wall.panel(size / 2, 4.02, size, .14, LIME, .06)
    # Notice board, left blank.
    wall.panel(24, 4.7, 7.2, 2.5, TRIM, .06)
    wall.panel(24, 4.85, 6.9, 2.2, "4e5c5d", .1)
    # Side rooms beside Pier 60, then the bayward gallery.
    for i, s in enumerate((36, 41, 46, 51, 56, 61, 66)):
        window(m, wall, s, 5.15, 3.0, 1.5, 4, (8, i))
    for i, (s, w) in enumerate(((84.5, 1.2), (89, 1.2), (92, 1.1), (95, 4.2), (98, 1.1), (101, 1.1), (104.4, 4.6),
                                (108, 1.2), (112, 1.2), (115.5, 4.3), (120, 3.2))):
        window(m, wall, s, 5.05, w, 1.9, max(1, round(w / .9)), (4, i, 1))
    if not m.detail:
        wall.panel(96.5, 3.35, 51.6, .5, TRIM, .09)
        wall.panel(96.5, 3.43, 51.4, .34, DARK, .12)
    for i in range(18 if m.detail else 0):
        s = 72 + i * 2.88
        wall.panel(s, 3.35, 2.6, .5, TRIM, .09)
        n = 5
        for j in range(n):
            each = 2.5 / n
            wall.panel(s - 1.25 + each * (j + .5), 3.43, each - .1, .34, DARK, .12)
    barn_door(m, wall, 80.5)
    for s in (93.5, 100.3, 106, 115):
        door(m, wall, s, 2.2 if s in (100.3, 106) else 1.3)


def bay_front(m):
    wall = m.wall((bay(HALF), HALF), (bay(-HALF), -HALF))
    size = wall.length
    k = size / 22
    m.quad(wall.pt(0, 0), wall.pt(size, 0), wall.pt(size, 9.1), wall.pt(0, 9.1), SIDING)
    front(m, wall, [(0, 9.76), (2.1 * k, 9.76)], 8.2, SIDING, 0, .4)
    front(m, wall, [(19.9 * k, 9.76), (size, 9.76)], 8.2, SIDING, 0, .4)
    outline = arch(m, wall, 11.95, 11.95, 7.2, 3.72, 8.95)
    front(m, wall, outline, 8.2, SIDING, .05, .45)
    arch_boards(m, wall, outline, 9.4, 15.0, .05)
    roundel(m, wall, size / 2, 13.2, 1.15, .05)
    wall.panel(size / 2, 11.62, 17.8 * k, .1, LIME, .12)
    # Low addition with a shed roof and shallow framed bays.
    lo, hi = -9.1, 6.9
    outer = [(porch(hi), hi), (porch(lo), lo)]
    base = m.wall(*outer)
    m.quad(base.pt(0, 0), base.pt(base.length, 0), base.pt(base.length, 7.85), base.pt(0, 7.85), SIDING)
    for v, flip in ((lo, False), (hi, True)):
        p = [(porch(v), v, 0), (bay(v), v, 0), (bay(v), v, 8.95), (porch(v), v, 7.85)]
        m.quad(*(p[::-1] if flip else p), SIDING)
    m.quad((porch(lo) - .35, lo - .25, 7.78), (bay(lo) - .05, lo - .25, 9.0),
           (bay(hi) - .05, hi + .25, 9.0), (porch(hi) - .35, hi + .25, 7.78), ROOF)
    base.box(base.length / 2, 7.55, base.length + .4, .2, .24, "58605e", .25)
    boards(m, base, .6, 7.4)
    for i in range(5):
        base.panel(base.length * (i + .5) / 5, .3, .22, 7.1, SEAM, .06)


def pier(m):
    ground = PLACE["lot"]["ground"]
    m.cap(list(ground), .09, DECK)
    # Pump house on the outer corner.
    m.box(-51.95, -17.8, .09, 6.7, 4.0, 2.75, SIDING, top=False)
    m.quad((-55.6, -20.05, 2.72), (-48.4, -20.05, 2.72), (-48.4, -15.6, 3.02), (-55.6, -15.6, 3.02), "c9cbc4")
    m.box(-51.95, -20.0, 2.55, 7.2, .1, .18, TRIM)
    # Rail around the open apron and its globe lamps.
    path = [(66, -15.6), (57, -15.6)], [(44, -15.6), (-48, -15.6)], [(-55.7, -15.6), (-58.9, -15.6), (-93.3, 15.1), (-44.3, 15.1)]
    for line in path:
        for z in ((1.15, .7) if m.detail else (1.1,)):
            m.rail([(*p, z) for p in line], .045, STEEL, 4 if m.detail else 3)
        if m.detail:
            for a, b in zip(line, line[1:]):
                n = max(1, round(sqrt((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) / 2.6))
                for i in range(n):
                    x, y = (p + (q - p) * i / n for p, q in zip(a, b))
                    m.box(x, y, .09, .08, .08, 1.05, STEEL, top=False, bottom=False)
    lamps = [(x, -15.1) for x in range(-40, 66, 15)] + [(-66, -8.2), (-77, 1.6), (-88, 11.4), (-72, 14.5), (-56, 14.5)]
    for x, y in lamps:
        m.column(x, y, .09, .07, 3.7, "303a3c", 5 if m.detail else 3, cap=False)
        m.light(x, y, 4.0, 4.2, "ffd59a", True)
    if m.detail:
        for i in range(5):
            e, v = -65 - i * 4.4, -4.6 + i * 3.9
            m.box(e, v, .09, 1.9, .6, .45, "8a7257", atan2(30.7, -34.4))


def build(m):
    pier(m)
    south_side(m)
    north_side(m)
    street_front(m)
    bay_front(m)
    roofs(m)
    equipment(m)
