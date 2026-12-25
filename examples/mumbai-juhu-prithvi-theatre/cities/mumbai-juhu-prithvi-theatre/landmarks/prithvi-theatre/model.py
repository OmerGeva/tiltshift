"""Prithvi Theatre, Juhu. Entrance court on the west, open-air cafe on the south.

Metres. The auditorium roof spans north to south on lattice frames that stand
outside the walls. Published stage figures set the scale of the hall. The
envelope, heights and orientation are estimates, listed in source.json.
"""
from art import glass, leaf, lit, metal, pavers, standing_seam, warm

WEST, EAST, EAVE_Y = -9.5, 11.0, 10.9
RIDGE, EAVE = 9.4, 6.2
FRAMES = (-9.5, -4.3, 0.85, 6.0, 11.0)

PLACE = dict(
    name="Prithvi Theatre",
    at=[72.82572, 19.10622],
    angle=1.5,
    group="attraction",
    view=[-3, -2, 3.2, 20.1, 58, 52],
    replace=[[(-14.5, -0.5), (-9.5, -5.5), (-9.5, -9.5), (11, -9.5), (11, -3.5),
              (12.8, -3.5), (12.8, 4), (17, 4), (17, 8.5), (11, 8.5), (11, 10),
              (-9.5, 10), (-9.5, 8.5), (-14.5, 8.5)]],
    lot=dict(ground=[-20.5, -16, 17.3, 12.2], surface="plaza"),
)

WALL = "84909b"
UPPER = "909ca6"
PLINTH = "434a52"
FASCIA = "c9cecf"
STEEL = metal("23282d")
ROOF = standing_seam("aeb6b8")
SOFFIT = "4a5056"
SLATE = pavers("5b636a")
BRICKS = pavers("93655a")
TIMBER = "33302e"
RED = "a8392f"


def roof(y):
    return RIDGE - (RIDGE - EAVE) * abs(y) / EAVE_Y


def edges(ring):
    return zip(ring, ring[1:] + ring[:1])


def hall(m):
    """Foyer, auditorium and backstage share one pitched roof."""
    ring = [(WEST, -8.5), (-8.5, -9.5), (-5.3, -9.5), (-4.3, -8.5), (-4.3, -5.5),
            (EAST, -5.5), (EAST, 9), (10, 10), (-8.5, 10), (WEST, 9)]
    for a, b in edges(ring):
        cuts = [a, b]
        if a[1] * b[1] < 0:
            cuts = [a, (a[0], 0), b]
        for p, q in zip(cuts, cuts[1:]):
            m.quad((*p, 0.9), (*q, 0.9), (*q, roof(q[1]) - 0.12), (*p, roof(p[1]) - 0.12), WALL)
            m.quad((*p, 0), (*q, 0), (*q, 0.9), (*p, 0.9), PLINTH)
    w, e = WEST - 0.55, EAST + 0.55
    for s in (-1, 1):
        y = s * (EAVE_Y + 0.3)
        z = roof(y)
        low, top = sorted(((y, z), (0, RIDGE)))
        m.quad((w, *low), (e, *low), (e, *top), (w, *top), ROOF)
        d = 0.16
        m.quad((w, top[0], top[1] - d), (e, top[0], top[1] - d),
               (e, low[0], low[1] - d), (w, low[0], low[1] - d), SOFFIT)
        m.box((w + e) / 2, y, z - 0.2, e - w, 0.16, 0.24, metal("707a80"))
        for x in (w, e):
            m.beam((x, y, z - 0.06), (x, 0, RIDGE - 0.06), 0.11, STEEL, 4)
    m.box((w + e) / 2, 0, RIDGE - 0.06, e - w, 0.5, 0.16, metal("8e979b"))


