"""Geylang Serai Market, the two-storey market and food centre of 2009.

The origin is the pinned position near the middle of the hall. Changi Road is on
the negative Y side. The plan extent follows an approximate inferred footprint.
Every height and roof depth is an estimate by eye.
"""
from art import glass, metal, standing_seam, warm

PLACE = dict(
    name="Geylang Serai Market",
    at=[103.8982195, 1.3166958],
    angle=12,
    group="attraction",
    view=[-4, -4, 7, 18.75, 65, 12],
    detail=70,
    replace=[[[-76.5, -20], [-6.7, -20], [-6.7, -23], [18.4, -23], [18.4, -20], [71, -20],
              [71, 8.3], [54.8, 8.3], [54.8, 17.8], [-20.4, 17.8], [-20.4, 25.2],
              [-39.4, 25.2], [-39.4, 17.8], [-76.5, 17.8]]],
    lot=dict(ground=[[-77.2, -20.7], [-7.4, -20.7], [-7.4, -23.6], [19, -23.6], [19, -20.7],
                     [71.7, -20.7], [71.7, 9], [55.5, 9], [55.5, 18.5], [-19.7, 18.5], [-19.7, 25.9],
                     [-40.1, 25.9], [-40.1, 18.5], [-77.2, 18.5]], surface="plaza"),
)

ROOF = standing_seam("a94640")
FASCIA = "8f3735"
RIDGE = "9a3d39"
UNDER = "b9a994"
TIMBER = "50332c"
CREAM = "ddd4c1"
WALL = "d6cdba"
SLAB = "c9bda8"
LOUVRE = metal("a99a78")
STEEL = metal("a5a9a8")
VOID = "3a322e"
SHUTTER = "9b8d7a"
PANE = glass("35424a")
LAMP = warm("6d5a45")
PATTERN = "d8cdb2"

W, E = -57.5, 54.8                 # the long hall, between the two end wings
BAYS = 18
STEP = (E - W) / BAYS
LEVEL = 5.6                       # upper floor
DORMERS = (-45, -25, 31, 47)      # the patterned cross gables
GATE = 5.85                       # centre of the wide entrance gable


def face(m, points, normal, tint):
    """One flat polygon, wound so that it looks along `normal`."""
    a, b, c = points[:3]
    u, v = [q - p for p, q in zip(a, b)], [q - p for p, q in zip(a, c)]
    n = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    if sum(p * q for p, q in zip(n, normal)) < 0:
        points = points[::-1]
    for i in range(1, len(points) - 1):
        m.tri(points[0], points[i], points[i + 1], tint)


def sheet(m, points, t=.34, top=ROOF, under=UNDER, edge=FASCIA):
    """A thin sloping roof plane with a deep painted fascia."""
    low = [(x, y, z - t) for x, y, z in points]
    face(m, points, (0, 0, 1), top)
    face(m, low, (0, 0, -1), under)
    cx, cy = (sum(p[i] for p in points) / len(points) for i in (0, 1))
    for i, a in enumerate(points):
        j = (i + 1) % len(points)
        b = points[j]
        out = ((a[0] + b[0]) / 2 - cx, (a[1] + b[1]) / 2 - cy, 0)
        # Use the edge normal in plan, pointing away from the middle.
        n = (b[1] - a[1], a[0] - b[0], 0)
        if n[0] * out[0] + n[1] * out[1] < 0:
            n = (-n[0], -n[1], 0)
        face(m, [a, b, low[j], low[i]], n, edge)


def pitched(m, x, half, ridge, eave, y0, y1, prow=1.4, prow1=0.):
    """A steep roof along Y. Its ridge reaches out past the eaves."""
    for s in (-1, 1):
        sheet(m, [(x, y0 - prow, ridge), (x + s * half, y0, eave),
                  (x + s * half, y1, eave), (x, y1 + prow1, ridge)])
        if m.detail:                                   # purlins under the open rake
            for k in (.3, .55, .8):
                px, pz = x + s * half * k, ridge + (eave - ridge) * k - .46
                m.box(px, y0 + .9, pz - .1, .16, 2.6, .2, TIMBER, top=False)
    m.box(x, (y0 - prow + y1 + prow1) / 2, ridge - .1, .5, y1 + prow1 - y0 + prow, .26, RIDGE, bottom=False)


def gable(m, x, y, half, base, top, side, kind):
    """The screen set back under a roof end. Patterned panels or open slats."""
    n = (0, side, 0)
    face(m, [(x - half, y, base), (x + half, y, base), (x, y, top)], n,
         PATTERN if kind == "panel" else VOID)
    rise = top - base
    m.box(x, y + side * .08, base - .25, 2 * half, .3, .34, TIMBER)
    if not m.detail:
        if kind == "panel":                           # keep the dark weave as one bold figure
            for cx, k in ((0, .36), (-.42, .17), (.42, .17)):
                diamond(m, x + cx * half, y + side * .05, base + rise * k, half * .19, rise * .16, side, TIMBER)
        return
    if kind == "slats":
        count = int(half * 2 / .62)
        for i in range(1, count):
            px = -half + 2 * half * i / count
            h = rise * (1 - abs(px) / half)
            if h > .3:
                q = y + side * .07
                face(m, [(x + px - .1, q, base), (x + px + .1, q, base),
                         (x + px + .1, q, base + h), (x + px - .1, q, base + h)], n, "80624f")
        return
    w = half / 4.0
    h = rise / 4.0
    for row in range(4):
        for col in range(-3, 4):
            if (row + col) % 2:
                continue
            cx, cz = col * w, (row + .85) * h * .92
            if abs(cx) / half + (cz + h * .5) / rise > 1.02:
                continue
            for k, tint, d in ((.88, TIMBER, .05), (.58, PATTERN, .09), (.28, TIMBER, .13)):
                diamond(m, x + cx, y + side * d, base + cz, w * k, h * k * .82, side, tint)
    for col in (-2, 0, 2):                            # frame posts between the panels
        px = col * w
        top_z = rise * (1 - abs(px) / half)
        q = y + side * .16
        face(m, [(x + px - .06, q, base), (x + px + .06, q, base),
                 (x + px + .06, q, base + top_z), (x + px - .06, q, base + top_z)], n, TIMBER)


def diamond(m, x, y, z, w, h, side, tint):
    face(m, [(x - w, y, z), (x, y, z - h), (x + w, y, z), (x, y, z + h)], (0, side, 0), tint)


def panel(m, x, y, z, w, h, side, tint):
    face(m, [(x - w / 2, y, z), (x + w / 2, y, z), (x + w / 2, y, z + h), (x - w / 2, y, z + h)],
         (0, side, 0), tint)


def occupied(i, floor, side):
    return (i * 7 + floor * 5 + (side > 0) * 3) % 11 in (0, 2, 5, 6)


def front(m, s, spans):
    """One long side: shops, lower canopy, open gallery and raking struts."""
    for a, b in spans:
        length, mid = b - a, (a + b) / 2
        sheet(m, [(a, s * 20, 4.35), (b, s * 20, 4.35), (b, s * 15.2, 5.45), (a, s * 15.2, 5.45)], .42)
        # Beside the entrance the upper canopy runs on until it meets the big roof.
        ua, ub = (a - 4.6 if s < 0 and a == 18.4 else a), (b + 4.6 if b == -6.7 else b)
        sheet(m, [(ua, s * 20, 8.95), (ub, s * 20, 8.95), (ub, s * 12.7, 10.45), (ua, s * 12.7, 10.45)], .36)
        m.box(mid, s * 16.6, LEVEL + .95, length, .1, .12, STEEL)
        if m.detail:
            m.box(mid, s * 16.6, LEVEL + .5, length, .05, .06, STEEL, bottom=False)
            count = int(length / 1.55)
            for i in range(count + 1):
                m.box(a + length * i / count, s * 16.6, LEVEL, .06, .06, .95, STEEL, top=False, bottom=False)
            for y, z in ((18.4, 8.88), (16.2, 9.33), (14.1, 9.76)):
                m.box(mid, s * y, z - .22, length, .14, .22, TIMBER, top=False)
    for i in range(BAYS + 1):
        x = W + STEP * i
        if not any(a - .2 <= x <= b + .2 for a, b in spans):
            continue
        m.box(x, s * 17.2, 0, .46, .46, 4.6, TIMBER, top=False, bottom=False)
        m.beam((x, s * 16.7, LEVEL - .1), (x, s * 18.7, 8.9), .17, TIMBER, 4)
        if m.detail:
            m.beam((x, s * 19.6, 8.72), (x, s * 12.9, 10.02), .15, TIMBER, 4)
    for i in range(BAYS):
        x = W + STEP * (i + .5)
        if not any(a <= x <= b for a, b in spans):
            continue
        lit = occupied(i, 0, s)
        panel(m, x, s * 14.06, .15, STEP - .7, 2.75, s, SHUTTER if i % 5 == 3 and not lit else VOID)
        if lit:
            panel(m, x - .5, s * 14.12, .95, 2.9, 1.65, s, LAMP)
        panel(m, x, s * 14.14, 3.0, STEP - .7, .62, s, ("72545a", "8a7a5a", "536a68")[i % 3])
        up = occupied(i, 1, s)
        panel(m, x, s * 12.56, LEVEL + .15, STEP - .5, 2.5, s, VOID)
        if up:
            panel(m, x + .4, s * 12.62, LEVEL + 1.15, 2.7, 1.2, s, LAMP)
        if m.detail:
            if i % 3 == 1:                            # timber blinds along the gallery
                panel(m, x - .4, s * 16.72, LEVEL + .2, 3.4, 1.9, s, "c6a77c")
            m.column(x, s * 18.0, 7.75, .24, .36, LAMP if up else UNDER, 6, .1)
            m.beam((x, s * 18.0, 8.1), (x, s * 18.0, 9.0), .035, TIMBER, 3)
            m.column(x, s * 18.0, 3.25, .2, .45, CREAM, 6)
            panel(m, x, s * 20.05, 4.02, .7, .16, s, "d0ccc2")
    for i in (2, 5, 14, 16):
        m.light(W + STEP * (i + .5), s * 18.4, 1.6, 4.0, "ffc98d")