def frames(m):
    """Laced steel columns outside the walls, tied to the roof."""
    for x in FRAMES:
        for s in (-1, 1):
            inner, outer = s * 10.25, s * 10.95
            for y in (inner, outer):
                m.box(x, y, 0, 0.13, 0.13, roof(y) - 0.16, STEEL, top=False, bottom=False)
            if m.detail:
                n = 8
                h = roof(outer) - 0.3
                for i in range(n):
                    a, b = (inner, outer) if i % 2 else (outer, inner)
                    m.beam((x, a, h * i / n), (x, b, h * (i + 1) / n), 0.035, STEEL, 3)
    # The rake girder shows against both gables.
    for x in (WEST - 0.22, EAST + 0.22):
        for s in (-1, 1):
            m.beam((x, s * 10.9, roof(10.9) - 0.85), (x, 0, RIDGE - 0.85), 0.07, STEEL, 4)
            if m.detail:
                for i in range(14):
                    a, b = 10.9 * i / 14, 10.9 * (i + 1) / 14
                    lift = (0.85, 0.2) if i % 2 else (0.2, 0.85)
                    m.beam((x, s * a, roof(a) - lift[0]), (x, s * b, roof(b) - lift[1]),
                           0.032, STEEL, 3)
    # Purlins cross the open cafe bay between the foyer and the machine room.
    for y in (-10.6, -8.1):
        m.box(3.35, y, roof(y) - 0.42, 15.3, 0.12, 0.2, STEEL)


def pane(m, wall, s, z, w, h, on=False, bars=2):
    wall.panel(s, z, w, h, TIMBER, 0.04)
    n = bars + 1
    step = (w - 0.14) / n
    for i in range(n):
        lamp = on and i != 1
        wall.panel(s - w / 2 + 0.07 + step * (i + 0.5), z + 0.07, step - 0.07, h - 0.14,
                   warm("a89a82") if lamp else glass("33424e"), 0.07)
    if m.detail:
        wall.box(s, z - 0.08, w + 0.16, 0.16, 0.08, FASCIA, 0.08)


def west_block(m):
    """Lobby and washrooms with the dressing rooms above."""
    x, y, w, d = -12, 4, 5, 9
    m.box(x, y, 0, w, d, 0.9, PLINTH, top=False, bottom=False)
    m.box(x, y, 0.9, w, d, 6.3, UPPER, top="7d868d", bottom=False)
    for a, b, c, e in ((x, -0.42, w, 0.16), (x, 8.42, w, 0.16), (-14.42, y, 0.16, d - 0.32)):
        m.box(a, b, 7.2, c, e, 0.38, UPPER)
    west = m.wall((-14.5, 8.5), (-14.5, -0.5))
    pane(m, west, 2.1, 4.9, 1.5, 1.0, True, 1)
    pane(m, west, 5.0, 4.9, 1.5, 1.0, False, 1)
    west.panel(1.5, 0.05, 1.25, 2.25, TIMBER, 0.05)
    for s in (4.8, 6.0, 7.2):
        west.panel(s, 2.2, 0.62, 0.5, glass("33424e"), 0.05)
    south = m.wall((-14.5, -0.5), (-9.5, -0.5))
    south.panel(3.9, 4.28, 0.85, 1.85, TIMBER, 0.05)
    north = m.wall((-9.5, 8.5), (-14.5, 8.5))
    pane(m, north, 2.5, 4.9, 1.5, 1.0, False, 1)
    # Condensers for the air-conditioned hall.
    for cy in (2.6, 4.6, 6.6):
        m.box(-12.4, cy, 7.28, 1.15, 1.25, 0.95, metal("b7bdbd"))
        if m.detail:
            m.column(-12.4, cy, 8.24, 0.42, 0.05, metal("4b545a"), 10)
            m.box(-12.4, cy, 7.2, 1.0, 1.1, 0.08, PLINTH)


def porch(m):
    """The splayed porch between the west block and the foyer doors."""
    a, b, c = (-14.5, -0.5), (-9.5, -5.7), (-9.5, -0.5)
    m.prism([a, b, c], 2.95, 4.2, FASCIA, cap="98a1a7")
    m.tri((*c, 2.94), (*b, 2.94), (*a, 2.94), "e3ddcf")
    m.cap([a, b, c], 0.17, SLATE)
    m.sides([a, b, c], 0, [a, b, c], 0.17, "71787d")
    # Foyer front: dark gates with diagonal slats and a view into the gallery.
    front = m.wall((WEST, -0.5), (WEST, -8.5))
    front.panel(2.6, 0.17, 4.5, 2.75, "24262a", 0.03)
    front.panel(2.6, 0.24, 1.9, 2.45, warm("a98f6b"), 0.05)
    for s in (0.95, 4.25):
        front.panel(s, 0.24, 1.05, 2.45, glass("3b4248"), 0.05)
    if m.detail:
        for left, way in ((0.38, 1), (1.65, -1), (2.62, 1), (3.7, -1)):
            for i in range(9):
                z = 0.28 + i * 0.25
                p, q = (z, z + 0.42) if way > 0 else (z + 0.42, z)
                m.beam(front.pt(left, p, 0.1), front.pt(left + 0.92, q, 0.1), 0.024, TIMBER, 3)
        for s in (0.36, 1.6, 2.6, 3.62, 4.68):
            front.box(s, 0.17, 0.07, 0.08, 2.7, TIMBER, 0.1)
        m.box(-10.9, -1.95, 2.7, 0.5, 0.5, 0.22, lit("ffe0ac"))
    m.light(-10.9, -1.95, 2.6, 4.2, "ffcf94")
    # Upper windows over the porch, then the blank notice panel by the doors.
    pane(m, front, 2.55, 5.25, 2.3, 0.85, True, 2)
    pane(m, front, 5.15, 5.4, 0.75, 0.85, False, 0)
    front.box(6.55, 1.0, 2.3, 0.12, 1.55, RED, 0.08)
    front.panel(6.55, 1.12, 2.06, 1.14, "2f3334", 0.15)
    if m.detail:
        for i in range(9):
            front.box(5.55 + i * 0.25, 2.6, 0.09, 0.09, 0.09, lit("ffcf8a"), 0.13)


def service(m):
    """Low rooms on the east side and the machine room by the cafe."""
    m.box(14, 6.25, 0, 6, 4.5, 3.3, WALL, top="7d868d", bottom=False)
    m.box(14, 4.05, 3.3, 6, 0.14, 0.25, UPPER)
    m.box(16.93, 6.25, 3.3, 0.14, 4.5, 0.25, UPPER)
    m.box(14, 8.43, 3.3, 6, 0.14, 0.25, UPPER)
    side = m.wall((11, 4), (17, 4))
    side.panel(1.1, 0.05, 1.2, 2.2, TIMBER, 0.05)
    outer = m.wall((17, 4), (17, 8.5))
    for s in (0.8, 2.25, 3.7):
        outer.panel(s, 2.2, 0.65, 0.5, glass("33424e"), 0.05)
    # Enclosed exit stair with a sloping cover.
    ring = [(11, -5), (12.8, -3.2), (12.8, 4), (11, 4)]
    m.prism(ring, 0, 3.7, WALL, cap="7d868d")
    m.wall((12.8, -3.2), (12.8, 4)).panel(6.0, 0.05, 1.2, 2.2, TIMBER, 0.05)
    # Machine room.
    ring = [(6, -8.6), (6.9, -9.5), (10.1, -9.5), (11, -8.6), (11, -5.5), (6, -5.5)]
    m.prism(ring, 0, 3.7, PLINTH, cap="5a636b")
    m.wall((6.9, -9.5), (10.1, -9.5)).panel(1.6, 1.9, 2.0, 0.9, "2b3035", 0.05)
    # High hall windows, dark for performances.
    east = m.wall((EAST, -5.5), (EAST, 9))
    pane(m, east, 3.2, 5.0, 1.5, 0.8, False, 1)
    pane(m, east, 9.7, 5.0, 1.5, 0.8, True, 1)
    back = m.wall((10, 10), (-8.5, 10))
    for i, s in enumerate((1.7, 6.7, 11.8, 16.6)):
        pane(m, back, s, 4.4, 1.5, 0.75, i == 3, 1)