def hall(m):
    mid, length = (W + E) / 2, E - W
    m.box(mid, 0, 0, length, 28, LEVEL - .35, WALL, top=False, bottom=False)
    m.box(mid, 0, LEVEL - .35, length, 34.6, .35, SLAB)
    m.box(mid, 0, LEVEL, length, 25, 5.75, WALL, top=False, bottom=False)
    for s in (-1, 1):
        panel(m, mid, s * 12.56, 10.45, length - .4, .8, s, LOUVRE)
        if m.detail:
            for i in range(BAYS * 2 + 1):
                m.box(W + .3 + (length - .6) * i / (BAYS * 2), s * 12.62, 10.4, .16, .16, .9, TIMBER,
                      top=False, bottom=False)
    for s in (-1, 1):                                 # long roof behind the cross gables
        sheet(m, [(W - .5, s * 14, 11.25), (E + 1, s * 14, 11.25), (E + 1, 0, 15.2), (W - .5, 0, 15.2)], .3)
    m.box(mid, 0, 15.1, length, .5, .26, RIDGE, bottom=False)
    for x, n in ((W - .05, -1), (E + .05, 1)):
        face(m, [(x, -12.5, 11.2), (x, 12.5, 11.2), (x, 0, 14.9)], (n, 0, 0), LOUVRE)
    for x in DORMERS:
        pitched(m, x, 7.4, 18.0, 11.35, -15.4, 15.4, 1.8, 1.8)
        for s in (-1, 1):
            gable(m, x, s * 13.6, 6.5, 11.45, 17.3, s, "panel")
    front(m, -1, [(W, -6.7), (18.4, E)])
    front(m, 1, [(W, -39.4), (-20.4, E)])


def stairs(m, x, y0, y1, width):
    """A straight flight up to the food centre, with dark railings."""
    n = 14 if m.detail else 5
    for i in range(n):
        d = (y1 - y0) / n
        z = LEVEL * (i + 1) / n
        m.box(x, y0 + d * (i + .5), 0, width, d, z, SLAB, bottom=False)
    for s in (-1, 1):
        px = x + s * (width / 2 + .06)
        m.beam((px, y0, 1.05), (px, y1, LEVEL + 1.05), .09, TIMBER, 4)
        if m.detail:
            for i in range(1, 9):
                q = i / 9
                y = y0 + (y1 - y0) * q
                m.beam((px, y, LEVEL * q), (px, y, LEVEL * q + 1.05), .04, TIMBER, 3)


def post(m, x, y, h):
    m.box(x, y, 0, .85, .85, h, WALL, top=False, bottom=False)
    if m.detail:
        for s in (-1, 1):
            panel(m, x, y + s * .44, .7, .26, h - 1.5, s, TIMBER)


def entrance(m):
    """The wide gable beside the footbridge landing."""
    pitched(m, GATE, 12.5, 15.1, 5.9, -23.0, -8, 1.7, 7.6)
    gable(m, GATE, -21.2, 7.8, 9.1, 14.6, -1, "slats")
    for x in (-7.2, 7.2):
        for y in (-20.8, -14.8):
            post(m, GATE + x, y, 9.2)
    m.box(GATE, -20.8, 8.6, 15.2, .4, .4, TIMBER)
    stairs(m, GATE, -21, -13, 4.2)
    for i, x in enumerate((-9, -4.8, 4.8, 9)):
        panel(m, GATE + x, -14.08, .3, 3.2, 2.6, -1, LAMP if i in (1, 3) else VOID)
    panel(m, GATE, -12.6, LEVEL + .15, 20, 2.7, -1, VOID)
    panel(m, GATE + 3.8, -12.66, LEVEL + .9, 3, 1.5, -1, LAMP)
    m.light(GATE, -19, 7.2, 9, "ffcf98")


def west(m):
    """Four stepped gables climbing back from the street corner."""
    x, half = -67.2, 9.6
    steps = [(-19.6, -8.5, 12.7), (-13.2, -2.5, 14.5), (-6.8, 3.5, 16.3), (-.4, 18.2, 18.0)]
    for i, (y0, y1, ridge) in enumerate(steps):
        pitched(m, x, half, ridge, ridge - 7.4, y0, y1, 1.6, 1.0 if i == 3 else 0)
        gable(m, x, y0 + 1.7, 7.3 if i else 6.8, ridge - 6.0 + (0 if i else .35), ridge - .55, -1,
              "panel" if i == 3 else "slats")
    for s in (-1, 1):
        for y, h in ((-18, 6.7), (-11.6, 8.5), (-5.2, 10.0)):
            post(m, x + s * 6.6, y, h)
        if m.detail:
            for y, z in ((-18, 5.0), (-11.6, 6.8)):
                m.beam((x + s * 6.6, y, z - .9), (x + s * 8.6, y, z + .7), .15, TIMBER, 4)
    stairs(m, x + 1.5, -14.5, -3.4, 3.6)
    m.box(x, 7.4, 0, 18, 21.4, 7.2, WALL, bottom=False)
    m.box(x, 9.2, 7.2, 17.6, 17.4, 3.3, LOUVRE, bottom=False)
    gable(m, x, 17.2, 8.2, 11.2, 17.3, 1, "panel")
    if m.detail:
        for i in range(8):
            m.box(x - 8.84, .7 + 2.4 * i, 7.2, .14, .14, 3.2, STEEL, top=False, bottom=False)
        for z in (7.8, 8.5, 9.2, 9.9):
            m.box(x - 8.84, 9.2, z, .08, 17.2, .1, STEEL)
    for i, y in enumerate((1, 6, 11, 15)):            # small rooms on the service side
        q = x - 9.05
        face(m, [(q, y - .8, 4.3), (q, y + .8, 4.3), (q, y + .8, 5.8), (q, y - .8, 5.8)],
             (-1, 0, 0), LAMP if i == 1 else PANE)
    face(m, [(x - 9.04, 3, .1), (x - 9.04, 13, .1), (x - 9.04, 13, 3.1), (x - 9.04, 3, 3.1)], (-1, 0, 0), VOID)
    m.box(x - 9.3, 8, 3.25, 1.2, 14, .3, CREAM)
    panel(m, x - 5.5, -3.36, .2, 4.5, 2.8, -1, LAMP)
    panel(m, x + 6.3, -3.36, .2, 3.6, 2.8, -1, VOID)
    m.light(x, -15, 5.2, 8, "ffcf98")


def east(m):
    """The smaller end wing. Its plan is known but its roof is an estimate."""
    x = 63.2
    pitched(m, x, 8.5, 13.0, 6.3, -19, -6.5, 1.3)
    pitched(m, x, 8.5, 15.0, 8.3, -8.6, 8.2, 1.4)
    gable(m, x, -17.4, 6.4, 7.5, 12.4, -1, "slats")
    gable(m, x, -7, 6.7, 9.4, 14.4, -1, "slats")
    gable(m, x, 7.45, 6.9, 9.0, 14.4, 1, "panel")
    for s in (-1, 1):
        for y in (-17.6, -12):
            post(m, x + s * 6.2, y, 7.4)
    stairs(m, x, -15.8, -7, 3.6)
    m.box(x - .4, .3, 0, 15.6, 14.4, 8.7, WALL, bottom=False)
    q = x + 7.44
    for i, y in enumerate((-4, 0, 4)):
        for z in (1.4, 5.9):
            face(m, [(q, y - 1.1, z), (q, y + 1.1, z), (q, y + 1.1, z + 1.5), (q, y - 1.1, z + 1.5)],
                 (1, 0, 0), LAMP if (i, z) in ((0, 5.9), (2, 1.4)) else PANE)


def north(m):
    """The low porch on the housing side."""
    x = -29.9
    m.box(x, 19.4, 0, 16.4, 10.4, 5.1, WALL, top=False, bottom=False)
    for s in (-1, 1):
        sheet(m, [(x, 12.7, 10.4), (x + s * 9.5, 12.7, 6.0), (x + s * 9.5, 25.2, 6.0), (x, 26, 10.4)])
    gable(m, x, 24.62, 8.2, 5.2, 9.75, 1, "panel")
    for i, dx in enumerate((-5.2, 0, 5.2)):
        panel(m, x + dx, 24.66, .2, 4, 3.4, 1, LAMP if i == 1 else SHUTTER)


def build(m):
    hall(m)
    entrance(m)
    west(m)
    east(m)
    north(m)