def cafe(m):
    """Counter, striped cloth canopies, tables and planting."""
    m.box(0.85, -6.5, 0, 5.6, 0.7, 1.08, RED, top="33383b")
    m.wall((-4.3, -5.5), (6, -5.5)).panel(5.15, 1.15, 5.4, 1.35, warm("b08d62"), 0.05)
    m.quad((-2.3, -7.7, 2.75), (4.0, -7.7, 2.75), (4.0, -5.55, 3.25), (-2.3, -5.55, 3.25), "4a4e52")
    m.quad((-2.3, -5.55, 3.2), (4.0, -5.55, 3.2), (4.0, -7.7, 2.7), (-2.3, -7.7, 2.7), "34383b")
    # Cloth sags between the eave and the planted south edge.
    steps = 4 if m.detail else 2
    for i in range(7):
        x = -4.0 + i * 2.15
        tint = "b5485a" if i % 2 else "35615f"
        pts = []
        for j in range(steps + 1):
            t = j / steps
            pts.append((-11.1 - 3.7 * t, 4.15 - 0.55 * t - 1.6 * t * (1 - t)))
        for (y1, z1), (y2, z2) in zip(pts, pts[1:]):
            m.quad((x, y2, z2), (x + 1.5, y2, z2), (x + 1.5, y1, z1), (x, y1, z1), tint)
            m.quad((x, y1, z1 - .03), (x + 1.5, y1, z1 - .03), (x + 1.5, y2, z2 - .03),
                   (x, y2, z2 - .03), tint)
    for x in (-4.3, 0.85, 6, 11):
        m.box(x, -14.85, 0, 0.11, 0.11, 3.75, STEEL)
        m.beam((x, -10.95, 4.25), (x, -14.85, 3.7), 0.05, STEEL, 4)
    m.box(3.35, -14.85, 3.6, 15.4, 0.1, 0.12, STEEL)
    for x in (-3.4, 1.0, 5.4, 9.8):
        m.box(x, -12.9, 0, 1.7, 0.75, 0.74, "3d3533", top="272a2c")
        for y in (-13.7, -12.1):
            m.box(x, y, 0, 1.7, 0.34, 0.45, RED)
        m.light(x, -12.9, 2.7, 2.7, "ffc47d", m.detail)
        if m.detail:
            for k in (-0.7, 0.05, 0.75):
                m.box(x + k, -11.3, 3.25, 0.1, 0.1, 0.1, lit("ffc982"))
                m.box(x + k, -14.7, 3.35, 0.1, 0.1, 0.1, lit("ffc982"))
    m.box(3.4, -15.5, 0, 17.2, 0.75, 0.55, RED, top="4a3b30")
    if m.detail:
        for i in range(17):
            m.ellipsoid(-4.7 + i * 1.02, -15.5, 1.25 + 0.2 * (i % 3), 0.62, 0.42, 0.95,
                        leaf("5f8445" if i % 2 else "4d7440"), 6, 4)
    else:
        m.box(3.4, -15.5, 0.55, 17, 0.7, 1.5, leaf("567c42"))


def grounds(m):
    m.cap([(-20.3, -15.8), (-5.6, -15.8), (-5.6, -9.9), (-9.5, -9.9), (-9.5, -5.7),
           (-14.5, -0.5), (-14.5, 8.6), (-20.3, 8.6)], 0.11, SLATE)
    m.cap([(-5.6, -15.8), (14.8, -15.8), (14.8, -5), (11, -5), (11, -5.5), (-4.3, -5.5),
           (-4.3, -9.9), (-5.6, -9.9)], 0.11, BRICKS)
    # Bookshop kiosk on the entrance court.
    m.box(-18.4, 2.6, 0, 2.5, 2.5, 2.6, "76808a", bottom=False)
    m.box(-18.4, 2.6, 2.6, 2.9, 2.9, 0.16, PLINTH)
    m.wall((-19.65, 1.35), (-17.15, 1.35)).panel(1.25, 0.85, 1.7, 1.3, warm("a08a69"), 0.05)
    # Low white court wall with an open entry rather than a gate.
    m.box(-15.6, -15.3, 0, 8.6, 0.28, 0.85, "d8d8d2", top="33383b")
    for x, y, h, kind in ((-18.6, -13.2, 9.5, "palm"), (-7.6, -14.4, 5.6, "oak"),
                          (-18.7, 7.0, 8.0, "oak"), (14.6, -12.8, 8.8, "oak"),
                          (15.4, -4.6, 6.4, "oak"), (13.6, -15.1, 9.0, "palm")):
        m.tree(x, y, 0, h, kind)
    m.light(-17.0, -6.6, 3.3, 3.6, "ffd19a")
    m.box(-17.0, -6.6, 0, 0.1, 0.1, 3.2, STEEL)
    m.box(-17.0, -6.6, 3.2, 0.36, 0.36, 0.22, lit("ffdca6"))


def build(m):
    hall(m)
    frames(m)
    west_block(m)
    porch(m)
    service(m)
    cafe(m)
    grounds(m)
